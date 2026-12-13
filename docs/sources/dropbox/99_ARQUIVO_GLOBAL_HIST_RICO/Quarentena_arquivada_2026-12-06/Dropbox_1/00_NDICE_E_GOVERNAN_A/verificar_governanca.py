#!/usr/bin/env python3
"""TRIPWIRE de governanca do Dropbox.

Compara o estado real de `00 — ÍNDICE E GOVERNANÇA` com SELO_GOVERNANCA.json.
Qualquer divergencia de content_hash = arquivo alterado depois do selo.

Uso: python3 verificar_governanca.py [--connector mcp_20101e25]
Saida: VERIFICADO / VIOLADO (exit 0 / 1)
"""
import json, subprocess, sys, argparse

def call(conn, tool, args):
    p = subprocess.run(["gsk","connector","call",conn,"-t",tool,"-a",json.dumps(args)],
                       capture_output=True, text=True, timeout=240)
    if p.returncode != 0: return {"error": (p.stderr or p.stdout)[-160:]}
    d = json.loads(p.stdout); raw = d.get("data")
    if isinstance(raw,str):
        try: raw=json.loads(raw)
        except Exception: pass
    if isinstance(raw,dict) and "content" in raw:
        t=raw["content"][0].get("text","")
        try: raw=json.loads(t)
        except Exception: raw={"text":t}
        if raw.get("isError"): return {"error": raw.get("text") or raw}
    return raw

def lst(conn, path):
    out, cur = [], None
    for _ in range(12):
        r = call(conn,"list_folder",{"cursor":cur} if cur else {"path":path,"recursive":False,"max_results":20})
        if r.get("error"): return []
        out += r.get("entries") or []
        if not r.get("has_more"): break
        cur = r.get("cursor")
    return out

def main():
    ap=argparse.ArgumentParser(); ap.add_argument("--connector",default="mcp_20101e25")
    ap.add_argument("--folder",default="ns:13849106449//00 — ÍNDICE E GOVERNANÇA")
    a=ap.parse_args()
    ents=[e for e in lst(a.connector,a.folder) if e.get("file")]
    selo_e=[e for e in ents if e["name"]=="SELO_GOVERNANCA.json"]
    if not selo_e:
        print("VIOLADO — SELO_GOVERNANCA.json ausente na pasta de governanca"); sys.exit(1)
    r=call(a.connector,"download_link",{"entries":[selo_e[0]["file_id"]],"expiration_in_sec":300})
    url=(r.get("entries") or [{}])[0].get("download_url")
    selo=json.loads(subprocess.run(["curl","-sL",url],capture_output=True,text=True).stdout)

    ids=[e["file_id"] for e in ents if e.get("file_id")]
    h={}
    for i in range(0,len(ids),20):
        rr=call(a.connector,"download_link",{"entries":ids[i:i+20],"expiration_in_sec":900})
        for e in (rr.get("entries") or []): h[e.get("id")]=e.get("content_hash")

    falhas, ok = [], 0
    for nm, meta in selo["arquivos"].items():
        cur = h.get(meta["file_id"])
        if cur == meta["content_hash"]: ok += 1
        else: falhas.append((nm, meta["content_hash"], cur))
    ignorar = set(selo.get("excluidos", [])) | {"SELO_GOVERNANCA.json"}
    for e in ents:
        if e["name"] not in selo["arquivos"] and e["name"] not in ignorar:
            falhas.append((e["name"], "ausente no selo", h.get(e.get("file_id"))))

    print(f"selo {selo['selo_sha256'][:16]} · gerado em {selo['gerado_em']}")
    for nm in selo.get("excluidos", []):
        print(f"  (excluído por design: {nm} — append-only)")
    if falhas:
        print(f"VIOLADO — {len(falhas)} divergencia(s), {ok} conferem")
        for nm, exp, cur in falhas:
            print(f"  ALTERADO/ADICIONADO: {nm}\n    esperado {exp}\n    atual    {cur}")
        sys.exit(1)
    print(f"VERIFICADO — nada foi alterado ({ok} arquivos conferem)")
    sys.exit(0)

if __name__ == "__main__":
    main()

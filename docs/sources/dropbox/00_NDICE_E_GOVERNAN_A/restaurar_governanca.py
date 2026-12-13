#!/usr/bin/env python3
"""Recria a pasta 00 — ÍNDICE E GOVERNANÇA a partir do pacote selado. NUNCA apaga nada."""
import json, os, subprocess, sys, argparse

MAP = {
 "NS-D_1.2.md": "NS-D 1.2 — Contrato de Pastas dos Drives.md",
 "_PADRAO_ESTRUTURA_v1.1.md": "_PADRAO_ESTRUTURA_v1.1.md",
 "padrao_raiz_manifest.json": "padrao_raiz_manifest.json",
 "SELO_GOVERNANCA.json": "SELO_GOVERNANCA.json",
 "leia_me.md": "LEIA-ME — GOVERNANÇA PROTEGIDA (NÃO ALTERAR).md",
 "verificar_governanca.py": "verificar_governanca.py",
 "NS-LOG-DRIVES.md": "NS-LOG-DRIVES.md",
}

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

def main():
    ap=argparse.ArgumentParser(); ap.add_argument("--bundle",default="./bundle")
    ap.add_argument("--connector",default="mcp_20101e25")
    ap.add_argument("--folder",default="ns:13849106449//00 — ÍNDICE E GOVERNANÇA")
    ap.add_argument("--apply", action="store_true", help="sem esta flag só mostra o plano")
    a=ap.parse_args()
    r=call(a.connector,"list_folder",{"path":a.folder,"recursive":False,"max_results":20})
    existentes={e["name"] for e in (r.get("entries") or [])}
    faltando=[(src,dst) for src,dst in MAP.items() if dst not in existentes]
    print(f"na pasta: {len(existentes)} arquivos | faltando: {len(faltando)}")
    for src,dst in faltando: print(f"  AUSENTE: {dst}")
    if not faltando: print("nada a restaurar — rode verificar_governanca.py"); return
    if not a.apply: print("\n(dry-run — use --apply para criar)"); return
    for src,dst in faltando:
        p=os.path.join(a.bundle,src)
        if not os.path.exists(p): print(f"  ERRO pacote sem {src}"); continue
        out=call(a.connector,"create_file",{"path":a.folder+"/"+dst,"content":open(p,encoding="utf-8").read()})
        print(f"  {'OK  ' if not out.get('error') else 'ERRO'} {dst}")
    print("\nagora rode: python3 verificar_governanca.py")

if __name__ == "__main__":
    main()


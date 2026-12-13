#!/usr/bin/env python3
"""Coleta LIVE da arvore do Dropbox via MCP (mcp_20101e25) -> dropbox_tree_live.json.

Envelope aninhado 2x: data(str) -> content[0].text(str) -> {entries, cursor}.
Pagina com max_results<=20: acima disso a resposta estoura o cap de 50 KB e trunca.
"""
import json, subprocess, sys, argparse, re, time

def call(args, connector):
    p = subprocess.run(["gsk", "connector", "call", connector, "-t", "list_folder",
                        "-a", json.dumps(args)], capture_output=True, text=True, timeout=180)
    if p.returncode != 0:
        print("ERRO", p.stderr[-200:], file=sys.stderr); return None, None
    d = json.loads(p.stdout); raw = d.get("data")
    if isinstance(raw, str): raw = json.loads(raw)
    if isinstance(raw, dict) and "content" in raw: raw = json.loads(raw["content"][0]["text"])
    return raw.get("entries") or [], raw.get("cursor")

def strip_ns(p):
    return re.sub(r"^ns:\d+//", "/", p or "")

def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--out", default="dropbox_tree_live.json")
    ap.add_argument("--connector", default="mcp_20101e25")
    ap.add_argument("--page", type=int, default=20)
    a = ap.parse_args()
    tree, cursor, pages, calls = {}, None, 0, 0
    while True:
        args = {"cursor": cursor} if cursor else {"path": "", "recursive": True, "max_results": a.page}
        entries, cur = call(args, a.connector); calls += 1; pages += 1
        if entries is None: break
        for e in entries:
            p = strip_ns(e.get("path_display") or e.get("path_lower") or e.get("path") or "")
            if not p: continue
            ot = (e.get("object_type") or "").lower()
            f = e.get("file") or {}
            tree[p] = {"name": e.get("name"), "path": p, "file_id": e.get("id"),
                       "bytes": f.get("size"),
                       "client_modified": e.get("client_modified"),
                       "server_modified": e.get("modified_time") or e.get("server_modified"),
                       "object_type": "file" if ot == "file" else ("folder" if ot == "folder" else ("file" if f else "folder"))}
        if not cur or cur == cursor: break
        cursor = cur
        time.sleep(0.15)
        if pages > 200: break
    json.dump({"collected_at": time.strftime("%Y-%m-%dT%H:%M:%S%z"), "pages": pages, "calls": calls, "tree": tree},
              open(a.out, "w", encoding="utf-8"), ensure_ascii=False, indent=1)
    nf = sum(1 for v in tree.values() if v["object_type"] == "file")
    print(f"OK {a.out}: {len(tree)} entradas | arquivos {nf} | pastas {len(tree)-nf} | paginas {pages}")

if __name__ == "__main__":
    main()

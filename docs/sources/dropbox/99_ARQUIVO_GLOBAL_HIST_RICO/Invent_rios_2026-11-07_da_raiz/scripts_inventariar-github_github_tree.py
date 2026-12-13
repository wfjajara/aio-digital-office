#!/usr/bin/env python3
"""Inventario de repositorios GitHub via `gsk github` -> github_tree.json.

Nao existe API de arvore no gsk (nem conector MCP do GitHub): a unica enumeracao
possivel e a UNIAO dos arquivos alterados em TODOS os commits de cada repositorio.
Isso recobre todo arquivo que ja existiu em algum commit; arquivos nunca commitados
nao existem no Git, logo a uniao e a arvore real (menos os removidos, que ficam marcados).

Uso: python3 github_tree.py --out github_tree.json [--per-page 100]
"""
import json, subprocess, sys, argparse, time

def run(args):
    p = subprocess.run(["gsk", "github"] + args, capture_output=True, text=True, timeout=180)
    if p.returncode != 0:
        print("ERRO", args[:2], p.stderr[-200:], file=sys.stderr); return {}
    try: return json.loads(p.stdout).get("data") or {}
    except Exception:
        print("JSON invalido", args[:2], file=sys.stderr); return {}

def repos():
    out, page = [], 1
    while page <= 10:
        d = run(["list_repos", "--page", str(page), "--per_page", "100"])
        rs = d.get("repositories") or []
        out += rs
        if len(rs) < 100: break
        page += 1
    return out

def commits(owner, repo, per_page):
    out, page = [], 1
    while page <= 20:
        d = run(["list_commits", "--owner", owner, "--repo", repo, "--per_page", str(per_page), "--page", str(page)])
        cs = d.get("commits") or []
        out += cs
        if len(cs) < per_page: break
        page += 1
    return out

def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--out", default="github_tree.json"); ap.add_argument("--per-page", type=int, default=100)
    ap.add_argument("--sleep", type=float, default=0.1)
    a = ap.parse_args()
    tree, meta = {}, {}
    for r in repos():
        owner, name = r["full_name"].split("/")
        print(f"-> {r['full_name']} ({r.get('language')})")
        cl = commits(owner, name, a.per_page)
        files, commit_rows = {}, []
        for c in cl:
            sha = c["sha"]; date = c.get("date", "")[:10]
            d = run(["get_commit", "--owner", owner, "--repo", name, "--sha", sha])
            fl = d.get("files") or []
            truncated = bool(d.get("files_truncated"))
            for f in fl:
                path = f.get("filename")
                if not path: continue
                e = files.setdefault(path, {"add": 0, "del": 0, "touches": 0, "first": date, "last": date,
                                            "status": f.get("status"), "renamed_from": f.get("previous_filename")})
                e["add"] += int(f.get("additions") or 0); e["del"] += int(f.get("deletions") or 0)
                e["touches"] += 1
                if date and (not e["first"] or date < e["first"]): e["first"] = date
                if date and (not e["last"] or date > e["last"]): e["last"] = date; e["status"] = f.get("status")
            commit_rows.append({"sha": sha[:12], "date": date, "author": c.get("author_login"),
                                "message": (c.get("message") or "").split("\n")[0][:160],
                                "files": len(fl), "add": int((d.get("stats") or {}).get("additions") or 0),
                                "del": int((d.get("stats") or {}).get("deletions") or 0), "truncated": truncated})
            time.sleep(a.sleep)
        tree[r["full_name"]] = {"files": files, "commits": commit_rows}
        meta[r["full_name"]] = {k: r.get(k) for k in ("name", "private", "language", "html_url", "pushed_at", "updated_at", "open_issues_count", "stargazers_count", "forks_count")}
    json.dump({"repos": meta, "tree": tree}, open(a.out, "w", encoding="utf-8"), ensure_ascii=False, indent=1)
    print(f"OK {a.out}")
    for k, v in tree.items():
        print(f"  {k}: {len(v['files'])} arquivos | {len(v['commits'])} commits")

if __name__ == "__main__":
    main()

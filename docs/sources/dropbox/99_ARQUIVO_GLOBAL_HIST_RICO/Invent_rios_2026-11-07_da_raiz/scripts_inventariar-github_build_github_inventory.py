#!/usr/bin/env python3
"""Planilha do inventario GitHub a partir de github_tree.json."""
import json, sys, os, csv, re
from collections import Counter, defaultdict
from datetime import datetime

EXT_RE = re.compile(r"\.([A-Za-z0-9]{1,5})$")
LANG = {".js": "JavaScript", ".mjs": "JavaScript", ".cjs": "JavaScript", ".ts": "TypeScript", ".tsx": "TypeScript",
        ".jsx": "JavaScript", ".py": "Python", ".md": "Markdown", ".json": "JSON", ".yml": "YAML", ".yaml": "YAML",
        ".html": "HTML", ".css": "CSS", ".sh": "Shell", ".toml": "TOML", ".txt": "Text", ".sql": "SQL", ".env": "Config"}

def ext(path):
    m = EXT_RE.search(path or ""); return ("." + m.group(1).lower()) if m else "(sem extensao)"

def main():
    src, out = sys.argv[1], sys.argv[2]
    D = json.load(open(src, encoding="utf-8")); meta, tree = D["repos"], D["tree"]
    rows = []
    for repo, v in tree.items():
        owner = repo.split("/")[0]
        for path, e in v["files"].items():
            parts = path.split("/")
            rows.append({"repo": repo, "caminho": path, "nome": parts[-1], "dir": "/".join(parts[:-1]) or "(raiz)",
                         "nivel": len(parts), "ext": ext(path), "lang": LANG.get(ext(path), ""),
                         "touches": e["touches"], "add": e["add"], "del": e["del"], "churn": e["add"] + e["del"],
                         "first": e["first"], "last": e["last"], "status": e["status"] or "",
                         "renamed_from": e.get("renamed_from") or "",
                         "url": f"https://github.com/{repo}/blob/HEAD/{path}"})
    commits = [(repo, c) for repo, v in tree.items() for c in v["commits"]]
    removidos = [r for r in rows if r["status"] == "deleted"]
    vivas = [r for r in rows if r["status"] != "deleted"]
    exts = Counter(r["ext"] for r in vivas); exts_ch = Counter()
    for r in vivas: exts_ch[r["ext"]] += r["churn"]
    dirs = Counter(r["dir"] for r in vivas)
    churn_repo = Counter()
    for r in vivas: churn_repo[r["repo"]] += r["churn"]
    trunc = [c for _, c in commits if c["truncated"]]

    from openpyxl import Workbook
    from openpyxl.styles import Font, PatternFill, Alignment
    from openpyxl.utils import get_column_letter
    wb = Workbook(); H = Font(bold=True, color="FFFFFF"); F = PatternFill("solid", fgColor="1F3864")
    def sheet(name, header, data, widths):
        ws = wb.create_sheet(name); ws.append(header)
        for c in range(1, len(header) + 1):
            cell = ws.cell(1, c); cell.font = H; cell.fill = F; cell.alignment = Alignment(vertical="center")
        for r in data: ws.append(r)
        ws.freeze_panes = "A2"
        for i, w in enumerate(widths, 1): ws.column_dimensions[get_column_letter(i)].width = w
    ws = wb.active; ws.title = "RESUMO"; ws.append(["METRICA", "VALOR"])
    for c in (1, 2): ws.cell(1, c).font = H; ws.cell(1, c).fill = F
    datas = sorted(c["date"] for _, c in commits if c["date"])
    for k, v in [
        ("Fonte", "GitHub API via `gsk github` (sem conector MCP; sem gh CLI autenticado)"),
        ("Data do inventario", datetime.now().strftime("%Y-%m-%d")),
        ("Repositorios", len(meta)),
        ("Repositorios privados", sum(1 for m in meta.values() if m.get("private"))),
        ("Commits analisados", len(commits)),
        ("Arquivos distintos (vivos)", len(vivas)),
        ("Arquivos removidos (aparecem como deleted)", len(removidos)),
        ("Total de caminhos observados", len(rows)),
        ("Linhas adicionadas", sum(r["add"] for r in vivas)),
        ("Linhas removidas", sum(r["del"] for r in vivas)),
        ("Commit mais antigo", datas[0] if datas else ""),
        ("Commit mais recente", datas[-1] if datas else ""),
        ("Commits com lista de arquivos truncada", len(trunc)),
        ("Bytes", "NAO DISPONIVEL — nenhuma acao do `gsk github` expoe tamanho de arquivo"),
        ("COBERTURA", "Uniao de arquivos alterados em todos os commits = arvore real; arquivo nunca commitado nao existe no Git"),
        ("CAVEAT", "Se um commit listar >300 arquivos, a API trunca (files_truncated) e parte da arvore escapa"),
    ]: ws.append([k, v])
    ws.column_dimensions["A"].width = 44; ws.column_dimensions["B"].width = 92
    sheet("REPOS", ["repositorio", "privado", "linguagem", "arquivos vivos", "removidos", "commits", "churn", "ultimo push", "issues", "url"],
          [[repo, "SIM" if m.get("private") else "nao", m.get("language") or "",
            sum(1 for r in vivas if r["repo"] == repo), sum(1 for r in removidos if r["repo"] == repo),
            sum(1 for x, _ in commits if x == repo), churn_repo[repo], (m.get("pushed_at") or "")[:10],
            m.get("open_issues_count"), m.get("html_url")]
           for repo, m in sorted(meta.items())], [38, 8, 12, 12, 10, 9, 10, 12, 7, 46])
    sheet("ARQUIVOS", ["repositorio", "caminho", "nome", "diretorio", "nivel", "extensao", "linguagem", "touches", "add", "del", "churn", "primeiro", "ultimo", "status", "renomeado de", "url"],
          [[r["repo"], r["caminho"], r["nome"], r["dir"], r["nivel"], r["ext"], r["lang"], r["touches"], r["add"], r["del"], r["churn"], r["first"], r["last"], r["status"], r["renamed_from"], r["url"]]
           for r in sorted(vivas, key=lambda x: (x["repo"], x["caminho"]))],
          [34, 74, 40, 44, 7, 11, 12, 9, 7, 7, 8, 12, 12, 10, 30, 76])
    sheet("POR REPO", ["repositorio", "arquivos", "churn", "commits"],
          [[k, sum(1 for r in vivas if r["repo"] == k), churn_repo[k], sum(1 for x, _ in commits if x == k)]
           for k, _ in churn_repo.most_common()], [38, 10, 10, 9])
    sheet("FORMATOS", ["extensao", "linguagem", "arquivos", "churn"],
          [[k, LANG.get(k, ""), exts[k], exts_ch[k]] for k, _ in exts.most_common()], [14, 14, 10, 10])
    sheet("DIRETORIOS", ["diretorio", "arquivos"], [[k, v] for k, v in dirs.most_common()], [70, 10])
    motor = []
    for r in vivas:
        if r["touches"] >= 5: motor.append(["frequentemente alterado", f"{r['touches']}x", r["caminho"]])
    for r in removidos: motor.append(["removido", r["last"], r["caminho"]])
    for r in vivas:
        if r["ext"] == "(sem extensao)": motor.append(["sem extensao", r["nome"], r["caminho"]])
    for r in vivas:
        if r["nivel"] >= 5: motor.append(["profundidade >= 5", f"{r['nivel']} niveis", r["caminho"]])
    sheet("ANOMALIAS", ["tipo", "detalhe", "caminho"], motor, [26, 20, 100])
    sheet("COMMITS", ["repositorio", "sha", "data", "autor", "arquivos", "add", "del", "truncado", "mensagem"],
          [[repo, c["sha"], c["date"], c["author"], c["files"], c["add"], c["del"], "SIM" if c["truncated"] else "", c["message"]]
           for repo, c in sorted(commits, key=lambda x: (x[0], x[1]["date"]), reverse=True)],
          [34, 14, 12, 14, 9, 7, 7, 9, 100])
    wb.save(out)
    if "--csv" in sys.argv:
        with open(os.path.splitext(out)[0] + ".csv", "w", newline="", encoding="utf-8-sig") as f:
            w = csv.writer(f, delimiter=";")
            w.writerow(["repositorio", "caminho", "nome", "diretorio", "nivel", "extensao", "linguagem", "touches", "add", "del", "churn", "primeiro", "ultimo", "status", "url"])
            for r in sorted(vivas, key=lambda x: (x["repo"], x["caminho"])):
                w.writerow([r["repo"], r["caminho"], r["nome"], r["dir"], r["nivel"], r["ext"], r["lang"], r["touches"], r["add"], r["del"], r["churn"], r["first"], r["last"], r["status"], r["url"]])
    print(f"OK {out}")
    print(f"  repos {len(meta)} | arquivos vivos {len(vivas)} | removidos {len(removidos)} | commits {len(commits)} | truncados {len(trunc)}")
    for k, v in churn_repo.most_common(): print(f"    {k}: {sum(1 for r in vivas if r['repo']==k)} arq, churn {v}")

if __name__ == "__main__":
    main()

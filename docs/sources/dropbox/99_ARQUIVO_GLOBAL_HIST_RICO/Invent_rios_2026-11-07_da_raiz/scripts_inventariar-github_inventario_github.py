#!/usr/bin/env python3
"""
inventario_github.py — inventário auditável de repositórios GitHub em um único comando.

Padrão de procedência: INV-PROV-1.0 (o mesmo dos inventários de Dropbox, Drive e Notion).
Toda planilha gerada abre com a aba PROCEDENCIA dizendo QUEM gerou, quando, como,
com que impressão digital — para comparar inventários feitos por LLMs diferentes.

Como a árvore é obtida:
  `gsk github` não expõe contents/tree/branches. A árvore é a UNIÃO dos arquivos
  alterados em TODOS os commits (list_repos -> list_commits -> get_commit de cada um).
  Completo por construção: todo arquivo que existe no Git aparece no commit que o criou.

Uso:
  python3 inventario_github.py                       # coleta ao vivo + planilha
  python3 inventario_github.py --from-json x.json    # só regera a planilha
  python3 inventario_github.py --agent "Outra LLM" --out-dir ./saida
"""
import argparse
import csv
import hashlib
import json
import os
import re
import subprocess
import sys
import time
from collections import Counter
from datetime import datetime, timedelta, timezone

try:
    from zoneinfo import ZoneInfo
    TZ = ZoneInfo("America/Campo_Grande")
except Exception:
    TZ = timezone(timedelta(hours=-4), "UTC-04")

STANDARD = "INV-PROV-1.0"
DEFAULT_AGENT = "Genspark Super Agent (Genspark AI)"
PLATFORM = "Genspark AI — orquestração de múltiplos modelos de IA"

EXT_RE = re.compile(r"\.([A-Za-z0-9]{1,5})$")
LANG = {".js": "JavaScript", ".mjs": "JavaScript", ".cjs": "JavaScript", ".ts": "TypeScript",
        ".tsx": "TypeScript", ".jsx": "JavaScript", ".py": "Python", ".md": "Markdown",
        ".json": "JSON", ".yml": "YAML", ".yaml": "YAML", ".html": "HTML", ".css": "CSS",
        ".sh": "Shell", ".toml": "TOML", ".txt": "Text", ".sql": "SQL", ".env": "Config"}


# ---------------------------------------------------------------- utils
def ext_of(path):
    m = EXT_RE.search(path or "")
    return ("." + m.group(1).lower()) if m else "(sem extensao)"


def sha256_file(path):
    if not path or not os.path.exists(path):
        return ""
    h = hashlib.sha256()
    with open(path, "rb") as f:
        for b in iter(lambda: f.read(1 << 20), b""):
            h.update(b)
    return h.hexdigest()


def run_gh(args):
    """Executa `gsk github ...` e devolve o objeto data (ou {} em falha)."""
    p = subprocess.run(["gsk", "github"] + args, capture_output=True, text=True, timeout=180)
    if p.returncode != 0:
        print(f"  ! falha em {' '.join(args[:2])}: {p.stderr.strip()[-160:]}", file=sys.stderr)
        return {}
    try:
        return json.loads(p.stdout).get("data") or {}
    except Exception:
        print(f"  ! JSON inválido em {' '.join(args[:2])}", file=sys.stderr)
        return {}


# ---------------------------------------------------------------- coleta
def list_repos():
    out, page = [], 1
    while page <= 20:
        d = run_gh(["list_repos", "--page", str(page), "--per_page", "100"])
        rs = d.get("repositories") or []
        out += rs
        if len(rs) < 100:
            break
        page += 1
    return out


def list_commits(owner, repo, per_page=100):
    out, page = [], 1
    while page <= 30:
        d = run_gh(["list_commits", "--owner", owner, "--repo", repo,
                    "--per_page", str(per_page), "--page", str(page)])
        cs = d.get("commits") or []
        out += cs
        if len(cs) < per_page:
            break
        page += 1
    return out


def collect(sleep=0.1):
    repos = list_repos()
    print(f"repositorios encontrados: {len(repos)}")
    tree, meta = {}, {}
    for r in repos:
        full = r.get("full_name") or ""
        owner, _, name = full.partition("/")
        if not name:
            continue
        print(f"-> {full} ({r.get('language')})")
        cl = list_commits(owner, name)
        files, commit_rows = {}, []
        for c in cl:
            sha = c.get("sha")
            date = (c.get("date") or "")[:10]
            d = run_gh(["get_commit", "--owner", owner, "--repo", name, "--sha", sha])
            fl = d.get("files") or []
            for f in fl:
                path = f.get("filename")
                if not path:
                    continue
                e = files.setdefault(path, {"add": 0, "del": 0, "touches": 0,
                                            "first": date, "last": date,
                                            "status": f.get("status"),
                                            "renamed_from": f.get("previous_filename")})
                e["add"] += int(f.get("additions") or 0)
                e["del"] += int(f.get("deletions") or 0)
                e["touches"] += 1
                if date and (not e["first"] or date < e["first"]):
                    e["first"] = date
                if date and (not e["last"] or date > e["last"]):
                    e["last"] = date
                    e["status"] = f.get("status")
            st = d.get("stats") or {}
            commit_rows.append({"sha": (sha or "")[:12], "date": date,
                                "author": c.get("author_login"),
                                "message": (c.get("message") or "").split("\n")[0][:160],
                                "files": len(fl),
                                "add": int(st.get("additions") or 0),
                                "del": int(st.get("deletions") or 0),
                                "truncated": bool(d.get("files_truncated"))})
            time.sleep(sleep)
        tree[full] = {"files": files, "commits": commit_rows}
        meta[full] = {k: r.get(k) for k in ("name", "private", "language", "html_url",
                                            "pushed_at", "updated_at",
                                            "open_issues_count", "stargazers_count",
                                            "forks_count", "default_branch")}
        print(f"   {len(files)} arquivos | {len(cl)} commits")
    return {"collected_at": datetime.now(TZ).strftime("%Y-%m-%dT%H:%M:%S%z"),
            "repos": meta, "tree": tree}


# ---------------------------------------------------------------- procedência
def provenance_dict(kind, source, method, collected_at, totals, limits, src_files, agent):
    stamp = datetime.now(TZ)
    return {
        "padrao": STANDARD,
        "tipo_de_inventario": kind,
        "gerado_por_agente": agent,
        "plataforma": PLATFORM if agent == DEFAULT_AGENT else "(declarado pelo usuário)",
        "identificador_do_agente": agent,
        "gerado_em": stamp.strftime("%Y-%m-%dT%H:%M:%S%z"),
        "gerado_em_legivel": stamp.strftime("%Y-%m-%d %H:%M:%S %Z (UTC%z)"),
        "fuso_horario": "America/Campo_Grande (UTC-04:00)",
        "fonte": source,
        "metodo_de_coleta": method,
        "coletado_em": collected_at or "(não registrado)",
        "metricas": [[k, v] for k, v in totals],
        "impressao_digital_fonte": {os.path.basename(p): sha256_file(p) for p in src_files if p},
        "limites": limits,
    }


def provenance_rows(p, sha_out=""):
    rows = [("INV-PROV-1.0 — QUEM GEROU ESTE INVENTÁRIO", "")]
    rows += [
        ("Agente / LLM", p["gerado_por_agente"]),
        ("Plataforma", p["plataforma"]),
        ("Data e hora da geração", p["gerado_em_legivel"]),
        ("Fuso horário", p["fuso_horario"]),
        ("Versão do padrão de procedência", p["padrao"]),
        ("Tipo de inventário", p["tipo_de_inventario"]),
        ("", ""),
        ("COMO FOI FEITO", ""),
        ("Fonte de dados", p["fonte"]),
        ("Método de coleta", p["metodo_de_coleta"]),
        ("Momento da coleta dos dados", p["coletado_em"]),
        ("", ""),
        ("IMPRESSÃO DIGITAL (comparar com outros LLMs)", ""),
    ]
    for k, v in p["metricas"]:
        rows.append((k, v))
    for name, h in p["impressao_digital_fonte"].items():
        rows.append((f"SHA-256 da fonte ({name})", h))
    rows.append(("SHA-256 deste arquivo", sha_out or "(ver .provenance.json ao lado)"))
    rows += [("", ""), ("LIMITES DESTE INVENTÁRIO", "")]
    for lim in p["limites"]:
        rows.append(("Não coberto / não verificado", lim))
    rows.append(("Assinatura", f"{p['padrao']} | {p['gerado_por_agente']} | {p['gerado_em']}"))
    return rows


# ---------------------------------------------------------------- planilha
def build(data, out_path, agent, src_files, with_csv=True):
    from openpyxl import Workbook
    from openpyxl.styles import Alignment, Font, PatternFill
    from openpyxl.utils import get_column_letter

    meta, tree = data["repos"], data["tree"]
    rows = []
    for repo, v in tree.items():
        for path, e in v["files"].items():
            parts = path.split("/")
            rows.append({"repo": repo, "caminho": path, "nome": parts[-1],
                         "dir": "/".join(parts[:-1]) or "(raiz)", "nivel": len(parts),
                         "ext": ext_of(path), "lang": LANG.get(ext_of(path), ""),
                         "touches": e["touches"], "add": e["add"], "del": e["del"],
                         "churn": e["add"] + e["del"], "first": e["first"], "last": e["last"],
                         "status": e["status"] or "", "renamed_from": e.get("renamed_from") or "",
                         "url": f"https://github.com/{repo}/blob/HEAD/{path}"})
    commits = [(repo, c) for repo, v in tree.items() for c in v["commits"]]
    removidos = [r for r in rows if r["status"] == "deleted"]
    vivas = [r for r in rows if r["status"] != "deleted"]
    truncados = [c for _, c in commits if c["truncated"]]
    exts = Counter(r["ext"] for r in vivas)
    exts_ch = Counter()
    for r in vivas:
        exts_ch[r["ext"]] += r["churn"]
    churn_repo = Counter()
    for r in vivas:
        churn_repo[r["repo"]] += r["churn"]
    datas = sorted(c["date"] for _, c in commits if c["date"])
    add_total = sum(r["add"] for r in vivas)
    del_total = sum(r["del"] for r in vivas)

    totals = [
        ("Repositórios", len(meta)),
        ("Repositórios privados", sum(1 for m in meta.values() if m.get("private"))),
        ("Commits analisados", len(commits)),
        ("Arquivos vivos", len(vivas)),
        ("Arquivos removidos", len(removidos)),
        ("Caminhos observados", len(rows)),
        ("Linhas adicionadas", add_total),
        ("Linhas removidas", del_total),
        ("Churn total (add+del)", add_total + del_total),
        ("Commit mais antigo", datas[0] if datas else ""),
        ("Commit mais recente", datas[-1] if datas else ""),
        ("Commits com arquivos truncados", len(truncados)),
    ]
    limits = [
        "Bytes por arquivo: nenhuma ação do `gsk github` expõe tamanho — churn é o proxy de volume.",
        "Cobertura = união dos arquivos alterados em todos os commits; arquivo nunca commitado não existe no Git.",
        "Commit que altere >300 arquivos tem a lista truncada pela API (campo files_truncated).",
        "Não inclui issues, PRs, releases, LFS nem conteúdo dos arquivos.",
    ]
    linhas_commits = sum(1 for _ in commits)
    method = (f"gsk github: list_repos paginado -> list_commits (--per_page 100) -> "
              f"get_commit de cada um dos {linhas_commits} commits; união dos arquivos alterados")
    p = provenance_dict("github", "GitHub API via `gsk github` (conector OAuth)", method,
                        data.get("collected_at", ""), totals, limits, src_files, agent)

    wb = Workbook()
    H = Font(bold=True, color="FFFFFF")
    F = PatternFill("solid", fgColor="1F3864")

    def sheet(name, header, body, widths, first=False):
        ws = wb.active if first else wb.create_sheet(name)
        ws.title = name
        ws.append(header)
        for c in range(1, len(header) + 1):
            cell = ws.cell(1, c)
            cell.font = H
            cell.fill = F
            cell.alignment = Alignment(vertical="center")
        for r in body:
            ws.append(r)
        ws.freeze_panes = "A2"
        for i, w in enumerate(widths, 1):
            ws.column_dimensions[get_column_letter(i)].width = w

    # PROCEDENCIA primeiro
    ws0 = wb.active
    ws0.title = "PROCEDENCIA"
    G = Font(bold=True, color="1F3864", size=12)
    GB = PatternFill("solid", fgColor="DCE6F1")
    for i, (k, v) in enumerate(provenance_rows(p), 1):
        ws0.append([k, v])
        if v == "" and k:
            ws0.cell(i, 1).font = G
            ws0.cell(i, 1).fill = GB
        else:
            ws0.cell(i, 1).font = Font(bold=True)
    ws0.column_dimensions["A"].width = 46
    ws0.column_dimensions["B"].width = 104

    sheet("RESUMO", ["METRICA", "VALOR"],
          [("GERADO POR", agent), ("Gerado em", p["gerado_em_legivel"]),
           ("Padrao de procedencia", STANDARD), ("Fonte", p["fonte"]),
           ("Metodo", p["metodo_de_coleta"]), ("Coletado em", p["coletado_em"])]
          + totals, [46, 96])
    sheet("REPOS", ["repositorio", "privado", "linguagem", "branch", "arquivos vivos",
                    "removidos", "commits", "churn", "ultimo push", "issues", "url"],
          [[repo, "SIM" if m.get("private") else "nao", m.get("language") or "",
            m.get("default_branch") or "",
            sum(1 for r in vivas if r["repo"] == repo),
            sum(1 for r in removidos if r["repo"] == repo),
            sum(1 for x, _ in commits if x == repo), churn_repo[repo],
            (m.get("pushed_at") or "")[:10], m.get("open_issues_count"), m.get("html_url")]
           for repo, m in sorted(meta.items())],
          [38, 8, 12, 12, 13, 10, 9, 10, 12, 7, 46])
    sheet("ARQUIVOS", ["repositorio", "caminho", "nome", "diretorio", "nivel", "extensao",
                       "linguagem", "touches", "add", "del", "churn", "primeiro", "ultimo",
                       "status", "renomeado de", "url"],
          [[r["repo"], r["caminho"], r["nome"], r["dir"], r["nivel"], r["ext"], r["lang"],
            r["touches"], r["add"], r["del"], r["churn"], r["first"], r["last"],
            r["status"], r["renamed_from"], r["url"]]
           for r in sorted(vivas, key=lambda x: (x["repo"], x["caminho"]))],
          [34, 74, 40, 44, 7, 11, 12, 9, 7, 7, 8, 12, 12, 10, 30, 76])
    sheet("POR REPO", ["repositorio", "arquivos", "churn", "commits"],
          [[k, sum(1 for r in vivas if r["repo"] == k), churn_repo[k],
            sum(1 for x, _ in commits if x == k)] for k, _ in churn_repo.most_common()],
          [38, 10, 10, 9])
    sheet("FORMATOS", ["extensao", "linguagem", "arquivos", "churn"],
          [[k, LANG.get(k, ""), exts[k], exts_ch[k]] for k, _ in exts.most_common()],
          [14, 14, 10, 10])
    sheet("DIRETORIOS", ["diretorio", "arquivos"],
          [[k, v] for k, v in Counter(r["dir"] for r in vivas).most_common()], [70, 10])
    anom = []
    for r in vivas:
        if r["touches"] >= 5:
            anom.append(["frequentemente alterado", f"{r['touches']}x", r["caminho"]])
    for r in removidos:
        anom.append(["removido", r["last"], r["caminho"]])
    for r in vivas:
        if r["ext"] == "(sem extensao)":
            anom.append(["sem extensao", r["nome"], r["caminho"]])
        if r["nivel"] >= 5:
            anom.append(["profundidade >= 5", f"{r['nivel']} niveis", r["caminho"]])
        if r["renamed_from"]:
            anom.append(["renomeado", r["renamed_from"], r["caminho"]])
    sheet("ANOMALIAS", ["tipo", "detalhe", "caminho"], anom, [26, 40, 100])
    sheet("COMMITS", ["repositorio", "sha", "data", "autor", "arquivos", "add", "del",
                      "truncado", "mensagem"],
          [[repo, c["sha"], c["date"], c["author"], c["files"], c["add"], c["del"],
            "SIM" if c["truncated"] else "", c["message"]]
           for repo, c in sorted(commits, key=lambda x: (x[0], x[1]["date"]), reverse=True)],
          [34, 14, 12, 14, 9, 7, 7, 9, 100])
    wb.save(out_path)

    if with_csv:
        cp = os.path.splitext(out_path)[0] + ".csv"
        with open(cp, "w", newline="", encoding="utf-8-sig") as f:
            w = csv.writer(f, delimiter=";")
            w.writerow(["repositorio", "caminho", "nome", "diretorio", "nivel", "extensao",
                        "linguagem", "touches", "add", "del", "churn", "primeiro", "ultimo",
                        "status", "url"])
            for r in sorted(vivas, key=lambda x: (x["repo"], x["caminho"])):
                w.writerow([r["repo"], r["caminho"], r["nome"], r["dir"], r["nivel"],
                            r["ext"], r["lang"], r["touches"], r["add"], r["del"],
                            r["churn"], r["first"], r["last"], r["status"], r["url"]])

    p["sha256_do_arquivo_gerado"] = sha256_file(out_path)
    side = os.path.splitext(out_path)[0] + ".provenance.json"
    with open(side, "w", encoding="utf-8") as f:
        json.dump(p, f, ensure_ascii=False, indent=2)
    return p, vivas, removidos, commits


# ---------------------------------------------------------------- main
def main():
    ap = argparse.ArgumentParser(description="Inventário GitHub com procedência INV-PROV-1.0")
    ap.add_argument("--out-dir", default=".")
    ap.add_argument("--name", default=None)
    ap.add_argument("--json-out", default=None, help="onde salvar a coleta bruta")
    ap.add_argument("--from-json", default=None, help="regera a planilha sem recoletar")
    ap.add_argument("--agent", default=DEFAULT_AGENT)
    ap.add_argument("--sleep", type=float, default=0.1)
    ap.add_argument("--no-csv", action="store_true")
    a = ap.parse_args()
    os.makedirs(a.out_dir, exist_ok=True)
    stem = a.name or f"Inventario_GitHub_{datetime.now(TZ).strftime('%Y-%m-%d')}"
    out_xlsx = os.path.join(a.out_dir, stem + ".xlsx")

    if a.from_json:
        data = json.load(open(a.from_json, encoding="utf-8"))
        src = a.from_json
        print(f"usando coleta existente: {a.from_json}")
    else:
        data = collect(a.sleep)
        src = a.json_out or os.path.join(a.out_dir, "github_tree.json")
        with open(src, "w", encoding="utf-8") as f:
            json.dump(data, f, ensure_ascii=False, indent=1)
        print(f"coleta salva em {src}")

    p, vivas, removidos, commits = build(data, out_xlsx, a.agent, [src], not a.no_csv)
    print(f"\nOK {out_xlsx}")
    print(f"  gerado por: {p['gerado_por_agente']} em {p['gerado_em_legivel']}")
    print(f"  repos {len(data['repos'])} | arquivos vivos {len(vivas)} | "
          f"removidos {len(removidos)} | commits {len(commits)}")
    print(f"  padrao {STANDARD} | sha256 saida {p['sha256_do_arquivo_gerado']}")


if __name__ == "__main__":
    main()

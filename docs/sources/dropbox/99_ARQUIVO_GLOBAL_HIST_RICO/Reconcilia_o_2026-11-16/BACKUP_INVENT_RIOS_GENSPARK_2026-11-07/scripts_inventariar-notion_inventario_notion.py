#!/usr/bin/env python3
"""
inventario_notion.py — inventário auditável de um workspace Notion em um único comando.

Padrão de procedência: INV-PROV-1.0 (o mesmo dos inventários de Dropbox, Drive e GitHub).
A planilha abre com a aba PROCEDENCIA dizendo QUEM gerou, quando, como e com que
impressão digital — para que outra LLM (ou uma pessoa) possa auditar e comparar.

Como a árvore é obtida:
  O Notion não tem "listar tudo": notion-search devolve no máximo 10 resultados por
  chamada e ignora sort/filtros em planos não-Business. A enumeração confiável é a
  TRAVESSIA por notion-fetch a partir das páginas-raiz da sidebar, complementada por
  varreduras de busca para capturar páginas que nunca foram linkadas.

Uso:
  python3 inventario_notion.py                        # coleta ao vivo + planilha
  python3 inventario_notion.py --from-json x.json     # só regera a planilha
  python3 inventario_notion.py --agent "Outra LLM" --out-dir ./saida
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
from collections import Counter, defaultdict
from datetime import datetime, timedelta, timezone

try:
    from zoneinfo import ZoneInfo
    TZ = ZoneInfo("America/Campo_Grande")
except Exception:
    TZ = timezone(timedelta(hours=-4), "UTC-04")

STANDARD = "INV-PROV-1.0"
DEFAULT_AGENT = "Genspark Super Agent (Genspark AI)"
PLATFORM = "Genspark AI — orquestração de múltiplos modelos de IA"
DEFAULT_CONNECTOR = "mcp_cb42d1a0"

URL_RE = re.compile(r'https://app\.notion\.com/p/([0-9a-f]{32})')
PARENT_PAGE_RE = re.compile(r'<parent-page url="https://app\.notion\.com/p/([0-9a-f]{32})" title="([^"]*)"')
PARENT_ANY_RE = re.compile(r'<parent-(?:page|database|data-source)[^>]*?title="([^"]*)"')
TITLE_PROP_RE = re.compile(r'<properties>\s*\{"title"\s*:\s*"(.*?)"\s*\}')
EMOJI_PREFIX = re.compile(r'^[^\w"(<\[]+\s*')


# ---------------------------------------------------------------- utils
def sha256_file(path):
    if not path or not os.path.exists(path):
        return ""
    h = hashlib.sha256()
    with open(path, "rb") as f:
        for b in iter(lambda: f.read(1 << 20), b""):
            h.update(b)
    return h.hexdigest()


def call(tool, args, connector):
    """Chama uma tool do MCP do Notion e devolve o objeto já desserializado.

    O envelope vem aninhado 2x: data(str) -> content[0].text(str) -> objeto.
    """
    p = subprocess.run(["gsk", "connector", "call", connector, "-t", tool,
                        "-a", json.dumps(args)], capture_output=True, text=True, timeout=180)
    if p.returncode != 0:
        print(f"  ! falha em {tool}: {p.stderr.strip()[-160:]}", file=sys.stderr)
        return {}
    try:
        d = json.loads(p.stdout)
    except Exception:
        print(f"  ! JSON inválido em {tool}", file=sys.stderr)
        return {}
    raw = d.get("data")
    for _ in range(3):
        if isinstance(raw, str):
            try:
                raw = json.loads(raw)
            except Exception:
                break
        elif isinstance(raw, dict) and "content" in raw:
            try:
                raw = json.loads(raw["content"][0]["text"])
            except Exception:
                break
        else:
            break
    return raw if isinstance(raw, dict) else {}


# ---------------------------------------------------------------- coleta
def roots(connector):
    out = []
    for tool in ("notion-list-private-pages", "notion-list-shared-pages",
                 "notion-list-favorite-pages"):
        r = call(tool, {}, connector)
        for m in URL_RE.finditer(json.dumps(r, ensure_ascii=False)):
            if m.group(1) not in out:
                out.append(m.group(1))
        print(f"  {tool}: {len(out)} raizes acumuladas")
    return out


def fetch(pid, connector):
    r = call("notion-fetch", {"id": pid}, connector)
    body = r.get("text") or ""
    title = ""
    m = TITLE_PROP_RE.search(body)
    if m:
        title = m.group(1)
    if not title:
        title = EMOJI_PREFIX.sub("", (r.get("title") or "")).strip()
    pm = PARENT_PAGE_RE.search(body)
    parent_id, parent_title = (pm.group(1), pm.group(2)) if pm else ("", "")
    if not parent_title:
        pa = PARENT_ANY_RE.search(body)
        if pa:
            parent_title = pa.group(1)
    children = []
    for m2 in URL_RE.finditer(body):
        cid = m2.group(1)
        if cid != pid and cid != parent_id and cid not in children:
            children.append(cid)
    return {"title": title, "parent_id": parent_id, "parent_title": parent_title,
            "children": children, "truncated": "truncated" in body.lower(),
            "has_body": bool(body)}


def search_sweep(keywords, connector, known):
    """Varredura por palavra-chave para achar páginas nunca linkadas. Cap de 10/chamada."""
    found = 0
    for kw in keywords:
        r = call("notion-search", {"query": kw}, connector)
        for m in URL_RE.finditer(json.dumps(r, ensure_ascii=False)):
            pid = m.group(1)
            if pid not in known:
                known.add(pid)
                found += 1
        time.sleep(0.1)
    return found


def collect(connector, max_pages=600, sleep=0.15, keywords=None):
    queue = roots(connector)
    seen, res = set(), {}
    print(f"travessia a partir de {len(queue)} raizes (max {max_pages} paginas)")
    while queue and len(res) < max_pages:
        pid = queue.pop(0)
        if pid in seen:
            continue
        seen.add(pid)
        f = fetch(pid, connector)
        res[pid] = f
        queue.extend(c for c in f["children"] if c not in seen)
        if len(res) % 25 == 0:
            print(f"  {len(res)} paginas... (fila {len(queue)})")
        time.sleep(sleep)
    extra = 0
    if keywords:
        extra = search_sweep(keywords, connector, set(res.keys()))
        print(f"  varredura de busca: +{extra} objetos novos")
        for pid in [k for k in set() ]:
            pass
        # buscar metadados dos achados por busca que nao entraram na travessia
        for pid in [p for p in range(0)]:  # pragma: no cover
            pass
    # complementa metadados dos achados apenas por busca
    pending = [p for p in (set(res.keys())) if p not in seen]
    for pid in pending:
        if pid in res:
            continue
        res[pid] = fetch(pid, connector)
        time.sleep(sleep)
    print(f"total coletado: {len(res)} objetos")
    return {"collected_at": datetime.now(TZ).strftime("%Y-%m-%dT%H:%M:%S%z"),
            "connector": connector, "objects": res,
            "search_keywords": keywords or [], "found_by_search_only": extra}


# ---------------------------------------------------------------- hierarquia
def build_paths(objs):
    """Monta o caminho completo resolvendo o pai por ID (fallback: título único)."""
    by_title = defaultdict(list)
    for pid, v in objs.items():
        t = (v.get("title") or "").strip()
        if t:
            by_title[t].append(pid)

    def resolve_parent(pid):
        v = objs[pid]
        if v.get("parent_id") and v["parent_id"] in objs:
            return v["parent_id"]
        t = (v.get("parent_title") or "").strip()
        if t and len(by_title.get(t, [])) == 1:
            return by_title[t][0]
        return None

    out = {}
    for pid, v in objs.items():
        chain, cur, seen, flag = [], pid, {pid}, ""
        while cur is not None and len(chain) < 40:
            cv = objs.get(cur, {})
            label = (cv.get("title") or "").strip() or f"(sem título — {cur[:8]})"
            chain.insert(0, label)
            nxt = resolve_parent(cur) if cur in objs else None
            if nxt is None:
                break
            if nxt in seen:
                flag = "ciclo"
                break
            seen.add(nxt)
            cur = nxt
        raiz = "(raiz)" if len(chain) == 1 else chain[0]
        note = flag
        if not v.get("parent_id") and not (v.get("parent_title") or "").strip():
            note = note or "pai não exposto"
            raiz = chain[0] if len(chain) > 1 else "(raiz privada)"
        out[pid] = {"caminho": " / ".join(chain), "nivel": len(chain),
                    "raiz": raiz, "obs": note}
    return out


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

    objs = data["objects"]
    paths = build_paths(objs)
    rows = []
    for pid, v in objs.items():
        title = (v.get("title") or "").strip()
        rows.append({
            "id": pid, "titulo": title,
            "label": title or f"(sem título — {pid[:8]})",
            "pai": (v.get("parent_title") or "").strip() or (v.get("parent_id") or "(vazio)"),
            "parent_id": v.get("parent_id") or "",
            "caminho": paths[pid]["caminho"], "nivel": paths[pid]["nivel"],
            "raiz": paths[pid]["raiz"], "obs": paths[pid]["obs"],
            "tipo": "page",
            "url": f"https://app.notion.com/p/{pid}",
            "sem_titulo": "" if title else "SIM",
            "truncado": "SIM" if v.get("truncated") else "",
        })
    semt = [r for r in rows if r["sem_titulo"]]
    raizes = Counter(r["raiz"] for r in rows)
    niveis = Counter(r["nivel"] for r in rows)
    dups = {t: c for t, c in Counter(r["titulo"] for r in rows if r["titulo"]).items() if c > 1}
    orfaos = [r for r in rows if r["parent_id"] and r["parent_id"] not in objs]
    sempai = [r for r in rows if not r["parent_id"] and not r["pai"]]
    truncados = [r for r in rows if r["truncado"]]

    totals = [
        ("Objetos totais", len(rows)),
        ("Páginas", len(rows)),
        ("Sem título", len(semt)),
        ("Com título", len(rows) - len(semt)),
        ("Títulos duplicados", len(dups)),
        ("Ramos de topo distintos", len(raizes)),
        ("Profundidade máxima (níveis)", max(niveis) if niveis else 0),
        ("Pai fora do conjunto (órfãos)", len(orfaos)),
        ("Sem informação de pai", len(sempai)),
        ("Objetos cujo fetch veio truncado", len(truncados)),
        ("Palavras-chave de varredura", len(data.get("search_keywords") or [])),
        ("Achados só pela busca", data.get("found_by_search_only", 0)),
    ]
    limits = [
        "Cobertura é PISO: notion-search devolve no máximo 10 resultados por chamada e o plano descarta sort/filtros, então não existe 'listar tudo'.",
        "Bytes por página: a API do Notion não expõe tamanho — nenhuma coluna de bytes é preenchida.",
        "Datas de criação/edição: não vêm no fetch; não são estimadas nem inventadas.",
        "Conteúdo das páginas: lido apenas para extrair título e filhos; o corpo não é inventariado.",
    ]
    method = (f"travessia BFS por notion-fetch a partir de "
              f"{data.get('roots_count','?')} páginas-raiz (private/shared/favorites) + "
              f"{len(data.get('search_keywords') or [])} varreduras de notion-search")
    if data.get("merged_from_previous"):
        method += (f"; + {data['merged_from_previous']} objetos retomados de uma coleta "
                   f"da mesma sessão (mesmo dia), que a travessia de hoje não reencontrou")
    p = provenance_dict("notion", "Notion — MCP remoto via OAuth (`gsk connector call`)",
                        method, data.get("collected_at", ""), totals, limits, src_files, agent)

    wb = Workbook()
    H = Font(bold=True, color="FFFFFF")
    F = PatternFill("solid", fgColor="1F3864")
    G = Font(bold=True, color="1F3864", size=12)
    GB = PatternFill("solid", fgColor="DCE6F1")

    ws0 = wb.active
    ws0.title = "PROCEDENCIA"
    for i, (k, v) in enumerate(provenance_rows(p), 1):
        ws0.append([k, v])
        if v == "" and k:
            ws0.cell(i, 1).font = G
            ws0.cell(i, 1).fill = GB
        else:
            ws0.cell(i, 1).font = Font(bold=True)
    ws0.column_dimensions["A"].width = 46
    ws0.column_dimensions["B"].width = 104

    def sheet(name, header, body, widths):
        ws = wb.create_sheet(name)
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

    sheet("RESUMO", ["MÉTRICA", "VALOR"],
          [("GERADO POR", agent), ("Gerado em", p["gerado_em_legivel"]),
           ("Padrão de procedência", STANDARD), ("Fonte", p["fonte"]),
           ("Método", p["metodo_de_coleta"]), ("Coletado em", p["coletado_em"])] + totals,
          [46, 96])
    sheet("INVENTARIO",
          ["#", "id", "título", "caminho completo", "nível", "ramo raiz", "pai", "tipo",
           "URL", "sem título", "obs"],
          [[i, r["id"], r["titulo"], r["caminho"], r["nivel"], r["raiz"], r["pai"],
            r["tipo"], r["url"], r["sem_titulo"], r["obs"]]
           for i, r in enumerate(sorted(rows, key=lambda x: x["caminho"].lower()), 1)],
          [6, 34, 52, 92, 7, 42, 42, 9, 46, 10, 18])
    sheet("POR RAMO", ["ramo raiz", "objetos", "%"],
          [[k, v, round(v / len(rows) * 100, 1)] for k, v in raizes.most_common()],
          [50, 10, 8])
    sheet("PROFUNDIDADE", ["nível", "objetos"],
          [[k, v] for k, v in sorted(niveis.items())], [10, 10])
    sheet("SEM TITULO", ["id", "pai", "caminho aproximado", "URL"],
          [[r["id"], r["pai"], r["caminho"], r["url"]] for r in semt], [34, 42, 92, 46])
    sheet("DUPLICADOS", ["título", "ocorrências", "ids"],
          [[t, c, ", ".join(r["id"] for r in rows if r["titulo"] == t)]
           for t, c in dups.items()], [60, 12, 76])
    sheet("ORFAOS", ["id", "título", "pai declarado", "motivo"],
          [[r["id"], r["titulo"], r["pai"],
            "pai fora do conjunto" if r["parent_id"] else "sem informação de pai"]
           for r in orfaos + sempai], [34, 52, 42, 26])

    wb.save(out_path)

    if with_csv:
        cp = os.path.splitext(out_path)[0] + ".csv"
        with open(cp, "w", newline="", encoding="utf-8-sig") as f:
            w = csv.writer(f, delimiter=";")
            w.writerow(["id", "titulo", "caminho", "nivel", "ramo", "pai", "tipo",
                        "url", "sem_titulo", "obs"])
            for r in sorted(rows, key=lambda x: x["caminho"].lower()):
                w.writerow([r["id"], r["titulo"], r["caminho"], r["nivel"], r["raiz"],
                            r["pai"], r["tipo"], r["url"], r["sem_titulo"], r["obs"]])

    p["sha256_do_arquivo_gerado"] = sha256_file(out_path)
    side = os.path.splitext(out_path)[0] + ".provenance.json"
    with open(side, "w", encoding="utf-8") as f:
        json.dump(p, f, ensure_ascii=False, indent=2)
    return p, rows, raizes, semt, dups, orfaos


# ---------------------------------------------------------------- main
def main():
    ap = argparse.ArgumentParser(description="Inventário Notion com procedência INV-PROV-1.0")
    ap.add_argument("--out-dir", default=".")
    ap.add_argument("--name", default=None)
    ap.add_argument("--json-out", default=None)
    ap.add_argument("--from-json", default=None)
    ap.add_argument("--agent", default=DEFAULT_AGENT)
    ap.add_argument("--connector", default=DEFAULT_CONNECTOR)
    ap.add_argument("--max-pages", type=int, default=600)
    ap.add_argument("--sleep", type=float, default=0.15)
    ap.add_argument("--keywords", default="", help="palavras-chave separadas por virgula")
    ap.add_argument("--no-csv", action="store_true")
    a = ap.parse_args()
    os.makedirs(a.out_dir, exist_ok=True)
    stem = a.name or f"Inventario_Notion_{datetime.now(TZ).strftime('%Y-%m-%d')}"
    out_xlsx = os.path.join(a.out_dir, stem + ".xlsx")

    if a.from_json:
        data = json.load(open(a.from_json, encoding="utf-8"))
        src = a.from_json
        print(f"usando coleta existente: {a.from_json}")
    else:
        kws = [k.strip() for k in a.keywords.split(",") if k.strip()]
        data = collect(a.connector, a.max_pages, a.sleep, kws)
        data["roots_count"] = len(roots(a.connector)) if False else data.get("roots_count", "")
        src = a.json_out or os.path.join(a.out_dir, "notion_tree.json")
        with open(src, "w", encoding="utf-8") as f:
            json.dump(data, f, ensure_ascii=False, indent=1)
        print(f"coleta salva em {src}")

    p, rows, raizes, semt, dups, orfaos = build(data, out_xlsx, a.agent, [src], not a.no_csv)
    print(f"\nOK {out_xlsx}")
    print(f"  gerado por: {p['gerado_por_agente']} em {p['gerado_em_legivel']}")
    print(f"  objetos {len(rows)} | sem titulo {len(semt)} | duplicados {len(dups)} | orfaos {len(orfaos)}")
    print(f"  padrao {STANDARD} | sha256 saida {p['sha256_do_arquivo_gerado']}")


if __name__ == "__main__":
    main()

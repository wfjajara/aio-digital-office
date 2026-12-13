#!/usr/bin/env python3
"""
inventario_drive.py — inventário auditável do Google Drive em um único comando.

Padrão de procedência: INV-PROV-1.0 (o mesmo dos inventários de Dropbox, Notion e GitHub).
A planilha abre com a aba PROCEDENCIA dizendo QUEM gerou, quando, como e com que
impressão digital — para que outra LLM (ou uma pessoa) possa auditar e comparar.

Como a árvore é obtida:
  O Drive só lista um nível por pasta. A enumeração é um BFS por `gsk google_drive
  list --folder_id <id> --all_pages`, acumulando o caminho completo.
  `search --query '*'` NÃO serve: para em 100 resultados e não pagina.

Uso:
  python3 inventario_drive.py                          # coleta ao vivo + planilha
  python3 inventario_drive.py --from-json drive.json   # só regera a planilha
  python3 inventario_drive.py --agent "Outra LLM" --out-dir ./saida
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

FOLDER = "application/vnd.google-apps.folder"
EXT_RE = re.compile(r"\.([A-Za-z0-9]{1,5})$")
GNATIVE = {
    "application/vnd.google-apps.document": "GDOC",
    "application/vnd.google-apps.spreadsheet": "GSHEET",
    "application/vnd.google-apps.presentation": "GSLIDE",
    "application/vnd.google-apps.drawing": "GDRAW",
    "application/vnd.google-apps.form": "GFORM",
    "application/vnd.google-apps.script": "GSCRIPT",
    "application/vnd.google-apps.site": "GSITE",
    "application/vnd.google-apps.shortcut": "ATALHO",
    "application/vnd.google-apps.folder": "PASTA",
}


# ---------------------------------------------------------------- utils
def ext_of(name, mime):
    if mime in GNATIVE:
        return GNATIVE[mime]
    m = EXT_RE.search(name or "")
    return m.group(1).lower() if m else "(sem extensao)"


def human(n):
    if n is None:
        return ""
    n = float(n)
    for u in ("B", "KB", "MB", "GB"):
        if n < 1024 or u == "GB":
            return f"{n:.0f} B" if u == "B" else f"{n:.1f} {u}"
        n /= 1024.0


def sha256_file(path):
    if not path or not os.path.exists(path):
        return ""
    h = hashlib.sha256()
    with open(path, "rb") as f:
        for b in iter(lambda: f.read(1 << 20), b""):
            h.update(b)
    return h.hexdigest()


def gd_list(folder_id):
    p = subprocess.run(["gsk", "google_drive", "list", "--folder_id", folder_id, "--all_pages"],
                       capture_output=True, text=True, timeout=300)
    if p.returncode != 0:
        print(f"  ! falha ao listar {folder_id}: {p.stderr.strip()[-160:]}", file=sys.stderr)
        return []
    try:
        d = json.loads(p.stdout)
    except Exception:
        print(f"  ! JSON inválido em {folder_id}", file=sys.stderr)
        return []
    data = d.get("data") or {}
    if isinstance(data, str):
        data = json.loads(data)
    return data.get("files") or []


# ---------------------------------------------------------------- coleta
def collect(root="root", max_folders=2000, sleep=0.05):
    tree, queue, seen = {}, [(root, "")], set()
    while queue and len(seen) < max_folders:
        fid, path = queue.pop(0)
        if fid in seen:
            continue
        seen.add(fid)
        for f in gd_list(fid):
            name, mid = f.get("name", ""), f.get("id")
            if not mid:
                continue
            p = f"{path}/{name}"
            tree[p] = {"id": mid, "mime": f.get("mimeType"), "size": f.get("size"),
                       "modified": f.get("modifiedTime"), "created": f.get("createdTime"),
                       "shared": f.get("shared"), "owned": f.get("ownedByMe"),
                       "parents": f.get("parents")}
            if f.get("mimeType") == FOLDER:
                queue.append((mid, p))
        time.sleep(sleep)
    folders = sum(1 for v in tree.values() if v.get("mime") == FOLDER)
    print(f"coleta: {len(tree)} entradas | {len(tree)-folders} arquivos | {folders} pastas | {len(seen)} pastas varridas")
    return {"collected_at": datetime.now(TZ).strftime("%Y-%m-%dT%H:%M:%S%z"),
            "root": root, "folders_scanned": len(seen), "tree": tree}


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

    tree = data["tree"]
    rows = []
    for path, v in tree.items():
        mime = v.get("mime") or ""
        is_folder = mime == FOLDER
        size = int(v["size"]) if str(v.get("size") or "").isdigit() else None
        parts = [p for p in path.split("/") if p]
        name = parts[-1] if parts else path
        rows.append({
            "caminho": path, "nome": name,
            "pai": "/".join(parts[:-1]) or "(raiz)",
            "raiz": parts[0] if len(parts) > 1 else "(raiz)",
            "nivel": len(parts), "tipo": "pasta" if is_folder else "arquivo",
            "id": v.get("id"), "mime": mime, "formato": ext_of(name, mime),
            "bytes": size, "legivel": human(size) if not is_folder else "",
            "modificado": (v.get("modified") or "")[:10],
            "criado": (v.get("created") or "")[:10],
            "compartilhado": "SIM" if v.get("shared") else "",
            "meu": "SIM" if v.get("owned") else "",
            "nativo": "SIM" if mime in GNATIVE and mime != FOLDER else "",
            "url": (f"https://drive.google.com/drive/folders/{v.get('id')}" if is_folder
                    else f"https://drive.google.com/file/d/{v.get('id')}/view"),
        })

    files = [r for r in rows if r["tipo"] == "arquivo"]
    folders = [r for r in rows if r["tipo"] == "pasta"]
    known = [r for r in files if r["bytes"] is not None]
    native = [r for r in files if r["nativo"]]
    total = sum(r["bytes"] for r in known)
    raizes = Counter(r["raiz"] for r in rows)
    rb = Counter()
    for r in files:
        rb[r["raiz"]] += r["bytes"] or 0
    fb, fn = Counter(), Counter()
    for r in files:
        fb[r["formato"]] += r["bytes"] or 0
        fn[r["formato"]] += 1
    niveis = Counter(r["nivel"] for r in rows)
    dups = defaultdict(list)
    for r in files:
        dups[r["nome"]].append(r["caminho"])
    dups = {k: v for k, v in dups.items() if len(v) > 1}
    datas = sorted(r["modificado"] for r in files if r["modificado"])

    totals = [
        ("Entradas totais", len(rows)),
        ("Arquivos", len(files)),
        ("Pastas", len(folders)),
        ("Pastas de nível raiz", len([r for r in folders if r["nivel"] == 1])),
        ("Profundidade máxima (níveis)", max(niveis) if niveis else 0),
        ("Pastas varridas", data.get("folders_scanned", "")),
        ("Bytes contabilizados", total),
        ("Tamanho contabilizado", human(total)),
        ("Arquivos com tamanho informado", len(known)),
        ("Arquivos Google nativos (sem binário)", len(native)),
        ("Nomes duplicados", len(dups)),
        ("Arquivos compartilhados", len([r for r in files if r["compartilhado"]])),
        ("Data mais antiga (modificação)", datas[0] if datas else ""),
        ("Data mais recente (modificação)", datas[-1] if datas else ""),
    ]
    limits = [
        "Bytes ausentes para os arquivos Google nativos (Docs/Sheets/Slides): a API não expõe tamanho binário — estão fora do total contabilizado.",
        "Não inclui a lixeira (list sem --trashed) nem o conteúdo dos arquivos (apenas metadados).",
        "Atalhos (shortcuts) são listados como item, não seguidos como pasta, para evitar ciclos.",
        "Escopo: tudo que a conta autenticada enxerga a partir de root.",
    ]
    method = (f"BFS por pasta com `gsk google_drive list --folder_id <id> --all_pages`; "
              f"{data.get('folders_scanned','?')} pastas varridas; caminho completo como chave")
    p = provenance_dict("drive", "Google Drive — API via `gsk google_drive`", method,
                        data.get("collected_at", ""), totals, limits, src_files, agent)

    wb = Workbook()
    H = Font(bold=True, color="FFFFFF")
    F = PatternFill("solid", fgColor="1F3864")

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

    sheet("RESUMO", ["MÉTRICA", "VALOR"],
          [("GERADO POR", agent), ("Gerado em", p["gerado_em_legivel"]),
           ("Padrão de procedência", STANDARD), ("Fonte", p["fonte"]),
           ("Método", p["metodo_de_coleta"]), ("Coletado em", p["coletado_em"])] + totals,
          [46, 96])
    sheet("INVENTARIO",
          ["#", "caminho", "nome", "pai", "raiz", "nivel", "tipo", "formato", "bytes",
           "legivel", "modificado", "criado", "compartilhado", "meu", "nativo google",
           "mime", "id", "url"],
          [[i, r["caminho"], r["nome"], r["pai"], r["raiz"], r["nivel"], r["tipo"],
            r["formato"], r["bytes"], r["legivel"], r["modificado"], r["criado"],
            r["compartilhado"], r["meu"], r["nativo"], r["mime"], r["id"], r["url"]]
           for i, r in enumerate(sorted(rows, key=lambda x: x["caminho"].lower()), 1)],
          [6, 92, 46, 60, 34, 7, 9, 12, 12, 11, 12, 12, 14, 6, 13, 46, 36, 56])
    sheet("POR PASTA RAIZ", ["raiz", "arquivos", "pastas", "bytes", "legivel", "share %"],
          [[k, sum(1 for r in files if r["raiz"] == k),
            sum(1 for r in folders if r["raiz"] == k), rb[k], human(rb[k]),
            round(rb[k] / total * 100, 1) if total else 0]
           for k, _ in raizes.most_common()], [52, 10, 9, 14, 12, 9])
    sheet("FORMATOS", ["formato", "arquivos", "bytes", "legivel", "share %"],
          [[k, fn[k], fb[k], human(fb[k]), round(fb[k] / total * 100, 1) if total else 0]
           for k, _ in fb.most_common()], [16, 10, 14, 12, 9])
    sheet("MAIORES ARQUIVOS", ["bytes", "legivel", "formato", "caminho"],
          [[r["bytes"], r["legivel"], r["formato"], r["caminho"]]
           for r in sorted(known, key=lambda x: -x["bytes"])[:100]], [12, 11, 10, 110])
    sheet("PASTAS", ["caminho", "nivel", "modificado", "id"],
          [[r["caminho"], r["nivel"], r["modificado"], r["id"]]
           for r in sorted(folders, key=lambda x: x["caminho"].lower())], [100, 7, 12, 36])
    anom = []
    for k, v in sorted(dups.items(), key=lambda x: -len(x[1])):
        anom.append(["nome duplicado", f"{len(v)} ocorrencias", " | ".join(v[:3])])
    for r in known:
        if r["bytes"] == 0:
            anom.append(["arquivo de 0 byte", "", r["caminho"]])
    for r in files:
        if r["formato"] == "(sem extensao)":
            anom.append(["sem extensao", r["nome"], r["caminho"]])
    for r in rows:
        if r["nivel"] >= 5:
            anom.append(["profundidade >= 5", f"{r['nivel']} niveis", r["caminho"]])
    for r in native:
        anom.append(["google nativo (sem binario)", r["formato"], r["caminho"]])
    sheet("ANOMALIAS", ["tipo", "detalhe", "caminho"], anom, [28, 18, 110])
    ym = Counter((r["modificado"] or "")[:7] for r in files if r["modificado"])
    sheet("TIMELINE", ["mes de modificacao", "arquivos"],
          [[k, v] for k, v in sorted(ym.items())], [20, 10])
    sheet("GOOGLE NATIVOS", ["formato", "caminho", "id"],
          [[r["formato"], r["caminho"], r["id"]]
           for r in sorted(native, key=lambda x: x["caminho"].lower())], [12, 110, 36])

    wb.save(out_path)

    if with_csv:
        cp = os.path.splitext(out_path)[0] + ".csv"
        with open(cp, "w", newline="", encoding="utf-8-sig") as f:
            w = csv.writer(f, delimiter=";")
            w.writerow(["caminho", "nome", "pai", "raiz", "nivel", "tipo", "formato",
                        "bytes", "legivel", "modificado", "criado", "compartilhado",
                        "meu", "nativo_google", "mime", "id", "url"])
            for r in sorted(rows, key=lambda x: x["caminho"].lower()):
                w.writerow([r["caminho"], r["nome"], r["pai"], r["raiz"], r["nivel"],
                            r["tipo"], r["formato"], r["bytes"], r["legivel"],
                            r["modificado"], r["criado"], r["compartilhado"], r["meu"],
                            r["nativo"], r["mime"], r["id"], r["url"]])

    p["sha256_do_arquivo_gerado"] = sha256_file(out_path)
    side = os.path.splitext(out_path)[0] + ".provenance.json"
    with open(side, "w", encoding="utf-8") as f:
        json.dump(p, f, ensure_ascii=False, indent=2)
    return p, files, folders, total


# ---------------------------------------------------------------- main
def main():
    ap = argparse.ArgumentParser(description="Inventário Google Drive com procedência INV-PROV-1.0")
    ap.add_argument("--out-dir", default=".")
    ap.add_argument("--name", default=None)
    ap.add_argument("--json-out", default=None)
    ap.add_argument("--from-json", default=None, help="regera a planilha sem recoletar")
    ap.add_argument("--agent", default=DEFAULT_AGENT)
    ap.add_argument("--sleep", type=float, default=0.05)
    ap.add_argument("--max-folders", type=int, default=2000)
    ap.add_argument("--no-csv", action="store_true")
    a = ap.parse_args()
    os.makedirs(a.out_dir, exist_ok=True)
    stem = a.name or f"Inventario_GoogleDrive_{datetime.now(TZ).strftime('%Y-%m-%d')}"
    out_xlsx = os.path.join(a.out_dir, stem + ".xlsx")

    if a.from_json:
        data = json.load(open(a.from_json, encoding="utf-8"))
        src = a.from_json
        print(f"usando coleta existente: {a.from_json}")
    else:
        data = collect(sleep=a.sleep, max_folders=a.max_folders)
        src = a.json_out or os.path.join(a.out_dir, "drive_tree.json")
        with open(src, "w", encoding="utf-8") as f:
            json.dump(data, f, ensure_ascii=False, indent=1)
        print(f"coleta salva em {src}")

    p, files, folders, total = build(data, out_xlsx, a.agent, [src], not a.no_csv)
    print(f"\nOK {out_xlsx}")
    print(f"  gerado por: {p['gerado_por_agente']} em {p['gerado_em_legivel']}")
    print(f"  arquivos {len(files)} | pastas {len(folders)} | bytes {total} ({human(total)})")
    print(f"  padrao {STANDARD} | sha256 saida {p['sha256_do_arquivo_gerado']}")


if __name__ == "__main__":
    main()

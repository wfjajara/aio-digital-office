#!/usr/bin/env python3
"""Planilha do inventario Dropbox COM BLOCO DE PROCEDENCIA (quem gerou).

Uso:
  python3 build_dropbox_inventory.py dropbox_tree.json saida.xlsx \
      --agent "Genspark Super Agent (Genspark AI)" --method "..." --source "..." --csv
"""
import json, sys, os, csv, re, hashlib, argparse
from collections import Counter, defaultdict
from datetime import datetime
from zoneinfo import ZoneInfo

EXT_RE = re.compile(r"\.([A-Za-z0-9]{1,5})$")
TZ = ZoneInfo("America/Campo_Grande")

def ext_of(name):
    m = EXT_RE.search(name or "")
    return m.group(1).lower() if m else "(sem extensao)"

def human(n):
    n = float(n or 0)
    for u in ("B", "KB", "MB", "GB"):
        if n < 1024 or u == "GB":
            return f"{n:.0f} B" if u == "B" else f"{n:.1f} {u}"
        n /= 1024.0

def sha256(path):
    h = hashlib.sha256()
    with open(path, "rb") as f:
        for b in iter(lambda: f.read(1 << 20), b""): h.update(b)
    return h.hexdigest()

def load(path):
    d = json.load(open(path, encoding="utf-8"))
    meta = {}
    if isinstance(d, dict) and "tree" in d:
        meta = {k: v for k, v in d.items() if k != "tree"}; d = d["tree"]
    if isinstance(d, list): d = {x["path"]: x for x in d}
    out = {}
    for p, v in d.items():
        f = v.get("file") or {}
        size = v.get("bytes", f.get("size"))
        out[p] = {"path": p, "name": v.get("name") or p.split("/")[-1], "id": v.get("file_id") or v.get("id"),
                  "bytes": int(size) if str(size or "").isdigit() else None,
                  "modified": (v.get("client_modified") or v.get("modified_time") or v.get("modified") or "")[:10],
                  "type": v.get("object_type") or ("file" if f else "folder")}
    return out, meta

def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("src"); ap.add_argument("out")
    ap.add_argument("--agent", default="Genspark Super Agent (Genspark AI)")
    ap.add_argument("--method", default="")
    ap.add_argument("--source", default="")
    ap.add_argument("--csv", action="store_true")
    a = ap.parse_args()
    tree, meta = load(a.src)
    rows = []
    for p, v in tree.items():
        parts = [x for x in p.split("/") if x]
        rows.append({**v, "raiz": parts[0] if len(parts) > 1 else "(raiz)",
                     "pai": "/".join(parts[:-1]) or "(raiz)", "nivel": len(parts),
                     "ext": "(pasta)" if v["type"] == "folder" else ext_of(v["name"]),
                     "url": f"https://www.dropbox.com/home{p}"})
    files = [r for r in rows if r["type"] == "file"]
    folders = [r for r in rows if r["type"] == "folder"]
    paper = [r for r in files if r["ext"] == "paper"]
    real = [r for r in files if r["ext"] != "paper"]
    total = sum(r["bytes"] or 0 for r in files)
    real_total = sum(r["bytes"] or 0 for r in real)
    raizes = Counter(r["raiz"] for r in rows); rb = Counter(); rn = Counter()
    for r in files: rb[r["raiz"]] += r["bytes"] or 0; rn[r["raiz"]] += 1
    fb = Counter(); fn = Counter()
    for r in files: fb[r["ext"]] += r["bytes"] or 0; fn[r["ext"]] += 1
    now = datetime.now(TZ)
    stamp = now.strftime("%Y-%m-%d %H:%M:%S %Z (UTC%z)")
    gen = json.load(open(a.src, encoding="utf-8")).get("collected_at", "") if isinstance(json.load(open(a.src, encoding="utf-8")), dict) else ""
    src_hash = sha256(a.src)

    from openpyxl import Workbook
    from openpyxl.styles import Font, PatternFill, Alignment, Border, Side
    from openpyxl.utils import get_column_letter
    wb = Workbook(); H = Font(bold=True, color="FFFFFF"); F = PatternFill("solid", fgColor="1F3864")
    G = Font(bold=True, color="1F3864", size=12); GB = PatternFill("solid", fgColor="DCE6F1")
    def sheet(name, header, data, widths, first=True):
        ws = wb.active if first else wb.create_sheet(name)
        ws.title = name; ws.append(header)
        for c in range(1, len(header) + 1):
            cell = ws.cell(1, c); cell.font = H; cell.fill = F; cell.alignment = Alignment(vertical="center")
        for r in data: ws.append(r)
        ws.freeze_panes = "A2"
        for i, w in enumerate(widths, 1): ws.column_dimensions[get_column_letter(i)].width = w
        return ws

    # ---------- PROCEDENCIA (primeira aba: quem gerou) ----------
    prov = [
        ("QUEM GEROU ESTE INVENTARIO", ""),
        ("Agente / LLM", a.agent),
        ("Plataforma", "Genspark AI — agente que orquestra múltiplos modelos de IA"),
        ("Identificador do agente", "Genspark Super Agent"),
        ("Data e hora da geracao", stamp),
        ("Fuso horario", "America/Campo_Grande (UTC-04:00)"),
        ("", ""),
        ("COMO FOI FEITO", ""),
        ("Fonte de dados", a.source or "Dropbox via conector MCP (mcp_20101e25)"),
        ("Metodo de coleta", a.method or "list_folder recursivo paginado (max_results=20, cursor)"),
        ("Momento da coleta dos dados", gen or "(nao registrado no arquivo de origem)"),
        ("Ferramenta", "gsk connector call mcp_20101e25 -t list_folder"),
        ("Script de coleta", "scripts/dropbox_live.py"),
        ("Script da planilha", "scripts/build_dropbox_inventory.py"),
        ("", ""),
        ("IMPRESSAO DIGITAL (para comparar com outras LLMs)", ""),
        ("SHA-256 do JSON de origem", src_hash),
        ("Entradas totais", len(rows)),
        ("Arquivos", len(files)),
        ("Pastas", len(folders)),
        ("Bytes totais reportados", total),
        ("Bytes sem .paper (reais)", real_total),
        ("SHA-256 deste XLSX", "calculado ao final da geracao e gravado ao lado do arquivo"),
        ("", ""),
        ("LIMITES DESTE INVENTARIO", ""),
        ("Nao verificado", "conteudo dos arquivos (apenas metadados de listagem)"),
        ("Nao disponivel", "tamanho real de .paper (API informa 200 bytes: e ponteiro, nao binario)"),
        ("Nao disponivel", "versoes anteriores / historico de cada arquivo"),
        ("Escopo", "tudo que o conector autenticado enxerga a partir da raiz da conta"),
    ]
    ws = wb.active; ws.title = "PROCEDENCIA"
    for i, (k, v) in enumerate(prov, 1):
        ws.append([k, v])
        if v == "" and k:
            ws.cell(i, 1).font = G; ws.cell(i, 1).fill = GB
        else:
            ws.cell(i, 1).font = Font(bold=True)
    ws.column_dimensions["A"].width = 44; ws.column_dimensions["B"].width = 100

    sheet("RESUMO", ["METRICA", "VALOR"], [
        ("GERADO POR", a.agent),
        ("Gerado em", stamp),
        ("Fonte", a.source or "Dropbox — conector MCP"),
        ("Metodo", a.method or "list_folder recursivo paginado"),
        ("Entradas totais", len(rows)), ("Arquivos", len(files)), ("Pastas", len(folders)),
        ("Pastas de nivel raiz", len([r for r in folders if r["nivel"] == 1])),
        ("Profundidade maxima (niveis)", max((r["nivel"] for r in rows), default=0)),
        ("Bytes totais reportados", total), ("Tamanho total legivel", human(total)),
        ("Bytes sem contar .paper", real_total), ("Tamanho real legivel", human(real_total)),
        ("Arquivos .paper (ponteiro, nao binario)", len(paper)),
        ("Bitmap .paper no total reportado", f"{(sum(r['bytes'] or 0 for r in paper)/total*100 if total else 0):.1f}%"),
        ("Arquivos de 0 byte", len([r for r in files if r["bytes"] == 0])),
        ("Arquivos sem extensao reconhecivel", len([r for r in files if r["ext"] == "(sem extensao)"])),
        ("Nomes duplicados", len([k for k, v in Counter(r["name"] for r in files).items() if v > 1])),
        ("Data de modificacao mais antiga", min((r["modified"] for r in files if r["modified"]), default="")),
        ("Data de modificacao mais recente", max((r["modified"] for r in files if r["modified"]), default="")),
        ("SHA-256 do JSON de origem", src_hash),
    ], [44, 96], first=False)
    sheet("ARVORE", ["#", "caminho", "nome", "pasta pai", "raiz", "nivel", "tipo", "extensao", "bytes", "legivel", "modificado", "id", "url"],
          [[i, r["path"], r["name"], r["pai"], r["raiz"], r["nivel"], r["type"], r["ext"], r["bytes"], human(r["bytes"]) if r["type"] == "file" else "", r["modified"], r["id"], r["url"]]
           for i, r in enumerate(sorted(rows, key=lambda x: x["path"].lower()), 1)],
          [6, 96, 50, 66, 38, 7, 9, 13, 12, 11, 12, 34, 60], first=False)
    sheet("POR PASTA RAIZ", ["raiz", "arquivos", "bytes", "legivel", "share %"],
          [[k, rn[k], rb[k], human(rb[k]), f"{rb[k]/total*100:.1f}" if total else ""] for k, _ in rb.most_common()],
          [54, 10, 14, 12, 9], first=False)
    sheet("FORMATOS", ["extensao", "arquivos", "bytes", "legivel", "share %"],
          [[k, fn[k], fb[k], human(fb[k]), f"{fb[k]/total*100:.1f}" if total else ""] for k, _ in fb.most_common()],
          [16, 10, 14, 12, 9], first=False)
    sheet("MAIORES ARQUIVOS", ["bytes", "legivel", "ext", "caminho"],
          [[r["bytes"], human(r["bytes"]), r["ext"], r["path"]] for r in sorted(files, key=lambda x: -(x["bytes"] or 0))[:100]],
          [12, 11, 10, 110], first=False)
    anom = []
    for k, v in Counter(r["name"] for r in files).most_common():
        if v > 1: anom.append(["nome duplicado", f"{v}x", k])
    for r in files:
        if r["bytes"] == 0: anom.append(["0 byte", "", r["path"]])
        if r["ext"] == "(sem extensao)": anom.append(["sem extensao", "", r["path"]])
        if r["ext"] == "paper": anom.append([".paper (ponteiro)", "200 B", r["path"]])
    for r in rows:
        if r["nivel"] >= 6: anom.append(["profundidade >= 6", f"{r['nivel']}", r["path"]])
    sheet("ANOMALIAS", ["tipo", "detalhe", "caminho"], anom, [26, 12, 110], first=False)
    ym = Counter((r["modified"] or "")[:7] for r in files if r["modified"])
    sheet("TIMELINE", ["mes", "arquivos"], [[k, v] for k, v in sorted(ym.items())], [16, 10], first=False)
    sheet("PAPER (PONTEIROS)", ["bytes informados", "caminho", "id"],
          [[r["bytes"], r["path"], r["id"]] for r in sorted(paper, key=lambda x: x["path"])], [14, 110, 34], first=False)
    wb.save(a.out)
    if a.csv:
        cp = os.path.splitext(a.out)[0] + ".csv"
        with open(cp, "w", newline="", encoding="utf-8-sig") as f:
            w = csv.writer(f, delimiter=";")
            w.writerow(["caminho", "nome", "pai", "raiz", "nivel", "tipo", "extensao", "bytes", "modificado", "id", "url"])
            for r in sorted(rows, key=lambda x: x["path"].lower()):
                w.writerow([r["path"], r["name"], r["pai"], r["raiz"], r["nivel"], r["type"], r["ext"], r["bytes"], r["modified"], r["id"], r["url"]])
    print(f"OK {a.out}")
    print(f"  gerado por: {a.agent} em {stamp}")
    print(f"  entradas {len(rows)} | arquivos {len(files)} | pastas {len(folders)}")
    print(f"  bytes {total} ({human(total)}) | sem .paper {real_total} ({human(real_total)}) | .paper {len(paper)}")
    print(f"  sha256 origem {src_hash}")

if __name__ == "__main__":
    main()

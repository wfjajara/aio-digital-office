#!/usr/bin/env python3
"""INV-PROV-1.0 — padrao unico de procedencia para todos os inventarios.

Mesmo bloco em qualquer inventario (Dropbox, Drive, Notion, GitHub) para que
inventarios gerados por LLMs diferentes possam ser comparados campo a campo.

Modulo:
    from provstd import add_provenance, write_sidecar
CLI (retrofit num XLSX existente):
    python3 provstd.py arq.xlsx --kind drive --source "..." --method "..." \
        --collected "..." --total "Arquivos=878" --limit "..." --src fonte.json
"""
import json
import os
import hashlib
from datetime import datetime, timedelta, timezone

try:
    from zoneinfo import ZoneInfo
    TZ = ZoneInfo("America/Campo_Grande")
except Exception:  # tzdata do sandbox pode nao trazer esse fuso
    TZ = timezone(timedelta(hours=-4), "UTC-04")

STANDARD = "INV-PROV-1.0"
AGENT = "Genspark Super Agent (Genspark AI)"
PLATFORM = "Genspark AI — orquestração de múltiplos modelos de IA"


def sha256_file(path):
    if not path or not os.path.exists(path):
        return ""
    h = hashlib.sha256()
    with open(path, "rb") as f:
        for b in iter(lambda: f.read(1 << 20), b""):
            h.update(b)
    return h.hexdigest()


def now():
    return datetime.now(TZ)


def provenance_dict(kind, source, method, collected_at="", totals=None, limits=None,
                    src_files=None, out_path=None, extra=None):
    stamp = now()
    d = {
        "padrao": STANDARD,
        "tipo_de_inventario": kind,
        "gerado_por_agente": AGENT,
        "plataforma": PLATFORM,
        "identificador_do_agente": "Genspark Super Agent",
        "gerado_em": stamp.strftime("%Y-%m-%dT%H:%M:%S%z"),
        "gerado_em_legivel": stamp.strftime("%Y-%m-%d %H:%M:%S %Z (UTC%z)"),
        "fuso_horario": "America/Campo_Grande (UTC-04:00)",
        "fonte": source,
        "metodo_de_coleta": method,
        "coletado_em": collected_at or "(não registrado)",
        "metricas": [[k, v] for k, v in (totals or [])],
        "impressao_digital_fonte": {os.path.basename(p): sha256_file(p) for p in (src_files or []) if p},
        "limites": list(limits or []),
    }
    if out_path:
        d["arquivo_gerado"] = os.path.basename(out_path)
    if extra:
        d.update(extra)
    return d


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
    for name, h in (p.get("impressao_digital_fonte") or {}).items():
        rows.append((f"SHA-256 da fonte ({name})", h))
    rows.append(("SHA-256 deste arquivo", sha_out or "(ver arquivo .provenance.json ao lado)"))
    rows += [("", ""), ("LIMITES DESTE INVENTÁRIO", "")]
    for lim in p.get("limites", []):
        rows.append(("Não coberto / não verificado", lim))
    rows.append(("Assinatura", f"{p['padrao']} | {p['gerado_por_agente']} | {p['gerado_em']}"))
    return rows


def add_provenance(wb, **kw):
    from openpyxl.styles import Font, PatternFill
    p = provenance_dict(**kw)
    name = "PROCEDENCIA"
    if name in wb.sheetnames:
        del wb[name]
    ws = wb.create_sheet(name, 0)
    G = Font(bold=True, color="1F3864", size=12)
    GB = PatternFill("solid", fgColor="DCE6F1")
    for i, (k, v) in enumerate(provenance_rows(p), 1):
        ws.append([k, v])
        if v == "" and k:
            ws.cell(i, 1).font = G
            ws.cell(i, 1).fill = GB
        else:
            ws.cell(i, 1).font = Font(bold=True)
    ws.column_dimensions["A"].width = 46
    ws.column_dimensions["B"].width = 104
    return p


def write_sidecar(p, out_path):
    p = dict(p)
    p["sha256_do_arquivo_gerado"] = sha256_file(out_path)
    side = os.path.splitext(out_path)[0] + ".provenance.json"
    with open(side, "w", encoding="utf-8") as f:
        json.dump(p, f, ensure_ascii=False, indent=2)
    return side, p["sha256_do_arquivo_gerado"]


def _cli():
    import argparse
    from openpyxl import load_workbook
    ap = argparse.ArgumentParser()
    ap.add_argument("xlsx")
    ap.add_argument("--kind", required=True)
    ap.add_argument("--source", required=True)
    ap.add_argument("--method", required=True)
    ap.add_argument("--collected", default="")
    ap.add_argument("--total", action="append", default=[])
    ap.add_argument("--limit", action="append", default=[])
    ap.add_argument("--src", action="append", default=[])
    a = ap.parse_args()
    totals = []
    for t in a.total:
        k, _, v = t.partition("=")
        totals.append((k.strip(), v.strip()))
    wb = load_workbook(a.xlsx)
    p = add_provenance(wb, kind=a.kind, source=a.source, method=a.method,
                       collected_at=a.collected, totals=totals, limits=a.limit,
                       src_files=a.src, out_path=a.xlsx)
    wb.save(a.xlsx)
    side, h = write_sidecar(p, a.xlsx)
    print("PROCEDENCIA inserida em", a.xlsx)
    print("sidecar:", os.path.basename(side), "| sha256:", h)


if __name__ == "__main__":
    _cli()

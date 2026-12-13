#!/usr/bin/env python3
"""Resolve qual conector Dropbox usar.

Ordem de precedência:
  1. --connector na linha de comando
  2. variável de ambiente DROPBOX_CONNECTOR
  3. campo "connector" de conector_governanca.json (ao lado deste script)
  4. fallback mcp_20101e25 (conector de escrita — modo NÃO protegido)

O objetivo é que os scripts de auditoria/verificação rodem com o conector READ-ONLY
assim que ele existir, sem editar código.
"""
import json, os

FALLBACK = "mcp_20101e25"

def resolve(explicit=None, here=None):
    if explicit: return explicit, "argumento"
    env = os.environ.get("DROPBOX_CONNECTOR")
    if env: return env, "env"
    here = here or os.path.dirname(os.path.abspath(__file__))
    cfg = os.path.join(here, "conector_governanca.json")
    if os.path.exists(cfg):
        try:
            d = json.load(open(cfg, encoding="utf-8"))
            r = d.get("connector_readonly") or d.get("connector")
            if r: return r, "conector_governanca.json"
        except Exception: pass
    return FALLBACK, "fallback (escrita)"

def banner(conn, origem):
    modo = "READ-ONLY" if origem != "fallback (escrita)" else "ESCRITA — nível 4 inativo"
    print(f"conector: {conn}  [{origem}]  ->  {modo}")
    return modo

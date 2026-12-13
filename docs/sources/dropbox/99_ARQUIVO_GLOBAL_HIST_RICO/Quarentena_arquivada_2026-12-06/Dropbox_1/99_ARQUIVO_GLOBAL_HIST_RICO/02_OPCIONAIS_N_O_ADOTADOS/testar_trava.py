#!/usr/bin/env python3
"""TESTE NEGATIVO da trava (nível 4).

Prova que o conector em uso NÃO consegue escrever — sem criar, mover ou apagar nada.
Usa operações cuja origem não existe: falham sempre, mas por motivos DIFERENTES:

  read-only de verdade      -> missing_scope / insufficient_scope
  com escopo de escrita     -> path_lookup/not_found  (provou que PODE escrever)
  caminho inválido          -> malformed_path (também prova escopo de escrita)

Saída: exit 0 = trava ATIVA · exit 1 = trava INATIVA · exit 2 = inconclusivo
"""
import json, subprocess, sys, argparse, re
from conector import resolve, banner

SCOPE = ("missing_scope", "insufficient_scope", "permission_denied")

def call(conn, tool, args):
    p = subprocess.run(["gsk","connector","call",conn,"-t",tool,"-a",json.dumps(args)],
                       capture_output=True, text=True, timeout=180)
    return (p.stdout or "") + (p.stderr or "")

def is_error(raw):
    t = raw.lower()
    return '"iserror": true' in t or '"iserror":true' in t or "insufficient_scope" in t

def tags(raw):
    found = [k for k in SCOPE if k in raw.lower()]
    if found: return found
    m = re.findall(r'"tag"\s*:\s*"([a-z_]+)"', raw)
    if m: return m
    m = re.findall(r'\.tag[^a-z]{0,4}([a-z_]+)', raw)
    return m

def classify(raw, expect_read):
    tg = tags(raw)
    scope = [t for t in tg if t in SCOPE]
    if expect_read:
        ok = not is_error(raw) and ("entries" in raw or "files" in raw or "content" in raw)
        return ("OK" if ok else "FALHOU"), (tg[0] if tg else ("—" if ok else "erro sem tag"))
    if scope:
        return "BLOQUEADO (correto)", scope[0]
    return "PERMITIU (trava ausente)", (tg[0] if tg else "sem erro")

def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--connector")
    a = ap.parse_args()
    conn, origem = resolve(a.connector)
    banner(conn, origem)

    probes = [
        ("LEITURA  list_folder raiz", "list_folder", {"path":"","recursive":False,"max_results":20}, True),
        ("LEITURA  download_link", "download_link", {"entries":["id:R0dSpLSZfuUAAAAAAAAFGQ"],"expiration_in_sec":300}, True),
        ("ESCRITA  move (origem inexistente)", "move",
         {"entries":[{"source_path":"/__probe_trava_nao_existe__","destination_path":"/__probe_trava_dest__"}],"autorename":False}, False),
        ("ESCRITA  create_folder (caminho inválido)", "create_folder",
         {"path":"/__trava__/__trava__/__trava__"}, False),
    ]
    res = []
    for label, tool, args, is_read in probes:
        v, tag = classify(call(conn, tool, args), is_read)
        res.append((label, v, tag))

    print()
    w = max(len(r[0]) for r in res)
    for label, v, tag in res:
        print(f"  {label:<{w}}  {v:<24} [{tag}]")

    leitura = all(v == "OK" for l, v, _ in res if l.startswith("LEITURA"))
    escrita = all(v.startswith("BLOQUEADO") for l, v, _ in res if l.startswith("ESCRITA"))
    print()
    if not leitura:
        print("INCONCLUSIVO — a leitura também falhou; verifique token e permissões de leitura.")
        sys.exit(2)
    if escrita:
        print("TRAVA ATIVA — nível 4 confirmado: lê tudo, não escreve nada.")
        sys.exit(0)
    print("TRAVA INATIVA — este conector consegue escrever. Nível 4 NÃO está ativo.")
    print("Use o conector read-only (CREDENCIAL_LEITURA.md, passos 1-6).")
    sys.exit(1)

if __name__ == "__main__":
    main()

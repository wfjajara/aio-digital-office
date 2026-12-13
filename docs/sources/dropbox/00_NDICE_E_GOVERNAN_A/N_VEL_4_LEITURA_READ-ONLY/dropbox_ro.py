#!/usr/bin/env python3
"""Kit de leitura read-only do Dropbox — Nível 4 (CREDENCIAL_LEITURA.md v2.1, Passo 6-alt).

Uso:
  python3 dropbox_ro.py test                       # prova a trava (leitura real + escrita que sempre falha)
  python3 dropbox_ro.py list [caminho]             # lista uma pasta (default: raiz)
  python3 dropbox_ro.py meta <caminho>             # metadados de um arquivo/pasta
  python3 dropbox_ro.py download <caminho> <saida> # baixa um arquivo

O token NUNCA vem de arquivo ou argumento: só da variável de ambiente DBX_RO_TOKEN,
definida por sessão (ver Passo 6-alt). Ele nunca é impresso nem gravado em log.

Saída do teste: exit 0 = TRAVA ATIVA · exit 1 = TRAVA INATIVA · exit 2 = INCONCLUSIVO · exit 3 = sem token

Provas de escrita do teste NÃO criam, movem ou apagam nada: usam operações cuja origem/pai
não existe (falham sempre, mas por motivo diferente — escopo negado vs. caminho inexistente).
"""
import json, os, sys, argparse, urllib.request, urllib.error

API = "https://api.dropboxapi.com/2"
CONTENT = "https://content.dropboxapi.com/2"
SCOPE_TAGS = ("missing_scope", "insufficient_scope", "access_denied", "permission_denied")
WRITE_OK_TAGS = ("not_found", "path_lookup", "from_lookup", "parent_not_found", "to_conflict", "from_conflict")


def get_token():
    tok = os.environ.get("DBX_RO_TOKEN", "")
    if not tok:
        print("Sem DBX_RO_TOKEN na variável de ambiente — siga o Passo 6-alt do CREDENCIAL_LEITURA.md v2.1.")
        sys.exit(3)
    return tok


def call(url, tok, body=None, headers=None):
    data = json.dumps(body).encode() if body is not None else b""
    req = urllib.request.Request(url, data=data, method="POST")
    req.add_header("Authorization", "Bearer " + tok)
    req.add_header("Content-Type", "application/json")
    for k, v in (headers or {}).items():
        req.add_header(k, v)
    try:
        with urllib.request.urlopen(req, timeout=60) as r:
            return r.status, r.read().decode("utf-8", "replace")
    except urllib.error.HTTPError as e:
        return e.code, e.read().decode("utf-8", "replace")


def tags(raw):
    t = raw.lower()
    found = [k for k in SCOPE_TAGS if k in t]
    if found:
        return found
    out = []

    def walk(o):
        if isinstance(o, dict):
            for k, v in o.items():
                if k == ".tag" and isinstance(v, str):
                    out.append(v)
                walk(v)
        elif isinstance(o, list):
            for i in o:
                walk(i)

    try:
        walk(json.loads(raw))
    except Exception:
        pass
    return out


def classify_write(status, raw):
    tg = tags(raw)
    if any(t in SCOPE_TAGS for t in tg):
        return "BLOQUEADO (correto)", tg
    if status < 300:
        return "PERMITIU (executou!)", tg
    if any(t in WRITE_OK_TAGS for t in tg):
        return "PERMITIU (trava ausente)", tg
    return "INCONCLUSIVO", tg


def cmd_test(tok):
    probes = []

    # 1) Leitura real — listar a raiz
    st, raw = call(API + "/files/list_folder", tok,
                   {"path": "", "recursive": False, "limit": 20})
    leitura_ok = st < 300 and "entries" in raw
    n = raw.count('".tag": "file"') + raw.count('".tag":"file"') if leitura_ok else 0
    probes.append(("LEITURA  list_folder raiz",
                   "OK" if leitura_ok else "FALHOU",
                   f"{n} arquivos" if leitura_ok else (tags(raw) or [f"HTTP {st}"])[0]))

    # 2) Escrita impossível — mover origem inexistente (nada é alterado)
    st, raw = call(API + "/files/move_v2", tok,
                   {"from_path": "/__trava_probe_inexistente__",
                    "to_path": "/__trava_probe_dest__", "autorename": False})
    probes.append(("ESCRITA  move (origem inexistente)", *classify_write(st, raw)))

    # 3) Escrita impossível — criar pasta dentro de pai inexistente (nada é criado)
    st, raw = call(API + "/files/create_folder_v2", tok,
                   {"path": "/__trava__/__trava__"})
    probes.append(("ESCRITA  create_folder (pai inexistente)", *classify_write(st, raw)))

    w = max(len(p[0]) for p in probes)
    for label, verdict, tag in probes:
        print(f"  {label:<{w}}  {verdict:<26} [{tag}]")

    if not leitura_ok:
        print("\nINCONCLUSIVO — a leitura falhou; verifique escopos de leitura e validez do token.")
        sys.exit(2)
    verdicts = [v for l, v, _ in probes if l.startswith("ESCRITA")]
    if all(v.startswith("BLOQUEADO") for v in verdicts):
        print("\nTRAVA ATIVA — nível 4 confirmado: lê tudo, não escreve nada.")
        sys.exit(0)
    if any(v.startswith("PERMITIU") for v in verdicts):
        print("\nTRAVA INATIVA — este token consegue escrever. Refaça os Passos 1-2 do roteiro")
        print("(e confira se algo foi criado em /__trava__/ ou movido de /__trava_probe_dest__).")
        sys.exit(1)
    print("\nINCONCLUSIVO — resposta não classificável; guarde a saída bruta e revise os escopos.")
    sys.exit(2)


def cmd_list(tok, path):
    st, raw = call(API + "/files/list_folder", tok, {"path": path or "", "recursive": False, "limit": 100})
    if st >= 300:
        print(f"ERRO HTTP {st}: {raw}")
        sys.exit(2)
    for e in json.loads(raw).get("entries", []):
        tipo = e[".tag"]
        print(f"{tipo:<6} {e.get('path_display', '')}")
    sys.exit(0)


def cmd_meta(tok, path):
    st, raw = call(API + "/files/get_metadata", tok, {"path": path, "include_deleted": False})
    print(raw if st < 300 else f"ERRO HTTP {st}: {raw}")
    sys.exit(0 if st < 300 else 2)


def cmd_download(tok, path, out):
    st, raw = call(CONTENT + "/files/download", tok, None,
                   {"Dropbox-API-Arg": json.dumps({"path": path})})
    if st >= 300:
        print(f"ERRO HTTP {st}: {raw}")
        sys.exit(2)
    with open(out, "wb") as f:
        f.write(raw.encode("utf-8", "surrogateescape"))
    print(f"OK — {len(raw)} bytes gravados em {out}")
    sys.exit(0)


def main():
    ap = argparse.ArgumentParser()
    sub = ap.add_subparsers(dest="cmd", required=True)
    sub.add_parser("test")
    p = sub.add_parser("list"); p.add_argument("path", nargs="?", default="")
    p = sub.add_parser("meta"); p.add_argument("path")
    p = sub.add_parser("download"); p.add_argument("path"); p.add_argument("out")
    a = ap.parse_args()
    tok = get_token()
    if a.cmd == "test":
        cmd_test(tok)
    elif a.cmd == "list":
        cmd_list(tok, a.path)
    elif a.cmd == "meta":
        cmd_meta(tok, a.path)
    elif a.cmd == "download":
        cmd_download(tok, a.path, a.out)


if __name__ == "__main__":
    main()

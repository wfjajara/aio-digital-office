# RELATORIO-GOVERNANCA-2026-12-12
- Data/hora (America/Caracas): 2026-12-12T09:30:00-04:00
- Escopo: /00 — ÍNDICE E GOVERNANÇA/SELO_GOVERNANCA.json (v3.5) e padrao_raiz_manifest.json
- Método: content_hash nativo Dropbox; selo_sha256 = SHA-256 do JSON canônico de `arquivos` (sort_keys, separators(',',':'), ensure_ascii=False, UTF-8), excluindo NS-LOG-DRIVES.md e SELO_GOVERNANCA.json.

## Veredito: DRIFT (conteúdo íntegro nos selados; 1 arquivo novo fora do selo)
- Arquivos no selo: 30
- Conferidos OK (id, bytes, content_hash, server_modified): 30/30
- selo_sha256 armazenado: a73e6aa45458b23bbd5a02a72d613613e2bfaf9fa11ef42f7a798afd7954085f
- selo_sha256 recalculado (canônico): a73e6aa45458b23bbd5a02a72d613613e2bfaf9fa11ef42f7a798afd7954085f — bate: sim
- Ausentes: 0
- Hash divergente / bytes divergente / id divergente: 0

## Novo fora do selo/manifesto
| Item | ID | Bytes | server_modified |
|---|---|---|---|
| scope-fechar-os-807-compartilhados.md | id:R0dSpLSZfuUAAAAAAAAPjQ | 3287 | 2026-12-12T04:26:39Z |

## NS-LOG-DRIVES.md
- Arquivo real em 00: ns-log-drives.md (minúsculas), 48610 bytes, server_modified 2026-12-10T19:10:37Z; excluído do selo.
- Linhas com timestamp: 250 / 254 linhas.
- Última linha: 2026-12-10T15:10:34-04:00 | OpenBot (dono WFJA) | EDITOU | ... SELO_GOVERNANCA.json v3.5 ...
- Cauda (últimas 15 com timestamp): cronológica, 0 violações.
- Fora de ordem total histórico: 3 pares antigos de 2026-12-06 (já registrados em 2026-12-06T17:40:00-04:00 DECISAO de higiene); log preservado append-only, sem reescrita.

## Decisão
- Sem re-selo: a única diferença não é só `server_modified`; há arquivo novo fora do manifesto. Alterar manifesto/selo exige frase nominal (AGENTS.md). Nenhum arquivo foi substituído, movido, apagado ou com permissão alterada.
- NS-LOG não escrito (append só ao re-selar, 1 por execução).
- Próximo passo sugerido: decidir se `scope-fechar-os-807-compartilhados.md` entra no selo (re-selo v3.6) ou sai de 00 para pasta de trabalho/relatórios.

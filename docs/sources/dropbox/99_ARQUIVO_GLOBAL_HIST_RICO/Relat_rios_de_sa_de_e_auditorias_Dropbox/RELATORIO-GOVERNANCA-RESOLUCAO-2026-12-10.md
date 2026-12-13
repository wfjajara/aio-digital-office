# RELATÓRIO — RESOLUÇÃO DE GOVERNANÇA — 2026-12-10

- **Execução:** 2026-12-10T15:10:34-04:00 (America/Caracas)
- **Executor:** OpenBot — Dropbox Steward (AG-02), conta WFJA
- **Autorização:** mensagem do dono em 2026-12-10 — "decisão técnica é com você, autorizado, aprovado resolver agora"
- **Modo:** escrita com verificação. **Nada apagado. Nenhuma permissão ou compartilhamento alterado. Nenhum arquivo movido ou renomeado.**

## 1. Resolvido nesta execução

| # | Pendência | Decisão técnica | Resultado |
|---|---|---|---|
| 1 | Drift do selo (28/29) | Re-selar como v3.5 depois de corrigir as âncoras | SELO v3.5 com 30 arquivos; **30/30 conferem, 0 drift** |
| 2 | G1 — padrão v1 vs v1.1 | v1.1 é vigente; v1 fica como histórico no lugar | Registrar em DECISOES (sem mover, sem risco de referência) |
| 3 | G2 — Papers r1 vs r2 | Manter os dois; r2 é a revisão posterior | Preservação histórica intacta |
| 4 | G3 — espelho 04 vs 05/01 | 04 é a casa canônica; 05/01 é espelho somente leitura | Regra registrada; nada movido |
| 5 | 11 âncoras quebradas | Corrigir LLM-ENTRY e INDICE para os caminhos reais | 0 apontadores quebrados nas duas páginas |

## 2. Escritas (com readback)

| Arquivo | file_id | bytes | server_modified | content_hash (16) |
|---|---|---|---|---|
| LLM-ENTRY.md | id:R0dSpLSZfuUAAAAAAAAO9Q | 6693 | 2026-12-10T19:09:04Z | 91c7a2849d34e0c6 |
| INDICE — ONDE SALVO ISSO.md | id:R0dSpLSZfuUAAAAAAAAFQQ | 2197 | 2026-12-10T19:09:06Z | 746aa802a9ae2c06 |
| padrao_raiz_manifest.json | id:R0dSpLSZfuUAAAAAAAAO_w | 7540 | 2026-12-10T19:09:07Z | 461aeafb27f21cbf |
| DECISOES-GOVERNANCA-2026-12-10.md | id:R0dSpLSZfuUAAAAAAAAPcg | 3054 | 2026-12-10T19:09:08Z | 544c15be9261b57e |
| SELO_GOVERNANCA.json (v3.5) | id:R0dSpLSZfuUAAAAAAAAPAA | 9175 | 2026-12-10T19:09:28Z | 4c2b09383faafe0d |
| ns-log-drives.md (1 append) | id:R0dSpLSZfuUAAAAAAAAO5g | 48610 | 2026-12-10T19:10:37Z | 368ceaa89823b06b |

Selo: `selo_sha256` = `a73e6aa45458b23b...` (SHA-256 do JSON canônico de `arquivos`). Versão anterior v3.4 preservada no histórico do Dropbox.

## 3. O que mudou nos textos

- **LLM-ENTRY.md:** auditorias de 2026-11-18 apontam para 99; `04 — AIO — Operação & Sistemas`; exceção PONTE-PROBE encerrada; `audit_dropbox.py` removido; nível 4 no caminho real; selo v3.5.
- **INDICE:** NS-D 1.4; 05/06 com números corretos; `90 — Staging`; 98 sem triagem datada; backups em `99/Backups governança`; raiz com 16 pastas (00–13, 98, 99).
- **padrao_raiz_manifest.json:** exceção PONTE-PROBE encerrada, `verificacao` aponta para `verificar_governanca.py`, bloco `selo` em v3.5, decisão de 2026-12-10 registrada.

## 4. Pendências que continuam com o dono

1. **Links:** 222 públicos sem expiração (212 em 00). Revogar ou converter mexe em compartilhamento e precisa de autorização nomeando ação e conjunto.
2. **Espelho 05/01:** consolidação exigiria mover pasta.
3. **Higiene de 00:** primeiro arquivamento vence em 2027-01-07 (`2026-11-08 — Inventário Dropbox — v1.1.md`).
4. **Box e Google Drive:** presença **Desconhecido** — sem relatório novo em 99. Pedido enviado aos stewards.
5. **NS-LOG histórico:** 6 dias sem registro em dezembro, 3 inversões e 8 linhas fora do formato na semana de 06/12. Log é append-only: não se reescreve.

## 5. Reversão

Cada arquivo acima tem versão anterior no histórico do Dropbox (`files/list_revisions` / `restore_file_revision`). O log não foi reescrito; apenas recebeu uma linha no fim.

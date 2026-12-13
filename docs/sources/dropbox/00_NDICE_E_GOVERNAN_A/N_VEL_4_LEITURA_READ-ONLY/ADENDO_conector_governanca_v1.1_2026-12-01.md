# ADENDO — conector_governanca.json v1.1 no Dropbox

[NSD-ID] REG-NIVEL4-2026-12-01-AD1 · [NSD-DATA] 2026-12-01 · [NSD-AUTORIDADE] WFJA

Conteúdo fornecido pelo dono e publicado sem alteração na mesma sessão do registro principal.

| Ação | Caminho | file_id | bytes |
|---|---|---|---|
| Publicado (v1.1) | `.../NÍVEL 4 — LEITURA READ-ONLY/conector_governanca.json` | `id:R0dSpLSZfuUAAAAAAAAPNQ` | 422 |
| v1.0 retirada da quarentena (movida) | `.../conector_governanca — v1.0 — superado 2026-12-01.json` | `id:R0dSpLSZfuUAAAAAAAAJ6A` | 228 |

- Origem da movimentação: `/98 — QUARENTENA DE RECONCILIAÇÃO/Dropbox/99 — ARQUIVO GLOBAL &
  HISTÓRICO/02 — OPCIONAIS NÃO ADOTADOS/conector_governanca.json`. Nada apagado; mesmo file_id.
- v1.1 parseia como JSON válido: `connector_readonly = null` e `fallback = null`. O valor antes
  era o conector hospedado `mcp_20101e25`, read-write — removido por furar o nível 4.
- Nenhum segredo no arquivo: a única ocorrência de "token" é o nome da variável de ambiente
  `DBX_RO_TOKEN` na nota explicativa.
- Espelho legado em `00 — ÍNDICE E GOVERNANÇA/placeholders-legados/...` **não** foi tocado
  (árvore de placeholder histórica, permanece como estava).
- Cópia do Box (`99 — ARQUIVO GLOBAL & HISTÓRICO/02 — OPCIONAIS NÃO ADOTADOS`, 228 B) segue
  em v1.0: atualização do Box é do Box Steward, não deste serviço.

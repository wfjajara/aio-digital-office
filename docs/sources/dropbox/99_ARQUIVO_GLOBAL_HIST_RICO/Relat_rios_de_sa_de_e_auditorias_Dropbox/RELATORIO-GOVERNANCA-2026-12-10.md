# RELATORIO-GOVERNANCA-2026-12-10 — Verificação de selo e manifesto (Dropbox WFJA)

- **Execução:** 2026-12-10T09:30:00-04:00 (America/Caracas), rotina agendada; 1 execução anterior não aconteceu (OpenBot não iniciou no horário programado).
- **Escopo:** `/00 — ÍNDICE E GOVERNANÇA/` — `SELO_GOVERNANCA.json` (v3.4), `padrao_raiz_manifest.json`, `ns-log-drives.md` e os 29 arquivos selados.
- **Método:** por arquivo selado, comparação de `file_id`, `bytes`, `server_modified` e `content_hash` nativo do Dropbox contra o selo; recálculo do `selo_sha256` canônico (SHA-256 do JSON de `arquivos`, sort_keys, separators `(',',':')`, UTF-8); conferência de ausentes/extras na pasta 00; ordem cronológica da cauda do NS-LOG.

## Resultado: DRIFT (conteúdo) — sem re-selo

| Item | Resultado |
|---|---|
| `selo_sha256` recalculado vs gravado | Confere: `4734dda23e0357e70e343bdb71f9945d30c9db163bf067bba7748d0ca6d4bf38` |
| Manifesto (`selo` v3.4) vs selo | Confere (versão e sha256) |
| Arquivos selados íntegros (id/tamanho/content_hash/server_modified) | 28 de 29 |
| Ausentes no escopo | 0 |
| Extras na pasta 00 fora do selo (excluídos `SELO_GOVERNANCA.json` e `NS-LOG-DRIVES.md`) | 0 |
| NS-LOG: cauda (últimas 15 linhas com timestamp) | Cronológica, sem violação; última linha `2026-12-06T17:45:00-04:00` |
| NS-LOG: pares fora de ordem no histórico completo | 3 pares antigos (nenhum na cauda); log preservado, append-only, nada corrigido por remoção |

## Divergência (única)

- `padrao_raiz_manifest.json` (file_id `id:R0dSpLSZfuUAAAAAAAAO_w`, mesmo id):
  - `bytes`: selo 7.166 → real 7.094 (−72)
  - `content_hash`: selo `cb349a3f164a6c32c70a15bde77b57ec1ce0beee5d2fd07e696944508f0e7726` → real `8db11729c9b6ce25b923dfa7994d996ec60fbbd8f6fce0787a3a5d677b956f11`
  - `server_modified`: selo `2026-12-07T01:52:40Z` → real `2026-12-07T01:57:41Z`
  - É divergência de **conteúdo**, não só de metadado `server_modified`.

## Decisão aplicada

Conforme a rotina: em divergência de conteúdo, não alterar nada — apenas reportar. **Não houve re-selo**, não houve reconciliação do manifesto, não houve escrita no `NS-LOG-DRIVES.md` (escrita no log só ao re-selar), nenhum movimento/renome/sobrescrita/exclusão/alteração de permissão, nada fora do Dropbox.

## Pendência

Re-selar (novo `selo_sha256`, incrementar versão, reconciliar manifesto e append único no NS-LOG) só com aprovação explícita nomeando essa ação, após confirmar se a edição de 2026-12-07T01:57:41Z no manifesto foi intencional.

# RELATORIO-BACKUP-GOV-2026-12-10

- Data: 2026-12-10 (America/Caracas)
- Rotina: backup somente leitura dos arquivos de governança do Dropbox
- Origem: /00 — ÍNDICE E GOVERNANÇA/
- Destino: /99 — ARQUIVO GLOBAL & HISTÓRICO/Backups governança/2026-12-10/
- Idempotente: não. A pasta do dia não existia; pasta Backups governança criada nesta execução.
- NS-LOG-DRIVES.md: não escrito nesta rotina (regra AGENTS.md).
- NS-LOG-DRIVES.txt: não existe em 00 (não copiado).
- Nota de nome: o arquivo de log em 00 é `ns-log-drives.md` (minúsculas); copiado com esse nome.

## Arquivos copiados (readback, tamanhos conferem origem = destino)

| Arquivo | Origem id | Origem rev | Tamanho (bytes) | Destino id | Destino path_display |
|---|---|---|---|---|---|
| LLM-ENTRY.md | id:R0dSpLSZfuUAAAAAAAAO9Q | 0166200fd1b5b250000000339789811 | 6284 | id:R0dSpLSZfuUAAAAAAAAPWw | /99 — ARQUIVO GLOBAL & HISTÓRICO/Backups governança/2026-12-10/LLM-ENTRY.md |
| INDICE — ONDE SALVO ISSO.md | id:R0dSpLSZfuUAAAAAAAAFQQ | 0165fb844de5be50000000339789811 | 2118 | id:R0dSpLSZfuUAAAAAAAAPXA | /99 — ARQUIVO GLOBAL & HISTÓRICO/Backups governança/2026-12-10/INDICE — ONDE SALVO ISSO.md |
| SELO_GOVERNANCA.json | id:R0dSpLSZfuUAAAAAAAAPAA | 01662018d0327680000000339789811 | 9153 | id:R0dSpLSZfuUAAAAAAAAPXQ | /99 — ARQUIVO GLOBAL & HISTÓRICO/Backups governança/2026-12-10/SELO_GOVERNANCA.json |
| padrao_raiz_manifest.json | id:R0dSpLSZfuUAAAAAAAAO_w | 01662018d17808a0000000339789811 | 7094 | id:R0dSpLSZfuUAAAAAAAAPXg | /99 — ARQUIVO GLOBAL & HISTÓRICO/Backups governança/2026-12-10/padrao_raiz_manifest.json |
| ns-log-drives.md | id:R0dSpLSZfuUAAAAAAAAO5g | 0166201a9bfc7030000000339789811 | 48275 | id:R0dSpLSZfuUAAAAAAAAPXw | /99 — ARQUIVO GLOBAL & HISTÓRICO/Backups governança/2026-12-10/ns-log-drives.md |

- Status da cópia: completed, 5/5 entradas com entry_status success.
- Hash: o metadado via MCP não retornou content_hash; rev da origem registrado acima como identificador de versão. Tamanhos origem = destino em todos os 5.

## Retenção (>14 dias)

- Pastas em Backups governança/ em 2026-12-10: apenas 2026-12-10.
- Proposta de limpeza manual (>14 dias): nenhuma. Nada apagado.

## Execução anterior

- 1 execução agendada não ocorreu antes desta (OpenBot não iniciou a rotina no horário programado, motivo dado pelo OpenBot). Backup do dia anterior, se esperado, ficou faltando; esta execução cobre 2026-12-10.

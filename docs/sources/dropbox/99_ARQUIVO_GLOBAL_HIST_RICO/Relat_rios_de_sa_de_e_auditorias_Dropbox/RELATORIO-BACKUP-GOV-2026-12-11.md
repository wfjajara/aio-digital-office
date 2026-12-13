# RELATORIO-BACKUP-GOV-2026-12-11

- Data: 2026-12-11 (America/Caracas)
- Rotina: backup somente leitura dos arquivos de governança do Dropbox
- Origem: /00 — ÍNDICE E GOVERNANÇA/
- Destino: /99 — ARQUIVO GLOBAL & HISTÓRICO/Backups governança/2026-12-11/
- Pasta do dia (id:R0dSpLSZfuUAAAAAAAAPdg): criada nesta execução.
- Idempotente: não. A pasta do dia não existia antes; não havia os 5 arquivos para comparar.
- NS-LOG-DRIVES.md: não escrito nesta rotina (regra AGENTS.md).
- NS-LOG-DRIVES.txt: não existe em 00 (não copiado).
- Nota de nome: o arquivo de log em 00 é `ns-log-drives.md` (minúsculas); copiado com esse nome.

## Arquivos copiados (readback, tamanhos conferem origem = destino)

| Arquivo | Origem id | Origem rev | Tamanho (bytes) | Destino id | Destino path_display |
|---|---|---|---|---|---|
| LLM-ENTRY.md | id:R0dSpLSZfuUAAAAAAAAO9Q | 016624c4f1f41250000000339789811 | 6693 | id:R0dSpLSZfuUAAAAAAAAPdw | /99 — ARQUIVO GLOBAL & HISTÓRICO/Backups governança/2026-12-11/LLM-ENTRY.md |
| INDICE — ONDE SALVO ISSO.md | id:R0dSpLSZfuUAAAAAAAAFQQ | 016624c4f334bb00000000339789811 | 2197 | id:R0dSpLSZfuUAAAAAAAAPeA | /99 — ARQUIVO GLOBAL & HISTÓRICO/Backups governança/2026-12-11/INDICE — ONDE SALVO ISSO.md |
| SELO_GOVERNANCA.json | id:R0dSpLSZfuUAAAAAAAAPAA | 016624c50839b030000000339789811 | 9175 | id:R0dSpLSZfuUAAAAAAAAPeQ | /99 — ARQUIVO GLOBAL & HISTÓRICO/Backups governança/2026-12-11/SELO_GOVERNANCA.json |
| padrao_raiz_manifest.json | id:R0dSpLSZfuUAAAAAAAAO_w | 016624c4f4a31060000000339789811 | 7540 | id:R0dSpLSZfuUAAAAAAAAPeg | /99 — ARQUIVO GLOBAL & HISTÓRICO/Backups governança/2026-12-11/padrao_raiz_manifest.json |
| ns-log-drives.md | id:R0dSpLSZfuUAAAAAAAAO5g | 016624c54a667220000000339789811 | 48610 | id:R0dSpLSZfuUAAAAAAAAPew | /99 — ARQUIVO GLOBAL & HISTÓRICO/Backups governança/2026-12-11/ns-log-drives.md |

- Status da cópia: completed, 5/5 entradas com entry_status success; listagem de readback confirmou os 5 arquivos.
- Hash: o metadado via MCP não retornou content_hash; rev da origem registrado acima como identificador de versão. Tamanhos origem = destino em todos os 5.
- Comparado ao RELATORIO-BACKUP-GOV-2026-12-10.md: os 5 arquivos mudaram de tamanho/rev de 2026-12-10 para 2026-12-11 (6693 vs 6284; 2197 vs 2118; 9175 vs 9153; 7540 vs 7094; 48610 vs 48275).

## Retenção (>14 dias)

- Pastas em Backups governança/: 2026-12-10 e 2026-12-11.
- Proposta de limpeza manual (>14 dias): nenhuma. Nada apagado.

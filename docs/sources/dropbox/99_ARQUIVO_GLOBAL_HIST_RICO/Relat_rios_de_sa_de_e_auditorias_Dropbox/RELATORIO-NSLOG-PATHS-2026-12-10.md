# RELATORIO-NSLOG-PATHS-2026-12-10

Rotina diária: amostra de integridade de caminhos citados no NS-LOG (2026-12-10T10:40-04:00, America/Caracas).
Fonte: cauda (~80 linhas finais) de `/00 — ÍNDICE E GOVERNANÇA/NS-LOG-DRIVES.md`.
Método: extraídos caminhos absolutos `/…` únicos; verificados até 30 via `get_file_metadata`. Somente leitura + este relatório. NS-LOG não editado; nenhum movimento/exclusão/permissão.

## Resumo

- Amostra: 30 caminhos únicos verificados.
- Existentes: 23.
- Faltando no caminho citado: 7.
- Leitura: os 7 faltando são origens de entradas `MOVEU` da própria cauda (estado pós-movimento); 6 destinos correspondentes foram confirmados na amostra. Não há faltando sem explicação registrada na cauda, exceto o destino de `RELATORIO-QUARENTENA-2026-12-06.md`, não incluído nesta amostra de 30.

## Resultado por caminho

| # | Caminho citado | Status | ID / tipo | Observação |
|---|---|---|---|---|
| 1 | `/RELATORIO-ARQUIVAMENTO-2026-12-06.md` | faltando | — | Origem (raiz) de MOVEU 2026-12-06T17:03:52-0400; destino confirmado no item 28 |
| 2 | `/RELATORIO-DUPLICATAS-2026-12-06.md` | faltando | — | Origem (raiz) de MOVEU; destino confirmado no item 29 |
| 3 | `/RELATORIO-GOVERNANCA-2026-12-06.md` | faltando | — | Origem (raiz) de MOVEU; destino confirmado no item 30 |
| 4 | `/RELATORIO-QUARENTENA-2026-12-06.md` | faltando | — | Origem (raiz) de MOVEU (lote 17:03:52-0400); destino em 99 não verificado nesta amostra |
| 5 | `/00 — ÍNDICE E GOVERNANÇA/NÍVEL 4 — LEITURA READ-ONLY/CREDENCIAL_LEITURA v2.8 — 2026-12-01.md` | existe | id:R0dSpLSZfuUAAAAAAAAPSw · file · 16009 B | — |
| 6 | `/00 — ÍNDICE E GOVERNANÇA/NÍVEL 4 — LEITURA READ-ONLY/CREDENCIAL_LEITURA v2.9 — 2026-12-06.md` | existe | id:R0dSpLSZfuUAAAAAAAAPTA · file · 17202 B | — |
| 7 | `/00 — ÍNDICE E GOVERNANÇA/NÍVEL 4 — LEITURA READ-ONLY/diag_trava.py` | existe | id:R0dSpLSZfuUAAAAAAAAPTQ · file · 0 B | Tamanho 0 conforme registrado no log |
| 8 | `/RELATORIO-ROTINA-2026-12-06.md` | faltando | — | Origem (raiz); MOVEU posterior para 99 confirmado no item 27 |
| 9 | `/00 — ÍNDICE E GOVERNANÇA/LLM-ENTRY.md` | existe | id:R0dSpLSZfuUAAAAAAAAO9Q · file · 6284 B | — |
| 10 | `/00 — ÍNDICE E GOVERNANÇA/padrao_raiz_manifest.json` | existe | id:R0dSpLSZfuUAAAAAAAAO_w · file · 7094 B | — |
| 11 | `/00 — ÍNDICE E GOVERNANÇA/restaurar_governanca.py` | existe | id:R0dSpLSZfuUAAAAAAAAO_A · file · 2531 B | — |
| 12 | `/00 — ÍNDICE E GOVERNANÇA/SELO_GOVERNANCA.json` | existe | id:R0dSpLSZfuUAAAAAAAAPAA · file · 9153 B | — |
| 13 | `/00 — ÍNDICE E GOVERNANÇA/NÍVEL 4 — LEITURA READ-ONLY/dropbox_ro.py` | existe | id:R0dSpLSZfuUAAAAAAAAPMw · file · 6633 B | — |
| 14 | `/03 — AIO Money — Projeto Oficial — PT-BR/00 — Documentação Mestre — AIO Money` | existe | id:R0dSpLSZfuUAAAAAAAAFmQ · folder | Destino de MOVEU LIMPEZA 2b (pasta) |
| 15 | `/PONTE-PROBE-93593.md` | faltando | — | Origem (raiz); MOVEU para 99 confirmado no item 16 |
| 16 | `/99 — ARQUIVO GLOBAL & HISTÓRICO/Relatórios de saúde e auditorias — Dropbox/PONTE-PROBE-93593.md` | existe | id:R0dSpLSZfuUAAAAAAAAK-Q · file · 14 B | — |
| 17 | `/99 — ARQUIVO GLOBAL & HISTÓRICO/Relatórios de saúde e auditorias — Dropbox` | existe | id:R0dSpLSZfuUAAAAAAAAPQQ · folder | — |
| 18 | `/99 — ARQUIVO GLOBAL & HISTÓRICO/Quarentena arquivada 2026-12-06/Google AI Studio (1)` | existe | id:R0dSpLSZfuUAAAAAAAAOmQ · folder | — |
| 19 | `/99 — ARQUIVO GLOBAL & HISTÓRICO/Quarentena arquivada 2026-12-06/Arquivos Soltos Raiz` | existe | id:R0dSpLSZfuUAAAAAAAAFiA · file · 1275 B | Registrado como pasta no log; na API consta como arquivo |
| 20 | `/99 — ARQUIVO GLOBAL & HISTÓRICO/Quarentena arquivada 2026-12-06/(ARCHIVED 2025-11-06) AIO_Investimentos_e_Apostas_Esportivas` | existe | id:R0dSpLSZfuUAAAAAAAAHCQ · folder | — |
| 21 | `/99 — ARQUIVO GLOBAL & HISTÓRICO/Quarentena arquivada 2026-12-06/(ARCHIVED 2025-11-06) AIO_Money_Marketing` | existe | id:R0dSpLSZfuUAAAAAAAAHHQ · file · 8106 B | — |
| 22 | `/99 — ARQUIVO GLOBAL & HISTÓRICO/Quarentena arquivada 2026-12-06/(ARCHIVED 2025-11-06) AIO_Money_Master_Operational_Plan` | existe | id:R0dSpLSZfuUAAAAAAAAHGw · file · 16086 B | — |
| 23 | `/99 — ARQUIVO GLOBAL & HISTÓRICO/Quarentena arquivada 2026-12-06/(ARCHIVED 2025-11-06) ARQUITETURA_CENTRAL` | existe | id:R0dSpLSZfuUAAAAAAAAHHg · file · 3864 B | — |
| 24 | `/99 — ARQUIVO GLOBAL & HISTÓRICO/Quarentena arquivada 2026-12-06` | existe | id:R0dSpLSZfuUAAAAAAAAPTw · folder | — |
| 25 | `/00 — ÍNDICE E GOVERNANÇA/2026-11-08 — Inventário Dropbox — v1.0.md` | faltando | — | Origem em 00; MOVEU para 99 confirmado no item 26 (com sufixo `(superado)`) |
| 26 | `/99 — ARQUIVO GLOBAL & HISTÓRICO/Relatórios de saúde e auditorias — Dropbox/2026-11-08 — Inventário Dropbox — v1.0 (superado).md` | existe | id:R0dSpLSZfuUAAAAAAAAFXA · file · 5166 B | — |
| 27 | `/99 — ARQUIVO GLOBAL & HISTÓRICO/Relatórios de saúde e auditorias — Dropbox/RELATORIO-ROTINA-2026-12-06.md` | existe | id:R0dSpLSZfuUAAAAAAAAPTg · file · 3119 B | — |
| 28 | `/99 — ARQUIVO GLOBAL & HISTÓRICO/Relatórios de saúde e auditorias — Dropbox/RELATORIO-ARQUIVAMENTO-2026-12-06.md` | existe | id:R0dSpLSZfuUAAAAAAAAPPg · file · 3864 B | Destino inferido do lote da raiz (log cita destino abreviado `99/Relatórios…`) |
| 29 | `/99 — ARQUIVO GLOBAL & HISTÓRICO/Relatórios de saúde e auditorias — Dropbox/RELATORIO-DUPLICATAS-2026-12-06.md` | existe | id:R0dSpLSZfuUAAAAAAAAPPQ · file · 7350 B | Destino inferido do lote da raiz |
| 30 | `/99 — ARQUIVO GLOBAL & HISTÓRICO/Relatórios de saúde e auditorias — Dropbox/RELATORIO-GOVERNANCA-2026-12-06.md` | existe | id:R0dSpLSZfuUAAAAAAAAPQA · file · 7966 B | Destino inferido do lote da raiz |

## Suspeitos / pendências

- Nenhum faltando inexplicado: os 7 `NOT_FOUND` são origens já movidas segundo linhas posteriores da própria cauda.
- Ressalva: destino de `/RELATORIO-QUARENTENA-2026-12-06.md` não foi verificado (fora da amostra de 30); conferir em próxima amostra se necessário.
- Ressalva de tipo: item 19 (`Arquivos Soltos Raiz`) consta como arquivo na API, não pasta como descrito no log; conteúdo preservado, só divergência de tipo no registro.
- Sem ação corretiva: rotina é somente leitura + relatório, conforme `AGENTS.md`.

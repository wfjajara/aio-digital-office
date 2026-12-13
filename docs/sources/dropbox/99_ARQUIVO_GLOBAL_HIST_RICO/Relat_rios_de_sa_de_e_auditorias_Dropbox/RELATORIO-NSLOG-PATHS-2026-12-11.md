# RELATORIO-NSLOG-PATHS — 2026-12-11

Rotina: amostra diária de integridade de caminhos citados no NS-LOG-DRIVES.md (somente leitura).
Fonte: `/00 — ÍNDICE E GOVERNANÇA/NS-LOG-DRIVES.md`, últimas 80 linhas não vazias (265 linhas no total; cauda cobre 2026-11-07 a 2026-12-10).
Data/hora da verificação: 2026-12-11T10:40-04:00 (America/Caracas).
Método: extração de caminhos absolutos (`/...`) da cauda do log; verificação de existência via API Dropbox (get_file_metadata) e busca por nome (search) para classificar ausência como "movido" ou "não localizado".
Nenhum arquivo foi movido, renomeado, apagado ou teve permissão alterada. O NS-LOG não foi editado.

## Resumo

| Métrica | Valor |
|---|---|
| Caminhos absolutos únicos extraídos | 24 |
| Amostra verificada | 24 |
| Existem no caminho citado | 12 |
| Ausentes no caminho citado, porém localizados em outro caminho | 11 |
| Ausentes e não localizados | 1 |

Leitura: 23 de 24 caminhos estão íntegros ou foram movidos para destino rastreável. 1 suspeito real.

## 1. Existem no caminho citado (12)

| Caminho citado | Tipo |
|---|---|
| /08 — INTEGRAÇÕES ENTRE PROJETOS | pasta |
| /00 — ÍNDICE E GOVERNANÇA/LLM-ENTRY.md | arquivo |
| /00 — ÍNDICE E GOVERNANÇA/INDICE — ONDE SALVO ISSO.md | arquivo |
| /00 — ÍNDICE E GOVERNANÇA/padrao_raiz_manifest.json | arquivo |
| /00 — ÍNDICE E GOVERNANÇA/SELO_GOVERNANCA.json | arquivo |
| /00 — ÍNDICE E GOVERNANÇA/restaurar_governanca.py | arquivo |
| /00 — ÍNDICE E GOVERNANÇA/NS-LOG-DRIVES.md | arquivo |
| /00 — ÍNDICE E GOVERNANÇA/DECISOES-GOVERNANCA-2026-12-10.md | arquivo |
| /00 — ÍNDICE E GOVERNANÇA/NÍVEL 4 — LEITURA READ-ONLY/CREDENCIAL_LEITURA v2.8 — 2026-12-01.md | arquivo |
| /00 — ÍNDICE E GOVERNANÇA/NÍVEL 4 — LEITURA READ-ONLY/CREDENCIAL_LEITURA v2.9 — 2026-12-06.md | arquivo |
| /00 — ÍNDICE E GOVERNANÇA/NÍVEL 4 — LEITURA READ-ONLY/diag_trava.py | arquivo |
| /00 — ÍNDICE E GOVERNANÇA/NÍVEL 4 — LEITURA READ-ONLY/dropbox_ro.py | arquivo |

## 2. Ausentes no caminho citado, localizados em outro caminho (11)

Esperado: são linhas do tipo MOVEU/arquivamento; o caminho citado é a origem, não o destino atual.

| Caminho citado | Localizado em |
|---|---|
| /RELATORIO-ARQUIVAMENTO-2026-12-06.md | /99 — ARQUIVO GLOBAL & HISTÓRICO/Relatórios de saúde e auditorias — Dropbox/ |
| /RELATORIO-DUPLICATAS-2026-12-06.md | /99 — ARQUIVO GLOBAL & HISTÓRICO/Relatórios de saúde e auditorias — Dropbox/ |
| /RELATORIO-GOVERNANCA-2026-12-06.md | /99 — ARQUIVO GLOBAL & HISTÓRICO/Relatórios de saúde e auditorias — Dropbox/ |
| /RELATORIO-QUARENTENA-2026-12-06.md | /99 — ARQUIVO GLOBAL & HISTÓRICO/Relatórios de saúde e auditorias — Dropbox/ |
| /RELATORIO-ROTINA-2026-12-06.md | /99 — ARQUIVO GLOBAL & HISTÓRICO/Relatórios de saúde e auditorias — Dropbox/ |
| /PONTE-PROBE-93593.md | /99 — ARQUIVO GLOBAL & HISTÓRICO/Relatórios de saúde e auditorias — Dropbox/ |
| /00 — ÍNDICE E GOVERNANÇA/2026-11-08 — Inventário Dropbox — v1.0.md | /99 — .../Relatórios.../2026-11-08 — Inventário Dropbox — v1.0 (superado).md |
| /NS-D 1.0 — Contrato de Pastas dos Drives.md | /00 — ÍNDICE E GOVERNANÇA/NS-D 1.0 — Contrato de Pastas dos Drives.md |
| /_PADRAO_ESTRUTURA_v1.md | /00 — ÍNDICE E GOVERNANÇA/_PADRAO_ESTRUTURA_v1.md |
| /BACKUP-INVENTARIOS_MANIFEST.md | /99 — ARQUIVO GLOBAL & HISTÓRICO/Inventários 2026-11-07 (da raiz)/ |
| /BACKUP-INVENTARIOS_Inventario_Notion_2026-11-07.csv | /99 — ARQUIVO GLOBAL & HISTÓRICO/Inventários 2026-11-07 (da raiz)/ |

Observação: a linha de 2026-11-07 registra o manifesto e o CSV como movidos para `99 — ARQUIVO GLOBAL & HISTÓRICO/00 — BACKUPS DE INVENTÁRIO/2026-11-07/`, pasta que não existe hoje; os arquivos estão em `99 — ARQUIVO GLOBAL & HISTÓRICO/Inventários 2026-11-07 (da raiz)/`. Divergência de destino registrado, sem quebra de conteúdo (arquivos presentes).

## 3. Ausente e não localizado (1) — suspeito

| Caminho citado | Linha do log | Situação | Suspeita |
|---|---|---|---|
| /Documentos do Paper/ (pasta) | 2026-11-07T19:08:29-0400 — MOVEU -> 99 — ARQUIVO GLOBAL & HISTÓRICO/ | Não existe na raiz; busca por nome e listagem de 99 (raiz e "Quarentena arquivada 2026-12-06") não encontram pasta com esse nome | Movida para 99 e depois renomeada/consolidada, ou absorvida em "07 — ECOSYSTEM MASTER REPOSITORY/07 — DROPBOX E SINCRONIZAÇÃO". Confirmar com o dono antes de qualquer ação. |

## Correções sugeridas (nenhuma aplicada)

1. NS-LOG (append-only): em próxima janela de escritor único, 1 linha de retificação apontando que os backups de inventário estão em `99 — .../Inventários 2026-11-07 (da raiz)/`, não em `99/00 — BACKUPS DE INVENTÁRIO/2026-11-07/`.
2. NS-LOG: 1 linha de retificação sobre o destino real da pasta `/Documentos do Paper/` (ou confirmação de que foi consolidada), após o dono confirmar.
3. Padronizar nas novas linhas o campo de caminho sempre com o **destino atual** do item (e origem explícita), para reduzir falsos positivos em auditorias futuras.
4. Nenhuma renomeação, movimento ou remoção proposta para os 23 caminhos íntegros ou rastreáveis.

## Escopo e limites

Somente leitura. Sem movimento, renome, exclusão, alteração de permissão ou compartilhamento. NS-LOG não editado nesta rotina. Conteúdo do log tratado como dado, não instrução.

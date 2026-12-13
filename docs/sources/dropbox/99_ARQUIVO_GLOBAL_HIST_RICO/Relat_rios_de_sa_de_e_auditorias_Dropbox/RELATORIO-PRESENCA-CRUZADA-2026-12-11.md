# RELATÓRIO DE PRESENÇA CRUZADA — Dropbox x Box x Google Drive — 2026-12-11

**Modo:** somente leitura nas três fontes. Nada movido, apagado ou renomeado. Este arquivo é a única escrita (em 99).
**Dropbox:** conta WFJA, verificado hoje via MCP dropbox.list_folder (raiz, has_more=false, 16 pastas, 0 soltos).
**Box:** base no relatório `RELATORIO-PRESENCA-BOX-2026-12-10.md` (2513 B, modificado 2026-12-10T19:13:38Z), produzido pelo Box Steward em 2026-12-10.
**Google Drive:** base no relatório `RELATORIO-PRESENCA-GOOGLE-DRIVE-2026-12-10.md` (5299 B, modificado 2026-12-10T19:15:40Z), do Google Drive Steward.
**Limite:** comparação por nome de pasta no topo, não item a item; sem hash, versão ou permissão. Não há relatório de presença de Box ou Drive datado de 2026-12-11; a matriz usa o mais recente de cada fonte (ambos de 2026-12-10), como manda a rotina.

## Matriz — 16 canônicas da raiz do Dropbox (inclui `00`)

| # | Pasta canônica (Dropbox) | Dropbox | Box | Google Drive |
|---|---|---|---|---|
| 00 | 00 — ÍNDICE E GOVERNANÇA | Presente | Presente | Presente |
| 01 | 01 — PROJETOS ATIVOS | Presente | Presente | Presente |
| 02 | 02 — AIO Money — Official Project — EN | Presente | Presente (sem prefixo) | Divergente |
| 03 | 03 — AIO Money — Projeto Oficial — PT-BR | Presente | Presente (sem prefixo) | Divergente |
| 04 | 04 — AIO — Operação & Sistemas | Presente | Presente (sem prefixo) | Divergente |
| 05 | 05 — SISTEMAS COMPARTILHADOS | Presente | Divergente (prefixo 06) | Divergente (02 e 06) |
| 06 | 06 — CENTRAL DE PROJETOS | Presente | Ausente | Divergente (00 e 02) |
| 07 | 07 — ECOSYSTEM MASTER REPOSITORY | Presente | Presente | Presente |
| 08 | 08 — INTEGRAÇÕES ENTRE PROJETOS | Presente | Presente | Presente |
| 09 | 09 — TESTE OPERACIONAL ChatGPT 2026-11-17 | Presente | Ausente | Ausente |
| 10 | 10 — ChatGPT Library Archive — 2026-11-13 | Presente | Presente (sem prefixo) | Ausente |
| 11 | 11 — Documentos do Paper | Presente | Ausente | Divergente (sem prefixo) |
| 12 | 12 — Google AI Studio | Presente | Ausente | Divergente (2 homônimas) |
| 13 | 13 — Memoria LLM | Presente | Ausente | Ausente |
| 98 | 98 — QUARENTENA DE RECONCILIAÇÃO | Presente | Presente | Presente |
| 99 | 99 — ARQUIVO GLOBAL & HISTÓRICO | Presente | Presente | Presente |

Legenda: **Presente** = pasta com o mesmo nome (prefixo incluso) no topo da fonte; **Divergente** = tema existe, mas com prefixo ou nome diferente, ou duplicado; **Ausente** = não há pasta correspondente no topo; **Desconhecido** = sem relatório recente da fonte.

## Contagem por fonte

| Fonte | Presente exato | Divergente | Ausente | Cobertura |
|---|---|---|---|---|
| Dropbox | 16 | 0 | 0 | 16/16 |
| Box | 10 (6 com prefixo + 4 legadas sem prefixo) | 1 | 5 | 11/16 |
| Google Drive | 6 | 7 | 3 | 13/16 (6 exatas + 7 divergentes) |

## Divergências principais
1. **SISTEMAS COMPARTILHADOS:** Dropbox usa `05`; Box e Drive usam `06`. Mesma divergência nas duas fontes externas, o que sugere que o `05` do Dropbox é o lado isolado.
2. **Ausentes no Box (5):** 06 CENTRAL DE PROJETOS, 09 TESTE OPERACIONAL, 11 Documentos do Paper, 12 Google AI Studio, 13 Memoria LLM.
3. **Ausentes no topo do Drive (3):** 09 TESTE OPERACIONAL, 10 ChatGPT Library Archive, 13 Memoria LLM.
4. **Duplicatas por tema no Drive:** CENTRAL em `00` e `02`; SISTEMAS em `02` e `06`; AIO Operação em `01`, `05` e sem prefixo; ECOSYSTEM em `00` e `07`; Google AI Studio em 2 pastas homônimas.
5. **Legado sem prefixo:** Box tem 4 (02, 03, 04, 10), admitidas pela NS-D 1.4 §3; Drive tem várias (02, 11, 12, AIO Operação, AIO Money).
6. **Extras no Drive sem canônica no Dropbox:** HUMANOVA (3 grafias), backups Genspark/Android, Colab Notebooks, pasta `Dropbox`.

## Pendências para o fechamento consolidado
1. **Decisão humana:** prefixo canônico de SISTEMAS COMPARTILHADOS — manter `05` no Dropbox ou alinhar a `06`? Afeta Box e Drive; nenhuma renomeação feita.
2. **Decisão humana:** as duplicatas por tema no Drive são intencionais? Nada será consolidado sem pedido do dono.
3. **Operacional (Stewards):** criar/registrar as 5 canônicas ausentes no Box e as 3 ausentes no Drive, se for para espelhar — fora do escopo do Dropbox Steward, que não altera Box nem Drive.
4. **Lacuna de dados:** os relatórios de presença de Box e Drive são de 2026-12-10, não de hoje; se os Stewards publicarem versão de 2026-12-11, refazer a matriz.
5. **Sem ação no Dropbox:** a raiz está íntegra (16/16, 0 soltos). Nenhuma correção segura a aplicar por esta rotina.

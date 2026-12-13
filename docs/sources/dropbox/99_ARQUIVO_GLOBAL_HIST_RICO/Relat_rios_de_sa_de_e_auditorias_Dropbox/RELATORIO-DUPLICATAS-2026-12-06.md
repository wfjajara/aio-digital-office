CRIOU | relatório de duplicatas
# RELATÓRIO — ROTINA SEMANAL (DUPLICATAS E GÊMEAS) — 2026-12-06

- **Data/hora (America/Manaus):** 2026-12-06T15:30:00-04:00
- **Executor:** OpenBot (dono WFJA)
- **Modo:** SEGURO (somente leitura + criação deste relatório + append no log). **Nenhum arquivo/pasta movido ou apagado.**
- **Escopo lido (nível 1):** raiz + pastas da raiz (00,01,02,03,04,05,06,07,08,09,10,11,12,13,98,99). `has_more=false` na raiz.
- **Fonte de referência:** `/00 — ÍNDICE E GOVERNANÇA/INDICE — ONDE SALVO ISSO.md` (NS-D 1.2) e estrutura real observada.

## 1) Inventário da raiz (17 itens)
| Tipo | Nome | Tamanho | Modificado (server) |
|---|---|---:|---|
| file | PONTE-PROBE-93593.md | 14 B | 2026-11-17T14:31:57Z |
| folder | 00 — ÍNDICE E GOVERNANÇA | — | — |
| folder | 01 — PROJETOS ATIVOS | — | — |
| folder | 02 — AIO Money — Official Project — EN | — | — |
| folder | 03 — AIO Money — Projeto Oficial — PT-BR | — | — |
| folder | 04 — AIO — Operação & Sistemas | — | — |
| folder | 05 — SISTEMAS COMPARTILHADOS | — | — |
| folder | 06 — CENTRAL DE PROJETOS | — | — |
| folder | 07 — ECOSYSTEM MASTER REPOSITORY | — | — |
| folder | 08 — INTEGRAÇÕES ENTRE PROJETOS | — | — |
| folder | 09 — TESTE OPERACIONAL ChatGPT 2026-11-17 | — | — |
| folder | 10 — ChatGPT Library Archive — 2026-11-13 | — | — |
| folder | 11 — Documentos do Paper | — | — |
| folder | 12 — Google AI Studio | — | — |
| folder | 13 — Memoria LLM | — | — |
| folder | 98 — QUARENTENA DE RECONCILIAÇÃO | — | — |
| folder | 99 — ARQUIVO GLOBAL & HISTÓRICO | — | — |

## 2) Comparação com lista canônica informada na rotina
Lista informada (11): `00 — ÍNDICE E GOVERNANÇA`, `02 — CENTRAL DE PROJETOS`, `04 — HUMANOVA`, `03 — AIO Money — Projeto Oficial`, `05 — AIO — Operação & Sistemas`, `06 — SISTEMAS COMPARTILHADOS`, `07 — ECOSYSTEM MASTER REPOSITORY`, `08 — INTEGRAÇÕES ENTRE PROJETOS`, `98 — QUARENTENA DE RECONCILIAÇÃO`, `99 — ARQUIVO GLOBAL & HISTÓRICO` (+ 11ª canônica da raiz).

**Divergência (estrutura real vs lista informada):** prefixos diferem (CENTRAL DE PROJETOS = `06` real vs `02` informado; AIO Operação = `04` real vs `05` informado; Sistemas Compartilhados = `05` real vs `06` informado; AIO Money PT-BR = `03 — ... PT-BR` real vs `03 — ... Oficial` informado; HUMANOVA não existe na raiz, existe em `01 — PROJETOS ATIVOS/HUMANOVA`). **Nenhuma ação tomada**; decisão de governança necessária.

## 3) Duplicatas/gêmeas detectadas (nível 1, nome normalizado)

### 3.a Arquivos com mesmo nome normalizado
| # | Caminho A | Tam. A | Mod. A | Caminho B | Tam. B | Mod. B | Normalizado | Manter (proposto) | Ação proposta | Justificativa |
|---|---|---:|---|---|---:|---|---|---|---|---|
| D1 | /00 — ÍNDICE E GOVERNANÇA/_PADRAO_ESTRUTURA_v1.md | 7.346 B | 2026-11-17T00:56:10Z | /00 — ÍNDICE E GOVERNANÇA/_PADRAO_ESTRUTURA_v1.1.md | 9.292 B | 2026-11-07T23:25:42Z | `_padrao_estrutura_.md` | Manter A (mais recente) e manter B como histórico versionado | **NENHUMA MOVER** agora. Se higienizar: mover v1.0 para `99 — ARQUIVO GLOBAL & HISTÓRICO/` ou marcar status, só com aprovação. | Versões distintas (v1 vs v1.1), não cópia "(1)/(2)". v1.1 é maior mas mais antiga; v1.0 é mais recente. Confirmar vigência antes de mover. |
| D2 | /00 — ÍNDICE E GOVERNANÇA/2026-11-08 — Inventário Dropbox — v1.0.md | 5.166 B | 2026-11-08T17:05:13Z | /00 — ÍNDICE E GOVERNANÇA/2026-11-08 — Inventário Dropbox — v1.1.md | 6.038 B | 2026-11-08T17:09:49Z | `2026-11-08 - inventario dropbox -.md` | Manter B (v1.1, mais recente/completo) | Mover A (v1.0) para `99 — ARQUIVO GLOBAL & HISTÓRICO/` **somente após aprovação**; antes marcar como superado. | v1.1 é sucessor (pendência 2026-11-08 item 2). Não apagar. |

### 3.b Pastas gêmeas / nomes equivalentes
| # | Caminho A | Mod./Tam. A | Caminho B | Mod./Tam. B | Manter (proposto) | Ação proposta | Justificativa |
|---|---|---|---|---|---|---|---|
| G1 | /04 — AIO — Operação & Sistemas (raiz) | pasta (8 subpastas) | /05 — SISTEMAS COMPARTILHADOS/01 — AIO — Operação & Sistemas | pasta (não inspecionada em profundidade) | Manter A na raiz; avaliar B como ponte/integração | **NÃO MOVER**. Inspeção nível 2+ antes. | Mesmo nome normalizado em locais diferentes; pode ser espelho intencional ou duplicata. |
| G2 | /04 — AIO — Operação & Sistemas (raiz) | pasta | /98 — QUARENTENA DE RECONCILIAÇÃO/05 — AIO — Operação & Sistemas | pasta (quarentena) | Manter A (raiz) | **NÃO MOVER** (B já em quarentena). | Gêmea já isolada. |
| G3 | /03 — AIO Money — Projeto Oficial — PT-BR (raiz) | pasta | /98 — QUARENTENA DE RECONCILIAÇÃO/03 — AIO Money — Projeto Oficial | pasta (quarentena) | Manter A (raiz, PT-BR) | **NÃO MOVER** (B já em quarentena). | Nome próximo; B parece versão anterior quarentenada. |
| G4 | /12 — Google AI Studio (raiz) | pasta (1 arquivo) | /98 — QUARENTENA DE RECONCILIAÇÃO/Google AI Studio (1) | pasta (quarentena) | Manter A | **NÃO MOVER** (B já em quarentena). | Sufixo "(1)" já isolado. |
| G5 | /01 — PROJETOS ATIVOS/HUMANOVA | pasta | /98 — QUARENTENA DE RECONCILIAÇÃO/HUMANOVA — Projeto Oficial + /98 — QUARENTENA DE RECONCILIAÇÃO/04 — HUMANOVA — Projeto Oficial | pastas (quarentena) | Manter A (01 PROJETOS ATIVOS) | **NÃO MOVER**. B/C já em quarentena; revisar se duplicatas entre si. | HUMANOVA não está na raiz; duas entradas relacionadas em quarentena. |
| G6 | /06 — CENTRAL DE PROJETOS (raiz) | pasta (contém "00 — Índice e Governança") | /00 — ÍNDICE E GOVERNANÇA (raiz) | pasta (governança ativa) | Manter /00 — ÍNDICE E GOVERNANÇA como fonte | **NÃO MOVER** sem decisão. Inspecionar se /06 — CENTRAL DE PROJETOS/00 — Índice e Governança é stub/duplicata do /00. | Possível sobreposição estrutural histórica. |

## 4) Itens soltos na raiz (não movidos)
| Item | Tipo | Modificação | Destino proposto | Justificativa |
|---|---|---|---|---|
| PONTE-PROBE-93593.md | arquivo (14 B) | 2026-11-17T14:31:57Z | /_LIXEIRA/ (após teste concluído) **ou** manter até confirmação | Exceção viva de teste de ponte; não mover sem confirmação do dono. |

Nenhum outro item solto.

## 5) Limites / não verificado
- Duplicatas por **hash/conteúdo** não varridas (só nome normalizado, nível 1). Duplicata hash conhecida (xlsx 4.342.289 B, mesmo hash em A ROTEAR e Quarentena/Duplicatas Conflitantes) segue pendente de canonização.
- Sem inspeção nível 2+; G1/G5/G6 precisam inspeção antes de mover.
- Lista canônica informada difere da estrutura real; relatório não altera governança.

## 6) Ação proposta (fase 2 — aguarda aprovação)
1. **Nenhuma exclusão.** Só mover para `98 — QUARENTENA DE RECONCILIAÇÃO` (ou `/_LIXEIRA/` quando aplicável) com aprovação explícita.
2. Opcional D2: mover `2026-11-08 — Inventário Dropbox — v1.0.md` para `99 — ARQUIVO GLOBAL & HISTÓRICO/` após marcar superado — confirmar.
3. Opcional: inspecionar G1/G6 (nível 2).
4. Não mover D1 sem decisão de vigência.

**Status:** PENDENTE DE APROVAÇÃO DO DONO. Nenhum movimento executado.
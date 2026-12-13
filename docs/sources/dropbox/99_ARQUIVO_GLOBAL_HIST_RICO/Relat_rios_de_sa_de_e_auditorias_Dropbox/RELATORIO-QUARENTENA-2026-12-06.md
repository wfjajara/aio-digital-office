# RELATÓRIO — ROTINA SEMANAL (QUARENTENA) — 2026-12-06

- **Data/hora (America/Manaus):** 2026-12-06T15:50:00-04:00
- **Executor:** OpenBot (dono WFJA)
- **Modo:** SEGURO (somente leitura + criação deste relatório + append no log). **Nenhum arquivo/pasta movido ou apagado.**
- **Escopo:** `/98 — QUARENTENA DE RECONCILIAÇÃO` (nível 1 = 9 pastas; nível 1 de cada subpasta).
- **Critério "parado":** `server_modified` mais antigo/relevante > 7 dias (corte 2026-11-29). Itens > 30 dias destacados como **CRÍTICO**.

## 1) Resumo
- Total pastas no nível 1 da quarentena: **9** (todas > 30 dias paradas).
- Itens > 30 dias (críticos): **todos os 9 containers** (última modificação 2026-11-17/2026-11-18; ~19 dias desde 2026-11-17, ~18 dias desde 2026-11-18 — ver nota).
- **Nota de contagem:** "hoje" = 2026-12-06 → itens de 2026-11-18 estão parados há ~18 dias (>7, <30); itens de 2026-11-17 há ~19 dias (>7, <30). Nenhum passou de 30 dias ainda, mas todos já passaram de 7 dias.

## 2) Tabela (itens nível 1 da quarentena)

| Item (caminho) | Tipo | Última modificação | Dias parado | Destino proposto | Justificativa |
|---|---|---|---:|---|---|
| /98 — QUARENTENA DE RECONCILIAÇÃO/HUMANOVA — Projeto Oficial | pasta (1 subpasta: HUMANOVA — v3.6.0) | 2026-11-17T00:58:25Z | 19 | (c) Permanecer em quarentena | Gêmea de HUMANOVA (canônico em /01 — PROJETOS ATIVOS/HUMANOVA). Precisa comparação de conteúdo nível 2+ antes de mover para 99 ou descartar. |
| /98 — QUARENTENA DE RECONCILIAÇÃO/04 — HUMANOVA — Projeto Oficial | pasta (1 subpasta: 03 — HUMANOVA — v3.6.0) | 2026-11-17T00:58:23Z | 19 | (c) Permanecer em quarentena | Segunda variante HUMANOVA; provável duplicata da linha acima. Comparar com a outra e com /01 — PROJETOS ATIVOS/HUMANOVA antes de consolidar. |
| /98 — QUARENTENA DE RECONCILIAÇÃO/Google AI Studio (1) | pasta (vazia) | 2026-11-17T00:58:30Z | 19 | (b) 99 — ARQUIVO GLOBAL & HISTÓRICO/Reconciliação 2026-11-16/ (ou /_LIXEIRA/ se autorizado) | Pasta vazia, gêmea de /12 — Google AI Studio; sem valor. Mover para 99 para registro, ou para _LIXEIRA com autorização explícita. |
| /98 — QUARENTENA DE RECONCILIAÇÃO/Duplicatas Conflitantes | pasta (14 arquivos) | 2026-11-18T05:56:01Z | 18 | (c) Permanecer em quarentena (triagem item a item) | Contém duplicatas/conflitos conhecidos (RMD v1.22 conflito, .paper (1), xlsx 4.342.289 B mesmo hash). Cada arquivo precisa decisão de canônico antes de mover. |
| /98 — QUARENTENA DE RECONCILIAÇÃO/Dropbox | pasta (12 itens: 11 pastas-espelho + 1 docx) | 2026-11-17T00:58:34Z | 19 | (c) Permanecer em quarentena (inspeção profunda necessária) | Espelho de estrutura antiga "Dropbox"; pode conter cópias únicas. Exige comparação com raiz atual antes de (b) arquivar. |
| /98 — QUARENTENA DE RECONCILIAÇÃO/05 — AIO — Operação & Sistemas | pasta (8 subpastas) | 2026-11-17T00:58:28Z | 19 | (c) Permanecer em quarentena | Gêmea de /04 — AIO — Operação & Sistemas (raiz). Verificar se é cópia integral antiga antes de arquivar em 99. |
| /98 — QUARENTENA DE RECONCILIAÇÃO/Arquivos Soltos Raiz | pasta (6 arquivos, todos "superado"/Untitled/Intro Paper) | 2026-11-18T05:24:27Z | 18 | (b) 99 — ARQUIVO GLOBAL & HISTÓRICO/Reconciliação 2026-11-16/ | Conteúdo explicitamente superado/solto (NS-D 1.0/1.1/1.2 superados, Untitled, Intro Paper). Bom candidato a arquivamento histórico. |
| /98 — QUARENTENA DE RECONCILIAÇÃO/00 — ECOSYSTEM MASTER REPOSITORY | pasta (7 subpastas) | 2026-11-17T00:58:29Z | 19 | (c) Permanecer em quarentena | Gêmea histórica de /07 — ECOSYSTEM MASTER REPOSITORY; comparar antes de arquivar. |
| /98 — QUARENTENA DE RECONCILIAÇÃO/03 — AIO Money — Projeto Oficial | pasta (8 subpastas) | 2026-11-17T00:58:23Z | 19 | (c) Permanecer em quarentena | Gêmea de /03 — AIO Money — Projeto Oficial — PT-BR (raiz). Confirmar se idêntica/obsoleta antes de arquivar. |

## 3) Itens > 30 dias (CRÍTICOS)
**Nenhum item ultrapassa 30 dias** (máximo observado ~19 dias). Todos ultrapassam 7 dias — requerem decisão.

## 4) Detalhe de "Duplicatas Conflitantes" (para decisão)
| Arquivo | Tamanho | Modificado | Destino proposto | Justificativa |
|---|---:|---|---|---|
| AIO Prop Intelligence — Base Oficial do Protótipo v1 (1).xlsx | 4.342.289 B | 2026-11-18T06:09:36Z | (c) manter em quarentena até canonização | Mesmo hash de outra cópia em /00/A ROTEAR; há versão canônica diferente em 05/SISTEMAS COMPARTILHADOS. Dono decide canônico. |
| CONFLITO — RMD v1.22 ... .html/.md | 105.592 / 69.220 B | 2026-11-18T05:56:14Z | (c) manter em quarentena | Conflito explícito no nome; precisa reconciliação documental. |
| ARCHIVED — 00/01/02/03 ... (4 docs) | ~10-12 KB | 2026-11-18T05:56:15Z+ | (b) 99 — ARQUIVO GLOBAL & HISTÓRICO/Reconciliação 2026-11-16/ | Já marcados ARCHIVED/superseded no nome; candidatos a arquivamento histórico. |
| *.paper (1) (HUMANANOVA SOPs, AIO Prop Control Plane, etc., 5 arquivos) | 200 B | 2026-11-18T06:05:05Z+ | (c) manter em quarentena | Duplicatas "(1)" de .paper; confirmar se originais existem no local canônico antes de mover. |
| DROPBOX — Registro... / Pacote CEO... (2 .paper) | 200 B | 2026-11-18T05:56:40Z/06:07:36Z | (c) manter em quarentena | Avaliar se originais estão em 07/Dropbox. |

## 5) Ação proposta (fase 2 — aguarda aprovação)
- **Nenhuma movimentação executada.**
- Candidatos mais seguros (com aprovação): (b) mover Google AI Studio (1) (vazia) para 99; (b) mover Arquivos Soltos Raiz (itens superados) para 99 — ARQUIVO GLOBAL & HISTÓRICO/Reconciliação 2026-11-16/; (b) mover os 4 ARCHIVED da pasta Duplicatas Conflitantes para 99. Tudo sem apagar.
- Demais: manter em quarentena até inspeção nível 2+.

**Status:** PENDENTE DE APROVAÇÃO DO DONO.
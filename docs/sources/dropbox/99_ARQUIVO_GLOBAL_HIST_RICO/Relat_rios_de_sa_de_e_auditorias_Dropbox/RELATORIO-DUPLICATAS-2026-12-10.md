# RELATÓRIO — ROTINA SEMANAL (DUPLICATAS E GÊMEAS) — 2026-12-10

- **Data/hora (America/Caracas):** 2026-12-10T14:00:00-04:00 (execução agendada 06:30; geração deste relatório na continuação da mesma run)
- **Executor:** OpenBot (Dropbox Steward, conta WFJA)
- **Modo:** SEGURO (somente leitura + criação deste relatório). **Nenhum arquivo/pasta movido, renomeado, sobrescrito ou apagado. Nenhuma permissão/compartilhamento alterada.**
- **Escopo inventariado (nível 1):** raiz (16 pastas canônicas, 0 arquivos soltos, `has_more=false`) + nível 1 de 00–13. `98 — QUARENTENA DE RECONCILIAÇÃO` e `99 — ARQUIVO GLOBAL & HISTÓRICO` consultados apenas como destino/referência (não varridos como origem). Sem pasta "A ROTEAR" na raiz.
- **Fontes de referência:** relatório anterior `RELATORIO-DUPLICATAS-2026-12-06.md` (id:R0dSpLSZfuUAAAAAAAAPPQ, hash d90a3d2c54248e4aa1f66c257a399bd9feb7b8171bcff47b15d198f448d1ee0d) e `SELO_GOVERNANCA.json` (id:R0dSpLSZfuUAAAAAAAAPAA, 9153 B, mod 2026-12-07T01:57:40Z, path /00 — ÍNDICE E GOVERNANÇA/SELO_GOVERNANCA.json).

## 1) Resumo
| Categoria | Contagem |
|---|---:|
| Duplicatas prováveis (D, mesmo conteúdo/hash confirmado) | 0 |
| Gêmeas / versões paralelas (G, nome similar, conteúdo/escopo diferente ou não confirmado) | 3 |
| Não-duplicata (marcador faz parte do nome) | 1 |
| Resolvidos desde 2026-12-06 | 2 |
| Movimentos executados | 0 |

## 2) Itens resolvidos desde o relatório anterior (não requerem ação)
| # anterior | Item | Evidência atual | Status |
|---|---|---|---|
| D2 (2026-12-06) | Inventário Dropbox v1.0 vs v1.1 | v1.0 não está mais em /00; existe como `/99 — ARQUIVO GLOBAL & HISTÓRICO/Relatórios de saúde e auditorias — Dropbox/2026-11-08 — Inventário Dropbox — v1.0 (superado).md` (id:R0dSpLSZfuUAAAAAAAAFXA, 5166 B, mod 2026-12-07T01:54:25Z) e cópia histórica em Quarentena arquivada 2026-12-06. v1.1 permanece em /00 (id:R0dSpLSZfuUAAAAAAAAFXQ, 6038 B, mod 2026-11-08T17:09:49Z). | Resolvido (v1.0 já superado/arquivado). |
| Item solto (2026-12-06) | `PONTE-PROBE-93593.md` na raiz | Raiz atual sem arquivos soltos; arquivo está em `/99 — ARQUIVO GLOBAL & HISTÓRICO/Relatórios de saúde e auditorias — Dropbox/PONTE-PROBE-93593.md` (id:R0dSpLSZfuUAAAAAAAAK-Q, 14 B, mod 2026-12-07T01:50:21Z). | Resolvido. |

## 3) Candidatos atuais (somente leitura; nenhuma ação executada)

| # | Tipo | Caminho A (id / tam / mod) | Caminho B (id / tam / mod) | Evidência (hash/rev) | Destino proposto | Motivo / risco |
|---|---|---|---|---|---|---|
| G1 | G (versões paralelas) | /00 — ÍNDICE E GOVERNANÇA/_PADRAO_ESTRUTURA_v1.md (id:R0dSpLSZfuUAAAAAAAAFkg, 7346 B, server 2026-11-17T00:56:10Z, rev 016606e5c37ecbf0000000339789811) | /00 — ÍNDICE E GOVERNANÇA/_PADRAO_ESTRUTURA_v1.1.md (id:R0dSpLSZfuUAAAAAAAAFKg, 9292 B, server 2026-11-07T23:25:42Z, rev 0165fb80c2233e10000000339789811) | Tamanhos diferentes (7346 vs 9292), revs diferentes; nomes versionados (v1 vs v1.1). Hash não comparado (não necessário: tamanhos diferem). | **Manter ambos por ora.** Se vigência confirmar v1.1 como único vigente: mover v1 para 99/Relatórios ou 98 com evidência (somente após aprovação explícita). | Gêmea versionada, não duplicata byte a byte. Risco de mover o errado sem confirmação de vigência. |
| G2 | G (gêmeas de preservação, conteúdo não confirmado) | /01 — PROJETOS ATIVOS/AIO Digital Office/99 Histórico & Arquivo/AIO — Arquivo Histórico — Cópia de Preservação Box — M07-SK-02_v0.1_TC-016-Review_2026-11-16.md.paper (id:R0dSpLSZfuUAAAAAAAAPKg, 200 B, mod 2026-11-23T22:40:23Z, rev 01660f947864fde0000000339789811) | /01 — PROJETOS ATIVOS/AIO Digital Office/99 Histórico & Arquivo/AIO — Arquivo Histórico — Cópia de Preservação Box — M07-SK-02_v0.1_TC-016-Review_2026-11-16_r2.md.paper (id:R0dSpLSZfuUAAAAAAAAPLA, 200 B, mod 2026-11-23T23:17:54Z, rev 01660f9cdb7d44d0000000339789811) | Mesmo tamanho (200 B) e mesmo tipo (Dropbox Paper), nomes diferem por sufixo `_r2`; revs/modificações diferentes. Hash de conteúdo não disponível via metadata para Paper; download não tentado. | **Manter ambos por ora.** Se confirmar que r2 substitui r1: mover r1 para 98 com evidência (somente após aprovação explícita). | Podem ser revisões intencionais (r1/r2). Risco alto de perda histórica se mover sem confirmação. |
| G3 | G (espelho estrutural) | /04 — AIO — Operação & Sistemas (raiz, 8 subpastas; id:R0dSpLSZfuUAAAAAAAAFYw) | /05 — SISTEMAS COMPARTILHADOS/01 — AIO — Operação & Sistemas (8 subpastas, mesmos nomes; id:R0dSpLSZfuUAAAAAAAAFqw) | Mesma estrutura de nomes no nível 1 (8 pastas idênticas por nome). Conteúdo interno não comparado. | **Nenhuma ação.** Exige inspeção nível 2+ e decisão de governança (qual é canônico / se é ponte intencional). | Mover pode quebrar referências/ponte. Ambiguidade estrutural já conhecida. |

## 4) Não-duplicatas (marcador faz parte do nome/contexto)
| Item | Motivo |
|---|---|
| /01 — PROJETOS ATIVOS/AIO Digital Office/... "Cópia de Preservação Box ..." (2 arquivos acima) | "Cópia" no nome indica finalidade de preservação, não marcador acidental "(1)/copy". Ainda assim tratados como G2 por revisão r1/r2, não como duplicata por "cópia". |
| Arquivos com datas/IDs longos em /10 — ChatGPT Library Archive — 2026-11-13 e /13 — Memoria LLM | Números/datas fazem parte do nome/identificador; sem par duplicado. |

## 5) Verificações adicionais (leitura)
- Busca por marcadores "(1)", "copy", "cópia", "superado", "duplicado" fora de 98/99/placeholders-legados: **sem novos candidatos acionáveis** (resultados foram nomes com datas/IDs ou os 2 Papers de preservação já listados).
- /98 — QUARENTENA DE RECONCILIAÇÃO: vazia no nível 1 (confirmado em rotina anterior de hoje).
- /06 — CENTRAL DE PROJETOS/00 — Índice e Governança: vazia. /05 — SISTEMAS COMPARTILHADOS/00 — Integrações entre Projetos: vazia. (Espelhos vazios conhecidos; sem ação.)

## 6) Pendências que precisam de aprovação explícita (nenhuma executada)
1. **G1:** confirmar qual `_PADRAO_ESTRUTURA` é vigente (v1 ou v1.1) e se a não-vigente deve ir para 98 ou 99.
2. **G2:** confirmar se `..._r2.md.paper` substitui `..._2026-11-16.md.paper` (r1); só então mover r1 para 98 com evidência.
3. **G3:** decisão de governança sobre espelho `04 — AIO — Operação & Sistemas` (raiz) vs `05 — SISTEMAS COMPARTILHADOS/01 — ...` (manter ambos como ponte ou consolidar). Exige inspeção nível 2+.

## 7) Limites / não verificado
- Hash de conteúdo não comparado (metadata Dropbox não expõe `content_hash` via get_file_metadata; `download_link` não usado para evitar gerar URLs temporárias desnecessárias, e Paper não é suportado para download direto). Classificação D/G baseada em nome/tamanho/rev/tipo.
- Varredura profunda (nível 2+) não feita fora dos pontos pontuais acima; pode haver duplicatas em subpastas profundas.
- NS-LOG-DRIVES.md: **não escrito** (regra desta rotina).

**Nenhum arquivo deletado. Nenhum movimento executado.** Para desfazer qualquer movimento futuro aprovado: mover o item de volta da origem registrada (98/99) para o caminho de origem, com registro no NS-LOG.

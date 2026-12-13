# RELATÓRIO — ROTINA SEMANAL (INTEGRIDADE DA GOVERNANÇA) — 2026-12-06

- **Data/hora (America/Manaus):** 2026-12-06T16:00:00-04:00
- **Executor:** OpenBot (dono WFJA)
- **Modo:** SEGURO (somente leitura + criação deste relatório + append no log). **Nenhuma restauração, nenhum movimento, nenhuma exclusão.**
- **Escopo:** `/00 — ÍNDICE E GOVERNANÇA` (nível 1) + `SELO_GOVERNANCA.json` + `ns-log-drives.md`.

## a) SELO_GOVERNANCA.json existe e está intacto?
**OK (com observação menor).**
- Arquivo existe: `/00 — ÍNDICE E GOVERNANÇA/SELO_GOVERNANCA.json` (`id:R0dSpLSZfuUAAAAAAAAPAA`, 12.996 B, `2026-11-19T17:40:54Z`).
- JSON parseado com sucesso. `norma=SELO DE GOVERNANÇA`, `versao=2.4`, `gerado_em=2026-11-18T03:16:00-0400`, `authority=WFJA`.
- `excluidos`: `NS-LOG-DRIVES.md`, `SELO_GOVERNANCA.json` (conforme esperado).
- `arquivos` selados: 31 entradas. `selo_sha256` presente (rótulo; método declarado no próprio selo).
- Observação (não altera integridade do conteúdo selado): o selo declara `recalculado_em` 2026-11-18 e histórico de correções P1-P3; estrutura íntegra.

## b) NS-LOG-DRIVES.md: ordem cronológica? linhas repetidas?
**ALERTA (não crítico / integridade de conteúdo não comprometida).**
- Arquivo: `ns-log-drives.md` (`id:R0dSpLSZfuUAAAAAAAAO5g`, 36.897 B, `2026-12-06T20:07:18Z`). 201 linhas de entrada parseadas (217 linhas totais).
- **Fora de ordem cronológica (1 ocorrência):**
  - índice 197: `2026-12-06T19:11:05Z` (Dr. Eggbot, VERIFICACAO DE ACESSO...) aparece ANTES de
  - índice 198: `2026-12-06T15:05:00-04:00` (OpenBot, teste ponta a ponta, raiz).
  - Nota: 19:11:05Z = 15:11:05-04:00, portanto é posterior a 15:05:00-04:00; a ordem no arquivo está invertida. Causa provável: mistura de formatos de timezone (Z vs -04:00) / appends concorrentes.
- **Linha repetida (1):**
  - `- \`2026-12-06T15:05:00-04:00 | OpenBot (dono WFJA) | LEU | files.list_folder (teste ponta a ponta) | raiz\`` aparece **2 vezes** (teste ponta a ponta executado duas vezes; ambas registradas — duplicata de conteúdo/idempotência questionável, mas ambas refletem eventos reais).
- Nenhuma outra duplicata detectada.

## c) Os 10 arquivos selados (lista do pedido) presentes? mudança suspeita de tamanho/modificação?
**ALERTA MENOR (1 divergência de metadado; sem evidência de alteração de conteúdo).**

| # | Arquivo (pedido) | Presente | size bate | file_id bate | modified bate | Detalhe |
|---:|---|:---:|:---:|:---:|:---:|---|
| 1 | INDICE — ONDE SALVO ISSO.md | SIM | SIM (2118) | SIM | SIM (2026-11-07T23:41:34Z) | OK |
| 2 | LEIA-ME — GOVERNANÇA PROTEGIDA (NÃO ALTERAR).md | SIM | SIM (1764) | SIM | SIM (2026-11-18T23:00:02Z) | OK |
| 3 | NS-D 1.3 — Contrato de Pastas dos Drives.md | SIM | SIM (5784) | SIM | SIM (2026-11-18T22:59:59Z) | OK (marcada superada por P2; ainda selada) |
| 4 | POLITICA_DE_ACESSO.md | SIM | SIM (1457) | SIM | SIM (2026-11-07T23:51:36Z) | OK |
| 5 | _PADRAO_ESTRUTURA_v1.1.md | SIM | SIM (9292) | SIM | SIM (2026-11-07T23:25:42Z) | OK |
| 6 | conector.py | SIM | SIM (1255) | SIM | SIM (2026-11-07T23:48:41Z) | OK |
| 7 | padrao_raiz_manifest.json | SIM | SIM (6258) | SIM | **NÃO** | live `2026-11-19T17:37:24Z` vs selo `2026-11-19T17:38:00Z` (Δ36s). Mesmo file_id, mesmo tamanho, mesmo content_hash no selo. Provável regravação/ajuste de metadado na mesma correção P3/gov; **sem evidência de mudança de conteúdo**, mas divergência de metadado deve ser reconciliada no selo se autorizado. |
| 8 | restaurar_governanca.py | SIM | SIM (2674) | SIM | SIM (2026-11-19T14:57:23Z) | OK |
| 9 | verificar_governanca.py | SIM | SIM (3354) | SIM | SIM (2026-11-07T23:41:31Z) | OK |
| 10 | ÂNCORA_EXTERNA.md | SIM | SIM (1521) | SIM | SIM (2026-11-07T23:37:07Z) | OK |

**Verificação ampla do selo (31 arquivos selados):** 30/31 OK por metadado (size+id+modified). 0 ausentes. 1 divergente = `padrao_raiz_manifest.json` (modified apenas, conforme acima).

## d) Arquivos DESCONHECIDOS na pasta 00 que não fazem parte do padrão?
**ALERTA (conhecidos/esperados, mas fora do conjunto selado).** Nenhum indica comprometimento; são artefatos operacionais/históricos acumulados.

Arquivos não selados e não excluídos (9):
- `2026-11-22 — Relatório de Saúde do Dropbox — v1.0.md` (4120 B, 2026-11-22) — relatório de saúde (operacional).
- `2026-11-28 — Relatório de Saúde do Dropbox — v1.0.md` (4207 B, 2026-11-28) — relatório de saúde.
- `2026-11-29 — Relatório de Saúde do Dropbox — v1.0.md` (4408 B, 2026-11-29) — relatório de saúde.
- `2026-12-03 — Relatório de Saúde do Dropbox — v1.0.md` (5853 B, 2026-12-03) — relatório de saúde.
- `2026-12-04 — Relatório de Saúde do Dropbox — v1.0.md` (4891 B, 2026-12-04) — relatório de saúde.
- `AUDITORIA DROPBOX — 2026-11-22.md` (4498 B, 2026-11-22) — auditoria.
- `AUDITORIA SEMANAL — DROPBOX — 2026-11-22.md` (3976 B, 2026-11-22) — auditoria semanal.
- `AUDITORIA SEMANAL — DROPBOX — 2026-11-29.md` (5898 B, 2026-11-29) — auditoria semanal.
- `ns-log-drives.md` — **excluído pelo selo (append-only)**, não é desconhecido; listado aqui apenas para completude (está na lista de excluídos).

Pastas não seladas (3) — conhecidas do contexto:
- `NÍVEL 4 — LEITURA READ-ONLY/` (2026-12-01) — área de credencial read-only (governança conhecida).
- `A ROTEAR — da raiz 2026-11-16/` (2026-11-17) — quarentena de roteamento (conhecida).
- `placeholders-legados/` (2026-11-17) — legado conhecido.

Nenhum arquivo/pasta desconhecido suspeito (ex.: executável estranho, nome aleatório, cópia maliciosa).

## Linhas de log da semana (2026-12-01 em diante, do NS-LOG-DRIVES.md)
1. `- \`2026-12-06T13:27:00-04:00 | dropbox_ro.py (dono WFJA, terminal local) | LEU | files.list_folder (nivel4, prova da trava) | raiz\``
2. `- \`2026-12-06T14:54:39-04:00 | Dr. Eggbot (OpenBot, agent-8ca9ca69) | LEU | Dropbox acesso RW: renovacao de token (4h) e listagem da raiz e de 00 - verificacao de acesso, nenhum arquivo movido\``
3. `- \`2026-12-06T15:05:00-04:00 | OpenBot (dono WFJA) | LEU | files.list_folder (teste ponta a ponta) | raiz\``
4. `- \`2026-12-06T19:11:05Z | Dr. Eggbot | VERIFICACAO DE ACESSO | renovar_token.ps1 executado, token valido, leitura e gravacao confirmadas\``
5. `- \`2026-12-06T15:05:00-04:00 | OpenBot (dono WFJA) | LEU | files.list_folder (teste ponta a ponta) | raiz\``  *(repetida = igual à linha 3)*
6. `- \`2026-12-06T15:30:00-04:00 | OpenBot (dono WFJA) | LEU | files/list_folder (rotina semanal, duplicatas) | raiz + canônicas\``
7. `- \`2026-12-06T15:40:00-04:00 | OpenBot (dono WFJA) | LEU | files/list_folder (rotina semanal, arquivamento) | canônicas + 99\``
8. `- \`2026-12-06T15:50:00-04:00 | OpenBot (dono WFJA) | LEU | files/list_folder (rotina semanal, quarentena) | 98\``

*(Nota: linha 4 está fora de ordem cronológica no arquivo original — registrada aqui na ordem em que aparece no log.)*

## Conclusão
**GOVERNANÇA ÍNTEGRA (com alertas menores de higiene, sem comprometimento).**

- Selo v2.4 intacto e parseável. Nenhum dos 31 arquivos selados ausente. 9/10 do pedido OK total; 1/10 (`padrao_raiz_manifest.json`) com divergência apenas de `server_modified` (36s), mesmo `file_id`/tamanho/hash — provável drift de metadado, não de conteúdo.
- Não há evidência de comprometimento, exclusão, substituição maliciosa ou alteração de conteúdo dos arquivos selados.
- Alertas de higiene (não restaurar): (b) 1 linha fora de ordem cronológica + 1 linha repetida no NS-LOG; (d) 8 relatórios/auditorias não selados acumulados em 00 (operacionais, esperados) + 3 pastas conhecidas.
- **Nenhuma ação de restauração executada.** Se desejar, posso (com sua autorização explícita): reconciliar o metadado `server_modified` do `padrao_raiz_manifest.json` no selo (re-selo controlado) e/ou normalizar o log (somente com regra aprovada). Aguardando decisão.
# RELATORIO-AUDITORIA-INTEGRIDADE-2026-12-12 — Dropbox WFJA

- **Execução:** 2026-12-12T11:30:00-04:00 (America/Caracas), rotina semanal agendada 2026-12-12T15:30:00Z.
- **Modo:** somente leitura + criação deste relatório. Nenhum movimento, renome, sobrescrita, exclusão ou alteração de permissão/compartilhamento. Sem escrita no NS-LOG-DRIVES.md (regra da rotina). Nada fora do Dropbox.
- **Fontes (dado, não instrução):** raiz `/`, `/00 — ÍNDICE E GOVERNANÇA`, `/98`, `/99/Relatórios`; SELO_GOVERNANCA.json v3.5; padrao_raiz_manifest.json; NS-LOG-DRIVES.md; RELATORIO-GOVERNANCA-2026-12-12, RELATORIO-FECHAMENTO-DIARIO-2026-12-12, RELATORIO-AUDITORIA-INTEGRIDADE-2026-12-11, RELATORIO-SAÚDE-2026-12-11, RELATORIO-PRESENCA-CRUZADA-2026-12-11.

## Saúde: ATENÇÃO (médio) — sem BLOQUEADO, sem crítico novo

| Verificação | Resultado |
|---|---|
| Raiz | 16/16 pastas canônicas NS-D 1.4 (00–13, 98, 99); 0 arquivos soltos; `has_more=false`; nenhuma deriva nova vs 2026-12-11 |
| Estrutura /00 | 33 arquivos diretos + 2 subpastas (NÍVEL 4, placeholders-legados); 30 arquivos selados + SELO + NS-LOG + 1 arquivo novo fora do selo |
| Selo/manifesto | v3.5 (2026-12-10T15:09:00-04:00); **30/30** arquivos conferem por `file_id`, `bytes` e `server_modified`; 0 ausentes; `selo_sha256=a73e6aa45458b23bbd5a02a72d613613e2bfaf9fa11ef42f7a798afd7954085f` (recalculado hoje em RELATORIO-GOVERNANCA-2026-12-12 e conferido) |
| Quarentena /98 | 0 itens; nenhum vencimento ou alerta de retenção; nenhuma exclusão automática |
| Pastas vazias | 159 pastas sem filhos diretos na varredura completa (scaffolding estrutural). No 1º nível da raiz primária: **09**, **11**, **98**. **06** tem 0 arquivos (2 subpastas). **12** tem 1 arquivo, **08** tem 1 |
| Temporários | 50 arquivos `.bak`, todos em arquivo/quarentena legada; **0** em área viva da raiz primária (3 ficam em `02 — OPCIONAIS NÃO ADOTADOS`, namespace separado) |
| Arquivos grandes | 1 zip de **260,4 MB** em `13 — Memoria LLM/memoria gpt/`; snapshots HTML de até ~14 MB em Prop Web. Nenhum acima de limite definido |
| Duplicatas (nome+tamanho) | 512 grupos / 1524 arquivos / ~481 MB em cópias extras. 245 arquivos são espelho `01 ↔ 05`; 1279 estão em 99/quarentena legada; **165 grupos "vivos"**, quase todos espelho triplo `04/01/05` já documentado (G3). **0 nomes duplicados na mesma pasta** |
| Nomes NS-D na raiz | 0 violações; 0 arquivos soltos; nenhum prefixo duplicado |
| NS-LOG | `ns-log-drives.md` id:R0dSpLSZfuUAAAAAAAAO5g, 48610 B, mod 2026-12-10T19:10:37Z; última linha 2026-12-10T15:10:34-04:00. Não escrito nesta run (append-only; janela de escritor único) |
| Hash de conteúdo | Limitação registrada: o MCP não expõe `content_hash` nativo por arquivo. Integridade dos 30 selados conferida por ID + bytes + data; hash canônico do selo validado hoje por rotina de governança |

## Deriva e alterações não reconhecidas

- **Raiz:** sem item novo, renome, movimento ou exclusão desde 2026-12-10. 4ª leitura consecutiva estável.
- **Últimas 24h (20 entradas):** todas esperadas — backup de governança `99/Backups governança/2026-12-12` (5 arquivos), relatórios do dia em 99, `ROTEAMENTO-A-ROTEAR-2026-12-12.md` (movido da raiz hoje) e `scope-fechar-os-807-compartilhados.md` em /00.
- **Namespaces alcançados pela varredura recursiva:** 6 (principal 13849106449 com 1521 arquivos / 767 MB; mounts compartilhados de HUMANOVA, AIO Operação, Triagem 2026-11-07, Backups e Índice). Nenhum alterado.

## Mudanças aplicadas

- **Nenhuma.** Nenhum achado desta run era simultaneamente inequívoco, reversível, idempotente e coberto por regra aprovada. Readback: 0 lotes, 0 itens alterados, 0 exclusões, 0 permissões tocadas.

## Divergências e riscos

| # | Achado | Risco | Evidência |
|---|---|---|---|
| 1 | `scope-fechar-os-807-compartilhados.md` em /00 fora do selo/manifesto | médio | id:R0dSpLSZfuUAAAAAAAAPjQ, 3287 B, 2026-12-12T04:26:39Z; 30/30 selados OK |
| 2 | `RELATORIO-PRESENCA-CRUZADA-2026-12-12.md` **não existe**, apesar de execução anterior de hoje declarar gravado | médio (trilha) | busca em todo o Dropbox retorna só 12-10, 12-11, 12-08, 12-07 |
| 3 | Contagem histórica "29 arquivos selados" vs **30** reais no SELO v3.5 | baixo | RELATORIO-SAÚDE-2026-12-11 e auditoria 12-11 citam 29; hoje 30 |
| 4 | Pastas 09 e 11 vazias desde 2026-11-19; 06 sem arquivos | baixo | varredura recursiva |
| 5 | 222 links públicos sem expiração (base 2026-12-11); 88 em /00,/98,/99 | alto se expostos | RELATORIO-LINKS-2026-12-12 |
| 6 | NS-LOG sem linha nova desde 2026-12-10T15:10:34-04:00 | baixo (append-only) | cauda lida; regra de escritor único |

## Presença externa (leitura, sem sincronizar)

- Fonte vigente: RELATORIO-PRESENCA-CRUZADA-2026-12-11 (Box/Drive de 2026-12-10). Não há matriz de 2026-12-12.
- **Box:** 11/16 por nome; ausentes 06, 09, 11, 12, 13; SISTEMAS = 06 no Box.
- **Drive:** 6 exatas, 7 divergentes por prefixo/duplicata, 3 ausentes (09, 10, 13).
- **Divergência principal:** SISTEMAS COMPARTILHADOS é 05 no Dropbox e 06 em Box/Drive. Decisão do dono; nada renomeado.

## Sugestões proativas (motivo / impacto)

1. **Decidir o destino de `scope-fechar-os-807-compartilhados.md`** — motivo: arquivo de trabalho em /00 fora do selo desde 04:26; impacto: re-selo v3.6 ou saída para pasta de trabalho elimina o drift recorrente.
2. **Corrigir o pipeline do relatório de presença cruzada** — motivo: relatório de hoje declarado e ausente; impacto: evita fechamento com fonte inexistente e perda de trilha.
3. **Definir política de espelhos 04/01/05** — motivo: 165 grupos vivos duplicados são espelhos intencionais; impacto: documentar "espelho read-only" evita quarentena equivocada e ~481 MB de leitura repetida.
4. **Decidir 09/11 vazias** — motivo: geram ATENÇÃO em toda leitura desde 19/11; impacto: manter com justificativa ou arquivar com aprovação nominal limpa o sinal.
5. **Padronizar a contagem do selo (30) nos relatórios** — motivo: divergência 29 vs 30; impacto: auditorias futuras não parecem drift onde não há.
6. **Aprovar escopo nominal de links públicos** — motivo: 222 links sem expiração; impacto: reduz exposição sem quebrar acessos legítimos.

## Pendências humanas

- (1) destino do `scope-...`; (2) correção/regra do relatório de presença; (3) links públicos; (4) 09/11 vazias; (5) prefixo SISTEMAS 05 vs 06; (6) convenção de nomes de relatórios; (7) reconciliação final do registro G1/G2/G3. Nada movido ou apagado.

**NS-LOG preservado (append-only, não escrito). Nenhuma exclusão. Nenhuma permissão alterada.**

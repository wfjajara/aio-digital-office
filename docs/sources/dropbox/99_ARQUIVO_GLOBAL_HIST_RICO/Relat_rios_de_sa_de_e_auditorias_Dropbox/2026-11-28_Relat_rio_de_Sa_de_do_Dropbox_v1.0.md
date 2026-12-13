# Dropbox — Relatório de Saúde — 2026-11-28 (05:00 Caracas)

**Status geral: OK — sem deriva estrutural; selo verificado; nenhuma correção aplicada.**

## 1. Inventário (listagem recursiva paginada, 4 páginas)
- Arquivos: 1.980 · Pastas: 376 · Mounts: 6 · Bytes: 1.250.796.031 — igual a get_usage_and_quota().usage_bytes (cota 2 GB): integridade confirmada.
- Delta vs relatório 22/11: +24 arquivos, +16.599 bytes, pastas inalteradas.
- Eventos mais recentes (list_restore_events, raiz): 23/11 até 23:17Z, 10 eventos, todos EDITAL/ADD em /01 — PROJETOS ATIVOS/AIO Digital Office/99 Histórico & Arquivo, ator wfja jara. Nenhum evento em 24–28/11; sem movimentos, renomes ou exclusões nesse período.

## 2. Estrutura / raiz vs NS-D 1.4 §3
- Raiz: 16 pastas canônicas (00–13, 98, 99) + exceção viva PONTE-PROBE-93593.md. Nenhum outro arquivo solto.
- Deriva estrutural registrada em 22/11 (≈248 soltos + ≈6 pastas novas): FECHADA por readback. Mesmo estado do relatório de 27/11.
- Pastas sem descendentes na árvore lida: ~151 (Staging/Temporários; aceitas pelo contrato). 06/09/11 seguem conhecidas.

## 3. Selo e baseline
- SELO_GOVERNANCA.json v2.4: hash canônico SHA-256 recalculado = 5ed784ab16d709a4977ed1da4c40f2fe55f6940f9358a63f028c1c3b81b78372 — confere com o campo declarado.
- 32/32 arquivos de 00 conferem por content_hash, bytes e file_id (via links temporários de download; URLs não expostas). VERIFICADO.
- NS-LOG-DRIVES.md permanece com último append em 18/11; lacuna conhecida (seção 11-08, item 1), sem ferramenta de append seguro executada nesta sessão. Append preservado.

## 4. Quarentena 98
- 412 arquivos · 132 pastas · 19.383.200 bytes; item mais novo em 2026-11-22T10:34:20Z.
- Retenção 90 dias desde a triagem 07/11: vencimento ≈2027-02-05. Sem alerta de vencimento agora. Nenhuma exclusão.

## 5. Duplicatas
- Par AIO Prop Intelligence — Base Oficial do Protótipo v1.xlsx (4.342.289 B): 00/A ROTEAR — da raiz 2026-11-16 vs 98/Duplicatas Conflitantes/(1).xlsx. Mesmo content_hash 1a860125eb12641d1a591afa5583ca57e00deaee7cd9f4954c94808655d53069 — duplicata confirmada por hash. Sem canonização: decisão humana (qual cópia é a oficial). Nenhuma exclusão.
- Demais pares por nome+tamanho são espelhos esperados (HN-03/04, conector.py, HUMANOVA, Inventários 11-08).

## 6. Outros achados
- Extensões: md 723, html 411, paper 234, docx 216, json 82, b64 59, bak 50, xlsx 48, py 33, txt 25, svg 23, csv 21, demais menores. Sem temporários ou arquivos sem extensão relevantes (3 sem extensão, legados).
- Maior arquivo: zip 273 MB em /13 — Memoria LLM/memoria gpt (legado, conhecido).
- Soltos antigos em ns:13848189553//: não localizados na busca atual; apenas cópias em 98 e 00/placeholders-legados (espelhos esperados).

## 7. Riscos
- Crítico: 0 · Alto: 0 · Médio: duplicata xlsx não canonizada e append do NS-LOG ausente · Baixo: pastas vazias conhecidas.

## 8. Mudanças aplicadas
- Nenhuma alteração em arquivo existente. Único registro novo: este relatório (criação, sem sobrescrever versão). Sem delete, sem mudança de permissão/compartilhamento, sem ação fora do Dropbox.

## 9. Execução da rotina
- 5 execuções agendadas anteriores não ocorreram (OpenBot fechado nos horários; missed_policy=skip). Rotina permanece ativa; nada foi alterado nela.

## 10. Sugestões (motivo + impacto)
1. Decidir a cópia oficial do xlsx duplicado; impacto: fechar a última duplicata residual sem exclusão.
2. Autorizar append das correções P2/P3/gov ao NS-LOG-DRIVES.md; impacto: rastreabilidade append-only completa (a Skill de log depende do CLI gsk, não encontrado neste host).
3. Manter o OpenBot aberto às 05:00 America/Caracas ou mudar o horário; impacto: evitar novas execuções perdidas.

## 11. Ha alguma pendencia no Dropbox?
SIM. (a) correção segura autorizada: nenhuma pendente. (b) decisão humana: canonização do par xlsx e append tardio do NS-LOG. (c) bloqueio técnico: nenhum para a manutenção; append do NS-LOG depende de decisão/ferramenta adequada.

--- Registro gerado por: Dropbox Steward — leitura e verificação; sem mutação de conteúdo existente.

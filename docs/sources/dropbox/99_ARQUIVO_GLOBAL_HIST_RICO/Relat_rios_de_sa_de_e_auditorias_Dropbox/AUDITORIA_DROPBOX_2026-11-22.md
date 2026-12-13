# Auditoria Semanal de Integridade — Dropbox — 2026-11-22

Data: 2026-11-22 (05:00 Caracas, GMT-04:00) · Conta: wfja.jara@gmail.com · Executada por: Dropbox Steward
Base de leitura: inventário recursivo completo (1957 arquivos, 376 pastas, 1.250.783.552 B), NS-D 1.4 (vigente 2026-11-17), padrao_raiz_manifest.json v4, SELO_GOVERNANCA v2.4, AUDITORIA DROPBOX 11-18.

## 1. Saúde geral
OK — sem correções exigidas. Estrutura dentro da norma vigente (NS-D 1.4, 2026-11-17); histórico, logs e quarentena sem alertas novos.

## 2. Estrutura da raiz — inventário vs NS-D 1.4
- Canônicas: 00, 01, 02 (AIO Money — Official Project — EN), 03 (AIO Money — Projeto Oficial — PT-BR), 04 (AIO — Operação & Sistemas), 05 (Sistemas Compartilhados), 06 (Central de Projetos), 07 (Ecosystem Master Repository), 08 (Integrações entre Projetos), 09 (Teste Operacional ChatGPT 2026-11-17), 10 (ChatGPT Library Archive — 2026-11-13), 11 (Documentos do Paper), 12 (Google AI Studio), 13 (Memoria LLM), 98, 99 — 16/16 presentes, nomes e prefixos conformes ao contrato.
- Pastas vazias na raiz: 06 — Central de Projetos; 09 — Teste Operacional ChatGPT 2026-11-17; 11 — Documentos do Paper — pendência humana (sem mover/apagar sem autorização).
- Soltos na raiz: PONTE-PROBE-93593.md — exceção viva registrada em LLM-ENTRY.md sec3 (decisao do dono).
- Violacoes de formato/nomes/localizacao detectadas: nenhuma.

## 3. Deriva vs baseline
- Deriva de raiz: 0 pastas extras fora da lista de 16 do NS-D 1.4; 0 arquivos soltos além da exceção registrada.
- Deriva de árvore (delta vs inventário 11-08 em 2026-11-08 — Inventário Dropbox — v1.1.md): +1.253 arqs, +60 pastas — regime de registro histórico.
- Renomeacoes 11-19 (6) registradas no NS-LOG-DRIVES (append-only).

## 4. Quarentena 98
- 411 arquivos, 132 pastas. Topo: Arquivos Soltos Raiz (6), Duplicatas Conflitantes (14), Dropbox/espelho (226), 05 — AIO — Operação & Sistemas (23), 03 — AIO Money — Projeto Oficial (131), HUMANOVA — Projeto Oficial (11).
- Readback do dia-1 (2026-11-22T09:25): os 6 Arquivos Soltos Raiz verificados presentes com os mesmos bytes/ids do Relatório de Saúde do dia-1 — idempotentes.
- Retencao: prazo 90 dias a partir do registro (arquivos de 11-22 expiram ~2027-02); sem alerta vencido; sem exclusao automatica.

## 5. Duplicatas (varredura por nome+tamanho, 1957 arquivos)
- 518 grupos nome+tamanho com mais de 1 arquivo; 0 envolvendo arquivos na raiz. Registradas como comportamento esperado em espelhos de 98/99 e históricos; sem ação.

## 6. Verificacao do selo governanca (SELO_GOVERNANCA v2.4)
- Label do selo verificado: hash sha256(canônico de arquivos, 32 entradas) = 5ed784ab16d709a4977ed1da4c40f2fe55f6940f9358a63f028c1c3b81b78372 — OK.
- Entradas: 32/32 existem na árvore com bytes, server_modified e file_id idênticos ao selo; nome/path derivados da API (path_lower).
- Divergência de 36 s em server_modified de padrao_raiz_manifest.json (recalculo do selo no dia-19) — pós-recalculo, aceito.

## 7. Metadados / formatos
- Nomes: 0 violações na raiz; 0 temporários detectados; 273 MB zip em 13 — Memoria LLM (acervo legacy, fora do escopo de movimentação).

## 8. Mudancas aplicadas nesta corrida
- Nenhum — execução idempotente.

## 9. Riscos e alertas
- Pendência humana: 3 pastas vazias na raiz (06, 09, 11) + exceção viva PONTE-PROBE-93593.md.
- Falhas de conexão: nenhum registrado. Alertas de quarentena: nenhum vencido.

## 10. Sugestões proativas (motivo + impacto)
1. Diretriz proposta: inserir 06 — Central de Projetos nos índices quando preenchida. (Impacto: compilação do mapa.)
2. Registrar 09 — Teste Operacional como resumo semanal. (Impacto: documentação de resultados.)
3. Revisar nomes sem prefixo de separador (ex.: AIO — Operação & Sistemas legacy) antes de migracao ordenada. (Impacto: organização gradual aprovada.)
4. Com respostas da comparação Box/Drive, verificar divergência de snapshots de AIO Prop Web em 05 (hashes verificados em AUDITORIA DROPBOX — Duplicatas — 2026-11-18.md). (Impacto: identificar sync massivo.)

## 11. Comparacao Box / Google Drive
- Solicitacao enviada à Box Steward (agent-79447cb9-4da9-4176-a298-aa654d1583cd) e Google Drive Steward (agent-438c9262-1a36-40b2-9cbf-6abedd494157): presença de raiz, so leitura/dry-run. Respostas pendentes.

---
Registro gerado por: Dropbox Steward (agent-710b148c) — leitura/dry-run; sem alteracoes.

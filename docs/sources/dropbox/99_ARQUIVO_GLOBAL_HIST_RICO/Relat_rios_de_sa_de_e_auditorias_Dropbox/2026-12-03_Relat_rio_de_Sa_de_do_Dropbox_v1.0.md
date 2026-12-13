# Dropbox — Relatório de Saúde — 2026-12-03 (05:00 Caracas)

**Status geral: OK com ATENÇÃO — sem deriva estrutural nem exclusões; selo íntegro por conteúdo; duas divergências de metadados/documentação e pendências humanas abertas.**

## 1. Inventário (4 páginas, listagem recursiva)
- Arquivos: 1.992 · Pastas: 377 · Mounts: 6 · Bytes: 1.250.862.291 — igual a `get_usage_and_quota().usage_bytes` (cota 2 GB). Integridade confirmada.
- Delta vs 29/11: +11 arquivos, +1 pasta, +62.053 bytes. Reconciliação fechada:
  - +1 relatório de 29/11 (4.408 B) e +1 auditoria de 29/11 (5.898 B);
  - +9 arquivos e +1 pasta do `NÍVEL 4 — LEITURA READ-ONLY` (01/12, 51.618 B). Os outros 2 arquivos da pasta vieram de MOVE de `00`, não são novos;
  - +129 B no `NS-LOG-DRIVES.md` (append da prova do dono, 01/12 22:23 UTC).
- `list_restore_events` desde 29/11 08:00 UTC: 17 eventos, todos do dono — 12 ADD, 2 MOVE, 2 RENAME, 1 EDIT. **Zero DELETE.** Nenhuma alteração não reconhecida.
- Raiz: 16 pastas canônicas + exceção viva `PONTE-PROBE-93593.md` = 17 entradas. Nenhum arquivo solto novo.

## 2. Estrutura / NS-D 1.4
- Sem novas pastas canônicas, renomes ou movimentos fora da pasta do Nível 4.
- Pastas vazias: 151 (Staging/Temporários e conhecidas), sem ação.
- 66 nomes com sufixo de versão, `(1)`, `.bak` ou `tmp`; 31 dentro da quarentena. Sem ação.
- Maior arquivo: zip 273 MB em `13 — Memoria LLM/memoria gpt` (legado).

## 3. Selo e baseline
- `SELO_GOVERNANCA.json` v2.4: 32/32 arquivos com `bytes` e `file_id` idênticos; 31/32 com `server_modified` idêntico.
- **Achado novo (ATENÇÃO, baixo):** `padrao_raiz_manifest.json` tem `server_modified` declarado `2026-11-19T17:38:00Z`; valor real `17:37:24Z` (36 s). Conteúdo, bytes e `file_id` conferem — divergência de rótulo, não de conteúdo.
- Pendência de 29/11 permanece: `padrao_raiz_manifest.json.selo_status` declara `f144c72f…`, enquanto o selo vigente é `5ed784ab…78372`. Sem edição: selo/manifesto/contrato exigem decisão humana.

## 4. Quarentena 98
- 410 arquivos · 132 pastas · 19.383.200 bytes; item mais novo em 22/11. Retenção 90 dias desde 07/11: vencimento ≈ 2027-02-05. Sem alerta. Nenhuma exclusão.

## 5. Duplicatas
- Par `AIO Prop Intelligence — Base Oficial do Protótipo v1.xlsx` (4.342.289 B): `00/A ROTEAR — da raiz 2026-11-16` vs `98/Duplicatas Conflitantes/… (1).xlsx`. Sem canonização: decisão humana.
- Demais espelhos (03/98/99/`00/placeholders-legados`) são esperados; sem ação.

## 6. Nível 4 (novo desde 01/12)
- Pasta `00 — ÍNDICE E GOVERNANÇA/NÍVEL 4 — LEITURA READ-ONLY` com 11 arquivos: v2.0, v2.1 e v2.2 superadas, v2.3 vigente, 3 adendos, `dropbox_ro.py`, `REGISTRO`, `conector_governanca.json` v1.1 e v1.0 superado.
- Readback: v2.3 `id:R0dSpLSZfuUAAAAAAAAPOQ`, `[NSD-VERSAO] 2.3`, decisão de rejeitar a proposta de escrita para agentes.
- Correção do dono de 01/12 confirmada no Dropbox: linha `dropbox_ro.py ... LEU ... files.list_folder` no `NS-LOG-DRIVES.md`, append às 22:23 UTC.
- Ainda aberto na v2.3: `App key: [PREENCHER]` e "leitura da raiz OK (12 entradas)" — a raiz mede 17. Sem reprodução independente da trava (token do app read-only indisponível aqui).
- Conflito de vigência segue: este agente escreve pelo conector MCP read-write; a trava vale para o app novo, não para a rotina. Decisão do dono pendente.

## 7. Log e pendências de registro
- `NS-LOG-DRIVES.md` segue append-only; último append em 01/12 22:23 UTC, reconhecido e do dono. Não reescrito por este agente — recriar alteraria o `file_id` e quebraria o selo.
- Itens 1–3 e 8 de `2026-11-08 — Pendências de registro DRIVES` seguem em aberto e exigem decisão/edição humana.

## 8. Riscos
- Crítico: 0 · Alto: 0 · Médio: 4 (App key/contagem da prova; hash obsoleto no manifesto; `server_modified` divergente no selo; xlsx duplicado não canonizado) · Baixo: 2 (pastas vazias conhecidas; conflito de vigência do Nível 4).

## 9. Mudanças aplicadas
- Nenhuma alteração em arquivo existente. Único objeto novo: este relatório, criado após verificação de inexistência. Sem delete, sem mudança de permissão/compartilhamento, sem ação fora do Dropbox.

## 10. Execução da rotina
- Rotina inalterada; nenhuma condição de parada atingida. 3 execuções agendadas não ocorreram (OpenBot fechado no horário); o trabalho delas fica coberto por esta execução.
- Relatórios do Box Steward e do Google Drive Steward não estavam disponíveis no Dropbox nesta execução; comparência em leitura/dry-run não foi possível.

## 11. Sugestões proativas (motivo + impacto)
1. Anexar a saída bruta do `dropbox_ro.py test` e preencher a App key na v2.3 — fecha a evidência do Nível 4 para auditoria externa.
2. Incluir validação de `server_modified` na auditoria do selo — detecta deriva de metadados que bytes/`file_id` não veem.
3. Reenviar as 2 melhorias da revisão arquitetural (o texto chegou truncado) — permite registrar/decidir no Dropbox.
4. Decidir a exceção registrada para a escrita da rotina ou um destino alternativo — resolve o conflito de vigência do Nível 4.

## 12. Ha alguma pendencia no Dropbox?
SIM. (a) correção segura já autorizada: nenhuma pendente nesta execução. (b) decisão humana/dado do dono: App key e contagem 12 vs 17; hash vigente no manifesto; `server_modified` do manifesto no selo; xlsx duplicado; inventário v1.0 ainda "vigente", CSV ausente e append tardio ao log; vigência do Nível 4 para agentes; 2 melhorias da revisão arquitetural. (c) bloqueio técnico: nenhum para a manutenção; a reprodução independente da trava depende do token do app read-only, indisponível aqui.

--- Registro gerado por: Dropbox Steward — leitura e verificação; nenhuma mutação de conteúdo existente.

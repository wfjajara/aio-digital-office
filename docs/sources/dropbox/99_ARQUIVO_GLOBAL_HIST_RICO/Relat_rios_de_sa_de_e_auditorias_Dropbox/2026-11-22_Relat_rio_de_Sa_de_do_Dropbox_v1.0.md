# Dropbox — Relatório de Saúde — 2026-11-22 (05:00 Caracas)

**Status geral: ATENÇÃO — raiz com pendências estruturais (ver abaixo); sem correções aplicadas nelas**

## 1. Inventário (readback, árvore recursiva — 2026-11-22 05:00)
- Arquivos: 1.956 · Pastas: 376 · Mounts: 6 · Bytes (arquivos): 1.250.779.432 — ∑ == get_usage_and_quota().usage_bytes (cota 2 GB) — integridade verificada.
- Drift vs baseline NS-D 1.4 (2026-11-17): +5.6% arquivos (1.853 → 1.956), +20,5% pastas (312 → 376).

## 2. Estrutura / raiz vs NS-D 1.4 §3 — pendências
Raiz permitida (NS-D 1.4 §3): 00 — ÍNDICE E GOVERNANÇA, 01 — PROJETOS ATIVOS, 02 — SISTEMAS COMPARTILHADOS, 05 — SISTEMAS COMPARTILHADOS, 06 — SISTEMAS COMPARTILHADOS, 07 — ECOSYSTEM MASTER REPOSITORY, 08 — INTEGRAÇÕES ENTRE PROJETOS, AIO — Operação & Sistemas, AIO Money — Projeto Oficial — PT-BR, AIO Money — Official Project — EN, ChatGPT Library Archive — 2026-11-13, 98 — QUARENTENA DE RECONCILHAÇÃO, 99 — ARQUIVO GLOBAL & HISTÓRICO.

Encontradas (pendências, decisão humana):
- 03 — AIO Money — Projeto Oficial — PT-BR (permitida: "AIO Money — Projeto Oficial — PT-BR" sem prefixo)
- 06 — CENTRAL DE PROJETOS
- 09 — TESTE OPERACIONAL ChatGPT 2026-11-17
- 13 — Memoria LLM
- 02 — AIO Money — Official Project — EN (permitida: "AIO Money — Official Project — EN" sem prefixo)
- 10 — ChatGPT Library Archive — 2026-11-13 (permitida: "ChatGPT Library Archive — 2026-11-13")
- 12 — Google AI Studio
- 11 — Documentos do Paper (mount)
- 04 — AIO — Operação & Sistemas (permitida: "AIO — Operação & Sistemas" sem prefixo)
- PONTE-PROBE-93593.md — exceção viva (decisão do dono; não mexida)

## 3. Mudanças aplicadas (readback)
6 arquivos soltos movidos → 98 — QUARENTENA DE RECONCILIAÇÃO/Arquivos Soltos Raiz/:
- NS-D 1.0 — id:R0dSpLSZfuUAAAAAAAAHnQ (5.646 B)
- NS-D 1.1 — id:R0dSpLSZfuUAAAAAAAAHnw (6.658 B)
- NS-D 1.2 — id:R0dSpLSZfuUAAAAAAAAHnA (2.391 B)
- _PADRAO_ESTRUTURA_v1 — id:R0dSpLSZfuUAAAAAAAAHng (7.346 B)
- 🎉 Introdução ao Dropbox Paper.paper — id:R0dSpAAAAACJg (200 B)
- Untitled.paper — id:R0dSpAAAAACKA (200 B)
Readback: 6 arquivos confirmados em "98 — QUARENTENA DE RECONCILIAÇÃO/Arquivos Soltos Raiz". Registrados aqui (NS-LOG-DRIVES.md não foi atualizado: não há ferramenta de append-only disponível nesta sessão — append preservado).

## 4. Quarentena 98 — prazos
- Itens: 89 (Dropbox); todos trilhados 2026-11-07 (TRIAGEM). Prazo 90 dias: expira ~2027-02-05 — sem alerta imediato (sem exclusão automática; exclusão requer pedido escrito do dono, NS-D 1.3 §4).

## 5. Duplicatas
- Mesma pasta, nome+tamanho: 0 grupos.
- Indício entre pastas: resolvidos em 2026-11-18 (AUDITORIA DROPBOX — Duplicatas — 2026-11-18.md); resíduos em 98 — QUARENTENA DE RECONCILIAÇÃO/Duplicatas Conflitantes (ex: 8 arquivos .paper de 200 B).

## 6. Outros achados
- Arquivos > 50 MB: 0. Largest: 273,1 MB (13 — Memoria LLM/memoria gpt — legítimo).
- Pastas vazias: 280 (principalmente Staging/Temporários — aceitas pelo contrato).
- Looses em ns:13848189553// (root das montagens): NS-D 1.0, 1.1, 1.2, _PADRAO_ESTRUTURA_v1 — duplicatas das que agora estão em "98 — Arquivos Soltos Raiz"; sugerido: verificar necessidade e quarentenar ou excluir (excluir só com autorização do dono).
- Selo v2.4 lido; verificação de hashes: não executável nesta sessão (verificar_governanca.py fica em Dropbox; apenas extração de texto disponível).

## 7. Riscos
- Raiz fora do contrato (9 pastas) — ver item 2.
- Loose files em ns:13848189553// — ver item 6.
- NS-D 1.4 não alterado (sem autorização escrita do dono).

## 8. Ha alguma pendência no Dropbox?
SIM — ver item 2 (raiz com 9 pastas fora do contrato) e item 6 (loose files duplicados em ns:13848189553//).

## 9. Próximo passo
Aguardar decisão do dono: encurtar a raiz (03/06/09/13/12/11/04/10/02 renomeários) ou promover "AIO Money — Projeto Oficial — PT-BR" de frente; tratar os loose files de ns:13848189553//.

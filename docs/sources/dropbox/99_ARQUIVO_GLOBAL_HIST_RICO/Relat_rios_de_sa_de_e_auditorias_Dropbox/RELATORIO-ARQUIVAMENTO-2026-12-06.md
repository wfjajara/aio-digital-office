# RELATÓRIO — ROTINA SEMANAL (ARQUIVAMENTO) — 2026-12-06

- **Data/hora (America/Manaus):** 2026-12-06T15:40:00-04:00
- **Executor:** OpenBot (dono WFJA)
- **Modo:** SEGURO (somente leitura + criação deste relatório + append no log). **Nenhum arquivo/pasta movido ou apagado.**
- **Escopo lido:** pastas canônicas 00-08 (nível 1 e 2, 474 entradas / 350 arquivos) + `99 — ARQUIVO GLOBAL & HISTÓRICO` (nível 1 e 2).
- **Corte "60 dias":** arquivos com `server_modified` anterior a 2026-10-07T00:00:00Z.

## 1) Estrutura observada em 99 — ARQUIVO GLOBAL & HISTÓRICO (destino)
| Nível | Caminho | Conteúdo |
|---|---|---|
| 1 | /99 — ARQUIVO GLOBAL & HISTÓRICO/Reconciliação 2026-11-16/ | 4 subpastas |
| 2 | .../Reconciliação 2026-11-16/AIO Money - Projeto Oficial - PT-BR | pasta |
| 2 | .../Reconciliação 2026-11-16/AIO - Operação & Sistemas | pasta |
| 2 | .../Reconciliação 2026-11-16/BACKUP INVENTARIOS GENSPARK 2026-11-07 | pasta |
| 2 | .../Reconciliação 2026-11-16/BACKUP - INVENTÁRIOS GENSPARK - 2026-11-07 | pasta (nome gêmeo/variante) |
| 1 | /99 — ARQUIVO GLOBAL & HISTÓRICO/Inventários 2026-11-07 (da raiz)/ | 86 arquivos (backups .b64/.csv/.xlsx/.json/.md/.skill/.py) |

## 2) Candidatos a arquivamento (critérios a+b)
**Critério aplicado (ambos obrigatórios):** (a) sem modificação há >60 dias E (b) nome contém `superado/draft/rascunho/old/backup/bak` ou extensão `.bak/.old` OU cópia já existente no 99.

**Resultado:** **0 candidatos** atendem a+b simultaneamente.

- Arquivos em 00-08 com >60 dias: **0** (os mais antigos observados são de 2026-11-07, ~29 dias).
- Arquivos com marcador de nome (b), mas **recentes** (<60 dias) — NÃO candidatos por falhar (a):

| Caminho atual | Modificação | Motivo (b) | Destino proposto (se/quando elegível) | Observação |
|---|---|---|---|---|
| /00 — ÍNDICE E GOVERNANÇA/NÍVEL 4 — LEITURA READ-ONLY/CREDENCIAL_LEITURA — v2.0 — superado 2026-12-01.md | 2026-12-01T21:07:06Z | nome contém "superado" | 99/Reconciliação 2026-11-16/ (ou subpasta "Governança superada") | Recente; credencial superada mas dentro de janela de governança ativa. Não mover sem decisão. |
| /00 — ÍNDICE E GOVERNANÇA/NÍVEL 4 — LEITURA READ-ONLY/CREDENCIAL_LEITURA — v2.1 — superado 2026-12-01.md | 2026-12-01T21:14:53Z | nome contém "superado" | idem | Recente; idem. |
| /00 — ÍNDICE E GOVERNANÇA/NÍVEL 4 — LEITURA READ-ONLY/CREDENCIAL_LEITURA — v2.2 — superado 2026-12-01.md | 2026-12-01T21:20:36Z | nome contém "superado" | idem | Recente; idem. |
| /00 — ÍNDICE E GOVERNANÇA/NÍVEL 4 — LEITURA READ-ONLY/conector_governanca — v1.0 — superado 2026-12-01.json | 2026-12-01T21:08:50Z | nome contém "superado" | idem | Recente; idem. |

- Cópias de 00-08 já existentes no 99: **nenhuma evidência** encontrada por nome na varredura nível 1-2.

## 3) Observações (sem ação)
- Existem 2 pastas com nomes gêmeos dentro de 99 (`BACKUP INVENTARIOS GENSPARK 2026-11-07` e `BACKUP - INVENTÁRIOS GENSPARK - 2026-11-07`) — fora do escopo desta rotina (99), mas anotado para higiene futura.
- `00` contém muitos artefatos antigos (>0 dias mas <60) que são registros de governança; não atenderam critério (b) nem (a).

## 4) Ação proposta (fase 2 — aguarda aprovação)
- **Nenhuma movimentação proposta agora** (nenhum item atende a+b).
- Opcional (decisão sua): quando os 4 "superado" do Nível 4 ultrapassarem 60 dias (após ~2026-01-30) ou se quiser arquivar antes, mover para `99 — ARQUIVO GLOBAL & HISTÓRICO/Reconciliação 2026-11-16/` ou criar `99 — ARQUIVO GLOBAL & HISTÓRICO/2026-12 — arquivamento da rotina/Governança Nível 4 superados/` (justificativa: separar versões superadas de credenciais mantendo histórico). **Não mover agora.**

**Status:** PENDENTE. Nenhum movimento executado.
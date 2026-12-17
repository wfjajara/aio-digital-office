# Relatório de Auditoria G0 — Leitura Somente
**Tarefa:** AIO-AAB-G0-READONLY-2026-12-16  
**Data:** 2026-12-16  
**Autorização:** Aprovada pelo CEO (somente leitura). Nenhum arquivo, código, configuração, secret, workflow ou branch foi alterado.

---

## A. Inventário dos dois repositórios

### Repositório 1 — `wfjajara/gpt-openbot-bridge` (canal 1: GPT ↔ OpenBot)
- **Branch atual:** `main` (limpo, sem alterações não commitadas, atualizado com `origin/main`).
- **Últimos commits relevantes:** `c2d4adc fix(sync): stream downloads to disk and use chunked sha256 hashing`; branches `feat/g5-channel-separation`, `fix/maintenance-continuation-2026-12-13`, `fix/event-driven-webhook-hardening-2026-12-07` existem localmente e no remoto.
- **Scripts de canal 1 (`scripts/`):**
  - `openai-bridge.mjs` — camada OpenAI (Option C, fallback com limite de custo).
  - `openbot-webhook.mjs` — `getWebhookConfig` / `postSignedEvent` (assinatura HMAC, URL do webhook tratada como segredo).
  - `watch-bridge.mjs` — watcher que polling `agents/specs/` (reconciliamento/notificação, não é o produtor primário; o primário é a rotina OpenBot `gpt-spec-watch`, AG-21, polling 3 min).
  - `dispatch-claim.mjs` — dispatcher local de fallback (claim). Só executa depois de janela silenciosa (`MIN_PENDING_AGE_MS`), clona dedicado do executor, abre uma sessão `opencode run`.
  - `claim-spec.mjs` — ledger de claim git (ADR-0001).
  - `notify-openbot.mjs` — notifica eventos para o webhook OpenBot (extraído do workflow `openbot-spec.yml`).
  - `append-status.mjs` / `status-lib.mjs` — parsers compartilhados de `STATUS.md` (pipe rows + linhas tolerantes/garbadas UTF-16LE).
- **Estado de execução ignorado (gitignored):** `.bridge-dispatch-state.json`, `.bridge-watch-state.json`, `.bridge-ops-state.json`, `.bridge-dispatch-output.log`.
- **Resultados:** `results/STATUS.md` (índice append-only de pares spec@sha8) e `results/<spec>-<sha8>.{json,md}`.
- **Specs:** `agents/specs/*.json` (incluindo specs com `execution_target: "ORCA_LOCAL"` e `"OPENBOT_DIRECT"`).

### Repositório 2 — `wfjajara/ai-agent-bridge` (canal 2: GPT ↔ OrcaDev/OpenCode)
- **Branch atual:** `main` (limpo, sem alterações não commitadas). Último commit: `c847c6a Merge pull request #16 ... feat/g1-g6-canal2-bridge` (`6dd1e50 feat: G1-G6 canal 2 (ORCA_LOCAL) direct bridge for GPT <-> OrcaDev/OpenCode`).
- **Scripts de canal 2 (`scripts/`):**
  - `receive-gpt-task.mjs` (G2) — receiver direto de tarefas canal 2. HTTP bindado apenas a loopback (`127.0.0.1`), nenhuma porta pública. Valida HMAC (`X-Bridge-Signature`), timestamp (±300s), delivery-id, idempotência.
  - `return-result.mjs` — emite envelope de retorno assinado para `BRIDGE_RETURN_URL`; grava `channel-events.jsonl` com `channel: "orca_local"`.
- **Fontes (`src/`):**
  - `cli/bridge.js` — CLI da ponte.
  - `services/taskService.js` — serviço de tarefas (execução com runners).
  - `contracts/task.js` — contrato da tarefa. `DESTINATIONS = ['ORCA_LOCAL', 'OPENBOT']`; `DEFAULT_DESTINATION = 'ORCA_LOCAL'`; validação rejeita `destination` inválido (ex: `BOGUS`), aceita `OPENBOT`.
  - `contracts/stateMachine.js`, `contracts/result.js`, `contracts/returnContract.js` — máquina de estados e envelope de retorno (`RETURN_STATES = ['RECEIVED','CLAIMED','RUNNING','SUCCEEDED','FAILED','UNKNOWN','VERIFIED']`).
  - `runners/runner.js`, `runners/orcaRunner.js`, `runners/opencodeRunner.js`, `runners/mockRunner.js` — `OrcaRunner` roda worker-start/show/read/release com `--retry-request`; recusa `read_write`/edit (v1 read-only).
  - `policy/policy.js`, `store/store.js` — política de execução e `FileStore`.
- **Testes (`tests/`):** `e2e-canal2.test.js`, `g1-g6.test.js`, `service.test.js`, `runner.test.js`, `policy.test.js`, `store.test.js`, `cli.test.js`, `cancel.test.js`, `check-syntax.test.js`, `contracts.test.js`, `hardening.test.js`, `runner-hardening.test.js`, `security-hardening.test.js`.
- **Docs:** `docs/architecture/` (ARCHITECTURE.md, ADR-0001 HMAC relay, ADR-0002 Orca adapter, ADR-0007 webhook-first workspace-pinned), `docs/operations/` (return-contract.md, IMPLEMENTATION-STATUS.md).
- **Workflows:** `.github/workflows/ci.yml`.

---

## B. Fluxograma real dos dois canais

### Canal 1 — GPT → OpenBot (gpt-openbot-bridge)

```
GPT cria/edita spec em agents/specs/ (canal 1)
        |
        v
[webhook agent.spec.updated]  ==>  notify-openbot.mjs  ==>  POST webhook OpenBot
        |                                    (filtrado: ORCA_LOCAL NÃO é postado)
        v
[watch-bridge.mjs polling 1 min]  ==>  lê agents/specs/ + STATUS.md
        |                                    (filtrado: ORCA_LOCAL não entra em pending)
        v
  spec pendente (não em STATUS, não ORCA_LOCAL)
        |
        +---> dispatcher local fallback (dispatch-claim.mjs)
        |         (após janela silenciosa MIN_PENDING_AGE_MS)
        |         claim-spec.mjs (ledger git) -> executor clone dedicado
        |         -> opencode run (uma sessão) -> results/ + STATUS.md + push
        |
        +---> produtor primário OpenBot (gpt-spec-watch, AG-21, polling 3 min)
                  -> claim ledger -> execução OpenBot -> retorno canal 1
```

### Canal 2 — GPT → OrcaDev/OpenCode (ai-agent-bridge)

```
GPT envia POST /tasks (signed HMAC, loopback 127.0.0.1:8787)
        |
        v
receive-gpt-task.mjs (G2)
        |-- valida assinatura/timestamp/idempotencia
        |-- TaskService valida destination == ORCA_LOCAL (rejeita OPENBOT com 422)
        v
  TaskService executa com runner (orca/mock/opencode)
        |
        v
return-result.mjs emite envelope (SUCCEEDED/FAILED) + channel-events.jsonl (channel: orca_local)
        |
        v
  POST assinado para BRIDGE_RETURN_URL (canal de retorno)
```

---

## C. Evidências dos componentes que fazem o roteamento

### 1. `notify-openbot.mjs` (canal 1) — filtra ORCA_LOCAL do webhook OpenBot
`scripts/notify-openbot.mjs:22-25`:
```js
export function isOrcaLocalSpec(spec) {
  return spec.execution_target === "ORCA_LOCAL" || spec.destination === "ORCA_LOCAL";
}
```
Comentário (linhas 18-21): "ORCA_LOCAL specs belong to the AIO Agent Bridge (canal 2), never to the GPT OpenBot Bridge (canal 1). Defense in depth... it is not delivered to OpenBot and never claimed by the local fallback dispatcher."

### 2. `watch-bridge.mjs` (canal 1) — filtra ORCA_LOCAL da fila pending
`scripts/watch-bridge.mjs:109-126`:
```js
function specOrcaLocal(specPath) {
  // G5: ORCA_LOCAL specs belong to canal 2 (ai-agent-bridge) and must not be
  // reported as pending on canal 1 (they are never sent to OpenBot).
  ...
  return spec?.execution_target === "ORCA_LOCAL" || spec?.destination === "ORCA_LOCAL";
}
...
if (sha8 && !doneKeys.has(...) && !specOrcaLocal(specPath)) {
  pending.push({ specPath, sha8 });
}
```

### 3. `dispatch-claim.mjs` (canal 1) — bloqueia ORCA_LOCAL do claim local
`scripts/dispatch-claim.mjs:130-142`:
```js
} else if (spec.execution_target === "OPENBOT_DIRECT") {
  openbotDirect.push(item);
} else if (spec.execution_target === "ORCA_LOCAL" || spec.destination === "ORCA_LOCAL") {
  // G5: canal 2 (ORCA_LOCAL) is exclusively AIO Agent Bridge territory.
  // This fallback dispatcher must never claim or execute it.
  blocked.push({ ...item, reason: "orca-local-only-aio-agent-bridge" };
} else if (typeof spec.executor_target === "string" && /openbot|ag-21|gpt-spec-watch/i.test(...) && !/orca/i.test(...)) {
  blocked.push({ ...item, reason: "legacy-executor_target-openbot-side" };
} else {
  orca.push(item);   // <-- bucket "orca" do CANAL 1 (local fallback), NÃO canal 2
}
```

### 4. `task.js` (canal 2) — contrato de destino
`src/contracts/task.js`:
```js
export const DESTINATIONS = ['ORCA_LOCAL', 'OPENBOT'];
export const DEFAULT_DESTINATION = 'ORCA_LOCAL';
```
`validateTask` aceita `ORCA_LOCAL` e `OPENBOT`, rejeita valores inválidos. O canal 2 só executa `ORCA_LOCAL`.

---

## D. Causa raiz confirmada e pontos inconclusivos

### Causa raiz confirmada (com evidência de estado)

O estado persistente de canal 1 prova que specs `ORCA_LOCAL` **foram processadas pelo canal 1 (gpt-openbot-bridge)**, que é destino errado (devem ir ao canal 2 / AIO Agent Bridge):

**Evidência A — `.bridge-dispatch-state.json` (claims do dispatcher local de canal 1):**
- `agents/specs/aio-digital-office-resolucao-integral-pendencias-orca-2026-12-15.json@8d52b0b1` → `status: "done"`, `claimedAt: 2026-12-15T12:44:34Z`, `finishedAt: 2026-12-15T14:16:03Z` — spec com `execution_target: "ORCA_LOCAL"` claimada e concluída pelo dispatcher local de canal 1.
- `agents/specs/aio-do-technical-backlog-do3-boxsdk-v10-2026-12-16.json@8376f9a2` → `status: "running"`, `claimedAt: 2026-12-16T18:10:11Z` — spec `ORCA_LOCAL` em execução no canal 1 no momento da captura.
- `agents/specs/corrigir-h1-h4-healthcheck-ag17-2026-12-16.json@de839024` → `status: "claimed-elsewhere"`, `by=orca-opencode` — espec já claimada pelo canal 2.
- `agents/specs/diagnostico-ci-spec-legada-healthcheck-2026-12-16.json@4ae2ad07` → `status: "claimed-elsewhere"`, `by=orca-opencode`.
- `agents/specs/openbot-finalizar-configuracao-dez-agentes-aio-2026-12-16.json@9d33a1f2` → `status: "claimed-elsewhere"`, `by=gpt-spec-watch` — espec claimada pelo produtor OpenBot de canal 1.

**Evidência B — `results/` de canal 1 contém resultados de specs `ORCA_LOCAL`:**
Todos os specs `ORCA_LOCAL` listados na seção de inventário possuem par de resultados em `results/` (ex: `aio-digital-office-resolucao-integral-pendencias-orca-2026-12-15-8d52b0b1.{json,md}`), ou seja, foram executados pelo canal 1.

**Evidência C — `results/STATUS.md` de canal 1 não lista specs `ORCA_LOCAL`:**
`grep -c "ORCA_LOCAL" results/STATUS.md` → `0`, e `grep -i orca` não encontra. Isso indica que, embora os resultados existam em disco, o índice STATUS.md não as registra como pares concluídos — sintoma de roteamento inconsistente entre os componentes de canal 1.

### Interpretação da causa raiz

Os componentes de canal 1 **possuem atualmente** a defesa G5 (filtros em `notify-openbot.mjs`, `watch-bridge.mjs`, `dispatch-claim.mjs`), que impedem specs `ORCA_LOCAL` de seguir adiante no canal 1. Isso foi adicionado na branch `feat/g5-channel-separation` (já em `main`). No entanto, o estado persistente mostra que **antes (ou paralelamente) dessa defesa**, specs `ORCA_LOCAL` já estavam sendo claimadas e executadas pelo dispatcher local de canal 1 (`dispatch-claim.mjs`), gerando resultados em `results/` e colisões de claim (`claimed-elsewhere` por `orca-opencode` vs `gpt-spec-watch`).

Além disso, há um **ponto de rotação ambígua (inconclusivo)** que pode permitir novo vazamento: no `dispatch-claim.mjs`, o `else` (linhas 140-142) direciona specs **sem `execution_target` explícito** (`OPENBOT_DIRECT` nem `ORCA_LOCAL`, nem `destination ORCA_LOCAL`) para o bucket `orca` — que é o executor local de **canal 1**, não o canal 2. Qualquer spec nova/legada sem `execution_target: "ORCA_LOCAL"` explícito cairá no bucket local de canal 1 e será executada lá em vez de ser roteada explicitamente ao canal 2 (AIO Agent Bridge). Isso é uma fonte de roteamento incorreto para specs que não carregam o marcador `ORCA_LOCAL` explícito.

### Pontos inconclusivos
- Não foi possível determinar, apenas pelo estado lido, se há um agendador/cron atual disparando `dispatch-claim.mjs` ou `watch-bridge.mjs` com periodicidade que mantém o vazamento ativo hoje (os filtros G5 estão presentes, mas o histórico mostra execuções passadas).
- Não foi verificado se o produtor primário OpenBot (`gpt-spec-watch`, AG-21) recebe specs `ORCA_LOCAL` via webhook (o filtro está em `notify-openbot.mjs`, mas o caminho do webhook AG-21 não foi lido por estar fora destes repositórios).

---

## E. Arquivos que precisariam ser alterados

### No `gpt-openbot-bridge` (canal 1 — remover qualquer resíduo de roteamento ORCA_LOCAL)
1. `scripts/dispatch-claim.mjs` (linhas 140-142): o `else` que joga specs sem `execution_target` explícito no bucket `orca` (canal 1) deve ser revisado — specs sem destino explícito não devem ser executadas implicitamente pelo canal 1; devem ser bloqueadas/encaminhadas para roteamento explícito ao canal 2.
2. `scripts/watch-bridge.mjs` (linhas 109-126): já filtra ORCA_LOCAL — manter, verificar cobertura de specs sem `execution_target`.
3. `scripts/notify-openbot.mjs` (linhas 22-24): já filtra ORCA_LOCAL — manter.
4. `results/STATUS.md`: não editar manualmente (append-only); os pares `ORCA_LOCAL` já gravados devem ser deixados como evidência histórica.

### No `ai-agent-bridge` (canal 2 — garantir que ORCA_LOCAL chegue e seja executado)
5. `src/contracts/task.js`: `DEFAULT_DESTINATION = 'ORCA_LOCAL'` já está correto; manter validação que rejeita destinos inválidos.
6. `scripts/receive-gpt-task.mjs`: já rejeita `destination: 'OPENBOT'` com 422 (canal 2 só aceita ORCA_LOCAL) — manter.
7. `scripts/return-result.mjs`: já emite `channel: 'orca_local'` — manter.

### Documentação (ambos os repos)
8. `docs/architecture/ADR-0005-free-model-standard.md` (canal 1) e `docs/architecture/ADR-0007-webhook-first-workspace-pinned.md` (canal 2): registrar o contrato G5 de separação de canais e o bucket `orca` vs `ORCA_LOCAL` para evitar confusão de nomenclatura.

---

## F. Plano de correção no AIO Agent Bridge (canal 2) — não implementar nesta etapa

O foco da correção está no **AIO Agent Bridge (`ai-agent-bridge`)**, que é o destino legítimo das tarefas ORCA_LOCAL, e na contenção do canal 1 para não pegar essas tarefas:

1. **Confirmar contrato de destino:** tarefas com `destination: "ORCA_LOCAL"` (ou `execution_target: "ORCA_LOCAL"` na spec de origem) só entram no canal 2 via `receive-gpt-task.mjs`, que já valida HMAC, timestamp e idempotência.
2. **Garantir que `receive-gpt-task.mjs` aceite e persista tarefas ORCA_LOCAL** (já faz; `handleTaskPayload` retorna 202 AUTHORIZED).
3. **Garantir que o retorno assinado seja emitido para `BRIDGE_RETURN_URL`** com canal `orca_local` (já faz via `return-result.mjs` / `emitReturn`).
4. **No canal 1 (`gpt-openbot-bridge`):** fechar o `else` do `dispatch-claim.mjs` para que specs sem `execution_target` explícito não caiam no executor local de canal 1; manter os filtros G5 em `watch-bridge.mjs` e `notify-openbot.mjs`.
5. **Sincronizar estado:** limpar/reconciliar `.bridge-dispatch-state.json` e `results/STATUS.md` de canal 1 para não deixar pares `ORCA_LOCAL` órfãos (somente leitura nesta etapa; a limpeza exige autorização separada).
6. **Testes E2E:** adicionar teste que spec `ORCA_LOCAL` não é claimada por `dispatch-claim.mjs` nem postada por `notify-openbot.mjs`, e teste E2E canal 2 ponta-a-ponta (receber → executar com `OrcaRunner` → retornar envelope assinado).

---

## G. Dependências e riscos

### Dependências
- **Canal 2 depende de:** `BRIDGE_RECEIVE_SECRET`, `BRIDGE_DATA_DIR`, `BRIDGE_POLICY_PATH`, `BRIDGE_RETURN_URL`, `BRIDGE_RETURN_SECRET` (env); runtime Node ≥ 24; `opencode`/`orca` workers disponíveis no workspace.
- **Canal 1 depende de:** segredo do webhook OpenBot (nunca exponível), model `openrouter/openrouter/free` (quota esgotada em 2026-12-15 — motivo do fallback local).
- **Ambos dependem do ledger de claim git (`claim-spec.mjs`, ADR-0001) para evitar dupla execução.**

### Riscos
1. **Colisão de claim entre canais:** o estado mostra `claimed-elsewhere` por `orca-opencode` e `gpt-spec-watch` sobre as mesmas specs — risco de execução dupla ou perda de resultado se ambos pegarem a mesma spec.
2. **Nomenclatura ambígua:** o bucket `orca` em `dispatch-claim.mjs` é o executor local de **canal 1**, não o canal 2 (AIO Agent Bridge / ORCA_LOCAL). Isso induz a erro de roteamento.
3. **Specs sem `execution_target` explícito:** caem no bucket `orca` do canal 1 (execução local implícita) em vez de serem roteadas explicitamente ao canal 2.
4. **Resultado em canal errado:** specs `ORCA_LOCAL` executadas no canal 1 geram resultados que não chegam ao consumidor legítimo (canal 2 / OrcaDev), comprometendo rastreabilidade e evidências exigidas pelo CEO.
5. **Quota do modelo free esgotada:** força uso do fallback local, aumentando a superfície de execução fora do contrato de canal.

---

## H. Testes necessários para homologação E2E

### Canal 2 (AIO Agent Bridge — destino correto)
1. **E2E assinatura:** `receive-gpt-task.mjs` aceita payload assinado válido (202), rejeita body adulterado (401), rejeita timestamp fora da tolerância (401), rejeita delivery-id ausente.
2. **E2E idempotência:** mesma `idempotency_key` → 200 idempotente, não cria nova tarefa.
3. **E2E roteamento:** tarefa com `destination: 'OPENBOT'` → 422 (canal 2 não executa OpenBot); `destination: 'ORCA_LOCAL'` → 202.
4. **E2E execução + retorno:** receber tarefa ORCA_LOCAL → executar com `OrcaRunner` (worker-start/show/read/release com `--retry-request`) → `emitReturn` gera envelope `SUCCEEDED` com `correlation_id` e grava `channel-events.jsonl` com `channel: 'orca_local'`.
5. **E2E retorno assinado:** `emitReturn` com `BRIDGE_RETURN_URL`/`BRIDGE_RETURN_SECRET` faz POST assinado (HMAC `sha256=<hex>`) e não vazará o secret.
6. **E2E read-only:** `OrcaRunner` recusa operação `edit`/`read_write` (erro read-only).

### Canal 1 (gpt-openbot-bridge — contenção)
7. **Unit:** `notifyChangedSpecs` não posta specs `ORCA_LOCAL` ao webhook OpenBot (já coberto em `test/channel-separation.test.mjs`).
8. **Unit:** `isOrcaLocalSpec` detecta `execution_target` e `destination` ORCA_LOCAL.
9. **Unit:** `watch-bridge.mjs` não inclui specs `ORCA_LOCAL` na fila `pending`.
10. **Unit:** `dispatch-claim.mjs` não claima specs `ORCA_LOCAL` (bucket `blocked`, motivo `orca-local-only-aio-agent-bridge`).
11. **Unit (gap a fechar):** specs sem `execution_target` explícito não devem cair no bucket `orca` do canal 1; devem ser bloqueadas/encaminhadas para roteamento explícito ao canal 2.
12. **E2E de contenção:** spec `ORCA_LOCAL` subida a `agents/specs/` não gera resultado em `results/` do canal 1 nem é postada ao webhook OpenBot.

---

## Conclusão

A causa raiz é confirmada por evidência de estado (`.bridge-dispatch-state.json` e `results/`): specs com `execution_target: "ORCA_LOCAL"` foram claimadas e executadas pelo dispatcher local de canal 1 (`gpt-openbot-bridge/scripts/dispatch-claim.mjs`), que é destino incorreto — elas pertencem ao canal 2 (`ai-agent-bridge`, AIO Agent Bridge). Os componentes de canal 1 já contêm os filtros G5 (`notify-openbot.mjs`, `watch-bridge.mjs`, `dispatch-claim.mjs`) que impedem esse roteamento, mas o histórico mostra execuções passadas e colisões de claim entre canais (`claimed-elsewhere` por `orca-opencode` vs `gpt-spec-watch`). Um ponto de rotação ambígua permanece no `else` de `dispatch-claim.mjs` (specs sem `execution_target` explícito caem no executor local de canal 1).

Nenhuma correção foi implementada nesta etapa, conforme o escopo G0 somente leitura. O relatório está pronto para a próxima ordem.

---

**Assinatura (evidência de leitura apenas):**
- Repositórios auditados: `wfjajara/gpt-openbot-bridge` (main), `wfjajara/ai-agent-bridge` (main).
- Arquivos lidos: scripts de dispatch/claim/watch/notify/return/receive, contratos `task.js`/`returnContract.js`/`stateMachine.js`, runners `orcaRunner`/`opencodeRunner`/`mockRunner`, `taskService.js`, `policy.js`, `store.js`, testes `e2e-canal2.test.js`/`g1-g6.test.js`/`channel-separation.test.mjs`, estado `.bridge-dispatch-state.json`/`.bridge-watch-state.json`/`.bridge-ops-state.json`, `results/STATUS.md`, docs de arquitetura/ADR/operações, workflows CI/OpenBot.
- Nenhum arquivo modificado. Nenhum segredo revelado. Nenhum commit/push realizado.

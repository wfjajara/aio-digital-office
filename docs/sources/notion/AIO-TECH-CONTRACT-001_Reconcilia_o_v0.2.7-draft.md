# AIO-TECH-CONTRACT-001 — Reconciliação v0.2.7-draft

Identificador: AIO-TECH-CONTRACT-001
Versão: v0.2.7-draft
Data: 2026-10-30
Estado: DRAFT PARA REVISÃO TÉCNICA — NÃO NORMATIVO — NÃO RATIFICADO

# 1. Objetivo

Responder aos bloqueadores AUD6-01, AUD6-02 e AUD6-03 da auditoria independente v0.2.6. Esta versão melhora determinismo documental, explicita fronteiras de decisão e fornece matrizes/contratos candidatos para ratificação. Não declara os bloqueadores encerrados: decisões de owners, stack real, destinos concretos e testes continuam necessários.

Preserva v0.2.6-draft e auditorias anteriores. Não cria schema, código, fixtures executáveis, testes ou alterações de runtime.

# 2. AUD6-01 — Máquinas de estado e transições determinísticas

## 2.1 Separação de autoridade

Cada entidade tem um único campo de estado autoritativo:

- Task: task_status.
- Cycle: cycle_status.
- Attempt: attempt_status.
- Verification: verification_status.
- Dispatch: dispatch_state.
- Effect: effect_outcome.
- Reconciliation: reconciliation_state.
Estados derivados de interface são projeções; não podem ser gravados como segunda autoridade. Toda transição é um evento imutável com entity_id, from_state, to_state, actor_ref, trigger_event_id, guard_result, policy_ref, occurred_at, recorded_at, evidence_refs e contract_version.

## 2.2 Task — proposta de ciclo de vida

Estados: PROPOSED, AUTHORIZATION_PENDING, READY, IN_PROGRESS, ESCALATED, COMPLETED, CANCELLED, ARCHIVED.

Transições permitidas:

- criação → PROPOSED.
- PROPOSED → AUTHORIZATION_PENDING | READY | CANCELLED.
- AUTHORIZATION_PENDING → READY | ESCALATED | CANCELLED.
- READY → IN_PROGRESS somente após ciclo OPEN e primeira attempt RUNNING confirmados.
- IN_PROGRESS → READY somente após cycle CLOSED com disposição não final e decisão explícita de continuidade.
- IN_PROGRESS → COMPLETED somente após cycle CLOSED com COMPLETED e critérios globais satisfeitos.
- IN_PROGRESS → ESCALATED quando bloqueio exige autoridade humana.
- ESCALATED → READY | CANCELLED após decisão autorizada; COMPLETED somente após reconciliação e fechamento formal.
- COMPLETED → ARCHIVED após retenção/arquivo conforme policy; CANCELLED → ARCHIVED sob mesma regra.
- COMPLETED, CANCELLED e ARCHIVED são terminais para execução. Correção posterior cria nova task vinculada por supersedes_task_id; não reabre a anterior.
A ordem de abertura é transacional ou coordenada por saga com compensação explícita: (a) criar cycle OPEN; (b) criar attempt NOT_STARTED; (c) iniciar attempt; (d) mover task a IN_PROGRESS. Se qualquer etapa falhar, a task não avança a IN_PROGRESS; registra-se evento de falha e executa-se compensação/reconciliação antes de nova tentativa. O mecanismo técnico depende do ADR CTO.

## 2.3 Cycle

Estados: OPEN, CLOSED. OPEN nasce com cycle_id, task_id, ordinal e predecessor opcional. CLOSED é terminal. A transição OPEN→CLOSED exige disposition, close_reason, closing_actor, acceptance_criteria_ref, policy_ref, operation snapshot e evidências. Reabertura significa novo cycle_id com predecessor_cycle_id. Não há CLOSED→OPEN.

## 2.4 Attempt

Estados: NOT_STARTED, RUNNING, SUCCEEDED, PARTIAL, FAILED, BLOCKED, CANCELLED, UNKNOWN.

RUNNING exige cycle OPEN, task IN_PROGRESS e lease/ownership válido quando distribuído. CANCELLED ou BLOCKED não cancelam efeitos remotos por inferência: todas as operations despachadas devem ser classificadas/reconciliadas. UNKNOWN mantém explicitamente outcomes incertos. Retry cria novo attempt_id e só reutiliza operation_id quando DestinationContract permite repetição segura ou CONFIRMED_NO_EFFECT foi demonstrado.

## 2.5 Verification e fechamento

Verification avalia snapshot imutável: verification_snapshot_id, snapshot_hash, criteria_version, policy_version, operation_ids, effect_ids e evidence_refs. Alteração material cria nova verificação; a anterior permanece histórica e pode ser marcada STALE por evento, sem apagar closure emitida. Closure anterior não é reescrita: se invalidada, gera closure_review_required e decisão de reabertura por novo cycle/task conforme policy.

Disposições e efeitos na task:

- COMPLETED → task COMPLETED se todas as condições globais satisfeitas.
- ACCEPTED_PARTIAL → task READY apenas com remanescente, owner, autorização e próximo ciclo definidos; sem isso ESCALATED.
- REMAINING_WORK_TRANSFERRED → task COMPLETED apenas se transferência foi aceita pelo destino e critérios da task original permitem conclusão; caso contrário ESCALATED.
- ABANDONED_WITH_AUTHORIZATION → task CANCELLED ou estado terminal equivalente ratificado por OPS.
- BLOCKED_CLOSED → task ESCALATED, não READY automático.
- FAILED_CLOSED → task ESCALATED até decisão de continuidade/cancelamento.
- CANCELLED_CLOSED → task CANCELLED somente após reconciliação de dispatches pendentes.
## 2.6 Matriz de invariantes cruzadas

Matriz ainda precisa de validação OPS/CTO/Orquestrador e expansão para todas as combinações e corridas concorrentes. Combinação não listada é rejeitada até decisão formal.

# 3. AUD6-02 — Protocolo de durabilidade e recuperação

## 3.1 Decisão arquitetural pendente

Transactional outbox permanece opção preferencial, não decisão tomada. CTO deve comparar:
A. transação única local + outbox + worker + deduplicação/readback no destino;
B. log/event store transacional com projeções/outbox;
C. mecanismo equivalente comprovado no stack existente.

Critérios obrigatórios: atomicidade local; constraints únicas; publicação recuperável; fencing; commit ambíguo; backup/restore; replay; observabilidade; custo/complexidade; limites de destino. Nenhuma alternativa pode ser escolhida sem stack e evidência reais.

## 3.2 Invariantes de persistência

1. Uma operação não pode ser despachada antes de seu intent, idempotency reservation e dispatch record estarem duravelmente registrados.
1. A intenção local e a mensagem pendente devem compartilhar fronteira atômica ou protocolo equivalente demonstrado.
1. Identidades operation_id/dispatch_id/idempotency_key não mudam em retry/recovery da mesma intenção.
1. Todo claim tem claim_generation monotônica e worker_ref; mutações exigem generation vigente.
1. Worker com generation obsoleta não confirma nem altera dispatch.
1. Lease expirado não é prova de não envio.
1. SENT/DELIVERY_UNKNOWN exige reconciliação antes de novo envio, exceto deduplicação de destino comprovada.
1. Eventos de domínio não podem ser perdidos entre commit e publicação; mecanismo deve tolerar publicação duplicada e consumidores idempotentes.
1. Restore de backup exige reconciliar checkpoint local com destino antes de liberar replay de operações de risco.
1. Falha de prova leva a OUTCOME_UNKNOWN/MANUAL_REVIEW, nunca a CONFIRMED_NO_EFFECT.
## 3.3 Matriz de crash points

Esta matriz define comportamento requerido, não prova que qualquer stack o satisfaça.

## 3.4 ADR obrigatório do CTO

ADR deve registrar: tecnologia/versões; banco e isolamento; constraints/índices; fronteira transacional; fila/broker e semântica de entrega; outbox/inbox; idempotency store; claim/lease/fencing; ordenação e particionamento; commit ambíguo; crash points; backup/restore; retenção; observabilidade; falhas residuais; decisão e dissent; evidências e owners. Se não houver transação única, demonstrar protocolo alternativo por invariantes e cenários de falha.

# 4. AUD6-03 — DestinationContract operacional

## 4.1 Template obrigatório por destino/operação

Cada contrato deve ser instanciado e aprovado com:

- destination_id, operation_type, owner e criticidade;
- API/versão/documentação oficial e autenticação/escopo;
- idempotency_supported, key_scope, retention_window, same_key_same_payload behavior, same_key_different_payload behavior;
- request_fingerprint/canonicalization e versão;
- resposta técnica, resposta de negócio e effect_id;
- readback endpoint/fonte autoritativa e consistência;
- visibility_window e critérios de leitura repetida;
- evidência positiva que confirma efeito;
- evidência positiva que confirma ausência no escopo/janela;
- partial effect, conflitos, rate limit e falhas ambíguas;
- retry eligibility e retry budget aprovados;
- procedimento manual, compensação e segregação;
- data, versão, owner approval, Risk approval e fontes.
## 4.2 Gate de decisão

Nenhum DestinationContract real foi preenchido porque destinos/owners e suas capacidades não foram fornecidos ou ratificados nesta etapa. Não inventar endpoints, prazos ou garantias.

# 5. Disposição dos achados AUDIT-006

- AUD6-01: PARCIAL — determinismo e matriz inicial ampliados; matriz exaustiva, OPS/CTO/Orquestrador e concorrência pendentes.
- AUD6-02: PARCIAL — crash points e invariantes definidos; ADR e prova no stack real pendentes.
- AUD6-03: PARCIAL — template e gate de decisão definidos; contratos reais e aprovações pendentes.
- AUD6-04 a AUD6-10: ABERTOS, até evidência específica.
- Achados AUD5/AUD4 herdados permanecem conforme auditorias anteriores; não encerrar por inferência.
# 6. Aprovações e gates

1. OPS, CTO e Orquestrador revisam e ratificam máquinas e matriz.
1. CTO emite ADR baseado no stack efetivamente selecionado.
1. Owners de cada destino e Risk aprovam DestinationContracts.
1. Segurança/Risk/owners ratificam retenção, classificação, replay e segregação.
1. Auditor independente avalia nova versão.
1. Somente após parecer favorável e autorizações específicas: JSON Schema, fixtures e testes.
1. Persistência, migração, runtime, integração, enforcement, deploy e produção exigem autorizações próprias.
# 7. Estado de execução

v0.2.7-draft é proposta documental. Não é normativa nem ratificada. Nenhum owner é presumido como aprovador. Nenhum stack ou destino é inventado. JSON Schema não criado; fixtures/testes não executados; runtime, persistência, migração, integração, enforcement, deploy e produção não executados/não autorizados.

Conclusão: V0_2_7_DRAFT_PREPARED / AUD6_01_PARTIAL / AUD6_02_PARTIAL / AUD6_03_PARTIAL / OWNER_AND_STACK_DECISIONS_PENDING / SCHEMA_BLOCKED.

# 8. Proveniência

- AIO-TECH-AUDIT-006: AIO-TECH-AUDIT-006 — Auditoria Independente da v0.2.6
- AIO-TECH-CONTRACT-001 v0.2.6-draft: AIO-TECH-CONTRACT-001 — Reconciliação v0.2.6-draft
- AIO-TECH-AUDIT-005: AIO-TECH-AUDIT-005 — Auditoria Independente da v0.2.5
Nova página independente; nenhuma fonte anterior editada ou substituída.

> 🗄️ **SUPERADO — NS-1.2**
Substituído por `AIO-TECH-CONTRACT-001 — Reconciliação v0.2.9-draft`
Estado: histórico. Mantido como evidência; não é a versão válida.
Marcado em 2026-11-07.


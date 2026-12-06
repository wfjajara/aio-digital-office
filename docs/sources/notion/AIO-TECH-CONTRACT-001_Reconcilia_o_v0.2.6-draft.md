# AIO-TECH-CONTRACT-001 — Reconciliação v0.2.6-draft

Identificador: AIO-TECH-CONTRACT-001
Versão: v0.2.6-draft
Data: 2026-10-30
Estado: DRAFT PARA REVISÃO TÉCNICA — NÃO NORMATIVO — NÃO RATIFICADO

# 1. Objetivo e preservação

Esta versão responde documentalmente aos achados AUD5-01 a AUD5-10, priorizando máquinas de estado, durabilidade/idempotência e integração entre task, cycle, attempt, operation e effect. Preserva v0.2.5-draft, v0.2.4-draft, AUDIT-004, AUDIT-005 e contratos de origem. Não altera fontes anteriores.

Não é contrato normativo, JSON Schema, ADR ratificado ou implementação. Não autoriza fixtures executáveis, testes, persistência, migração, integração, enforcement, deploy ou produção. Decisões dependentes de owners, destinos e tecnologia permanecem propostas.

# 2. Modelo de entidades e cardinalidades — AUD5-03/AUD5-04

## 2.1 Identidades

- task_id: unidade lógica estável de trabalho.
- cycle_id: ciclo de execução/aceitação da task; nunca reaberto in-place.
- attempt_id: tentativa única dentro de um cycle.
- operation_id: intenção lógica de produzir efeito em destino/recurso; estável entre retries seguros e reconciliação da mesma intenção.
- effect_id: identificador do efeito no destino, quando fornecido/verificável.
- dispatch_id: identidade de cada instrução durável de despacho.
- event_id: identidade única e imutável de evento.
- trace_id: correlação técnica; não substitui as identidades acima.
## 2.2 Relações propostas

1. Uma task pode ter vários cycles sequenciais; cada cycle pertence a uma task.
1. Perfil padrão: no máximo um cycle OPEN por task.
1. Um cycle pode ter várias attempts sequenciais; cada attempt pertence a exatamente um cycle/task.
1. Perfil padrão: no máximo uma attempt RUNNING por cycle. Paralelismo exige partição explícita, exclusão independente e ratificação.
1. Uma attempt contém um conjunto declarado de operation_ids; uma operation pertence a exatamente uma task/cycle e pode ser referenciada por attempts sucessivas.
1. Uma operation pode ter vários dispatch_ids ao longo de recuperação/retry, mas nunca dois despachos concorrentes sem fencing e deduplicação comprovados.
1. Uma attempt PARTIAL preserva resultado individual de cada operation; operations confirmadas não são repetidas apenas porque outra falhou.
1. Retry cria novo attempt_id e reutiliza operation_id somente para a mesma intenção, destino, recurso e fingerprint compatível. Mudança material gera nova operation_id ou conflito.
1. Ciclo sucessor não reativa operations antigas automaticamente; reuso exige decisão explícita, policy e proveniência.
1. IDs são não reutilizáveis no respectivo namespace. Ordinais de cycle por task, attempt por cycle e dispatch por operation devem ser únicos.
1. Constraints precisam ser impostas pela autoridade de persistência, não apenas pela aplicação. Não se afirma que estejam implementadas.
# 3. Máquinas de estado separadas — AUD5-01/AUD5-05

Cada dimensão possui máquina própria. Toda transição deve identificar estado anterior/novo, evento, ator, guard conditions, autorização/policy, timestamp, evidência e versão do contrato. Nenhuma dimensão altera outra implicitamente.

## 3.1 Task

Estados candidatos: PROPOSED, AUTHORIZATION_PENDING, READY, IN_PROGRESS, ESCALATED, CANCELLED.

Transições candidatas:

- criação → PROPOSED;
- PROPOSED → AUTHORIZATION_PENDING | READY | CANCELLED;
- AUTHORIZATION_PENDING → READY | ESCALATED | CANCELLED;
- READY → IN_PROGRESS após abertura válida de cycle e início de attempt;
- IN_PROGRESS → READY após fechamento de cycle sem conclusão global, se restante puder ser retomado;
- IN_PROGRESS → ESCALATED por impedimento que exige decisão;
- ESCALATED → READY | CANCELLED após decisão autorizada.
A harmonização com estados institucionais OPS (incluindo concluído/arquivado) permanece pendente. Nenhuma transição para READY/IN_PROGRESS sem identidade, escopo, permissão e aprovações válidas.

## 3.2 Cycle

Estados: OPEN, CLOSED.

- criação válida → OPEN;
- OPEN → CLOSED somente com closure_disposition, motivo, ator, timestamp, acceptance criteria, policy refs e evidências exigidas;
- CLOSED é terminal e imutável;
- reabertura cria novo cycle_id com predecessor_cycle_id; o ciclo anterior permanece CLOSED.
## 3.3 Attempt

Estados: NOT_STARTED, RUNNING, SUCCEEDED, PARTIAL, FAILED, BLOCKED, CANCELLED, UNKNOWN.

- NOT_STARTED → RUNNING | BLOCKED | CANCELLED;
- RUNNING → SUCCEEDED | PARTIAL | FAILED | BLOCKED | CANCELLED | UNKNOWN;
- estados terminais não voltam a RUNNING; retry é novo attempt_id;
- UNKNOWN exige reconciliação por operation; não se reescreve o resultado histórico da tentativa;
- FAILED não prova ausência de efeito e não autoriza retry automaticamente;
- “tentativa final” não é estado: o resultado aceito do cycle deriva de conjunto explícito de attempts/operations e acceptance criteria.
## 3.4 Verification

Estados: NOT_REQUIRED, PENDING, VERIFIED, FAILED, STALE.
VERIFIED exige acceptance_criteria_ref, policy_id/version, conjunto de attempts/operations/effects, evidence_refs, verifier_ref e timestamp. NOT_REQUIRED exige policy/approval ref e motivo; não é default por ausência de configuração. Mudança relevante invalida evidência e pode tornar estado STALE.

## 3.5 Closure e invariantes cruzadas

Disposições candidatas: COMPLETED, ACCEPTED_PARTIAL, REMAINING_WORK_TRANSFERRED, ABANDONED_WITH_AUTHORIZATION, BLOCKED_CLOSED, FAILED_CLOSED, CANCELLED_CLOSED.

- Cycle CLOSED exige exatamente uma disposição.
- COMPLETED exige todas as operations requeridas com outcome confirmado e verification VERIFIED ou NOT_REQUIRED justificado.
- ACCEPTED_PARTIAL identifica operations/effects aceitos e remanescente, owner e destino.
- REMAINING_WORK_TRANSFERRED exige transferência confirmada e referência de destino.
- ABANDONED_WITH_AUTHORIZATION exige autorização explícita e escopo.
- BLOCKED_CLOSED exige impedimento, owner e condição de reabertura.
- FAILED_CLOSED não pode converter UNKNOWN em ausência de efeito; risco residual deve ser explicitado e aceito pelo owner.
- CANCELLED_CLOSED exige decisão autorizada e reconciliação de operações já despachadas.
- attempt SUCCEEDED não implica cycle COMPLETED; operation CONFIRMED_COMMITTED não implica verificação de negócio.
- task IN_PROGRESS requer cycle OPEN; attempt RUNNING requer cycle OPEN e task IN_PROGRESS.
- cycle CLOSED proíbe novas attempts nesse ciclo.
- COMPLETED com operation OUTCOME_UNKNOWN é inválido.
- task CANCELLED com cycle OPEN é inválido no perfil padrão; requer protocolo explícito de cancelamento/fechamento.
- combinações não enumeradas falham fechadas e vão para revisão.
A matriz acima é inicial, não exaustiva. Ratificação exige matriz completa de combinações/transições e fixtures.

# 4. Operation & Effect — AUD5-02/AUD5-04/AUD5-05

## 4.1 Dimensões separadas

Não condensar fluxo, resultado e reconciliação num único enum:

- dispatch_state: NOT_CREATED, READY, ENQUEUED, CLAIMED, SENT, ACKNOWLEDGED, DELIVERY_UNKNOWN, CANCELLED.
- effect_outcome: NOT_KNOWN, CONFIRMED_COMMITTED, CONFIRMED_NO_EFFECT, PARTIAL_EFFECT, CONFLICTING_EVIDENCE.
- reconciliation_state: NOT_REQUIRED, PENDING, IN_PROGRESS, RESOLVED, INCONCLUSIVE, MANUAL_REVIEW.
- conflict_state: NONE, IDEMPOTENCY_KEY_REUSE, FINGERPRINT_MISMATCH, DESTINATION_CONFLICT, DUPLICATE_EFFECT_SUSPECTED.
- eventual operation_status de apresentação é derivado, nunca autoridade concorrente.
Transições candidatas: dispatch segue NOT_CREATED→READY→ENQUEUED→CLAIMED→SENT→ACKNOWLEDGED, com caminhos alternativos para DELIVERY_UNKNOWN/CANCELLED conforme evidência. effect_outcome sai de NOT_KNOWN para resultado confirmado; resultados confirmados não são sobrescritos silenciosamente. Reconciliação segue PENDING→IN_PROGRESS→RESOLVED ou INCONCLUSIVE→MANUAL_REVIEW. Conflitos exigem revisão.

## 4.2 Vínculo com attempts

Cada attempt declara operation_ids. Primeiro despacho vincula dispatch_id, attempt_id e operation_id. Nova attempt pode reavaliar a mesma operation somente após CONFIRMED_NO_EFFECT e autorização de retry, ou quando destino idempotente comprovadamente aceita repetição segura. CONFIRMED_COMMITTED não é despachada novamente por retry de attempt. OUTCOME_UNKNOWN bloqueia repetição potencialmente duplicada. PARTIAL_EFFECT exige reconciliação; compensação é outra operation_id com autorização própria. Agregação de resultado da attempt e dependências entre operations exigem ratificação.

# 5. Durabilidade e recuperação crash-safe — AUD5-02

## 5.1 Garantias

Não prometer exactly-once. Garantia efetiva é por destino/operação: deduplicação/at-most-one dispatch sob autoridade transacional e fencing adequados, e/ou entrega at-least-once com chave idempotente aplicada pelo destino, mais reconciliação antes de repetir resultado incerto. Sem cooperação do destino, não há retry automático após despacho incerto.

## 5.2 Arquitetura candidata: transactional outbox

Proposta preferencial para avaliação, NÃO ratificada: gravar em uma única transação local operation intent, idempotency record, vínculo com attempt, dispatch intent e mensagem outbox. Worker entrega mensagem durável; destino deve deduplicar por chave estável ou oferecer consulta autoritativa. Outbox assegura atomicidade local entre estado e intenção de despacho, mas não torna atômico o efeito remoto e não fornece exactly-once sozinha.

CTO deve ratificar ADR com banco/isolamento, fronteira transacional, particionamento, worker, lease/fencing, retry, poison messages e garantias. Se stack não suportar transação conjunta, propor alternativa e demonstrar equivalência. Nenhuma tecnologia está escolhida.

## 5.3 Transação local candidata

Uma única transação deve incluir: validação/criação de operation_id e fingerprint; reserva única da idempotency_key; vínculo task/cycle/attempt; dispatch_id em READY/ENQUEUED; inserção outbox; evento append-only ou publicação transacional posterior garantida. Ou todos os registros são confirmados, ou nenhum. Worker não chama destino com base em estado parcial. Commit ambíguo deve ser reconciliado por chave/registro, nunca recriado por suposição.

## 5.4 Worker, lease e fencing

Claim outbox deve ser atômico e produzir worker_ref, lease_expiry e claim_generation/fencing_token. Updates exigem token vigente; worker obsoleto não altera dispatch. Lease expiry não prova que worker parou ou que destino não recebeu chamada. Em SENT/DELIVERY_UNKNOWN, novo worker reconcilia destino antes de retransmitir, salvo deduplicação nativa comprovada. Fencing protege estado local, não cancela efeito remoto. Tempos, relógio, quorum e mecanismo dependem do stack/CTO.

## 5.5 DestinationContract

Cada destino deve declarar owner, suporte/escopo de idempotency key, resposta para chave igual/fingerprint igual e divergente, consulta/readback autoritativo, modelo de consistência, janela de visibilidade, prova de efeito e de ausência, retenção de deduplicação, rate limits, estados ambíguos e procedimento manual. Compensação é operação separada.

Para consistência eventual, readback negativo isolado não prova ausência. Janela, leituras e autoridade devem ser documentadas pelo owner. Sem critério suficiente, resultado permanece INCONCLUSIVE/MANUAL_REVIEW.

## 5.6 Classificação de resultados

- CONFIRMED_COMMITTED: resposta/readback autoritativo com referência do efeito.
- CONFIRMED_NO_EFFECT: evidência positiva de fonte autorizada de que não houve efeito no escopo/janela.
- PARTIAL_EFFECT: apenas parte do efeito foi confirmada.
- OUTCOME_UNKNOWN: evidência insuficiente.
- CONFLICTING_EVIDENCE: fontes discordam; bloquear retry e escalar.
Timeout, reset, encerramento de processo, HTTP 5xx, ausência temporária em readback ou lease expirado nunca são, isoladamente, prova de CONFIRMED_NO_EFFECT.

## 5.7 Crash recovery

1. Recuperar operations/outbox da autoridade local preservando IDs.
1. READY/ENQUEUED sem claim podem ser claimadas.
1. CLAIMED com lease expirado invalida geração antiga e investiga possível envio.
1. SENT/DELIVERY_UNKNOWN não retransmite antes de reconciliação ou deduplicação nativa comprovada.
1. Consultar destino segundo DestinationContract e guardar readback/evidence.
1. Inconclusivo permanece bloqueado e escala para MANUAL_REVIEW.
1. Só CONFIRMED_NO_EFFECT com policy permite novo dispatch_id/attempt linkado à mesma operation_id.
1. CONFIRMED_COMMITTED impede repetição daquela operação.
1. Perda do registro local exige reconstrução por evidência autoritativa; sem ela, bloquear.
1. Registrar decisão, ator, fencing generation, evidência, transição e versão do protocolo.
## 5.8 Destino sem cooperação

Sem chave idempotente, consulta confiável ou prova de ausência, bloquear despacho automático de risco material ou exigir procedimento manual com autorização explícita. Não declarar recuperação automática segura.

# 6. Retenção, replay e fingerprint — AUD5-06

Escopo de unicidade da chave (namespace, destination, principal/action class, resource) permanece decisão de owners. Fingerprint versionado cobre destino, recurso, ação, target_scope e payload semântico. Chave igual com fingerprint divergente gera CONFLICT.

Owners definem retenção por risco, janela máxima de replay, tombstone, expiração, arquivo, privacidade e restauração de backup. Até decisão, não permitir reutilização de chave expirada em operação de risco sem consulta a histórico/tombstone. Nenhum prazo é inventado.

# 7. Eventos e observabilidade — AUD5-07

Catálogo candidato a reconciliar com P0/TECH:
task.created/state_changed/escalated/cancelled; cycle.opened/closed/successor_created; attempt.created/started/terminal; operation.created/reserved/conflict; dispatch.enqueued/claimed/sent/acknowledged/delivery_unknown; outbox.recovered; worker.lease_expired/fencing_rejected; destination.readback_requested/readback_observed; operation.effect_confirmed/no_effect_confirmed/partial_effect/outcome_unknown; reconciliation.started/resolved/inconclusive/manual_review; verification.started/completed/stale; closure.disposition_recorded.

Nomes são candidatos, não catálogo aprovado. Matriz final precisa produtor, semântica command/decision/transition/fact, payload/version, entidades correlacionadas, classificação, evidence refs e consumidores. Não declarar cobertura completa sem inventário.

# 8. Verificação, escalonamento e compatibilidade — AUD5-08/09/10

Fechamento referencia acceptance_criteria_ref, policy_id/version, attempt_ids, operation_ids, effect_ids, evidence_refs, verifier_ref e decisão de dispensa. Mudança material pode tornar verificação STALE.

Escalonamento exige escalation_id, fila/owner, motivo, risco, entidades afetadas, SLA se definido, decisões permitidas, segregação de funções, evidências e condição de retorno. MANUAL_REVIEW não é sucesso nem autorização de retry.

Matriz de compatibilidade: producer × consumer × contract_version × field/event_type × adapter × compatibility mode. Incluir TECH v0.1, OPS v0.1, IEE-P0-PACK v0.1 e consumidores encontrados. sequence legado permanece alias conforme v0.2.4; trace_sequence continua candidato canônico com AUD4-01 aberto. Downgrade que perca lineage, approval, classification ou evidence é bloqueado ou proibido.

# 9. Disposição AUDIT-005

- AUD5-01: PARCIAL — máquinas separadas e guardas iniciais; matriz completa/ratificação pendentes.
- AUD5-02: PARCIAL — transactional outbox proposto, não ratificado; contratos de destino, garantias e testes pendentes.
- AUD5-03: PARCIAL — cardinalidades/exclusões candidatas; constraints persistidas pendentes.
- AUD5-04: PARCIAL — relação task/cycle/attempt/operation/effect; agregação pendente.
- AUD5-05: PARCIAL — dimensões separadas; matrizes completas pendentes.
- AUD5-06: ABERTO — retenção/tombstone aguardam owners.
- AUD5-07: PARCIAL — catálogo inicial; reconciliação P0/TECH pendente.
- AUD5-08: PARCIAL — referências propostas; policy/fixtures pendentes.
- AUD5-09: PARCIAL — estrutura proposta; owner/SLA/autoridade pendentes.
- AUD5-10: ABERTO — matriz producer/consumer ainda não levantada.
AUD4-01/02/04/05/07/08/09/10 permanecem ABERTOS. AUD4-03 e AUD4-06 não são considerados encerrados.
# 10. Owners e decisões necessárias

Nenhuma ratificação é presumida.

# 11. Gates e limites

1. Revisão das máquinas por OPS/CTO/Orquestrador.
1. Ratificação do modelo operation/effect e concorrência.
1. ADR CTO para outbox ou alternativa.
1. DestinationContracts para idempotência, consistência, readback e prova de ausência.
1. Ratificação de retenção, classificação, approval e compatibilidade.
1. Auditoria independente v0.2.6.
1. JSON Schema candidato/local somente após gates e autorização separada.
1. Fixtures/testes unitários, concorrência, crash, recuperação e integração exigem autorização própria.
1. Persistência, migração, runtime, enforcement, deploy e produção exigem decisões/autorizações distintas.
# 12. Estado de execução

- v0.2.6-draft: PROPOSTA DOCUMENTAL.
- AUD5-01..05, AUD5-07..09: PARCIAIS conforme seção 9; nenhum encerrado.
- AUD5-06 e AUD5-10: ABERTOS.
- AUD4-01/02/04/05/07/08/09/10: ABERTOS.
- Ratificações CTO/OPS/Orquestrador/Segurança/owners: PENDENTES.
- ADR durabilidade: NÃO RATIFICADO.
- Inventário producer/consumer/eventos: PENDENTE.
- JSON Schema: NÃO CRIADO; BLOQUEADO.
- Fixtures/testes: NÃO EXECUTADOS.
- Runtime/integração/persistência/migração/enforcement/deploy/produção: NÃO EXECUTADOS / NÃO AUTORIZADOS.
Conclusão: V0_2_6_DRAFT_PREPARED / AUD5_01_PARTIAL / AUD5_02_PARTIAL / OWNER_RATIFICATIONS_PENDING / SCHEMA_BLOCKED.

# 13. Proveniência

- AIO-TECH-AUDIT-005: AIO-TECH-AUDIT-005 — Auditoria Independente da v0.2.5
- AIO-TECH-CONTRACT-001 v0.2.5-draft: AIO-TECH-CONTRACT-001 — Reconciliação v0.2.5-draft
- AIO-TECH-AUDIT-004: AIO-TECH-AUDIT-004 — Auditoria Independente da v0.2.4
- AIO-TECH-CONTRACT-001 v0.2.4-draft: AIO-TECH-CONTRACT-001 — Reconciliação v0.2.4-draft
- TECH v0.1: AIO-TECH-CONTRACT-001 — Contratos Compartilhados e Especificações Técnicas v0.1
- OPS v0.1: AIO-OPS-CONTRACT-001 — Contratos Operacionais Integrados v0.1 (Rascunho)
- IEE-P0-PACK v0.1: AIO-IEE-P0-PACK-001 — Contratos, Evidence Graph e Deduplicação v0.1
Nova página; nenhuma fonte anterior foi editada ou substituída.

> 🗄️ **SUPERADO — NS-1.2**
Substituído por `AIO-TECH-CONTRACT-001 — Reconciliação v0.2.9-draft`
Estado: histórico. Mantido como evidência; não é a versão válida.
Marcado em 2026-11-07.


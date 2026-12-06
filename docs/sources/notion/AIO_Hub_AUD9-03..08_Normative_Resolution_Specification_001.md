# AIO Hub — AUD9-03..08 Normative Resolution Specification 001

**Identificador:** AIO-HUB-AUD9-03-08-SPEC-001
**Versão:** 1.0
**Estado:** DOCUMENTARY DESIGN / DRAFT FOR CEO RATIFICATION
**Projeto:** AIO Hub
**Autoridade:** CEO
**Implementação:** NOT IMPLEMENTED
**Testes em infraestrutura durável:** NOT RUN
**Revisão independente:** NOT PERFORMED — função não instanciada

# 1. Objetivo e limites

Este documento transforma AUD9-03 a AUD9-08 em requisitos normativos e critérios de aceite. Não seleciona banco, provedor, região, fila ou arquitetura de produção. Não cria contratos de destino reais. Não encerra AUD9-01/AUD9-02 e não autoriza produção.

Termos MUST/MUST NOT são requisitos obrigatórios para implementação conforme. UNKNOWN nunca é convertido em falso, zero ou sucesso. NOT RUN significa que não há execução comprovada.

# 2. AUD9-03 — Identidade, canonicalização e retenção

## 2.1 Identificadores separados

Manter IDs imutáveis separados para tenant_id, project_id, workflow_id, task_id, cycle_id, attempt_id, operation_id, dispatch_id, destination_id, operation_type, idempotency_key, reservation_scope_id, fencing_token, event_id, trace_id, evidence_id e contract_version.

Retry cria novo attempt_id, mas preserva operation_id e idempotency_key quando representa a mesma intenção. Intenção materialmente diferente exige novo operation_id e nova idempotency_key.

## 2.2 Escopo de unicidade

A chave idempotente é única em (tenant_id, destination_id, operation_type, idempotency_key). Armazenar também digest da intenção canônica, usando serialização versionada. Definir ordenação de campos, normalização Unicode, decimais, null versus ausente, arrays, timestamps/timezones e referências de arquivos.

Mesma chave + mesmo digest retorna a operação existente. Mesma chave + digest diferente é conflito bloqueante e auditado. Não gerar nova chave automaticamente para contornar conflito.

## 2.3 Fencing e retenção

Reserva é única por (tenant_id, destination_id, operation_type, reservation_scope_id). Token de fencing é estritamente crescente, não reutilizável após failover/restore e validado no ponto do efeito. Se monotonicidade não puder ser provada após recuperação, quarentenar o escopo e bloquear dispatch.

Manter chaves/tombstones pelo maior prazo entre deduplicação do destino, retry/reconciliação, retenção de fila, auditoria/legal e replay de backup. Sem horizonte limitado do destino, tombstone local durável ou operação MANUAL_ONLY. Expiração não permite reutilização.

**Aceite:** constraints concorrentes; deduplicação same-key/same-intent; conflito same-key/different-intent; identidade estável entre tentativas; não reutilização após restore; testes de canonicalização e hash/versionamento.

Estado: SPECIFIED / NOT IMPLEMENTED / NOT TESTED.

# 3. AUD9-04 — Retry, reconciliação e compensação

Timeout, erro HTTP, crash, lease expirado ou ausência em consulta incompleta não provam ausência de efeito.

Compensação é nova operação, com compensates_operation_id, tipo, destino, precondições, reversibilidade, owner, approval_ref, idempotency_key, fencing, evidência e readback próprios. Não apagar histórico. Compensação automática só se contrato declarar segura, reversível, idempotente, testada e permitida.

Cada contrato define max_attempts, backoff/jitter, horizonte total, agenda de readback e stop conditions. Exaustão leva a RECONCILIATION_REQUIRED ou MANUAL_INTERVENTION_REQUIRED, nunca a READY silenciosamente.

**Aceite:** testes table-driven para todos os outcomes; unknown/partial não disparam efeito; CONFIRMED_NO_EFFECT exige proof object; compensação separada; esgotamento gera escalonamento.

Estado: SPECIFIED / NOT IMPLEMENTED / NOT TESTED.

# 4. AUD9-05 — Máquina de estados determinística

Separar estados de Task, Cycle, Attempt, Operation, Reservation, Dispatch, Effect, Verification, Reconciliation e Compensation. Não usar um status genérico para entidades diferentes.

Estados de operação: DRAFT, VALIDATED, AWAITING_APPROVAL, APPROVED, RESERVED, READY_TO_DISPATCH, DISPATCHING, OUTCOME_UNKNOWN, RECONCILIATION_REQUIRED, CONFIRMED_COMMITTED, CONFIRMED_NO_EFFECT, PARTIAL_EFFECT, CONFLICTING_EVIDENCE, COMPENSATION_REQUIRED, COMPENSATING, COMPENSATED, MANUAL_INTERVENTION_REQUIRED, BLOCKED, CANCELLED e CLOSED.

Transições são guardadas:

- DRAFT → VALIDATED: schema, escopo, destino, digest e política aprovados.
- VALIDATED → AWAITING_APPROVAL: política exige aprovação.
- AWAITING_APPROVAL → APPROVED: aprovação atribuída, vigente, escopo e digest correspondentes.
- APPROVED → RESERVED: aquisição atômica e fence novo.
- RESERVED → READY_TO_DISPATCH: contrato, identidade, permissões, aprovação e capacidade válidos.
- READY_TO_DISPATCH → DISPATCHING: outbox/dispatch durável e fence validado no limite.
- DISPATCHING → CONFIRMED_COMMITTED: readback positivo autoritativo.
- DISPATCHING → OUTCOME_UNKNOWN: timeout, resposta perdida ou crash após possível envio.
- OUTCOME_UNKNOWN → RECONCILIATION_REQUIRED: reconciliação obrigatória, sem retry de efeito.
- RECONCILIATION_REQUIRED → outcome final: somente evidência contratual válida.
- PARTIAL_EFFECT → COMPENSATION_REQUIRED ou MANUAL_INTERVENTION_REQUIRED.
- BLOCKED só retorna após causa corrigida e revalidação integral.
Invariantes: STARTING/RESERVED não autorizam efeito; sem aprovação/contrato/permissão/fence não há dispatch; stale fence é rejeitado no destino; partição/incerteza falha fechado; transições são eventos append-only; CAS/versionamento impede gravação obsoleta.

**Aceite:** testes model-based, transições ilegais rejeitadas, replay determinístico, concorrência e state_version atômica.

Estado: SPECIFIED / NOT IMPLEMENTED / NOT TESTED.

# 5. AUD9-06 — Testes e oráculos

Camadas: testes puros de modelo; banco/transação/outbox; workers/filas; adapters/destinos; fault injection; segurança; end-to-end em ambiente não produtivo autorizado.

Preservar AC-01..AC-22 do harness P0 e adicionar:

- AC-23: mesma chave e intenção canônica igual deduplica entre retries.
- AC-24: mesma chave e intenção diferente é rejeitada.
- AC-25: tombstone impede reutilização após expiração/restore.
- AC-26: crash no commit de outbox não perde dispatch autorizado.
- AC-27: aprovação expirada ou revogada bloqueia dispatch.
- AC-28: mudança de contrato durante operação em curso é tratada deterministicamente.
- AC-29: paginação, tombstones e janela de visibilidade impedem falso CONFIRMED_NO_EFFECT.
- AC-30: efeito parcial não permite retry integral.
- AC-31: compensação separada, aprovada e lida de volta.
- AC-32: evidência de operação/tentativa/contrato divergente é rejeitada.
- AC-33: retenção não remove chave durante horizonte de replay.
- AC-34: duplicidade e ordenação fora de ordem não corrompem eventos.
Cada run registra run_id, timestamp, actor, ambiente, branch, commit SHA, engine/version, migration hash, adapter hash, contract version, fixtures, scenario ID, assertions, logs, readback, SHA-256, referência imutável e reviewer real quando existir. Hash não prova autenticidade; autodeclaração não prova independência.

Release: todos os cenários mandatórios PASS no ambiente alvo; nenhum INCONCLUSIVE/NOT_RUN; evidências recuperáveis e vinculadas ao commit; nenhum P0/alto aberto no escopo; CI reproduzível no commit exato.

Estado: TEST PLAN SPECIFIED / DURABLE TARGET TESTS NOT RUN.

# 6. AUD9-07 — Risco e modo de execução

Classificar cada operação por reversibilidade, criticidade, impacto externo, sensibilidade dos dados, idempotência/dedup, fencing, blast radius, qualidade de evidência/readback e privilégio.

Classes:

- E0 OBSERVE: somente leitura.
- E1 INTERNAL_REVERSIBLE: alteração interna reversível, auditada.
- E2 EXTERNAL_BOUNDED: mutação externa limitada, idempotência/readback verificados e aprovação explícita.
- E3 HIGH_IMPACT: financeiro, legal, pessoal, cliente, público, bulk, irreversível ou privilegiado; aprovação CEO e controles adicionais.
- E4 MANUAL_ONLY: destino sem fencing/dedup/readback provados ou ambiguidade não resolvível com segurança.
UNKNOWN eleva o risco; não assume baixo. Sem contrato/owner/identidade/readback, classificar E4 e bloquear dispatch automático. Financeiro/irreversível é E3 no mínimo. A classificação é por operação, não por conector.

**Aceite:** cada operation_type tem classe e rationale; policy engine nega dimensões UNKNOWN; E3 exige aprovação delimitada; E4 não pode ser executada por automação.

Estado: POLICY SPECIFIED / ENGINE NOT IMPLEMENTED.

# 7. AUD9-08 — Eventos, observabilidade, retenção e replay

Envelope obrigatório: event_id, event_type, schema_version, occurred_at/recorded_at UTC, tenant/project/workflow/task, cycle/attempt/operation/dispatch quando aplicável, trace_id, causation_id, actor/service identity, destination/operation/contract version, prior/new state, state_version, approval_ref, policy_version, reservation_scope, fencing_token, evidence_refs, payload_digest, outcome/error class, data classification e redaction profile.

Não colocar segredos/tokens/dados pessoais em eventos gerais. Eventos append-only e ingestão idempotente por event_id. Ordem causal por state_version/sequence e causation_id; timestamp de relógio sozinho não prova causalidade.

Replay deve separar: rebuild de projeção read-only; replay de teste em fixture isolada; replay de efeito externo, proibido por padrão. Rebuild não chama adapters. Efeito exige nova aprovação, nova identidade, contrato vigente, permissões e fence.

Telemetria: fila e idade; contenção de reserva; lease e fencing rejects; stale workers; dispatch allow/deny; outbox lag; outcomes unknown; idade de reconciliação; latência/janela de readback; conflitos idempotentes; denials de policy/approval; lag/gaps/replay; fila de intervenção manual.

**Aceite:** eventos duplicados/out-of-order não corrompem projeções; replay não chama adapters; gaps/digest mismatch criam incidentes; logs redigem dados sensíveis; restore preserva cronologia sem efeitos.

Estado: EVENT DESIGN SPECIFIED / RUNTIME NOT IMPLEMENTED.

# 8. Dependências cruzadas e encerramento

- AUD9-03 sustenta idempotência, reserva e replay.
- AUD9-04 depende de contratos AUD9-02 e estados AUD9-05.
- AUD9-05 depende da autoridade/fencing AUD9-01 e outcomes AUD9-02.
- AUD9-06 valida os demais; não prova runtime sem infraestrutura alvo.
- AUD9-07 alimenta gates de execução.
- AUD9-08 fornece proveniência operacional.
Cada finding só fecha após especificação ratificada, implementação controlada, testes nos componentes reais, evidência recuperável vinculada a commit/config/contract, revisão independente quando houver revisor real e aceitação do risco residual pelo CEO.

# 9. Estado por finding

## 10. Decisões ainda necessárias

1. Ratificação desta especificação ou ajustes.
1. Escolha do primeiro destino/operação real do AIO Hub.
1. Teto orçamentário e autorização ou não para avaliação/provisionamento pago.
1. Escolha de banco/engine/provider/região após comparação técnica.
1. Classes de execução automatizáveis na primeira versão.
1. Retenção, RPO/RTO após análise de impacto.
## 11. Proveniência

- Auditoria AIO-TECH-AUDIT-009.
- ADR-001 CTO Review Package v0.2.
- Destination Contract Registry v0.1.
- Código experimental P0 em branch isolada.
- GitHub: AUD9-03-08-resolution-specification-001.md.
Este documento é um complemento versionado; não sobrescreve auditorias, contratos ou snapshots históricos.

## CEO-DEC-2026-11-22-UAA-PANEL-001 — Aprovação documental AUD9-03..08 — 2026-11-22

O CEO aprovou AIO-HUB-AUD9-03-08-SPEC-001 v1.0 como **baseline documental de requisitos**. AUD9-03..08 permanecem OPEN (HIGH/MEDIUM conforme finding), SPECIFIED / NOT IMPLEMENTED / NOT TESTED em infraestrutura durável. REC-01..REC-09 permanecem decisões aprovadas, não implementação nem fechamento automático; REC-03/07/08 seguem como entregáveis documentais, sem ratificação técnica implementada/testada. AUD9-01/02 permanecem FECHADOS COM CONDIÇÃO: MANUAL_ONLY e escopo zero; reabrir antes de automação ou destino real.

**Não autorizado:** schema freeze, código, runtime, grants, integração, testes duráveis, QA independente, gasto, deployment, produção ou sincronização externa.

**Estados:** APPROVED = baseline documental de requisitos; IMPLEMENTED = adendo de decisão; TESTED = não; VERIFIED = readback textual; SYNCED = não.


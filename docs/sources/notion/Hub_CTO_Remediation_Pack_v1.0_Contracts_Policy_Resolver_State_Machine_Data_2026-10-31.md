# Hub — CTO Remediation Pack v1.0 — Contracts, Policy, Resolver, State Machine & Data — 2026-10-31

**Identificador:** HUB-CTO-REMEDIATION-PACK-001
**Versão:** 1.0 — especificação corretiva documental
**Data:** 2026-10-31
**Projeto:** AIO Digital Office / Hub
**Autoridade:** CEO — delegação expressa para atividades técnicas da função CTO
**Executor:** ChatGPT — executor técnico delegado, análise e especificação documental
**Base:** HUB-CTO-REVIEW-PACK-001 v1.0 + HUB-CTO-DELEGATED-TECH-REVIEW-001 v1.0
**Estado:** DOCUMENTED — PROPOSED BASELINE / NOT IMPLEMENTED / NOT TESTED
**Objetivo:** resolver lacunas documentais G1-02, G1-03, G1-04, G1-08, G1-11, G1-12, G1-14 e G1-15.

# 1. Escopo e regras

Este pacote complementa os documentos anteriores sem sobrescrever originais, alterar decisões ratificadas ou selecionar tecnologia. Define contratos lógicos, estados, políticas, algoritmos, dados e métricas em nível independente de provider.

Não cria runtime, schemas físicos, migrations, credenciais, filas, serviços ou integrações. Os contratos abaixo são uma baseline normativa proposta para revisão executiva/técnica posterior. Antes de congelamento, devem ser reconciliados com os artefatos oficiais completos do Hub.

# 2. Capability Contract — G1-02

## 2.1 Envelope canônico da requisição

Cada solicitação de capacidade deve conter:

Regras: campos desconhecidos não podem ser ignorados silenciosamente; schema incompatível resulta em rejeição; IDs não podem ser reciclados; referência a aprovação deve apontar para aprovação específica, vigente e escopada.

## 2.2 Capability Manifest

Cada capacidade registrada deve publicar:

- capability_id, display_name, owner, lifecycle_state;
- contract_version e supported_schema_versions;
- actions e input/output schema references;
- effect_class e data_classification_allowed;
- identity requirements e permission scopes;
- destination_contract_id/version quando houver efeito;
- idempotency semantics;
- timeout/resource limits e cost model;
- retry policy e failure taxonomy;
- observability/evidence requirements;
- compatibility/deprecation policy;
- jurisdictions and data residency constraints;
- test/conformance status e last_verified_at.
Lifecycle: DRAFT → REVIEW → APPROVED → ACTIVE → DEPRECATED → DISABLED. Apenas ACTIVE e aprovado pode ser elegível; aprovação não elimina policy check por requisição.

## 2.3 Resposta canônica

Response contém request_id, execution_id, attempt_id, contract_version, execution_state, dispatch_state, effect_state, evidence_state, result_ref, error_code, retry_disposition, timestamps e trace_ref.

Nunca condensar execução, efeito e evidência num único booleano success. Resultado ausente ou incerto deve ser UNKNOWN/INCONCLUSIVE, não sucesso.

## 2.4 Compatibilidade

- PATCH: correção compatível, sem alterar semântica.
- MINOR: campos opcionais/comportamento compatível documentado.
- MAJOR: breaking change, nova versão e migração explícita.
- Remoção de campo/ação exige deprecation window e consumidores inventariados.
- Não permitir downgrade automático em efeito externo.
- Contract hash/version é fixado na criação da operação e registrado na evidência.
# 3. Policy Engine — G1-03

## 3.1 Ordem determinística de avaliação

1. Validar identidade/autenticidade do actor e workload.
1. Validar estado do projeto, capacidade e versão do contrato.
1. Validar classificação, finalidade, jurisdição e escopo de dados.
1. Aplicar bloqueios absolutos e listas de proibição.
1. Validar permissão mínima e escopo da ação.
1. Validar risco/efeito e exigência de aprovação.
1. Validar approval_ref: identidade do aprovador, escopo, versão, validade, limite, finalidade e não revogação.
1. Validar DestinationContract, idempotência, fencing e readback quando houver efeito.
1. Validar limites de custo, volume, tempo e recursos.
1. Emitir decisão imutável vinculada a policy_version e contract_version.
## 3.2 Precedência

DENY absoluto > restrição legal/privacidade > revogação > política de projeto > policy de capacidade > grant específico > permissões de conveniência.

Conflito entre regras de mesmo nível sem precedência definida = DENY/INDETERMINATE. Ausência de regra aplicável nunca é ALLOW implícito.

## 3.3 Decision object

decision_id, request_id, decision, policy_version, evaluated_at, expires_at, matched_rule_ids, deny_reasons, required_approvals, granted_scopes, constraints_digest, approver_ref, evidence_ref.

Decisões possíveis: ALLOW, DENY, REQUIRE_APPROVAL, DEFER, INDETERMINATE. Apenas ALLOW com grant válido autoriza a etapa indicada, nunca outras etapas subsequentes.

## 3.4 Revogação e expiração

- Revogação tem precedência imediata nas novas autorizações.
- Execuções em andamento seguem política de cancelamento por effect_class; efeito já submetido deve ser reconciliado, não presumido cancelado.
- Approval expirada não é renovada automaticamente.
- Policy version é fixada no evento de decisão; mudança de policy pode exigir reavaliação antes do dispatch.
- Falha do Policy Engine, identity provider ou policy store resulta em fail-closed.
## 3.5 Testes mínimos

ALLOW autorizado; DENY absoluto; falta de aprovação; approval fora de escopo; approval expirada; approval revogada; conflito de regras; identity unavailable; policy store unavailable; cost limit exceeded; destination unsupported; policy version alterada antes do dispatch.

# 4. Resolver — G1-04

## 4.1 Pipeline determinístico

1. Obter candidatos ACTIVE e aprovados.
1. Eliminar candidatos sem capability/action/schema compatível.
1. Eliminar candidatos que falhem policy, identity, jurisdiction, data scope ou DestinationContract.
1. Eliminar candidatos sem evidência de conformance vigente.
1. Calcular score apenas para candidatos elegíveis.
1. Aplicar desempate estável.
1. Verificar se a seleção muda custo, jurisdição, dados, risco ou efeito.
1. Se mudança material não estiver autorizada, retornar REQUIRE_APPROVAL ou NO_SAFE_CANDIDATE.
1. Persistir candidatos considerados, exclusões, score, regra e versão do Resolver.
## 4.2 Ranking

Ranking não pode superar gates de segurança ou autorização. Entre candidatos elegíveis, usar pesos configurados e versionados para:

- qualidade/conformance (25%);
- confiabilidade e frescor da evidência (20%);
- adequação funcional/compatibilidade (20%);
- custo total comparável (15%);
- latência/desempenho (10%);
- portabilidade/reversibilidade (10%).
Pesos são baseline proposta; exigem aprovação antes de produção e não podem ser alterados retroativamente. Métrica desconhecida não recebe score inventado: candidato pode ser marcado INSUFFICIENT_DATA ou comparado apenas em dimensões conhecidas, com penalidade explicitada e sem afirmar equivalência.

## 4.3 Desempate

1. maior score total;
1. maior conformance/evidence freshness;
1. menor risco residual;
1. menor custo comparável;
1. ordem lexicográfica de candidate_id como desempate técnico final.
O desempate final não pode sobrepor restrição material ou decisão reservada.

## 4.4 Fallback

Fallback só ocorre entre candidatos já elegíveis e materialmente equivalentes dentro de limites aprovados. Não trocar silenciosamente destino, região, finalidade, classe de dados, efeito, custo material ou jurisdição. Se nenhum candidato seguro restar: NO_SAFE_CANDIDATE, sem dispatch.

# 5. State Machine integrada — G1-08 / G1-11

## 5.1 Entidades e estados separados

**Execution:** CREATED, VALIDATING, AWAITING_APPROVAL, READY, RESERVED, STARTING, RUNNING, PAUSING, PAUSED, CANCEL_REQUESTED, COMPLETED, FAILED, BLOCKED, EXPIRED.

**Dispatch:** NOT_QUEUED, OUTBOX_PENDING, QUEUED, CLAIMED, SUBMITTED, ACKNOWLEDGED, DELIVERY_UNKNOWN, RETRY_SCHEDULED, DEAD_LETTER, CANCELLED.

**Effect:** NOT_APPLICABLE, NOT_STARTED, IN_PROGRESS, CONFIRMED_COMMITTED, CONFIRMED_NO_EFFECT, PARTIAL_EFFECT, OUTCOME_UNKNOWN, COMPENSATION_REQUIRED, COMPENSATED, CONFLICTING_EVIDENCE.

**Evidence:** NOT_REQUIRED, PENDING, INSUFFICIENT, PARTIAL, SUFFICIENT, CONFLICTING, VERIFIED.

## 5.2 Guardas obrigatórias

- READY exige policy ALLOW vigente, identidade válida, contrato ativo, dados válidos e aprovações exigidas.
- RESERVED exige reserva persistente e fencing token válido.
- STARTING não permite dispatch de efeito.
- Dispatch de efeito exige grant ainda válido, revalidação de policy, reserva/fencing atuais, DestinationContract suportado e idempotency key.
- CONFIRMED_COMMITTED exige confirmação autoritativa do destino e evidência suficiente.
- CONFIRMED_NO_EFFECT exige prova autoritativa de ausência de efeito, não apenas timeout ou erro.
- OUTCOME_UNKNOWN, PARTIAL_EFFECT e CONFLICTING_EVIDENCE bloqueiam retry automático.
- CANCELLED não implica efeito revertido; efeito deve ser reconciliado.
- DEAD_LETTER não equivale a ausência de efeito.
## 5.3 Heartbeat, lease e cancelamento

Heartbeat é observabilidade, não autoridade. Renovação de lease exige owner, reservation_id, fencing token e state_version atuais. Lease expirado não prova que o worker parou. Cancelamento é pedido; o estado final depende de confirmação do worker/destino e reconciliação do efeito.

## 5.4 Retry matrix

Backoff, máximo de tentativas e DLQ devem ser definidos por capability e não podem alterar idempotency_key para a mesma intenção lógica.

# 6. Modelo lógico multi-projeto — G1-12

## 6.1 Entidades canônicas

## 6.2 Isolamento

Toda entidade operacional de projeto deve conter project_id ou referência inequívoca a um escopo global explicitamente autorizado. A camada de autorização deve validar project_id em cada acesso; não confiar apenas no filtro da interface. Cross-project access é DENY por padrão e exige grant específico, finalidade e trilha.

Chaves únicas e idempotência devem incluir escopo de projeto quando a operação for local ao projeto. IDs globais não substituem autorização. Dados globais compartilhados devem ser marcados GLOBAL_SHARED, ter owner e policy próprios e não expor payloads de projeto por herança.

## 6.3 Retenção e exportação

Retenção é definida por classe de dados e obrigação legal; não há prazo presumido neste documento. Export deve preservar IDs, versões, referências, checksums, provenance e relações. Exclusão/anonimização deve registrar tombstone e não apagar silenciosamente evidência legalmente necessária. Regras de retenção precisam de revisão de privacidade/segurança.

# 7. IO Coach Intelligent — métricas e governança — G1-14

IO Coach Intelligent é capacidade transversal de observação, análise e recomendação. Não concede grants, não autoriza despesas, não altera policy e não inicia ações de efeito.

## 7.1 Dicionário mínimo de métricas

## 7.2 Campos de cada MetricDefinition

metric_id, version, name, purpose, numerator, denominator, unit, aggregation_window, source_entities, filters, exclusions, owner, freshness_sla, retention_policy, sensitivity_class, formula_hash, created_at, effective_from.

## 7.3 Regras de integridade

- Métrica sem fonte ou fórmula definida = NOT SCORABLE.
- UNKNOWN não entra no denominador de sucesso sem regra explícita e publicada.
- Alterações de fórmula criam nova versão; histórico não é recalculado silenciosamente.
- Custos devem ser reconciliados com fonte financeira; estimativa não é custo real.
- Valor gerado exige método, baseline, causalidade razoável e evidência; não atribuir receita bruta como valor líquido.
- IO Coach pode recomendar; CEO/CFO/policy autorizam decisões conforme governança.
# 8. Hub/Orchestrator handoff — G1-15

## 8.1 Contrato de handoff

Handoff envelope:

- handoff_id, correlation_id, project_id;
- source_component, target_component;
- task_id, operation_id quando aplicável;
- contract_version e schema_version;
- requested_action, purpose, effect_class;
- policy_decision_ref e approval_ref;
- ownership/claim_ref e fencing_ref quando aplicável;
- deadline, resource_limits, cost_constraints;
- state_snapshot_ref e evidence_refs;
- response_expected_by e escalation_policy.
## 8.2 Responsabilidades

- Hub/control plane: valida contratos, policy, identidade, grants, reservas e trilha.
- Orchestrator: coordena dependências e handoffs apenas quando instanciado e autorizado; não concede permissão por conta própria.
- Worker/adapter: executa a capacidade delimitada; não altera policy nem inventa aprovação.
- Destination boundary: valida fencing/idempotência e aplica o efeito.
- Evidence service: reconcilia e comprova o resultado.
- CEO: decisões estratégicas e riscos reservados.
A função arquitetural Orchestrator pode estar documentada sem existir instância operacional. Nenhuma capacidade de execução é presumida.

## 8.3 Falhas de handoff

Handoff sem ACK não significa falha nem sucesso. Registrar DELIVERY_UNKNOWN; consultar status por handoff_id; não criar novo efeito sem idempotency key e reconciliação. Handoff expirado retorna à fila de reconciliação; não se autoatribui owner alternativo sem policy e fencing.

# 9. Testes de conformidade documental e futura implementação

Estes são casos de teste especificados, NÃO EXECUTADOS. Não constituem evidência de implementação.

# 10. Impacto sobre G1 e ADR

# 11. Próxima sequência autorizada de trabalho documental

1. Revisar consistência entre esta baseline, ARQ-001, ADR-001, Capability Catalog e contratos existentes.
1. Criar matriz de rastreabilidade de requisitos → contrato → estado → evidência → teste.
1. Produzir threat model documental de Adapter Runtime/Credential Boundary.
1. Produzir plano de inventário read-only e workload questionnaire para ADR-01/ADR-08, sem solicitar credenciais ou executar alterações.
1. Manter P0 abertos até ambiente/destino e testes reais autorizados.
**Conclusão:** este pacote resolve documentalmente parte substancial das lacunas de especificação identificadas na revisão delegada. Não fecha G1, não fecha AUD9-01/AUD9-02 e não escolhe tecnologia. Todas as alterações são aditivas, versionadas e preservam os documentos-fonte.


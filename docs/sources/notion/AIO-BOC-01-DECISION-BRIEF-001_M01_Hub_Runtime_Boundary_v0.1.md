# AIO-BOC-01-DECISION-BRIEF-001 — M01 & Hub Runtime Boundary v0.1

**ID:** AIO-BOC-01-DECISION-BRIEF-001
**Version:** 0.1 — Documentary Candidate
**Status:** DRAFT FOR CEO / CTO / SECURITY REVIEW — NOT RATIFIED — NOT IMPLEMENTED
**Source:** AIO-BOUNDARY-DECISION-REGISTER-001 / BOC-01
**Baseline:** AIO-BOUNDARY-OWNERSHIP-CLOSURE-001 v0.1

## 1. Decision to prepare

Define the responsibility boundary between AIO-M01 Hub / Command & Orchestration and the technical Hub Platform Runtime capability for policy enforcement, execution, runtime state and traces.

This brief does not decide vendors, infrastructure, code, physical service separation, spending, contracts, deployment or production authorization.

## 2. Problem statement

M01's official name includes Hub and Command & Orchestration. The BOC-01 conflict is whether institutional catalog/coordination authority is being conflated with technical runtime/policy/execution authority. The name "Hub" does not prove that separate components already exist. Any proposed separation below is logical and must not be mistaken for a verified implementation topology.

Unresolved ambiguity could cause:

- a request to be mistaken for approval;
- a technical policy result to be mistaken for a business decision;
- runtime state to be treated as the business-domain source of truth;
- duplicate or missing security enforcement;
- untraceable responsibility for decisions, execution and records.
## 3. Responsibility model proposed for review

## 4. Alternatives

**A — Logical separation (recommended for evaluation):** M01 owns institutional catalog and coordination; Hub Runtime applies technical policy and controls execution; M06 defines/reviews controls; domain modules retain domain SoRs. This does not require physically separate services.

**B — Integrated Hub platform with explicit internal separation:** one platform/component may host both capabilities if responsibilities, interfaces, permissions, SoRs and logs remain separately testable. Risk: hidden coupling and ambiguous authority.

**C — Return for redesign:** select another model only with RACI, data/SoR map, handoffs, threat/failure model and evidence.

Non-binding recommendation: evaluate A as responsibility model and retain B as valid topology option. Do not decide physical topology in this brief.

## 5. Conceptual authority flow

```plain text
Requester
  -> M01: functional intent / coordination
  -> Human approval register, when required
  -> Hub Runtime: context validation + policy enforcement
       -> DENY / INDETERMINATE: no execution; record reason
       -> ALLOW: invoke domain capability
  -> Domain module: records business outcome in its SoR
  -> Hub Runtime: records technical outcome and traces
  -> M01: correlates workflow without replacing domain SoRs
```

Human approval is not technical ALLOW; technical ALLOW is not business approval; technical success is not independent QA acceptance.

## 6. Candidate logical SoR map — actual systems UNKNOWN

A logical candidate is not proof of a real system. Identify actual instance, owner, mandate, retention, access, export and readback before naming a SoR.

## 7. Candidate RACI — no appointments made

R=Responsible, A=Accountable, C=Consulted, I=Informed. These are candidate roles, not named appointments.

## 8. Missing evidence and dependencies

Required: real component inventory and version; current/target topology; named accountable owners and mandates; SoR per record; interface schemas and handoffs; policy lifecycle; approval register; fail-closed and failure-mode design; independent QA criteria and results.

Current status: NOT LOCATED / UNKNOWN or OPEN. No evidence is inferred from the existence of this brief.

Dependencies: BOC-02, BOC-04, BOC-06, BOC-18, BOC-19; TECH-01/04/09/12; applicable CEO decisions.

## 9. Questions for decision

1. Does CEO ratify the principle that M01 coordinates institutionally but does not replace technical enforcement or domain SoRs?
1. Does CTO ratify logical separation of coordination and runtime regardless of physical topology?
1. Does Security confirm M06 requirements/review and runtime enforcement separation?
1. Who are the named accountable M01 and Runtime owners, with mandates?
1. What real instances are SoRs for catalog, policy, enforcement, approvals and traces?
1. Is A or B selected, or is redesign required?
## 10. Decision fields — intentionally unresolved

- Decision ID:
- Selected alternative: NOT DECIDED
- CEO decision / date / evidence:
- CTO ratification / date / evidence:
- Security review / date / evidence:
- Named M01 owner / mandate:
- Named Runtime owner / mandate:
- SoR inventory / evidence:
- Exceptions and conditions:
- Status: OPEN
- Implementation authorization: NOT GRANTED
## 11. Closure criteria

BOC-01 can close only after a recorded decision by competent authority; explicit non-overlapping responsibilities; named owners and mandates; proven real SoRs; versioned interfaces/handoffs; Security and QA review; critical dependencies resolved or formally excepted; and evidence readback. Approval of this brief does not authorize implementation.

## 12. Preservation

AIO-M01–M14 preserved; no M15. BOC-01 remains CONFLICT / OPEN. BOC-04/06/18/19 remain open. IF-01..17 remain draft/open. Base44 laboratory remains HOLD. No code, integrations, spending, paid services, deployment or production activity performed. This is a new append-only documentary artifact.

## P06-T01 — Pacote individual de preparação: fronteira M01 × Hub Platform Runtime — 2026-11-22

**Estado:** PREPARADO PARA DELIBERAÇÃO — NÃO SELECIONADO — NÃO RATIFICADO — NÃO IMPLEMENTADO.

### 1. Objeto exato

Delimitar a autoridade de M01 — Hub / Command & Orchestration (catálogo funcional, coordenação institucional e correlação de workflows) em relação ao Hub Platform Runtime (validação de contexto técnico, aplicação de políticas ratificadas, enforcement, execução de controles, estado técnico e traces), sem transferir a nenhum deles os registros de negócio dos módulos de domínio.

### 2. Alternativas preservadas

- **A — Separação lógica:** M01 mantém catálogo funcional e coordenação; Hub Runtime aplica policy e controla execução; módulos mantêm seus SoRs. Não exige serviços fisicamente separados. É a recomendação documental do brief, não uma decisão.
- **B — Plataforma integrada com separação interna explícita:** um mesmo ambiente pode hospedar capacidades distintas se responsabilidades, interfaces, permissões, SoRs e logs forem separadamente especificados e testáveis. Não é prova de que isso já exista.
- **C — Redesign:** retornar com RACI, mapa de dados/SoR, handoffs, inventário de componentes e modelo de falhas/ameaças.
### 3. Questões que a deliberação deve separar

1. **Decisão institucional do CEO:** ratificar o princípio de que M01 coordena institucionalmente, mas não substitui enforcement técnico nem os SoRs dos domínios?
1. **Ratificação técnica:** qual alternativa é viável à luz da topologia, componentes, contratos e limitações reais?
1. **Security:** quais controles, exceções e falhas devem ser avaliados de forma independente?
1. **Ownership/SoR:** quais são as instâncias reais, owners e fontes autoritativas para catálogo, policy, enforcement, aprovações e traces?
### 4. Evidência mínima para prontidão técnica

- Inventário real de componentes, versões, ambiente e status.
- Topologia atual e alvo, marcando claramente o que é lógico e o que é físico.
- Contratos e schemas de interfaces/handoffs.
- SoR por classe de registro, com instância, owner, custodian, retenção, acesso, export e readback.
- Lifecycle de policy, aprovações, exceções e revogação.
- Comportamento documentado para DENY/INDETERMINATE, indisponibilidade e falha.
- Critérios de QA e Security review, com titular e mandato quando a independência for exigida.
### 5. Estado de evidência e autoridade

O brief BOC-01 v0.1 documenta as três alternativas e o fluxo conceitual, mas declara instâncias, owners e SoRs reais como UNKNOWN/NOT IDENTIFIED. A matriz de resposta BOC informa que não há alternativa selecionada nem ratificação CTO/Architecture registrada.

O CEO mantém coordenação arquitetural provisória, conforme o modelo de fundador único já aprovado. Isso não preenche a função de CTO técnico certificado, não substitui revisão independente e não prova a topologia atual.

### 6. Campos para decisão futura

- Decisão institucional do CEO: NOT PROVIDED.
- Alternativa: NOT SELECTED.
- Racional e condições: NOT PROVIDED.
- Ratificação técnica CTO/Architecture: NOT PROVIDED.
- Security review independente: NOT PROVIDED.
- Inventário/topologia/contratos/SoRs: INCOMPLETE / UNKNOWN.
- Implementação: NOT AUTHORIZED.
- Testes: NOT AUTHORIZED / NOT EXECUTED.
**Critério de conclusão do pacote:** decisão institucional atribuível e versionada; ratificação técnica com evidências de arquitetura; revisão Security quando aplicável; SoRs e owners comprovados; divergências e exceções explicitadas. A aprovação deste pacote como documento não fecha BOC-01.

## Adendo de disposição CEO — APPROVE_ALTERNATIVE_A — 2026-11-23

**Decisão institucional recebida:** BOC01-CEO-DEC-001 — APPROVE_ALTERNATIVE_A, vinculada exclusivamente a este brief v0.1. A decisão CEO ratifica a direção institucional de separar o mandato funcional de M01 da fronteira técnica de Hub Platform Runtime.

**M01 — mandato funcional ratificado:** Catálogo Funcional e Coordenação de Módulos, conforme CEO-M01-MANDATE-DEC-001 / AIO-W0-P01 ADENDO 22. O rótulo histórico oficial “M01 — Hub — Command & Orchestration” permanece até decisão separada de nomenclatura.

**Direção aprovada:** M01 mantém catálogo funcional e coordenação institucional/documental; Hub Platform Runtime é a fronteira lógica técnica para policy/enforcement, execução, estado técnico e traces; os módulos de domínio mantêm seus próprios SoRs. AIO Hub é capacidade transversal institucional do AIO Digital Office e não deve ser confundido com M01 ou Runtime. Motores operacionais são especializados/substituíveis, com uma única autoridade de scheduling/dispatch por Run.

**O que não foi aprovado:** owner/mandato individual M01 ou Runtime; SoRs físicos; IdP/issuer; policy engine; engine/scheduler específico; schemas/contratos técnicos; topologia física; BOC-01 CTO/Architecture ratification; Security independent review; QA; testes; implementação, integração ou deploy.

**Estado de fechamento:** BOC-01 direção institucional APPROVED; brief continua DRAFT / NOT TECHNICALLY RATIFIED; BOC-01 permanece OPEN até ratificação CTO/Architecture, Security independente, owners/mandatos, SoR evidence, QA evidence e readback. Implementation authorization NONE.

**Fontes:** Untitled; AIO-BOC-DECISION-RESPONSE-REGISTER-001 — Decision Response Capture v0.1; ARQ-001 — Arquitetura Consolidada do AIO Digital Office — v1.0.

**Estados:** APPROVED — direção institucional; DOCUMENTED — adendo; IMPLEMENTED — somente documentação; TESTED — não executado; VERIFIED — readback pendente; SYNCED — não realizado.


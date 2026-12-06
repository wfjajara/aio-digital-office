# AIO-DO-HUB-ADR-002 — Ecosystem Portal, Office and Hub Domain Separation v0.1 — Draft for Technical Review

**ADR ID:** AIO-DO-HUB-ADR-002
**Version:** 0.1 — DRAFT FOR CTO / SECURITY REVIEW
**Date:** 2026-10-31
**Status:** CEO CONCEPTUAL TARGET APPROVED; ADR NOT YET TECHNICALLY RATIFIED
**Parent:** AIO Digital Office & Hub — Separation, Restructuring & Operationalization Master Plan v1.0 — 2026-10-31
**Execution authorization:** AIO Digital Office & Hub — CEO Execution Authorization & Integrated Delivery Register v1.0 — 2026-10-31
**Inventory baseline:** AIO Digital Office & Hub — Phase 1–2 Inventory and Classification Baseline v0.1 — 2026-10-31

# 1. Context

The existing AIO documentation contains historical product boundaries in which “AIO Hub” is described as the central executive experience. Subsequent CEO decisions establish a new target model: Ecosystem Portal is the access/navigation layer; AIO Digital Office is the multi-office organizational product; Hub is the shared technical platform. The legacy documents and artifacts must remain preserved and be mapped to successors rather than silently rewritten.

# 2. Decision statement — target architecture

Adopt three distinct product/platform domains:

1. **Ecosystem Portal — access and navigation layer.** One central user identity and login experience; approved functional requirements include authentication, MFA, access recovery and session management. The Portal presents only applications the user may access.
1. **AIO Digital Office — organizational/business domain.** Manages multiple independent digital offices, their organizational structures, directorates, departments, teams/workforce, projects, processes, goals, finances, governance and results.
1. **Hub — shared technical platform.** Provides technical identity/access enforcement, Policy Engine, Orchestrator, Agent Registry/Runtime, Workflow Engine, integrations, execution traces, technical evidence provenance, security, state management and observability to the Office and other authorized systems.
# 3. Required visualization surfaces

The product experience must provide three distinct views:

- **CEO Global Dashboard (OFFICE):** consolidated executive view across authorized offices, companies, portfolios, financial/operational indicators, decisions, risks and approvals.
- **Office Dashboard (OFFICE):** operational management view for one selected office, including its structure, directorates, departments, workforce, projects, processes, goals, costs and results.
- **Hub Console (HUB):** technical operations and administration view for platform health, orchestration, policies, runtime, workflows, integrations, queues, traces, evidence, security, state and observability.
The CEO Global Dashboard and Office Dashboard belong to the AIO Digital Office product domain. Hub Console belongs to the Hub platform domain. Ecosystem Portal is the entry/navigation surface and is not a fourth operational control plane.

# 4. Identity and authorization model

- A user authenticates centrally through Ecosystem Portal.
- MFA, recovery and session management are functional requirements.
- Portal navigation and application visibility are filtered by entitlement.
- Shared login/session is not shared authorization.
- Office independently evaluates access to each office, company, project, record and organizational function.
- Hub independently evaluates technical roles, service privileges, agent identities, tools and execution scopes.
- Direct URL/API access must enforce the same authorization as navigation.
- Context propagation must be explicit, integrity-protected and bound to user, tenant/office, application, requested resource, purpose and trace correlation.
- Default is deny; missing/ambiguous identity, scope or permission fails closed.
- Identity provider, protocol, token/session design, MFA provider, secrets, vendor and infrastructure remain undecided.
# 5. Domain ownership and data boundaries

- Office owns organizational records, office lifecycle, business processes, business projects, human authority, business approvals and organizational reporting.
- Hub owns technical execution state, agent runtime identity, workflow/dispatch state, policy enforcement, technical telemetry and execution provenance.
- Portal owns access navigation and the identity-entry experience; it must not become a shadow source of business or execution records.
- Shared services (Jarvis, IO Coach Intelligent, AIO Second Brain, Evidence Center views) require explicit service ownership, data-source authority, authorization and cost attribution.
- Evidence Center must distinguish business evidence consumed by Office from technical integrity/provenance controls provided by Hub.
- Project systems remain canonical sources for their own data; no database consolidation or migration is implied.
- Multi-office data isolation is default. Cross-office aggregation and sharing require explicit authorization and evidence.
# 6. Integration boundary

Office ↔ Hub communication must use explicit, versioned API/event contracts. Each contract must define owner, consumer, producer, identity/context, tenant/office scope, authorization, schema/version, idempotency, state semantics, errors, retries, readback/evidence, correlation IDs, retention and acceptance tests. Portal identity handoff must be a separate contract from business workflow and technical execution contracts.

The logical contract set in Hub Integration Contracts v3.0 is a starting point, not proof of connected integrations or complete DestinationContracts.

# 7. Alternatives considered

- **A. One combined AIO Hub application owning Portal, Office and technical operations:** rejected because it conflates organizational ownership, access navigation and shared technical execution.
- **B. Separate Portal, Office and Hub domains with explicit contracts:** selected as the CEO-approved target model.
- **C. Separate login systems for each application:** rejected as the preferred user experience; the CEO approved one central login. This does not require equal permissions or a shared authorization policy.
# 8. Consequences

Positive:

- Clear product ownership and responsibility boundaries.
- Multi-office management can scale without turning Hub into an organizational owner.
- Shared technical services can support future authorized systems.
- CEO, office and technical views remain distinct.
- Independent application authorization limits privilege escalation and cross-office data leakage.
Costs / risks:

- Requires identity/context handoff and versioned integration contracts.
- Requires explicit split ownership for shared capabilities and evidence.
- Requires separate Office and Hub authorization models and audit paths.
- Legacy AIO Hub specifications and UI assets need module-by-module successor mapping.
- Additional operational complexity from separate domains and release lifecycles.
# 9. Non-decisions

This ADR does not select or authorize an identity provider, authentication protocol, database, cloud, region, queue, runtime, hosting provider, architecture vendor, budget, paid service, credential, infrastructure provisioning, external integration, data migration, deployment or production operation. It does not close AUD9-01/AUD9-02 or substitute for CTO, Security & Risk, CFO, OPS or QA review.

# 10. Required technical review and acceptance

CTO review must validate domain boundaries, API/event contracts, tenancy, identity context, state ownership, security and implementation sequencing. Security & Risk must review authentication, MFA, session handling, privilege separation, tenant isolation, direct-resource authorization, audit and threat model. CFO review is required before cost commitments. QA must define acceptance and E2E evidence.

**ADR status:** DRAFT — awaiting CTO and Security & Risk review. The CEO's conceptual direction is approved, but this ADR is not yet a technically ratified implementation baseline.

## Adendo de reconciliação semântica — AIO Hub institucional × Hub Platform — 2026-11-23

O alvo conceitual de três domínios deste ADR permanece: Ecosystem Portal (acesso/navegação), AIO Digital Office (domínio organizacional/de negócios) e Hub Platform (plataforma técnica compartilhada).

A arquitetura posterior distingue **AIO Hub** de **Hub Platform**:

- AIO Hub é capacidade transversal institucional do AIO Digital Office para inteligência organizacional, comando, controle e coordenação; não é o runtime técnico nem precisa despachar todas as Runs.
- Hub Platform continua como domínio técnico compartilhado; Hub Platform Runtime é sua fronteira lógica técnica para contexto, policy/enforcement, execução e traces, com instância/SoRs ainda UNKNOWN.
- Motores operacionais são componentes especializados/substituíveis dentro do domínio técnico; uma única autoridade de scheduling/dispatch por Run.
- Hub Console é superfície de administração técnica da Hub Platform; não é AIO Hub nem Ecosystem Portal.
- M01 é o módulo funcional Catálogo Funcional e Coordenação de Módulos, não AIO Hub, Hub Platform Runtime ou Hub Console.
Assim, o ADR-002 não deve ser interpretado como sinônimo entre “AIO Hub” e “Hub Platform”. A separação conceitual de 2026-10-31 permanece; o ARQ-001 ADENDO 016–023 refina a divisão interna das capacidades.

**Estado do ADR preservado:** DRAFT FOR CTO / SECURITY REVIEW; CEO CONCEPTUAL TARGET APPROVED; NOT TECHNICALLY RATIFIED. Esta nota não constitui ratificação técnica, aprovação de implementação, seleção de IdP/engine, schema, SoR, fornecedor, budget ou deploy.

**Fontes:** ARQ-001 — Arquitetura Consolidada do AIO Digital Office — v1.0; AIO Digital Office & Hub — Separation, Restructuring & Operationalization Master Plan v1.0 — 2026-10-31.


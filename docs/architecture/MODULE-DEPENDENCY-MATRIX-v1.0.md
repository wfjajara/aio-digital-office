# Module Dependency Matrix v1.0

Status: proposed architectural baseline; documentary only.
Scope: the 14 official AIO Digital Office modules in one unified portal. The portal is not a fifteenth module. Shared platform services are cross-cutting capabilities.

## Dependency principles
- Dependencies are logical contracts, not proof of deployed runtime connections.
- Prefer asynchronous, versioned, least-privilege interfaces.
- Consumers depend on published contracts, not internal storage or implementation details.
- A provider remains authoritative for its owned records; consumers receive only purpose-limited projections.
- No module may grant investment, financial, legal, security, or production approval on behalf of the CEO or designated control authority.

## Module dependency matrix

| Module | Primary inputs | Primary outputs / consumers |
|---|---|---|
| 01 AIO Hub — Command & Orchestration | Portfolio status, module capabilities, decisions, alerts | Commands and workflow orchestration to authorized modules; executive status |
| 02 Second Brain | Approved knowledge, documents, decisions, evidence | Searchable knowledge and citations to authorized modules |
| 03 Agent Ecosystem | Agent manifests, policies, capability requests | Agent registry, lifecycle metadata, execution identity |
| 04 Digital Ops | Authorized work orders, workflows, service contracts | Execution status, operational evidence, exceptions |
| 05 Universal Product Factory | Product briefs, market inputs, approved templates | Product candidates, build artifacts, release candidates |
| 06 Security & Risk | Identity, access requests, architecture, events, audit evidence | Risk decisions, policy results, security findings |
| 07 Decision Intelligence | Validated data, scenarios, metrics, evidence | Decision dossiers, forecasts, recommendations |
| 08 Integration & Tool Center | Approved connector requests, credentials references, contracts | Governed tool/connector capabilities and integration events |
| 09 Business & Portfolio Management | Venture/product status, decision dossiers, financial opinions | Portfolio priorities, business requests, performance context |
| 10 Financial & Resource Intelligence | Cost/resource telemetry, approved plans, usage records | Budgets/forecasts/efficiency analysis; no autonomous spending authority |
| 11 Product Lifecycle & Quality Management | Product submissions, test evidence, release candidates | Quality gates, defects, acceptance/rejection outcomes |
| 12 Customer & Partner Experience | Approved products/services, customer and partner interactions | Feedback, support cases, experience metrics |
| 13 Growth & Market Intelligence | Product briefs, market/customer signals, approved positioning | Market research, growth plans, campaign/performance insights |
| 14 Innovation & Research | Research questions, technology signals, experiment proposals | Research findings, prototypes, opportunity briefs |

## Logical dependency edges
- 01 consumes status from 04, 05, 06, 07, 09, 10, 11, 12, 13 and 14; it dispatches only authorized commands.
- 02 provides knowledge retrieval to all modules under access policy; source ownership remains with the originating system.
- 03 registers agents and requests authorization from 06; agents use tools through 08 and execute operational tasks through 04.
- 04 consumes authorized workflows from 01 and operational capabilities from 03/08; reports evidence to 01 and 06.
- 05 consumes market briefs from 13 and research inputs from 14; submits candidates to 11 and business context to 09.
- 06 evaluates access, risk and policy requests from every module; publishes allow/deny/conditions and audit findings.
- 07 consumes validated projections from 09/10/11/12/13/14 and evidence from 02; returns decision dossiers to 01 and 09.
- 08 exposes approved tools to authorized modules; sends integration health/events to 04 and 06.
- 09 consumes product, customer, market and financial projections; sends portfolio priorities to 01 and requests analysis from 07/10.
- 10 consumes resource and cost events from 03/04/05/08/11/12/13; provides financial analysis to 07/09.
- 11 receives release candidates from 05 and operational changes from 04; returns quality gates to 05/01.
- 12 consumes approved service/product releases from 05/11; sends customer feedback to 07/13/09.
- 13 consumes customer/market feedback from 12 and portfolio briefs from 09; supplies market intelligence to 05/07.
- 14 supplies research and experiment findings to 05/07/09; experiment execution remains subject to risk and approval gates.

## Current boundary qualifications — 2026-12-05

- M01 is the Functional Catalog and Module Coordination module; the historical “Command & Orchestration” label does not establish dispatcher, policy engine, approval authority, workflow SoR or runtime.
- AIO Hub institutional authority, Portal presentation/navigation, AG-ORCH logical coordination, Hub Platform Runtime logical enforcement and M04 operational execution are distinct responsibilities.
- M06 provides security requirements, policy intent, risk assessment and assurance; no runtime allow/deny output or enforcement is assigned to M06 by default.
- M09 is Organization Management and governs EP. EP is not a module. M09 does not become the transactional SoR for each DB or replace its BizOS.
- Dependency edges remain logical design relationships, not evidence of active connections, API calls, event subscriptions or runtime cycles.
- OpenBot First/P0.2 BLOCKED means AIO agent enablement remains on HOLD and current dispatch is manual/supervised. Paperclip's strategic selection is APPROVED, but its operational control plane is not yet homologated or activated; no active dispatcher runtime is asserted.


## Guardrails and unresolved validation
This matrix describes intended logical contracts only. It does not establish runtime connectivity, API availability, data residency, service-level objectives, or implementation readiness. Each edge requires a separately versioned contract, owner, authorization policy, failure behavior, and evidence before implementation.

No production deployment, integration, migration, spending, or change to external systems is authorized by this document.

## Historical M01 and dispatch-language qualification — 2026-12-06

The M01 label “AIO Hub — Command & Orchestration”, the table's “Commands and workflow orchestration” output, and the logical-edge statement that M01 “dispatches only authorized commands” are retained as historical proposed-baseline wording. They describe an earlier conceptual model and must not be read as the current M01 mandate, proof of an operational dispatcher, or evidence of active runtime connectivity.

For current interpretation, apply the later section “Current boundary qualifications — 2026-12-05”: M01 is the Functional Catalog and Module Coordination module; AG-ORCH is limited to logical coordination and traceable work-request preparation; M04 Digital Ops / authorized operators retain operational execution and records; dispatch remains manual/supervised. No native dispatcher, scheduler, worker or runtime is verified. Paperclip's strategic selection is CEO-approved, but technical homologation and activation remain HOLD / NOT COMPLETED; no active dispatcher runtime is asserted.

This qualification is additive. The historical matrix and its logical dependency edges remain preserved as proposal history, not as proof of implementation or current dispatch authority. No runtime connection, contract, deployment or operational activation is authorized by this note.

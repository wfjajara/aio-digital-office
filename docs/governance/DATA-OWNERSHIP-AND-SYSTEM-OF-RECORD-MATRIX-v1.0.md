# Data Ownership & System-of-Record Matrix v1.0

**Status:** PROVISIONAL GOVERNANCE BASELINE — DOMAIN VALIDATION PENDING

## Rules
1. Each business/domain entity has one authoritative system of record (SoR) at a time.
2. The domain-owning module is accountable for definitions, lifecycle, validation, correction, retention proposal, and access requirements.
3. Other modules may hold references, projections, caches, or derived analytics only with provenance, freshness, and reconciliation behavior.
4. Shared platform services may own technical identity, policy, audit, routing, and telemetry records; they do not own module business entities.
5. No module silently overwrites another module's authoritative record.
6. Cross-module reads are purpose-limited and permission-filtered. Writes go through the owning module's authorized contract.
7. No shared database or Neon connection is implied.
8. Classification and retention periods require explicit policy; none are invented here.

## Provisional domain ownership

| Data domain | Provisional owner | Consumers / derived use | Open validation |
|---|---|---|---|
| Portal preferences, navigation, workspace configuration | AIO Hub | Portal UX | Identity and tenant/workspace model |
| Knowledge collections, source refs, retrieval indexes | Second Brain | Authorized retrieval | Separate source documents from derived indexes |
| Agent metadata, capabilities, lifecycle | Agent Ecosystem | Orchestrator/policy consume metadata | Runtime identity and permission enforcement |
| Operational workflows, runbooks, execution records | Digital Ops | Hub status, audit, analytics | Record schema and retention |
| Product definitions, build artifacts, factory pipeline | Universal Product Factory | Lifecycle and Growth | Product catalog/release handoff |
| Security findings, risk assessments, control evidence | Security & Risk | Domain owners and CEO dossiers | Separate assessment from central audit log |
| Decision dossiers, options, decision history | Decision Intelligence | Portfolio and Hub | CEO approval record under governance |
| Connector catalog, config metadata, sync status | Integration & Tool Center | Authorized modules | Secrets remain in approved secret store |
| Venture/business portfolio records | Business & Portfolio Management | Finance and Decision Intelligence | Legal entity/commercial SoR |
| Cost/resource models and financial analysis | Financial & Resource Intelligence | Portfolio, Decision Intelligence, CEO | Actual accounting ledger may be external |
| Product acceptance, quality gates, test/release evidence | Product Lifecycle & Quality Management | Factory, Digital Ops, Hub | Separate test evidence from deployment state |
| Customer/partner profiles and interactions | Customer & Partner Experience | Authorized domain modules | Customer master/CRM and consent SoR |
| Market research, segments, positioning, growth insight | Growth & Market Intelligence | Product Factory and Portfolio | Separate research from campaign platform metrics |
| Research hypotheses, experiments, source corpus | Innovation & Research | Decision Intelligence and Product Factory | Separate research records from Second Brain storage |

## Shared technical records

| Record family | Platform authority | Boundary |
|---|---|---|
| Authentication subject/identity linkage | Identity platform function | Does not own module business profiles |
| Authorization policies and decision evidence | Shared identity/policy function | Modules define domain permissions; Security & Risk reviews controls |
| Audit envelope and trace index | Audit/evidence platform function | Domain event meaning and source records remain with domain owners |
| API/event schemas and compatibility metadata | Contract governance function | Producer owns semantic correctness |
| Portal route/module registry | Portal platform function | Module owners supply metadata; registry does not own implementation |
| Logs, metrics, traces | Observability platform function | Telemetry is not the business record |

## External systems
For CRM, accounting, commerce, campaign platforms, cloud services, and other integrations, SoR must be declared per entity and action. Connector availability does not imply authorization. Until verified, mark the SoR **UNRESOLVED**.

## Minimum dataset metadata
Dataset/entity name and stable ID; owning module and accountable role; authoritative source; classification and purpose; tenant/workspace scope; producer/consumer contracts; provenance, freshness and version; retention/legal-hold policy reference; correction/reconciliation/export/recovery process; audit reference and change history.

## Open decisions
- User/tenant/workspace identity and isolation model.
- External SoR for finance, customers, commerce, and campaign metrics.
- Classification and retention schedules.
- Named accountable data owners or approved digital roles.
- Correction, export, deletion, backup, and legal-hold responsibilities.
- Append-only/tamper-evident audit storage and independence model.

**Result:** provisional ownership map DOCUMENTED; actual SoR per entity PARTIALLY UNRESOLVED; classification/retention NOT RATIFIED; schemas, storage, access enforcement and integrations NOT IMPLEMENTED / NOT VERIFIED.

## Current ownership and unresolved SoR clarification — 2026-12-05

Functional responsibility is not proof of a verified system of record, physical datastore, write path, custodian or service owner.

- Portal preferences, navigation, tenant/workspace configuration and route registry remain UNRESOLVED unless a source, owner, write path and readback are evidenced. M01 provides functional catalog metadata; Portal presents navigation; neither is thereby tenant master or SoR.
- Authentication subject, identity linkage, session, authorization policy and decision evidence remain logical/UNRESOLVED capabilities. No IdP, tenant master, issuer, policy engine or grant service is selected.
- AIO Hub is institutional authority; M06 defines security requirements, risk, policy intent and assurance; Hub Platform Runtime is the logical enforcement boundary, not a verified instance.
- M09 Organization Management governs EP. EP is not a module. Each DB retains its own transactional domain records and BizOS after accepted handover; M09 does not become the universal DB SoR.
- Derived projections, analytics, audit, indexing and notifications do not become authoritative merely by consuming or transporting records.

Do not populate UNKNOWN fields by inference. A SoR is VERIFIED only with an authoritative source, accountable owner/custodian, write path, access boundary and reproducible readback.


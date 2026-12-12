# Permission Boundary Matrix v1.0

Status: governance specification; not a live IAM configuration.

## Global rules
- Deny by default; grant least privilege for a defined purpose and duration.
- Separate request, review, approval, execution and verification.
- Every privileged action must be attributable and auditable.
- Module ownership does not confer cross-module access.
- Agent roles are digital responsibilities, not human appointments.
- CEO is the final approver for strategic and reserved high-risk decisions.

| Actor / role | May request | May review / recommend | May approve | May execute |
|---|---|---|---|---|
| CEO | Any scoped action | Any decision dossier | Reserved strategic, financial, legal, risk and production gates | Only explicitly delegated actions |
| Module owner | Module-scoped work | Module design and readiness | Routine module actions only if separately delegated | Own module within approved scope |
| AIO Hub / orchestrator | Authorized workflows | Status aggregation | No reserved approvals | Dispatch approved commands; cannot self-authorize |
| Security & Risk | Access and risk assessments | Security/risk findings | Security policy decisions within delegated mandate | Containment actions if separately authorized |
| Finance & Resource Intelligence | Resource analysis | Cost, budget and forecast opinions | No spending commitment unless explicitly delegated | Approved reporting/analysis |
| Quality Management | Test and release reviews | Acceptance/rejection recommendation | Quality gate within documented delegation | Test and verification tasks |
| Agent / automation | Scoped task requests | Evidence and recommendations | No independent approval of its own authority | Only within identity, scope, limits and expiry |
| Human specialist | Assigned review or expertise | Professional opinion within competence | Only when formally delegated | Assigned work under contract and access policy |

## Current authority and enforcement separation — 2026-12-05

| Actor / boundary | Permitted role | Approval boundary | Execution / enforcement boundary |
|---|---|---|---|
| AIO Hub — institutional authority | Receives proposals/status; governs mandates, policies, contracts, approvals, controls and traceability | CEO or formally delegated authority only; no implied approval | No unrestricted dispatch or runtime execution |
| M01 — Functional Catalog and Module Coordination | Catalogs module metadata, dependencies and traceable coordination handoffs | No reserved approval authority | No policy enforcement, workflow SoR or autonomous dispatch |
| AG-ORCH — logical coordination | Prepares scoped work requests and handoff plans | No independent approval | No verified native dispatch/worker execution; current dispatch manual/supervised |
| M06 — Security & Risk | Defines security requirements, policy intent, risk findings and assurance recommendations | May approve a specific control only when explicitly delegated | No default runtime allow/deny enforcement |
| Hub Platform Runtime — logical technical boundary | Receives authorized technical policy/execution inputs | Does not grant business/CEO approval | Enforcement only after concrete runtime, approved policy source, owner, grants, tests and activation are verified |
| M04 / authorized operator | Executes approved operational runbooks/workflows | Does not create reserved approval by execution | Owns operational execution and its records within approved scope |

Paperclip's strategic selection as operational control plane / dispatcher is APPROVED by the CEO, but technical homologation and activation remain HOLD / NOT COMPLETED. It receives no institutional approval authority and may dispatch only when formally designated for a Run after the required technical and authorization gates. Until then, dispatch remains manual/supervised.

OpenBot First/P0.2 remains BLOCKED; no AIO agent enablement is asserted. Identity/IdP, tenant master, policy engine, grant service and runtime instances remain unselected/unverified unless separately evidenced. A recommendation, event, API response or agent output does not grant permission.


## Sensitive permission boundaries
- Financial: analysis and recommendation are separate from budget approval, commitment and payment.
- Production: design/readiness review is separate from activation and deployment.
- Security: connector registration is separate from risk assessment and authorization.
- Data: read access is purpose-limited; export, sharing, mutation and deletion require distinct scopes.
- Governance: an approved document is not itself authorization to change external systems.

## Required audit fields
Actor and identity; role; requested action; target resource; purpose; scope; approval reference; policy result; timestamp; execution result; evidence reference; expiry/revocation status.

This matrix defines intended boundaries only. It does not create accounts, grant permissions, appoint people, authorize spending, configure production, or alter external systems.


## Historical baseline qualification — 2026-12-06

The first table under **Global rules** is retained as a historical/proposed permission-boundary baseline. In particular, its row **“AIO Hub / orchestrator”** and the phrase “Dispatch approved commands; cannot self-authorize” must not be read as a current grant of dispatch capability or execution authority to AIO Hub, M01 or AG-ORCH.

For current interpretation, the later section **“Current authority and enforcement separation — 2026-12-05”** is authoritative and takes precedence over that initial snapshot. The current boundary is:

- **AIO Hub:** institutional authority for mandates, policies, contracts, approvals, controls and traceability; no unrestricted dispatch or runtime execution.
- **M01:** Functional Catalog and Module Coordination; no policy enforcement, workflow system-of-record authority or autonomous dispatch.
- **AG-ORCH:** logical coordination and preparation of scoped work requests/handoffs; no verified native dispatch/worker execution. Current dispatch is manual/supervised.
- **M04 / authorized operator:** executes approved operational runbooks/workflows and maintains execution records within the approved scope.
- **Paperclip:** strategic selection is APPROVED; technical homologation and activation remain HOLD / NOT COMPLETED. No active dispatcher capability is asserted.

This qualification is documentary only. It does not grant, revoke or modify permissions; appoint an owner; configure IAM; implement or activate a runtime; authorize a dispatch; or change any external system. The matrix remains a governance specification, not live IAM configuration.

**Evidence scope:** the clarification does not constitute a runtime test, independent review, external certification or CEO ratification of a final architecture baseline.

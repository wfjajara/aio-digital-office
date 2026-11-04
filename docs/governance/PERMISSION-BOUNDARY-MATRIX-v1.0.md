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

## Sensitive permission boundaries
- Financial: analysis and recommendation are separate from budget approval, commitment and payment.
- Production: design/readiness review is separate from activation and deployment.
- Security: connector registration is separate from risk assessment and authorization.
- Data: read access is purpose-limited; export, sharing, mutation and deletion require distinct scopes.
- Governance: an approved document is not itself authorization to change external systems.

## Required audit fields
Actor and identity; role; requested action; target resource; purpose; scope; approval reference; policy result; timestamp; execution result; evidence reference; expiry/revocation status.

This matrix defines intended boundaries only. It does not create accounts, grant permissions, appoint people, authorize spending, configure production, or alter external systems.

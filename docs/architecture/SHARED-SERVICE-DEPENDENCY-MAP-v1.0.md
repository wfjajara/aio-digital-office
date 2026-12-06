# Shared Service Dependency Map v1.0

Status: proposed architectural baseline; documentary only.
The following are cross-cutting shared capabilities, not additional modules and not independently approved products.

| Shared capability | Primary consumers | Dependency / ownership rule |
|---|---|---|
| Identity and access management | All 14 modules | Central identity authority; module-scoped roles, least privilege, deny by default |
| Policy and approval engine | All modules | Enforces approval gates; CEO remains final authority for reserved decisions |
| Workflow and orchestration runtime | 01, 04, 05, 11 | Hub coordinates; Digital Ops executes authorized workflows |
| Event transport and delivery | All modules | Versioned events, durable delivery, idempotency and replay controls |
| API gateway / service interface layer | All modules | Authenticated, rate-limited, versioned interfaces; no implicit trust |
| Audit and evidence ledger | All modules | Append-only evidence references, actor, timestamp, decision and outcome |
| Observability and incident telemetry | 01, 04, 06, 08, 10 | Shared telemetry with module-level ownership and access boundaries |
| Knowledge indexing and retrieval | 02 and authorized consumers | Retrieval does not transfer source-of-record ownership |
| Secrets and credential vault | 03, 04, 08 and approved services | Secret references only; no plaintext credential distribution |
| Configuration and feature policy | All modules | Environment-scoped configuration; no hidden production activation |
| File/object storage | 02, 04, 05, 11, 12, 14 | Tenant/project isolation, retention and provenance requirements |
| Metrics and analytics pipeline | 07, 09, 10, 12, 13 | Derived analytics do not supersede authoritative records |
| Notification and delivery service | 01, 04, 06, 11, 12 | Purpose-limited notifications; sensitive payloads remain access-controlled |

### Capability status and authority qualification — 2026-12-05

All rows in this map describe logical shared capabilities, not selected or deployed products/services. No provider, service instance, IdP, SoR, owner, credential, endpoint, event bus or runtime is established by the table.

AIO Hub retains institutional authority for mandates, policies, contracts, approvals and traceability. M01 maintains functional catalog/coordination metadata. M06 defines security requirements, policy intent, risk and assurance. Hub Platform Runtime is the logical technical enforcement boundary. M04 Digital Ops / authorized operators execute approved workflows and retain operational records.

OpenBot First is the current platform/host strategy; P0.2 remains BLOCKED and dispatch is manual/supervised. Paperclip's strategic selection as operational control plane / dispatcher is APPROVED, but technical homologation and activation remain HOLD / NOT COMPLETED. Derived analytics, indexing, audit and notifications do not acquire source-of-record ownership by consuming or transporting records.


## Dependency flow
Identity/policy authorize access to every shared capability. The API and event layers expose governed contracts. Workflow/orchestration coordinates work; module owners retain execution responsibility. Audit/evidence and observability collect traceable outcomes. Storage, knowledge and analytics services preserve source ownership and provenance.

## Non-functional requirements
- Tenant, project and environment isolation must be explicit and testable.
- Service contracts must define availability, timeout, retry, idempotency and failure semantics.
- Secrets are referenced, never copied into logs or ordinary events.
- Audit evidence must be attributable and tamper-evident.
- Shared-service failure must have documented containment and degraded-mode behavior.

This map does not prove that any service exists or is deployed. No connection, credential setup, migration, production activation or external integration is authorized by this specification.

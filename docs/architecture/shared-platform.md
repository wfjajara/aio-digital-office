# Shared Platform Boundaries

**Status:** Draft for review

Shared platform capabilities are cross-cutting services. They are not official modules and must not be counted as part of the 14-module ecosystem.

## Candidate capability domains

These domains are candidate boundaries only; ownership, implementation, and repository mapping remain to be approved.

| Domain | Candidate responsibility |
|---|---|
| Identity and access | Authentication, authorization, roles, policy enforcement |
| API and integration | API standards, integration contracts, gateways, events |
| Data governance | Data classifications, lineage, retention, access policy |
| Observability | Logging, metrics, traces, operational dashboards |
| Delivery platform | Build, deployment, environments, release controls |
| Security | Security controls, secret management, vulnerability processes |
| Experience platform | Shared design system and reusable portal shell capabilities |

## Ownership rules

- Every shared capability must have a named canonical owner.
- The owner defines contracts, lifecycle, security, and operational responsibility.
- Modules consume capabilities; they do not modify shared domain policy.
- Shared capabilities do not own module-specific workflows or canonical module data.
- Cross-module data access requires explicit contracts and authorization.
- A shared capability must not be promoted to an official module without approval.

Use [the shared platform ownership matrix](../governance/shared-platform-ownership.md) to record service ownership and lifecycle status.

## Boundary rules

- Shared capabilities must not implement module domain policy.
- Modules retain ownership of their domain data and workflows.
- Shared services use stable, versioned contracts.
- Shared infrastructure must not bypass module ownership or authorization.
- A capability becomes a module only through approved ecosystem governance.
- Repository placement does not determine architectural ownership.

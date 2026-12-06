# Architecture Traceability Matrix

**Status:** Pending source reconciliation

This matrix connects approved requirements to evidence, architecture decisions, implementation, tests, and verification.

| Requirement or decision | Source evidence | Architecture record | Implementation | Test evidence | Independent verification | Status |
|---|---|---|---|---|---|---|
| Unified portal and 14 modules | Repository README | ADR 0001 | Pending | Pending | Pending | Approved by scope |
| Shared platform is not a module | Repository README | ADR 0002 | Not applicable | Not applicable | Not applicable | Approved by scope |
| Separate lifecycle claims | Repository README | ADR 0003 | Pending | Pending | Pending | Approved by governance |
| M01 scope | Pending | Pending | Pending | Pending | Pending | Blocked |
| M02-M14 scope | Pending | Pending | Pending | Pending | Pending | Blocked |
| Shared capability ownership | Pending | Pending | Pending | Pending | Pending | Blocked |
| Repository mapping | GitHub remote and repository README | Repository inventory | Pending | Pending | Pending | Partial |
| Module contracts | Repository documentation only | Contract catalog | Pending | Pending | Pending | Blocked |
| Migration | Not authorized | Pending | Not authorized | Pending | Pending | Blocked |
| Production deployment | Not authorized | Pending | Not authorized | Pending | Pending | Blocked |

## Traceability rules

- Architecture approval, implementation, testing, and verification are separate cells.
- A pending source cannot be treated as accepted evidence.
- A successful test does not approve architecture or implementation scope.
- A merged commit does not replace independent verification.
- Deployment evidence does not retroactively imply architecture approval.
- Every accepted row must link to immutable source evidence.

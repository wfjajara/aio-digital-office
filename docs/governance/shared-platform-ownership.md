# Shared Platform Ownership Matrix

**Status:** Draft; owners and implementations are pending approval

This matrix prevents cross-cutting capabilities from being counted as modules or from becoming orphaned ownership areas.

| Capability domain | Canonical owner | Consuming modules | Contract | Implementation status | Verification status |
|---|---|---|---|---|---|
| Identity and access | Pending | All approved modules, when applicable | Pending | Not established | Not established |
| API and integration | Pending | Approved modules | Pending | Not established | Not established |
| Data governance | Pending | Approved modules | Pending | Not established | Not established |
| Observability | Pending | Approved modules | Pending | Not established | Not established |
| Delivery platform | Pending | Approved modules | Pending | Not established | Not established |
| Security | Pending | All approved modules | Pending | Not established | Not established |
| Experience platform | Pending | Unified portal and approved modules | Pending | Not established | Not established |

## Required service record

Every shared capability must document:

- Canonical owner and delegated operators
- Purpose and explicitly excluded module domain behavior
- Public contracts and versioning
- Authentication and authorization model
- Data owned, shared, or only processed
- Audit, retention, and observability requirements
- Availability and operational ownership
- Consumers and dependencies
- Repository and deployment ownership
- Approval, implementation, test, and verification status

## Promotion rule

A shared capability may become an official module only after a formal architecture decision identifies:

- Why it has independent module responsibility
- Which module boundary it owns
- Whether it changes the canonical module count
- Required governance and source evidence
- Approved migration and compatibility effects

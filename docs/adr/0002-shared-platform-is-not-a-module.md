# ADR 0002: Shared Platform Capabilities Are Not Modules

- Status: Accepted as repository scope fact
- Decision date: 2026-12-05
- Approver: CEO, for strategic and high-risk decisions

## Context

The ecosystem has one unified portal and 14 specialized modules. Shared platform capabilities are cross-cutting services and must not distort the official module count or imply module ownership.

## Decision

Identity, integration, observability, data governance, delivery, security, and experience capabilities remain shared-platform domains until a separate approved decision establishes module-level ownership.

The shared platform must:

1. Use explicit contracts.
2. Keep module domain policy outside shared services.
3. Maintain explicit canonical ownership.
4. Preserve independent implementation and deployment decisions.
5. Avoid redefining repository topology as architecture.

## Consequences

- Module counts remain 14 plus one unified portal.
- Candidate shared domains require evidence and canonical owners.
- Modules may consume shared capabilities without taking ownership of them.
- A shared capability can be promoted only through a superseding ADR.

## Evidence

- Repository `README.md`
- Repository purpose and scope controls

# ADR 0001: Unified Portal and Module Boundary

- Status: Accepted as repository bootstrap fact
- Decision date: 2026-12-05
- Approver: CEO, for strategic and high-risk decisions

## Context

The AIO Digital Office ecosystem is delivered through one unified portal with 14 specialized modules. The repository purpose and scope controls establish that the portal is not a fifteenth module and that shared platform capabilities are cross-cutting services.

## Decision

Architecture documentation will model the ecosystem as:

1. One unified portal.
2. Exactly 14 official specialized modules.
3. Cross-cutting shared platform capabilities.
4. Explicit module and data boundaries.

Repository topology will remain a separate decision. One module may share a repository, or use one repository per module, only when approved evidence supports that arrangement.

## Consequences

- Architecture views must distinguish the portal, modules, and shared platform.
- The module catalog is limited to the 14 official positions.
- Module-specific repositories cannot define global module identity or ownership.
- Unidentified module details remain unapproved rather than being inferred.

## Evidence

- Repository `README.md`
- Repository purpose and scope controls

# ADR 0003: Status Claims Require Evidence

- Status: Accepted as governance fact
- Decision date: 2026-12-05
- Approver: CEO, for strategic and high-risk decisions

## Context

Architecture work can advance through documentation, implementation, testing, and independent verification. These states must not be confused.

## Decision

Every status claim must distinguish:

1. Approved
2. Implemented
3. Tested
4. Independently verified

Documentation approval does not imply implementation, testing, or verification. Implementation does not imply independent verification.

## Consequences

- Catalog and roadmap records must contain separate lifecycle fields.
- Reviews must cite evidence for the claimed status.
- Unverified work remains marked as pending.
- Production release requires a separate approval gate.

## Evidence

- Repository `README.md`
- Governance statement that status claims must distinguish approved, implemented, tested, and independently verified work

# Architecture Review and Approval Gates

**Status:** Proposed

This process separates approval, implementation, testing, and verification.

## Gate G0 - Evidence intake

Required:

- Source identified
- Source location recorded
- Origin and owner recorded
- Conflicts and gaps noted

Outcome: evidence available, not approved.

## Gate G1 - Architecture review

Required:

- Module or capability boundary identified
- Responsibility and exclusions defined
- Dependencies and data ownership mapped
- ADR or existing decision record linked

Outcome: architecture proposed or rejected.

## Gate G2 - Strategic or high-risk approval

Required:

- CEO approval for strategic or high-risk decisions
- Applicable security, privacy, and operational review
- Traceable evidence

Outcome: architecture approved.

## Gate G3 - Implementation authorization

Required:

- Approved scope
- Repository and deployment strategy
- Preserved source history
- Rollback or safe-change plan
- No unauthorized migration or external integration

Outcome: implementation may begin.

## Gate G4 - Test and verification

Required:

- Focused test evidence
- Integration test evidence, if applicable
- Independent verification
- Status against acceptance criteria

Outcome: implementation verified or unresolved.

## Gate G5 - Production release

Required:

- Explicit production approval
- Operational readiness
- Security verification
- Release and rollback evidence

Outcome: release approved or rejected.

Production deployment is never assumed from repository creation or implementation.

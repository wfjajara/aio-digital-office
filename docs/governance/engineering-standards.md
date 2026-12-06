# Engineering Standards

**Status:** Draft for review

These standards govern architecture and implementation changes across the ecosystem. They do not authorize migration, deployment, or external integration.

## Repository standards

- Preserve existing project history and source artifacts.
- Make changes in reviewed branches.
- Keep architecture governance separate from module implementation ownership.
- Record repository topology as an architectural decision, not a naming assumption.
- Do not create bulk migrations or destructive changes by default.

## Traceability

Every change must link:

- Requirement or architecture decision
- Source evidence
- Module or shared capability affected
- Review approval
- Implementation commit
- Test evidence
- Independent verification evidence

## Architecture contracts

- Every public contract must have an owner and version.
- Consumers must depend on documented contracts, not implementation details.
- Breaking changes require compatibility analysis and approval.
- Data ownership and cross-module access must be explicit.
- Shared platform capabilities must not contain module domain policy.

## Security and operations

- Authentication and authorization requirements must be explicit.
- Audit, retention, secret, and observability requirements must be documented.
- Production deployment is not authorized solely by repository creation.
- External integration requires separate approval and threat review.
- Sensitive values must not be committed to source.

## Delivery evidence

An implementation claim must include:

- Approved architecture scope
- Passing focused tests
- Deployment artifact, if applicable
- Operational observability
- Security and privacy review
- Independent verification

The repository may contain approved documentation before implementation; documentation approval does not imply implementation or testing.

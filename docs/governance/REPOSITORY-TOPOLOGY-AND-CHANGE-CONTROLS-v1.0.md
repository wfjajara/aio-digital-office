# Repository Topology & Change Controls v1.0

**Status:** Working baseline — governance review required

## 1. Repository roles

### Global architecture repository
This repository, `wfjajara/aio-digital-office`, is the source location for:
- global ecosystem architecture and governance;
- official module catalog and ownership boundaries;
- shared-platform ownership and cross-module contracts;
- design, security, quality, and engineering standards;
- architecture decision records and change history;
- pointers to module implementation repositories.

### Module implementation repositories
A module repository may be created or designated only where there is a justified implementation boundary, such as independent ownership, release lifecycle, security boundary, deployment need, or codebase scale. A module repository is not mandatory.

### AIO Hub repository
The existing `wfjajara/aio-hub` repository remains associated with Module 01 implementation and its existing history. Global documents may be referenced and reconciled, but must not be bulk-moved or rewritten as part of this work.

## 2. Repository decision criteria

Before creating or splitting a repository, record:
- domain and accountable owner;
- implementation assets and dependencies;
- deployment/release boundary;
- security and access boundary;
- data ownership and integration contracts;
- operational support and recovery model;
- rationale for a repository rather than a folder/package;
- migration plan and rollback, if migration is later approved.

## 3. Change controls

- Work in a named feature branch.
- Preserve the existing default branch and historical commits.
- Add files; do not overwrite existing content without explicit approval and prior readback.
- No mass migration, deletion, history rewrite, or repository consolidation.
- Validate every written file by fetching it back from GitHub.
- Keep implementation, test, verification, and activation statuses distinct.
- Use pull requests for review; no automatic merge.
- No production deployment or external integration without a separate explicit approval.

## 4. Current execution boundary

The initial bootstrap commit on `main` establishes only repository identity and governance intent. All substantive architecture work is being prepared in a feature branch. The feature branch is not canonical until reviewed and approved.

## 5. Pending decisions

- final repository ownership and protection policy;
- whether any module needs a dedicated implementation repository;
- source-of-truth and reference strategy for existing Module 01 documents;
- branch protection, required reviews, and CI requirements;
- migration or synchronization policy, to be handled separately with explicit authorization.

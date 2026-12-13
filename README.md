# AIO Digital Office

Institutional repository for the global architecture, governance, module boundaries, shared-platform ownership, contracts, and engineering standards of the AIO Digital Office ecosystem.

> **Visibility (confirmed by the CEO, 2026-12-13):** this repository is intentionally public so the project can use free GitHub Actions resources. Because everything committed is permanently public, credentials must never enter the repository — see [`SECURITY.md`](SECURITY.md) for the never-expose list and active defenses (Secret Scanning + Push Protection enabled).

## Product identity

AIO Digital Office is the AI-first platform and organizational environment for creating, developing, managing, and evolving digital businesses, products, and services across multiple offices and portfolio ventures.

The Ecosystem Portal provides unified access and navigation. It is not a fifteenth module and does not replace the canonical source systems of projects or products.

## The 14-module structure

The AIO Digital Office retains exactly 14 functional modules (M01-M14). Their names, boundaries, and responsibilities are governed by the canonical architecture and module registry. Shared and transversal capabilities do not create additional modules.

Historical references to M01 as "Hub / Command & Orchestration" require reconciliation against the current institutional architecture. Do not use that historical label to redefine AIO Hub as an operational dispatcher or to create a fifteenth module.

## AIO Hub and operational authority

AIO Hub is the transversal institutional authority for ecosystem governance: mandates, policies, contracts, requirements, approval gates, human decisions, traceability, observability, and institutional coordination.

AIO Hub is not the operational task dispatcher or execution orchestrator. Paperclip is the selected operational control plane for agent tasks and Runs, operating only within AIO-defined mandates, scopes, permissions, and approval gates. Specialized engineering and execution tools remain replaceable and subordinate to AIO contracts.

## Repository scope

This repository is the institutional home for:
- Global ecosystem architecture and module boundaries.
- Shared-platform and transversal-capability ownership.
- Domain, interface, and integration contracts.
- Source-of-record and data-ownership decisions.
- Security, identity, permissions, audit, and evidence standards.
- Engineering, quality, lifecycle, and change-control standards.

Project-specific code and canonical business records remain in their respective repositories and source systems. This repository may link to those sources but must not silently absorb or replace them.

## Governance and change control

- The CEO is the final human approval authority for reserved strategic, financial, legal, risk, permission, publication, and production decisions.
- Preserve existing history, IDs, versions, branches, and evidence.
- Distinguish APPROVED, IMPLEMENTED, TESTED, VERIFIED, and SYNCED.
- A documented decision is not proof of implementation; a passing test is not institutional acceptance.
- Prefer additive, reviewable changes with explicit ownership, rationale, evidence, and rollback.
- No bulk migration, destructive change, production deployment, paid service, or external integration is authorized by repository existence or documentation alone.

## Current repository status

The default branch is the institutional baseline. Architecture work may be developed in dedicated branches and proposed through pull requests. A branch containing architecture material is not automatically ratified or integrated. Review each proposal against the canonical Notion decision and architecture records before merge.

## Security

- Public snapshot synchronization is deny-by-default and requires an exact path + SHA-256 approval. See [publication security gate](docs/operations/publication-security-gate.md).
- Existing snapshots already committed remain public; this gate does not remove historical content.

Never commit credentials, tokens, private keys, personal data, or live operational datasets. Apply least privilege and fail closed when identity, ownership, authorization, provenance, or evidence is uncertain. See also [`SECURITY.md`](SECURITY.md).

## Local verification (Windows, canonical)

```powershell
.\.venv\Scripts\python.exe -m unittest discover -s tests -v
powershell -ExecutionPolicy Bypass -File scripts/verify.ps1
```

`verify.ps1` runs the unit tests, the 4 skill-copy parity checks, UTF-8/mojibake guards on living docs, a high-confidence secret-pattern guard, and required-file checks. The same guards also run in CI (`.github/workflows/test-sync.yml`) and as unit tests (`tests/test_repo_hygiene.py`). To re-sync the skill copies after editing a canonical file, run `scripts/sync_skill_copies.ps1`.

## Architecture documentation

- [Ecosystem architecture overview](docs/architecture/README.md)
- [Official module catalog](docs/architecture/module-catalog.md)
- [Module mapping template](docs/architecture/module-mapping-template.md)
- [Source reconciliation register](docs/governance/source-reconciliation.md)
- [Shared platform boundaries](docs/architecture/shared-platform.md)
- [Shared platform ownership matrix](docs/governance/shared-platform-ownership.md)
- [Engineering standards](docs/governance/engineering-standards.md)
- [Architecture review and approval gates](docs/governance/approval-gates.md)
- [Documentation and status index](docs/governance/documentation-status.md)
- [Evidence intake template](docs/governance/evidence-intake-template.md)
- [Repository inventory](docs/governance/repository-inventory.md)
- Architecture repository review (2026-12-07) — internal record moved to the private AIO vault on 2026-12-13 (see [governance notice](docs/governance/README.md))
- [Architecture checklist execution (2026-12-07)](docs/governance/architecture-checklist-execution-2026-12-07.md)
- [Remediation plan (2026-12-07)](docs/governance/remediation-plan-2026-12-07.md)
- [Contract catalog](docs/contracts/README.md)
- [Contract record template](docs/contracts/contract-record-template.md)
- [Traceability matrix](docs/governance/traceability-matrix.md)
- [Data ownership register](docs/governance/data-ownership.md)
- Security and privacy review — internal record moved to the private AIO vault on 2026-12-13 (see [governance notice](docs/governance/README.md))
- [Documentation validation report](docs/governance/documentation-validation.md)
- [Architecture approval record](docs/governance/architecture-approval.md)
- [Operations backlog (living source)](docs/operations/backlog.md)
- [Review preparation](docs/governance/review-preparation.md)
- [Review checklist](docs/governance/review-checklist.md)
- [Change summary](docs/governance/change-summary.md)
- [Formal review report](docs/governance/formal-review-report.md)
- [Approval evidence template](docs/governance/approval-evidence-template.md)
- [Human review handoff](docs/governance/human-review-handoff.md)
- [Architecture Decision Records](docs/adr/README.md)
- [Document source synchronization architecture](docs/architecture/document-sync.md)
- [Document synchronization configuration guide](docs/governance/document-source-sync.md)

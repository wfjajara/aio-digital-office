# Repository Inventory

**Status:** Pending approved evidence

This inventory distinguishes module identity from repository topology. A repository is not assigned to a module until reconciliation and approval confirm the relationship.

| Repository | URL or location | Module or shared domain | Relationship | Evidence | Status |
|---|---|---|---|---|---|
| aio-digital-office | https://github.com/wfjajara/aio-digital-office | Global architecture and governance | Canonical governance | Repository README and commit `1225e31` | Identified |
| aio-hub | https://github.com/wfjajara/aio-hub | AIO Hub institutional capability; related to M01 | Project/architecture/governance repository | README and committed repository evidence; Notion M01 registry boundary note | Identified; one-to-one M01 mapping not established |
| Pending | Pending | M02 | Pending reconciliation | Pending | Unknown |
| Pending | Pending | M03 | Pending reconciliation | Pending | Unknown |
| Pending | Pending | M04 | Pending reconciliation | Pending | Unknown |
| Pending | Pending | M05 | Pending reconciliation | Pending | Unknown |
| Pending | Pending | M06 | Pending reconciliation | Pending | Unknown |
| Pending | Pending | M07 | Pending reconciliation | Pending | Unknown |
| Pending | Pending | M08 | Pending reconciliation | Pending | Unknown |
| Pending | Pending | M09 | Pending reconciliation | Pending | Unknown |
| Pending | Pending | M10 | Pending reconciliation | Pending | Unknown |
| Pending | Pending | M11 | Pending reconciliation | Pending | Unknown |
| Pending | Pending | M12 | Pending reconciliation | Pending | Unknown |
| Pending | Pending | M13 | Pending reconciliation | Pending | Unknown |
| Pending | Pending | M14 | Pending reconciliation | Pending | Unknown |
| aio-visual-atlas | https://github.com/wfjajara/aio-visual-atlas | Candidate navigation capability | Implementation/governance repository candidate | README and technical architecture proposal | Identified; module and shared-domain disposition pending |
| aio-prop-control-plane-dev | https://github.com/wfjajara/aio-prop-control-plane-dev | Candidate operational capability | Implementation repository with API evidence | README and route inventory | Identified; module disposition pending |
| gpt-openbot-bridge | https://github.com/wfjajara/gpt-openbot-bridge | Candidate integration capability | Integration repository | README and workflow inventory | Identified; shared/platform disposition pending |
| aiomoney | https://github.com/wfjajara/aiomoney | Candidate capability | Repository identity only | README | Scope pending |
| aio.io | https://github.com/wfjajara/aio.io | Candidate portal or experience capability | Repository identity; contents require reconciliation | Repository inventory | Scope pending |
| Shared platform candidates | Not mapped | Cross-cutting shared platform | Ownership pending | Repository inventory | Unknown |

## Confirmed local inventory

- Branch: `main`
- Origin: `https://github.com/wfjajara/aio-digital-office.git`
- Current tracked source: `README.md`
- Documentation branch files: architecture, governance, ADR, and contract Markdown
- Implemented application, package manifest, API specification, and contract schema: not found

## Mapping limitations

No implementation repository can be assigned to M01-M14 from the current evidence. No repository name, remote, module responsibility, or contract source establishes a mapping by itself.

## Repository classification

- **Architecture repository:** owns global architecture and governance.
- **Implementation repository:** implements one or more approved modules or shared capabilities.
- **Documentation repository:** owns governed documentation without implementation authority.
- **External repository:** an implementation or source repository not managed from this repository.

## Relationship rules

- A module may have one repository, several repositories, or share repositories only when approved.
- Repository ownership does not establish module ownership.
- Historical source repositories must be preserved and reconciled.
- Migrating or merging repository history requires separate approval.
- Repository creation does not authorize production deployment or external integration.

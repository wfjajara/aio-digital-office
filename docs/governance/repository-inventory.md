# Repository Inventory

**Status:** Pending approved evidence

This inventory distinguishes module identity from repository topology. A repository is not assigned to a module until reconciliation and approval confirm the relationship.

| Repository | URL or location | Module or shared domain | Relationship | Evidence | Status |
|---|---|---|---|---|---|
| aio-digital-office | https://github.com/wfjajara/aio-digital-office | Global architecture and governance | Canonical governance | Repository README and commit `1225e31` | Identified |
| Pending | Pending | M01 - AIO Hub | Pending reconciliation | Pending | Unknown |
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
| Pending | Pending | Shared platform | Pending reconciliation | Pending | Unknown |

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

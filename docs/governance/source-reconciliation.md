# Source Reconciliation Register

**Status:** Pending evidence

This register tracks approved sources used to define the 14 official modules. It must not be populated from assumptions, inferred names, or implementation state.

## Registry fields

For every source:

- Source identifier
- Source title
- Source location
- Source type
- Source owner
- Date observed
- Scope covered
- Trust and approval status
- Conflicts or gaps
- Reconciliation decision

## Module evidence register

| Module | Approved source | Name | Responsibility | Repository | State |
|---|---|---|---|---|---|
| M01 | Pending | AIO Hub identified | Pending reconciliation | Pending | Source needed |
| M02 | Pending | Pending | Pending | Pending | Source needed |
| M03 | Pending | Pending | Pending | Pending | Source needed |
| M04 | Pending | Pending | Pending | Pending | Source needed |
| M05 | Pending | Pending | Pending | Pending | Source needed |
| M06 | Pending | Pending | Pending | Pending | Source needed |
| M07 | Pending | Pending | Pending | Pending | Source needed |
| M08 | Pending | Pending | Pending | Pending | Source needed |
| M09 | Pending | Pending | Pending | Pending | Source needed |
| M10 | Pending | Pending | Pending | Pending | Source needed |
| M11 | Pending | Pending | Pending | Pending | Source needed |
| M12 | Pending | Pending | Pending | Pending | Source needed |
| M13 | Pending | Pending | Pending | Pending | Source needed |
| M14 | Pending | Pending | Pending | Pending | Source needed |

## External repository evidence discovered

| Repository | Evidence | Reconciled fact | Module relationship |
|---|---|---|---|
| `wfjajara/aio-hub` | README and governance documents | AIO Hub is the command center and institutional authority | M01 candidate; confirmed name, exact module number remains governed by this repository |
| `wfjajara/aio-visual-atlas` | README and technical proposal v0.1 | Visual Atlas is a visual navigation and intelligence capability | Candidate capability or module; not assigned to M02-M14 |
| `wfjajara/aio-prop-control-plane-dev` | README and implemented API routes | AIO Prop control plane has operational synchronization work | Candidate implementation or module; module number not established |
| `wfjajara/aiomoney` | README | Repository exists but no scope evidence is present | Not assigned |
| `wfjajara/gpt-openbot-bridge` | README and agent workflow | OpenBot is an integration bridge for agent specifications | Shared/platform integration candidate; not assigned |

No repository name or description is sufficient to assign an official module number.

## Canonical module inventory search

**Status:** Blocked - source location unknown

Repository searches performed:

- `owner:wfjajara "14 módulos"`
- `owner:wfjajara "M14"`
- `owner:wfjajara "14 specialized modules"`
- `owner:wfjajara "official modules"`

Result: no approved canonical inventory was found in the accessible private repositories or in this checkout.

The canonical inventory must identify:

- Official name of every module
- Official module number for every module
- Canonical responsibility
- Canonical owner
- Canonical repository disposition
- Approval evidence

## Reconciliation rules

1. A source is advisory until it is approved by the applicable authority.
2. Conflicting sources must remain visible and unresolved.
3. Existing implementation history must not overwrite architecture facts.
4. Repository names do not establish module names or responsibilities.
5. A module's implementation status is not evidence of architecture approval.
6. Missing evidence must remain explicit.

## Completion criteria

Source reconciliation is complete only when every module has:

- An approved identification source
- A reconciled name
- A reconciled responsibility statement
- A reconciled owner
- A reconciled repository disposition
- Explicitly resolved conflicts
- Traceable review and approval records

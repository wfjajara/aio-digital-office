# Official Module Catalog

**Status:** Provisional

The ecosystem has 14 official modules. Only Module 01 is currently identified in the repository. An implementation repository or separate application is not assumed from this catalog.

| ID | Module | Status | Responsibility | Canonical repository |
|---|---|---|---|---|
| M01 | AIO Hub | Reconciled in repository evidence | Command center and institutional authority for the AIO Digital Office | `wfjajara/aio-hub` |
| M02 | To be identified | Pending source reconciliation | Not defined | To be confirmed |
| M03 | To be identified | Pending source reconciliation | Not defined | To be confirmed |
| M04 | To be identified | Pending source reconciliation | Not defined | To be confirmed |
| M05 | To be identified | Pending source reconciliation | Not defined | To be confirmed |
| M06 | To be identified | Pending source reconciliation | Not defined | To be confirmed |
| M07 | To be identified | Pending source reconciliation | Not defined | To be confirmed |
| M08 | To be identified | Pending source reconciliation | Not defined | To be confirmed |
| M09 | To be identified | Pending source reconciliation | Not defined | To be confirmed |
| M10 | To be identified | Pending source reconciliation | Not defined | To be confirmed |
| M11 | To be identified | Pending source reconciliation | Not defined | To be confirmed |
| M12 | To be identified | Pending source reconciliation | Not defined | To be confirmed |
| M13 | To be identified | Pending source reconciliation | Not defined | To be confirmed |
| M14 | To be identified | Pending source reconciliation | Not defined | To be confirmed |

## Reconciliation evidence update

External repository inspection identified candidate capabilities, but it did not identify an approved 14-module inventory:

- AIO Hub: confirmed repository identity for the M01 candidate.
- Visual Atlas: capability evidenced; module number pending.
- AIO Prop: implementation repository evidenced; module number pending.
- Gestão Inteligente: approved departmental governance evidenced in AIO Hub; module number pending.
- aiomoney: repository identified; scope pending.
- OpenBot bridge: integration candidate; module number pending.

## Reconciled M01 record

Based on the evidence in `wfjajara/aio-hub`:

- Official repository identity: `AIO Hub`
- Ecosystem position: Module 01
- Purpose: command center for architecture, governance, contracts, technical decisions, and coordinated execution
- Institutional authority: governance and human approvals remain with CEO and approved policy
- Operational orchestration: Central Orchestrator coordinates authorized execution
- Explicit exclusions: this evidence does not establish runtime, persistence, authentication, integrations, deployment, production operations, or named individuals
- Implementation status: repository bootstrap/documentation, with workstreams and blockers tracked

M01 is reconciled at the identity and scope level. Technical implementation remains pending evidence and approval.

## Canonical inventory blocker

No source location or approved canonical inventory is currently available. Repository searches found evidence for AIO Hub, Visual Atlas, AIO Prop, Gestão Inteligente, aiomoney and OpenBot bridge, but did not find an approved list assigning official module numbers M02-M14.

This catalog must remain provisional until the source is provided and reconciled.

## Mapping workflow

The catalog is updated only after source reconciliation:

1. Record the approved source for a module name and purpose.
2. Define responsibility, exclusions, data ownership, and contracts.
3. Identify implementation dependencies and shared-platform dependencies.
4. Confirm repository or repository disposition.
5. Link the evidence and approval record.
6. Change the status only after the applicable review is complete.

Use [the module mapping template](module-mapping-template.md) for the evidence and approval fields of each module.

Use [the source reconciliation register](../governance/source-reconciliation.md) to track evidence and [the module record checklist](module-record-checklist.md) to verify completion.

## Required module record

Every official module must define:

- Purpose and in-scope responsibilities
- Explicitly excluded responsibilities
- Data ownership
- Public contracts
- Dependencies on modules and shared-platform capabilities
- Security and audit requirements
- Deployment and repository disposition
- Lifecycle, approval, implementation, test, and verification status

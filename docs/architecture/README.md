# AIO Digital Office - Ecosystem Architecture

**Status:** Draft for review — module identities reconciled with the official catalog on 2026-12-13 (see [Official Module Catalog](module-catalog.md)); contracts, owners, and repository mapping remain pending evidence gates.

## System context

The AIO Digital Office is delivered through one unified portal composed of 14 official specialized modules. The portal provides the integrated navigation and orchestration experience; it is not itself a fifteenth module.

The 14 official modules (identities transcribed from the Notion module registry; see the catalog for evidence state per module):

| ID | Official name | ID | Official name |
|---|---|---|---|
| M01 | Hub — Command & Orchestration (historical label; current CEO-ratified mandate: Functional Catalog and Module Coordination) | M08 | Integration & Tool Center |
| M02 | Second Brain | M09 | Organization Management |
| M03 | Agent Ecosystem | M10 | Financial & Resource Intelligence |
| M04 | Digital Ops | M11 | Product Lifecycle & Quality Management |
| M05 | Universal Product Factory | M12 | Customer & Partner Experience |
| M06 | Security & Risk | M13 | Growth & Market Intelligence |
| M07 | Decision Intelligence | M14 | Innovation & Research |

```mermaid
flowchart TB
    Users[Users and administrators]
    Portal[Unified portal]

    subgraph Modules[14 specialized modules]
        M01[Module 01 - Hub Command and Orchestration]
        M02[Module 02 - Second Brain]
        M03X[M03-M13 - see official module catalog]
        M14[Module 14 - Innovation and Research]
    end

    subgraph Platform[Shared platform capabilities]
        Identity[Identity and access]
        Contracts[Contracts and APIs]
        Observability[Observability]
        Data[Data governance]
    end

    Users --> Portal
    Portal --> M01
    Portal --> M02
    Portal --> M03X
    Portal --> M14
    Modules --> Platform
```

## Architectural principles

1. The portal and modules are separate architectural concerns.
2. Module-specific capabilities belong to the owning module.
3. Cross-cutting capabilities are shared-platform capabilities, not modules.
4. Modules expose explicit contracts and consume shared-platform capabilities.
5. Module boundaries must preserve independent evolution without duplicate ownership.
6. Repository topology is a deployment decision, not a module definition.
7. Existing histories and source artifacts must be reconciled before migration.
8. Architecture decisions require traceable evidence and approval.

## Responsibility boundaries

| Layer | Owns | Does not own |
|---|---|---|
| Unified portal | Navigation, shell composition, cross-module experience | Domain behavior owned by modules |
| Module | Domain policy, workflows, module data, module contracts | Shared identity, cross-cutting infrastructure, another module's domain |
| Shared platform | Reusable cross-cutting capabilities and standards | A module's domain policy |
| This repository | Global architecture, governance, contracts, standards | Module implementation unless explicitly approved |

## Interaction model

- Requests enter through the unified portal or an approved API entry point.
- The portal routes users and operations to the appropriate module.
- Modules use shared platform capabilities for identity, integration, and operations.
- Modules communicate through documented contracts rather than hidden internal coupling.
- Data ownership remains explicit for each module.

## Architecture status

The following information is not yet established and must not be inferred:

- Verified responsibilities and domain boundaries of Modules 01 through 14 beyond the registry descriptions recorded in the [Official Module Catalog](module-catalog.md)
- Module domain boundaries
- Canonical data ownership
- Integration protocols
- Deployment topology
- Shared-platform service ownership
- Repository-to-module mapping
- Source and migration reconciliation

Before architecture can advance from draft to approved status, a traceable source for each item must be added and reviewed.

## AIOX agent team — visual reference

Default 12-agent core squad of the AIOX skill (source: `.agents/skills/AIOX/agents/`, `.aiox-core/core-config.yaml`), grouped by work phase with explicit color tokens:

![Equipe padrão da Skill AIOX](aiox-team-mindmap.png)

Interactive HTML version with the documented design system: [aiox-team-mindmap.html](aiox-team-mindmap.html).

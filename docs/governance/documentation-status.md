# Documentation and Status Index

**Status:** Draft for review

This index records what the repository governs and what remains blocked by missing source evidence.

## Approved repository facts

| Item | Current status | Evidence |
|---|---|---|
| Unified portal and 14 modules | Established by repository scope | ADR 0001 |
| Shared capabilities are not modules | Established by repository scope | ADR 0002 |
| Lifecycle claims require evidence | Established governance rule | ADR 0003 |
| No migration or external integration authorized | Repository scope control | `README.md` |
| Existing histories and artifacts preserved | Repository scope control | `README.md` |

## Documentation delivered

- Ecosystem architecture overview
- 14-position module catalog
- Module mapping template
- Module record completion checklist
- Shared platform boundary model
- Shared platform ownership matrix
- Source reconciliation register
- Engineering standards
- Architecture review and approval gates
- [Evidence intake template](evidence-intake-template.md)
- [Repository inventory](repository-inventory.md)
- Architecture repository review (2026-12-07) — moved to the private AIO vault on 2026-12-13 (see [governance notice](README.md))
- [Architecture checklist execution (2026-12-07)](architecture-checklist-execution-2026-12-07.md)
- [Remediation plan (2026-12-07)](remediation-plan-2026-12-07.md)
- [Contract catalog](../contracts/README.md)
- [Traceability matrix](traceability-matrix.md)
- [Data ownership register](data-ownership.md)
- Security and privacy review — moved to the private AIO vault on 2026-12-13 (see [governance notice](README.md))
- [Documentation validation report](documentation-validation.md)
- [Architecture approval record](architecture-approval.md)
- [Operations backlog (living source)](../operations/backlog.md)
- [Review preparation](review-preparation.md)
- [Review checklist](review-checklist.md)
- [Change summary](change-summary.md)
- [Formal review report](formal-review-report.md)
- [Approval evidence template](approval-evidence-template.md)
- [Human review handoff](human-review-handoff.md)
- Architecture Decision Records

## Blocked work

| Work item | Blocker | Next evidence required |
|---|---|---|
| Define Module 01 implementation scope | Functional mandate is CEO-ratified; technical boundary closure, owner/SoR, and implementation remain unestablished | Technical ratification and implementation evidence |
| Verify module registry baseline | Accepted by the user as the identity/name baseline; Notion verification remains unverified and evidence is partial | Independent source verification |
| Define module owners | Functional owner fields are mostly blank; M04 has documentary-only provisional accountability | Approved owner assignments |
| Assign shared capability owners | No canonical owner evidence | Approved owner assignments |
| Map canonical repositories | Some repositories identified; no complete module-to-repository mapping | Approved repository dispositions |
| Map module contracts | Box.com integration contract scope aprovado (AIO-BOX-INTEGRATION-001); contratos de módulo ainda pendentes | Aprovação de contratos de módulo (item 6) |
| Assign data ownership | Module domains absent | Approved data inventory |
| Approve security and privacy controls | Box.com integration scope aprovado pelo CEO; revisão de segurança e privacidade (item 7) pendente | revisão de segurança/privacidade do Box (registro interno no cofre privado desde 2026-12-13) pendente aprovação do item 7 antes do Gate G3 |
| Approve implementation standards | Standards remain draft | Technical review and approval |

## Status meaning

- **Draft:** Documentation exists but is not approved.
- **Pending:** Required evidence has not been reconciled.
- **Approved:** Architecture authority approved the record.
- **Implemented:** Approved implementation exists.
- **Tested:** Applicable tests produced evidence.
- **Independently verified:** Verification was performed separately.

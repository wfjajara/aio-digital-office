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
- [Contract catalog](../contracts/README.md)
- [Traceability matrix](traceability-matrix.md)
- [Data ownership register](data-ownership.md)
- [Security and privacy review template](security-privacy-review.md)
- [Documentation validation report](documentation-validation.md)
- [Architecture approval record](architecture-approval.md)
- [Implementation backlog](implementation-backlog.md)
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
| Define Module 01 ownership | M01 responsibility not reconciled | Approved source for AIO Hub scope |
| Define Modules 02-14 | Names and responsibilities absent | Approved module inventory |
| Assign shared capability owners | No owner evidence | Approved owner assignments |
| Map canonical repositories | Repository assignments absent | Approved repository inventory |
| Map module contracts | Contract sources absent | Approved contract inventory |
| Assign data ownership | Module domains absent | Approved data inventory |
| Approve security and privacy controls | Module and integration scope absent | Threat and privacy evidence |
| Approve implementation standards | Standards remain draft | Technical review and approval |

## Status meaning

- **Draft:** Documentation exists but is not approved.
- **Pending:** Required evidence has not been reconciled.
- **Approved:** Architecture authority approved the record.
- **Implemented:** Approved implementation exists.
- **Tested:** Applicable tests produced evidence.
- **Independently verified:** Verification was performed separately.

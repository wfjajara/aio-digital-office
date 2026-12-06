# Data Ownership Register

**Status:** Pending source reconciliation

This register establishes canonical data ownership and controlled access across the unified portal, modules, and shared platform.

## Ownership rules

- One module or shared capability is the canonical owner of each governed data domain.
- Canonical ownership does not require physical data isolation.
- Copies, caches, projections, replicas, and event views must retain provenance and authorization.
- Cross-module access is read or write access only by an approved contract.
- The unified portal must not become a hidden owner of module data.
- Shared-platform capabilities must not own module domain records unless separately approved.

## Data register

| Data domain | Canonical owner | Sensitivity | Retention | Access contract | Source evidence | Status |
|---|---|---|---|---|---|---|
| Identity and account | Shared platform candidate | Pending | Pending | Pending | Pending | Blocked |
| AIO Hub data | M01 candidate | Pending | Pending | Pending | Pending | Blocked |
| M02 domain data | M02 candidate | Pending | Pending | Pending | Pending | Blocked |
| M03 domain data | M03 candidate | Pending | Pending | Pending | Pending | Blocked |
| M04-M14 domain data | Pending | Pending | Pending | Pending | Pending | Blocked |
| Audit and operational records | Shared platform candidate | Pending | Pending | Pending | Pending | Blocked |

## Required data record

For every data domain:

- Canonical owner
- Business purpose
- Data classification
- Source system
- Processing purpose
- Consumers
- Access policy
- Retention period
- Deletion process
- Export and portability process
- Audit requirements
- External transfer requirements
- Backup and recovery requirements

## Cross-domain access

Before access is approved:

1. Identify both source owner and consumer.
2. Specify purpose and minimum necessary fields.
3. Select a documented contract or event.
4. Apply authorization and audit controls.
5. Define retention and deletion behavior.
6. Record architecture and privacy approval.

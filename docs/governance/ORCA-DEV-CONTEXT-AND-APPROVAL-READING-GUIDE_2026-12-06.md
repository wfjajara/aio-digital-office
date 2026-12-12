# ORCA DEV — AIO Digital Office Context & Approval Reading Guide

**Record:** AIO-ORCA-CONTEXT-001  
**Observed:** 2026-12-06  
**Repository:** `wfjajara/aio-digital-office`  
**Work branch:** `docs/cross-repository-reconciliation-2026-12-06`  
**Current source manifest:** `docs/sources/manifest.reconciliation-2026-12-06.v5.json`  
**Canonical Notion hub:** [03 — AIO DIGITAL OFFICE](https://app.notion.com/p/411fd84ad77781059be2d99dd7e6c1b7)

## 1. Read these first

1. `docs/governance/AIO-DOC-SYNC-RECON-001_cross-repository-reconciliation_2026-12-06.md`
2. `docs/governance/AIO-DOC-SYNC-RECON-001_ADDENDUM-03_readback-verification_2026-12-06.md`
3. `docs/governance/AIO-DOC-SYNC-RECON-001_ADDENDUM-05_verified-box-expansion_2026-12-06.md`
4. `docs/governance/AIO-DOC-SYNC-RECON-001_ADDENDUM-06_dropbox-expansion_2026-12-06.md`
5. `docs/governance/AIO-DOC-SYNC-RECON-001_ADDENDUM-08_notion-expansion_2026-12-06.md`
6. `docs/sources/manifest.reconciliation-2026-12-06.v5.json`
7. `docs/sources/notion/AIO-STATE-INC-043-048_2026-12-05.md`
8. `docs/sources/notion/GITHUB-STD-001_institutional-repository-standard_v1.0.md`
9. `docs/sources/notion/AIOX-engineering-framework-decision_2026-11-08.md`
10. `docs/sources/notion/ARQ-002_AIO-Universal-Accelerator_v2.0.md`

## 2. What this branch represents

This branch is a manually assembled, additive documentary snapshot intended to give Orca Dev traceable context about AIO Digital Office architecture, governance, decisions, source artifacts, skills, evidence and open items.

It is **not** the approved production baseline, not a runtime implementation, not a release, and not proof of full parity between Notion, Dropbox, Box and GitHub.

The branch contains 70 selected source snapshots:
- Notion: 26
- Dropbox: 15
- Box: 29

Inventories show wider source populations:
- Box: 79 items in the canonical folder; 29 selected content exports, 50 inventory-only.
- Dropbox: 67 scoped search results; 15 selected content exports, 52 not yet content-reviewed.
- Notion: 26 selected pages exported; descendant pages and databases are not exhaustively enumerated.

## 3. Approval and execution semantics — mandatory

Never infer approval from a filename, document existence, version number, folder placement, Git commit or readback.

Keep these states separate:

| State | Meaning |
|---|---|
| PROPOSED / DRAFT / CANDIDATE | Not an approved decision baseline |
| APPROVED | Explicit approval recorded by the CEO for the stated scope only |
| DOCUMENTED | Content is recorded; this does not imply approval or implementation |
| IMPLEMENTED | The approved technical change has actually been applied |
| TESTED | A defined test was executed and its evidence is available |
| VERIFIED | A defined verification was completed, with evidence and verifier |
| SYNCED | The destination was read back and reconciled to the source under an explicit sync criterion |
| BLOCKED | A documented dependency or gate prevents progress |
| NOT_EVALUABLE | Evidence is insufficient to make the claim |

An approval is limited to the scope written in the source. For example:
- The AIOX decision approves strategic selection of AIOX as an engineering framework reference; it does not itself approve installation, configuration, integration, agent activation, spending or deployment.
- ARQ-002 / UAA v2.0 is approved for elaboration/documentation; its source does not declare technical implementation or functional testing.
- GITHUB-STD-001 is documented as an institutional repository standard, with final owner/name validation pending.
- The 2026-12-05 project state record is PROPOSED / evidence-supported, not an approved global baseline.
- The CEO-approved Dropbox strategic directive and repository-architecture source retain their own approval status and scope; they do not automatically approve every downstream technical action.

## 4. Source authority and conflict handling

- Notion: canonical source for governance, explicit CEO decisions, project status, history and provenance.
- Dropbox: primary working/document repository; preserve original paths and Paper IDs.
- Box: complementary repository and archive; preserve file IDs, revisions and hashes.
- GitHub: versioned engineering snapshot for consumption and review; not a source of approval.

If two sources conflict, do not silently choose the newest timestamp or overwrite one with the other. Record both source IDs, exact conflicting statements, dates and current decision status; mark the issue unresolved and request CEO disposition when required.

## 5. Engineering guardrails

1. Do not merge this branch into `main` or deploy from it without the required review and specific authorization.
2. Do not execute the existing scheduled/document-sync workflow. Its configuration and manifest have a documented mismatch and the operating mode remains manual/documentary.
3. Do not write changes back to Notion, Dropbox or Box as part of consuming these snapshots unless a separate scope authorizes it.
4. Do not activate external integrations, paid services, production services or Neon.
5. Do not copy secrets, tokens, credentials, private keys or unnecessary personal data into the repository.
6. Preserve existing files and history. Add new evidence through a new branch/commit; do not silently replace source snapshots.
7. Do not assume a skill file is approved for execution merely because it is present in Box or GitHub.
8. Do not claim that an audit, test, security review, QA review or maturity gate is complete without the cited evidence.

## 6. How to report a work item

For each proposed engineering task, report:
- Source document and exact source ID;
- source decision state and approved scope;
- dependencies and unresolved conflicts;
- implementation state;
- test plan and test result;
- verification evidence;
- synchronization/readback evidence;
- required CEO decision, if any.

If approval is missing or conflicting, stop before consequential implementation and surface the precise decision required.

## 7. Current limitations

The 70 source snapshots have been fetched again from GitHub during this reconciliation. This confirms destination retrievability, not complete byte-for-byte source parity. The remaining Box and Dropbox content and all unenumerated Notion descendants/databases require further review.

**Current state:** documentary context package CREATED and readback verified. Full synchronization NOT COMPLETED. GitHub `main` NOT MODIFIED by this reconciliation.

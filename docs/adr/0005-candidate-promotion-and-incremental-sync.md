# ADR 0005: Candidate snapshots, promotion, and incremental synchronization

- **Status:** Proposed
- **Date:** 2026-12-11

## Context

Operational evidence from December 2026 exposed three structural weaknesses in the pull-only sync (ADR 0004 implementation):

1. A Dropbox entry listed and then vanished before download (`LookupError not_found`, 2026-12-06) failed the whole provider — and, because the workflow's commit step was skipped on step failure, snapshots already produced by the Notion provider in the same run were discarded uncommitted.
2. Every run re-rendered the full Notion subtree (246 files) even when nothing changed, pushing runtime against the 30-minute job timeout (observed cancellations on 2026-12-07…09) and re-committing manifest churn.
3. The script, configuration, and requirements exist twice (installed instance at repo root and the bundled `notion-document-sync` skill under `.agents/skills/`), plus a committed `dist/notion-document-sync.zip` snapshot — three copies that can drift silently. A diverged third config variant (`references/document-sync.yml`, the scheduler template) already showed how easily they desync.

## Options

### Option A: Overwrite canonical snapshots in place (status quo ante)

Pros:
- Simple; snapshots always reflect the latest external state.

Cons:
- A bad or premature external edit lands in Git unreviewed, contradicting this repository's approval-gate governance.
- A transient download error loses the whole run's work.

### Option B: Hash-addressed candidates + separate promotion + incremental cache

Pros:
- Canonical snapshots change only through an explicit, reviewed promotion step (`--promote-candidates`, hash-verified).
- Failed providers no longer discard successful ones: per-provider isolation in the runner plus partial-commit semantics in the workflow.
- Incremental runs skip unchanged Notion subtrees (manifest `last_edited_time` + content hash) and unchanged Dropbox files (`size` + `server_modified` + hash), keeping scheduled runs well inside the timeout.
- Single-source discipline: the skill copy is canonical; installed copies must be byte-identical, enforced by a CI equality check. The committed zip is removed in favor of on-demand packaging.

Cons:
- Canonical snapshots can lag external sources until someone runs promotion.
- Manifest schema grows (`pages`/`files` caches), which consumers must tolerate.

### Option C: Manual export/publication per change

Pros:
- Full human review of every snapshot.

Cons:
- Operationally heavy at 246+ documents; stale snapshots are the predictable outcome (rejected by ADR 0004 already).

## Decision

Adopt Option B for the sync runner and workflow:

- Changed content is written as a hash-addressed candidate under `docs/sources/.candidates/`; identical content is a no-op; new content is created canonically.
- Promotion is a separate, explicit operation (`scripts/sync_documents.py --promote-candidates`, optionally via `workflow_dispatch` with `promote_candidates=true`).
- The previous run's `manifest.json` is the incremental cache: Notion subtrees whose page `last_edited_time` and file hash match are skipped entirely; Dropbox downloads are skipped when size + `server_modified` + hash match the cache. A Dropbox entry that vanishes between listing and download (`not_found`) is skipped and counted, not fatal; unknown download errors still fail the provider.
- The workflow commits whatever the sync produced (including partial provider failures, recorded in the manifest) and only then fails the job, so evidence is never discarded silently.
- Skill and installed copies of script/config/requirements must remain byte-identical (enforced in CI); `dist/` is no longer committed.

## Consequences

- Scheduled runs remain pull-only and non-destructive (ADR 0004 invariants preserved: no source deletions, no credential material in artifacts).
- A run that fails on one provider still commits the other providers' snapshots and the manifest describing the failure.
- Promotion lag is visible: candidates accumulate under `.candidates/` in Git until promoted; sync status labels (`synced_with_candidates`, `skipped_documents`, `skipped_missing`) make the state explicit in every manifest.
- First run after this change is a full render (no cache yet); subsequent scheduled runs should drop well below the timeout.

## Required evidence

- Unit tests for candidate creation/promotion, hash-mismatch skip, incremental Notion skip, Dropbox error classification, and manifest cache behavior (`tests/test_sync_documents.py`).
- Workflow validation that partial results commit and that a failing sync step still fails the job after committing.
- CI equality check for skill/installed copies.

## Approval authority

Repository governance per `docs/governance/approval-gates.md`; this ADR is recorded as **Proposed** with the implementation, pending the approval flow defined there.

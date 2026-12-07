# Remediation Plan — Architecture Review 2026-12-07

- **Author:** Aria (architect), via `*create-plan`
- **Inputs:** `architecture-repository-review-2026-12-07.md` (findings HIGH-1…LOW), `architecture-checklist-execution-2026-12-07.md` (26 criteria: 7 Pass / 8 Partial / 11 Fail)
- **Status:** Planning artifact. **Implementation is not authorized by this plan** — per `implementation-backlog.md` and the CEO approval record, Gate G3 remains closed until Phase 0 completes. Code changes below are sequenced *preparation* items for approval, executed later by @dev (Dex); pushes/PRs/branch cleanup by @github-devops (Gage); data-ownership items consulted with @data-engineer (Dara).
- **Sequencing:** Phase 0 (decision) gates everything that *enables* automation. Phases 1–2 (hardening + tests) can be built on a review branch once Phase 0 ratifies scope. Phases 3–5 are hygiene and can proceed in parallel after Phase 0.

## Phase 0 — Governance reconciliation (blocks enablement)

Objective: make the written authorization match reality — one way or the other.

| ID | Action | Owner | Gate / depends | Exit criterion | Effort |
|---|---|---|---|---|---|
| R0.1 | Decide: ratify bounded sync exception **or** suspend automation (disable schedule + Dropbox) until G3 | CEO (user) | — | Decision recorded with date/scope/immutable reference | S |
| R0.2 | Amend ADR 0004 to Accepted (if ratified) with: Dropbox scope rule, direct-commit-vs-PR policy, snapshot fidelity + pruning stance; update `document-sync.md` status | @architect | R0.1 | ADR status Accepted as governance fact; arch doc no longer "Draft" | S |
| R0.3 | Reconcile stale claims: README scope/initial-state, `documentation-status.md`, formal review report addendum, CEO record (fill approval reference; explicit Decision 4 placeholder) | @architect | R0.2 | No document asserts "no implementation/integration" while automation is enabled (or vice versa); checklist #3/#4/#5 → Pass | M |
| R0.4 | Record this review + checklist + plan in the traceability matrix / documentation index | @architect | R0.3 | New artifacts linked from README + documentation-status | S |

## Phase 1 — Harden the runner and workflow (safety)

Objective: ingestion fails closed, artifacts are deterministic, automation is reviewable and least-privilege.

| ID | Action | Owner | Gate / depends | Exit criterion | Effort |
|---|---|---|---|---|---|
| R1.1 | Dropbox: require explicit non-empty root folder (fail if unset/`/`); enforce `TEXT_SUFFIXES` allowlist + per-file size cap before download | @dev | Phase 0 | Config-validation test: missing/root scope → SyncError; oversized/binary files skipped with manifest count | M |
| R1.2 | Deterministic manifest: replace wall-clock `generated_at` in committed artifact with content-derived data (per-source hashes/counts); keep run timestamp in logs only | @dev | Phase 0 | Two consecutive syncs over unchanged sources produce zero diff | S |
| R1.3 | Automated commits via pull request branch (bot branch + PR) instead of direct push to `main`; protect `main` | @dev + @github-devops | Phase 0, R0.2 policy | Bot commits appear only through reviewed PRs; checklist #14 → Pass | M |
| R1.4 | Least-privilege secrets: inject only enabled providers' secrets (or split workflows per provider); pin Actions by full SHA | @dev + @github-devops | Phase 0 | Workflow env contains only enabled providers' vars; actions pinned by SHA | S |
| R1.5 | Remove dead config/code surface: wire or delete `schedule_timezone`, `commit_changes`, `prune_stale_files`, `NOTION_ROOT_PAGE_ID` secret, `google_export_mime()` | @dev | Phase 0 | Config keys all consumed or absent; single resolution path for Notion root ID | S |

## Phase 2 — Testability and CI gate

Objective: the daily-running code gains a safety net before it gains features.

| ID | Action | Owner | Gate / depends | Exit criterion | Effort |
|---|---|---|---|---|---|
| R2.1 | Split `scripts/sync_documents.py` into provider adapter modules (notion/dropbox/box/google) + shared core; lazy provider imports so helpers import without SDKs | @dev | Phase 0 | Helper tests import without provider deps; adapters independently unit-testable | L |
| R2.2 | Mocked provider tests: Notion pagination/429 retry/block rendering incl. unsupported blocks; Dropbox pagination/unsupported-skip; Box offset pagination; Google export routing; path-collision behavior | @dev | R2.1 | Adapter test suite green in `.venv` and in CI; checklist #16 → Pass | L |
| R2.3 | PR quality workflow: install requirements, run unit tests, validate config (fail-closed scope), check internal links | @dev + @github-devops | R2.2 | Failing tests block merge; checklist #17 → Pass | M |
| R2.4 | Retry policy for Dropbox/Box/Google transports (bounded backoff), consistent with Notion | @dev | R2.2 | Transient-failure tests pass; checklist #18 → Pass | M |

## Phase 3 — Deduplicate artifacts (single source of truth)

Objective: one canonical runner/config; generated packages are built, not tracked.

| ID | Action | Owner | Gate / depends | Exit criterion | Effort |
|---|---|---|---|---|---|
| R3.1 | Remove tracked `dist/notion-document-sync.zip`; build it in CI/release from canonical sources | @dev + @github-devops | Phase 0 | Zip absent from tree; release artifact reproducible from `scripts/` + `config/` | S |
| R3.2 | Make `.agents/skills/notion-document-sync/` reference (not copy) the canonical script/config, or generate skill copies in CI with equality check | @dev | R3.1 | CI fails if copies diverge; checklist #22 → Pass | M |
| R3.3 | Rename skill references unambiguously (`workflow-document-sync.yml` vs `document-sync.yaml`) | @dev | R3.2 | No `.yaml`/`.yml` collision in names or docs | S |

## Phase 4 — Snapshot fidelity and lifecycle

Objective: generated snapshots become *measured* evidence, not silent approximations.

| ID | Action | Owner | Gate / depends | Exit criterion | Effort |
|---|---|---|---|---|---|
| R4.1 | Manifest metrics per provider: files written, blocks/files skipped by reason, collisions, bytes; fix `documents` count semantics | @dev | Phase 0 (design in R0.2) | Manifest reconciles with `docs/sources/**` file counts | M |
| R4.2 | Collision-safe filenames (content hash or numeric suffix) for Notion/Dropbox/Box/Google outputs | @dev | R4.1 | Two same-title pages produce two files; regression test | M |
| R4.3 | Stale-snapshot policy decision + implementation (prune, quarantine, or retain-with-report) | CEO + @architect + @data-engineer (ownership) | R0.2 | Policy recorded in ADR 0004 amendment; stale files handled per policy | M |
| R4.4 | Failure visibility: partial-sync artifacts preserved for inspection (upload Actions artifact / PR with manifest) instead of discarded | @dev + @github-devops | R1.3 | Failed runs leave inspectable evidence; checklist #26 → Pass | S |

## Phase 5 — Repository hygiene

Objective: small, safe cleanups that prevent recurrence.

| ID | Action | Owner | Gate / depends | Exit criterion | Effort |
|---|---|---|---|---|---|
| R5.1 | Replace absolute home paths in tracked inventory docs with relative placeholders; add `.env*` (and local secret patterns) to `.gitignore` | @dev | Phase 0 | `git grep` for home paths returns only historical generated sources (accepted) or nothing in governed docs | S |
| R5.2 | Branch hygiene: short-lived branches per change; delete superseded remote branches (`docs/readme-governance-boundaries-2026-11-27`, `feat/global-architecture-and-module-boundaries-v1`) after merge/supersession confirmation | @github-devops | Phase 0 | Remote branch list matches active work only | S |
| R5.3 | Refresh stale prose (`README.md` initial-state, module-catalog/source-reconciliation deltas from this branch) | @architect + @dev | R0.3 | Spot-check: no forward-looking "to be added" claims for delivered docs | S |

## Sequencing

```text
Phase 0 (decision + records)
   ├── Phase 1 (hardening) ──► Phase 2 (tests/CI) ──► re-review ──► G2/G3 gate evaluation
   ├── Phase 3 (dedupe) ─────┘ (parallel with 1–2 after Phase 0)
   ├── Phase 4 (fidelity) ───┘ (needs R0.2 policy for pruning)
   └── Phase 5 (hygiene) ────┘ (independent, anytime after Phase 0)
```

## Risks if deferred

- **Daily unreviewed commits to `main`** continue accumulating unvetted generated content (incl. possible full-Dropbox ingestion if the root secret is ever unset) — HIGH-2/HIGH-3.
- **Governance credibility:** every new sync/implementation commit widens the gap with the CEO record and formal review; future audits will read this as unauthorized implementation rather than documented exception — HIGH-1.
- **Silent snapshot corruption:** title collisions and skipped blocks keep degrading the snapshot that traceability depends on — MEDIUM-2.
- **Copy drift:** the skill/zip copies of the runner diverge from `scripts/` at the next edit, and nobody can tell which copy automation used — MEDIUM-1.

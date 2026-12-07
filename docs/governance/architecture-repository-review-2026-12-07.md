# Formal Architecture Repository Review — 2026-12-07

- **Reviewer:** Aria (architect) — holistic, read-only repository review
- **Repository:** `aio-digital-office` (private architecture & governance repository)
- **Branch / commit reviewed:** `docs/aiox-architecture-governance` @ `e9e2cf2` (18 commits ahead of `origin/main`; branch diff vs `main` is docs-only, 13 files)
- **Verdict:** **CONCERNS** — sound documentary architecture; governance records have drifted from implemented practice, and the sync runner/automation need hardening before gates G2+ can advance.
- **Scope:** repository structure, the document-sync runner (`scripts/sync_documents.py`), its config and GitHub Actions workflow, governance/ADR coherence, generated snapshot content, branch/CI hygiene, and consistency with the REST-verified GitHub inventory of 2026-12-07.
- **Out of scope:** no code changes, commits, pushes, PRs, or secret inspection were performed in this review (Aria is read-only for Git; push/PR belong to @github-devops).

## Method and limitations

- Static review of tracked files (`git ls-files`: 299 files), Git history/branches, and internal documentation links (52 checked, excluding generated `docs/sources`, **0 broken**).
- Test evidence: `tests/test_sync_documents.py` passes 5/5 under the repo `.venv`; under a bare interpreter it fails at import (`requests` not installed), because the runner imports provider dependencies at module top level.
- CodeRabbit was **not** run: the binary is not installed in WSL (`~/.local/bin/coderabbit` absent). Install it and re-run `--base main` for an automated pass.
- Framework task definitions (`.aiox-core/development/tasks/document-project.md`, `execute-checklist.md`, `plan-create-implementation.md`, and `checklists/architect-checklist.md`) are **not present** in this repository or the local AIOX skill package (searched both). This review, the checklist execution, and the remediation plan were therefore executed from the architect command definitions (`*document-project`, `*execute-checklist`, `*create-plan`) and the persona's architectural patterns.

## Evidence base (snapshot at review time)

|signal|value|
|---|---|
|Tracked files|299 (docs 285; `docs/sources/notion` 246 generated snapshots)|
|Tracked content size|~14.1 MB, of which ~13.9 MB (98.8%) is generated Notion snapshots|
|Largest tracked file|~1.17 MB single generated Markdown file|
|Branch state|`docs/aiox-architecture-governance` synced with origin, clean tree; 18 commits ahead of `main`|
|Remote branches|current branch + 2 stale unmerged (`docs/readme-governance-boundaries-2026-11-27`, `feat/global-architecture-and-module-boundaries-v1`)|
|Tests|5 unit tests (helpers only), passing in `.venv`; no CI test workflow|
|Local clones|1 per repository (6 total), duplicates resolved 2026-12-07 with verified bundle backups|

## Strengths (keep)

- **Clear constitutional boundaries:** ADR 0001 (unified portal is not a 15th module), ADR 0002 (shared platform is not a module), ADR 0003 (status claims require evidence) are Accepted and consistently reflected in the module catalog and backlog.
- **Honest pending states:** owners, module contracts, and M02–M14 repository mappings are explicitly marked pending rather than invented (consistent with the 2026-12-06 formal review, Finding 2).
- **Pull-only sync model:** the runner never writes back to sources and never deletes repository files (`prune_stale_files: false`); external platforms remain authoritative.
- **Credential handling by design:** config holds only environment-variable *names* and a source page ID (documented as non-credential configuration data); workflow injects values from Actions secrets. No credential values were found in the inspected code/config.
- **Reproducible dependencies:** `requirements-document-sync.txt` pins exact versions; internal documentation links are intact (52/52).

## Findings

### HIGH-1 — Implementation and automation have outrun their approval records

Evidence: ADR 0004 is still **Proposed** and `docs/architecture/document-sync.md` is *Draft for implementation*, while `main` already contains the runner, the scheduled workflow, and a config with Notion **and Dropbox enabled**, including a direct `github-actions[bot]` commit on `main` (2026-12-06). README/`documentation-status.md` still state that no external integration is authorized; `formal-review-report.md` declares G3–G5 closed and implementation "not reviewed or started"; `ceo-approval-record.md:114` states no implementation/commit/push is authorized. These statements were mutually true as governance intent, but as *status claims* they are now stale — the exact failure ADR 0003 exists to prevent.

Recommendation: either ratify ADR 0004 (Accepted) with an explicit, bounded exception — Dropbox scope, direct-commit policy, snapshot fidelity and pruning decisions — or disable the schedule/Dropbox until G3, and reconcile README, documentation-status, formal review, and the CEO record with the decision in the same change set.

### HIGH-2 — Dropbox ingestion is fail-open and unfiltered

`sync_dropbox` derives the root from an optional env var; unset, empty, or `/` all normalize to `""`, i.e. **the entire account root** is crawled (`scripts/sync_documents.py:204-245`). `TEXT_SUFFIXES` (:17) is defined but never used, so every file object is downloaded into Git regardless of type or size.

Recommendation: fail closed — require a specific, non-empty root folder; enforce the suffix allowlist (and a size cap) before download; add a config-validation test for missing scope.

### HIGH-3 — Scheduled automation commits directly to `main`, bypassing review

`.github/workflows/document-sync.yml` runs daily (cron), holds `contents: write`, checks out the triggering branch, syncs, commits, and pushes — with no PR and no human review, contradicting the architecture diagram ("Git commit and review") and the repo's own approval gates. Additionally, `docs/sources/manifest.json` embeds a fresh `generated_at` timestamp on every run, so the workflow produces a commit even when no source document changed.

Recommendation: bot commits should land via a pull request (or `main` should be protected with required review); make the manifest deterministic (content hashes instead of wall-clock timestamps in the committed artifact).

### HIGH-4 — No CI gate for the code that runs daily; provider logic untested

The only workflow is the sync job. There is no pull-request test workflow, and the 5 existing tests cover helpers only. The four provider adapters (Notion recursion/pagination, Dropbox walk/skip logic, Box offset pagination, Google exports) have no mocked tests, despite `document-sync.md` promising them in its test strategy. The runner is a single 445-line module importing all provider SDKs at top level, which also makes helper tests depend on every provider dependency.

Recommendation: add a PR test workflow; split the runner into provider adapter modules and add mocked pagination/download/config-validation tests (see remediation plan Phases 1–2).

### MEDIUM-1 — Triplicated runner/config artifacts will drift

`scripts/sync_documents.py` is byte-identical to `.agents/skills/notion-document-sync/scripts/sync_documents.py` today, and a third copy ships inside the tracked binary `dist/notion-document-sync.zip`. The skill's `references/document-sync.yml` is actually a copy of the *workflow* (`.yml`) alongside `document-sync.yaml` (the config) — a naming collision. Recommendation: single source of truth; build the zip in CI/release instead of tracking it; rename references unambiguously.

### MEDIUM-2 — Snapshot fidelity is silent and unmeasured

Unsupported Notion blocks return empty strings, `child_database` blocks are skipped, and pages sharing a sanitized title overwrite each other — all without any counter in the manifest, which reports `documents: 1` (the root page) while 246 files exist. Combined with `prune_stale_files: false` and no pruning policy, the snapshot can be simultaneously incomplete and stale. Recommendation: manifest metrics (files written, blocks/files skipped, collisions), content-hash filenames or collision suffixes, and an explicit stale-file policy decision.

### MEDIUM-3 — Dead and misleading configuration surface

`schedule_timezone`, `commit_changes`, and `prune_stale_files` are declared in `config/document-sync.yaml` but only `output_root` is consumed by the runner; the workflow's `NOTION_ROOT_PAGE_ID` secret is never read (the config `root_page_id` always wins); `google_export_mime()` is dead code. Configuration that does not configure misleads operators. Recommendation: wire or remove each key; make the root page ID resolvable from exactly one place.

### MEDIUM-4 — Least-privilege and supply-chain gaps in the workflow

Every run injects secrets for all four providers, including disabled Box/Google. Actions are pinned by mutable major tags (`actions/checkout@v4`, `actions/setup-python@v5`) and pip installs are exact-pinned but not hash-pinned. Recommendation: inject only enabled providers' secrets; pin actions by SHA.

### MEDIUM-5 — Approval evidence remains incomplete and internally inconsistent

Formal review Finding 3 (no immutable approval identity/reference) is still open: Decision 1 is marked approved while noting the traceable reference is "pending completion by the CEO", and the decision sequence skips number 4 (it appears only in the pending-items list). Recommendation: record the immutable reference/date/scope per decision and give Decision 4 an explicit pending placeholder.

### MEDIUM-6 — Branch hygiene

The same long-lived branch was reused across PRs #2–#6 (merged, then kept receiving commits), and two stale unmerged remote branches remain. Recommendation: short-lived branches per change; delete merged/stale branches after confirming supersession — via @github-devops (Gage), since Aria cannot push or delete remotes.

### LOW

- Absolute home-directory paths are versioned in the two inventory artifacts (and two generated sources). Prefer home-relative placeholders; add `.env*` to `.gitignore` (currently only `.venv/`, `__pycache__/`, `*.pyc`).
- `README.md:23` ("Initial state… to be added in reviewed working branches") is stale.
- `env_value(config, …)` takes an unused parameter; Notion rich-text conversion drops link targets.

## Checklist cross-reference

The companion execution (`architecture-checklist-execution-2026-12-07.md`, 26 criteria) scored **7 Pass / 8 Partial / 11 Fail**, overall **CONCERNS**. Every Fail maps to a finding above and a remediation item in `remediation-plan-2026-12-07.md`.

## Decision required (Phase 0)

Before any runner hardening is *enabled*, one governance decision is required from the approval authority: **ratify the bounded sync exception (amended ADR 0004) or suspend automation until Gate G3.** All technical remediation can be prepared as plans/tests in the interim, but enabling or expanding automation should follow that decision.

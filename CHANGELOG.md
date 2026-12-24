# Changelog

## 2026-12-13
- Maintenance continuation (AIOX team audit — architecture/security/QA): fixed dead governance links left by the private-vault move (`90d0062`), restored mojibake-corrupted accents in living docs + `repo-maintainer` skill and hardened the mojibake guard (`verify.ps1` + `tests/test_repo_hygiene.py`, incl. local-link checks); sync gate fixes (Google `google-drive` prefix variant, removed dead `REVIEW` sentinel, library-level fail-closed writes) with pagination tests (Notion cursor, Google `nextPageToken`); CI now triggers on `docs/**` so the secret guard covers doc-only changes; added `.nvmrc`, expanded `.gitignore`, aligned env baseline, and `scripts/sync_skill_copies.ps1` (DO-1 short-term).
- Publication security gate by exact path + SHA-256 (`publication.mode: sha256_allowlist`); duplicate top-level `permissions:` fix in `document-sync.yml` (PRs #35/#36); public-repo hardening (secret scanning/push protection, SHA-pinned actions, least-privilege permissions, PR #34).
- NOTE: `docs/reports/audits/review-2026-12-12.md` cited below was moved to the private AIO vault on 2026-12-13.

## 2026-12-12
- Added multi-lens review record (`docs/reports/audits/review-2026-12-12.md`) and backlog update.
- Fixed `scripts/verify.ps1` to return explicit success exit code when checks pass.
- Added `.editorconfig` and repository hygiene files.

## 2026-12-11 / 2026-12-12 (prior)
- Structured docs/operations baseline, env baseline, AGENTS alignment, verify script, and AIOX runtime updates (see git history).

# B-03 — DEC-030 Security Baseline

## Document control

- Project: AIO Money
- Artifact: B-03 — Supabase Auth + RLS
- Version: 1.0
- Baseline date: September 5, 2026
- Gate classification: **HOLD_BLOCKER_OPEN**
- User testing: **NOT AUTHORIZED**
- PT-BR parity: created simultaneously

## Executive result

The PWA core v1.1 was converted from local-first into an authentication-gated flow. Supabase Auth, authenticated persistence, mandatory row ownership, deny-by-default RLS, object authorization, server-generated audit events, and bounded/deduplicated import quarantine were implemented.

The executable local baseline passed in full: Golden Dataset 28/28, PWA structure, DEC-030 static analysis, and 16 adversarial policy-model attacks. All model attacks were blocked or isolated and the model observed zero cross-user leaks.

This **does not close B-03**. No configured Supabase project, CLI, local Postgres, or database credentials were available. Therefore, the pgTAP suite and the real two-session cross-user attack could not run. Final database evidence of zero cross-user access remains pending.

## DEC-030 controls

| Control | Implementation | Evidence obtained | Status |
|---|---|---|---|
| 1. User isolation | `owner_id`, RLS, and `FORCE RLS` on seven tables | Static analysis + A/B policy model | Partial — live database pending |
| 2. Object authorization | SELECT/INSERT/UPDATE/DELETE policies and owner-scoped composite FKs | Cross-owner read/update/delete attempts blocked in the model | Partial — live API pending |
| 3. Import protection | `QUARANTINED` batch, SHA-256 hash, and isolated rows | Rules and cross-owner injection attack materialized | Partial — live execution pending |
| 4. Resource limits | 10,000 rows, 5 MiB per batch, 32 KiB per payload | Constraints verified statically | Implemented in code |
| 5. Audit trail | `SECURITY DEFINER` trigger, fixed `search_path`, own-read only, no client mutation | Audit forgery/update/delete blocked in the model | Partial — live trigger pending |
| 6. Credential protection | Browser accepts publishable key only; service role rejected; no third-party scripts | Bundle scan: zero credentials | Implemented in code |
| 7. Cross-user access test | 23-assertion two-user pgTAP suite + adversarial model | Model: 16/16 blocked, 0 leaks; pgTAP not executed | **Open blocker** |
| 8. Recovery and integrity | Transactional migration, constraints, FKs, timestamps, deduplication | Local functional tests; restore not executed | **Open blocker** |

## Materialized artifacts

- `supabase/migrations/202609050001_financial_core_rls.sql`
- `supabase/tests/database/rls_isolation_test.sql`
- `dist/supabase-client.mjs`
- `dist/runtime-config.mjs`
- `tests/dec030-static.test.mjs`
- `tests/rls-adversarial-model.test.mjs`
- `evidence/dec030-baseline-results.json`

## Executed evidence

- `PASS` — Golden Dataset: 28/28; seven markets; five currencies.
- `PASS` — PWA: 11 required files; nine critical elements; complete offline cache.
- `PASS_STATIC_DEC030` — seven RLS tables; five policy sets; zero secrets found.
- `PASS_POLICY_MODEL` — 16 attacks; 16 blocked/isolated; zero model cross-user leaks.
- `NOT_EXECUTED` — pgTAP against a real Supabase database.
- `NOT_EXECUTED` — two real authenticated API sessions.
- `NOT_EXECUTED` — database restore/recovery.

## Mandatory conditions to reopen the Gate

1. Connect a staging Supabase project.
2. Apply the B-03 migration and confirm seven tables with enabled and forced RLS.
3. Run all 23 pgTAP assertions with no failures.
4. Create disposable users A/B and repeat cross-user read, owner spoofing, update, delete, import, and audit attempts.
5. Record **zero leaked rows and zero cross-user mutations** at both database and API layers.
6. Restrict `connect-src` to the exact project host.
7. Execute and document at least one recovery/integrity test.
8. Only then change the state to `READY_FOR_VALIDATION` or `READY_WITH_CONDITIONS`.

## Decision

B-03 is **implemented in code and reproducible**, but **not operationally approved**. The core must remain unavailable to test users until real isolation and recovery evidence exists.

# MVP Minimum Gate v1 — Reopening after B-01

| Field | Value |
|---|---|
| Project | AIO Money |
| Code | AIO-GATE-MVP-001 |
| Revision | 1.1 |
| Baseline date | September 5, 2026 |
| Scope | B-01, B-02, DEC-P02, DEC-026, DEC-027, DEC-029, and DEC-030 |
| Classification | **HOLD_BLOCKER_OPEN** |

## Decision

Blocker B-01 is closed at artifact level: the canonical financial PWA core v1.0 was built, packaged, and made available. The First Value Action now supports initial capital entry, one operation, and consolidated and per-market balance, net result, costs, and ROI.

The financial engine passed **28 of 28** DEC-027 Golden Dataset cases across seven markets and five currencies. The PWA manifest, icons, critical files, and offline cache also passed automated validation.

The Gate remains **HOLD_BLOCKER_OPEN** because engine and package approval do not replace the DEC-030 critical controls or the DEC-P02 real-user test.

## DEC-P02 status

| ID | State | Evidence / pending work |
|---|---|---|
| MVP-01 | NOT_MEASURED | Median ≤ 5 min and p90 ≤ 8 min require real sessions |
| MVP-02 | NOT_MEASURED | Requires at least five unassisted users |
| MVP-03 | PASS_ENGINE | 28/28 deterministic cases passed |
| MVP-04 | PARTIAL | Local persistence and unique IDs implemented; import reconciliation and deduplication remain untested in-product |
| MVP-05 | PASS_IMPLEMENTED | Every KPI exposes formula, currency, FX rate, update time, and condition |
| MVP-06 | HOLD_BLOCKER_OPEN | Quarantine dataset exists; import flow is not yet part of the core |
| MVP-07 | HOLD_BLOCKER_OPEN | Multi-user isolation, object authorization, and cross-user access require an authenticated backend |
| MVP-08 | PASS_STATIC | Manifest, icons, service worker, and offline cache validated; real devices pending |
| MVP-09 | PARTIAL | Validation, messages, and local recovery implemented; remote conflicts and sync pending |
| MVP-10 | NOT_MEASURED | Comprehension must be measured with real users |

## Blockers

| ID | Status | Next condition |
|---|---|---|
| B-01 | **CLOSED** | Canonical PWA v1.0 built and packaged |
| B-02 | **CLOSED_ENGINE / USER_TEST_PENDING** | Flow implemented and calculations passed; human test pending |
| B-03 | **OPEN_CRITICAL** | Run DEC-030 on an authenticated backend |
| B-04 | **OPEN_CRITICAL** | Run the First Value Action with at least five users |

## Automated evidence

- Golden Dataset: 28/28 passed.
- Markets: 7/7.
- Currencies: 5/5.
- Engine assertions: 8/8.
- Required PWA files: 9/9.
- Critical flow elements: 7/7.
- Manifest: valid.
- Offline cache: complete.
- JavaScript syntax: passed.
- Search for `eval`, `new Function`, and dynamic HTML injection: no occurrence in application code.

## Final state

The core is **ready for controlled technical validation**, but not for a pilot or promotion to `READY_FOR_VALIDATION`. Reopen the Gate again after the authenticated Supabase backend, DEC-030 execution, and the initial user sample are complete.


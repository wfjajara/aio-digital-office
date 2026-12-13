# AIO Prop Web — Canonical Reconciliation & Backend Sync Wave v1

**Decision:** HOLD — backend credentials gate open  
**Canonical promoted:** No  
**PASS token emitted:** No

## Readback
- Candidate SHA-256: `0cf644df744a71441c2b7852d7fa49ae0c7541efbdf3662c6890671343adb45f`
- Embedded dataset: DATA-20260907-BASE-WEB-SYNC-1735-v01015
- Firms: 229
- Strict: 61/228 resolved; buckets 61 + 86 + 33 + 48 = 228
- Materialized rankings: 264 total; Combined Overall 35/35 contiguous; duplicate ranks 0; orphan ranking rows 0
- Availability Gate: 64 rows; S0 preserved at 24h
- Final S0 cohort: 5 READY_TO_CONSIDER refreshed at 2026-09-07T15:38:40-04:00
- Recent Material Changes: 27 rows; 1 orphan data row; 0 orphan actions renderable after patch
- Browser GViz calls: 0
- Dynamic script.src Google probe calls: 0
- STALE is explicit and no longer collapsed into UNKNOWN
- IoSync and Reset Watch now require backend canonical manifest; Reset Watch consumes live rows only on MANIFEST_READBACK_PASS

## Backend
- Branch: `prop-web-canonical-reconciliation-v1`
- Draft PR: #4
- Head: `657b7edb2a0c722a5040d9be5d87f03a99dcc088`
- Endpoint: `/api/prop-web/manifest`
- Preview build: READY
- Production server-side sync probe: `503 GOOGLE_CREDENTIALS_NOT_CONFIGURED`

## Gate decision
The candidate is intentionally **STAGING_HOLD**. The official Drive artifact was not replaced. `AIO_PROP_WEB_CANONICAL_RECONCILIATION_PASS` must not be emitted until the backend has read-only Google credentials and the manifest returns `MANIFEST_READBACK_PASS` against the live Base.

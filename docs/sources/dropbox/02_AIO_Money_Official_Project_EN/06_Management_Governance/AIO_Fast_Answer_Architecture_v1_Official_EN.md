# AIO Fast Answer Architecture v1 — Official

**Status:** Approved and made official on 2026-09-02  
**Scope:** AIO Money / AIO Prop Intelligence / Jarvis  
**Primary objective:** drastically reduce the time between a user question and the first useful answer without weakening Evidence Gates.

## Core principle

**Research and answering are not the same operation.**

- The **Research Plane** keeps intelligence current.
- The **Read / Answer Plane** serves already-consolidated intelligence.
- External research is used only when required data is missing, stale, or contradictory.

## Approved components

1. **Jarvis Query Router v1** — routes each question to database/index or research only when necessary.
2. **AIO Answer Index v1** — query-ready normalized layer for common firm/program fields.
3. **Known-Data Zero-Research Gate** — `KNOWN_DATA → ZERO_WEB_CALLS`.
4. **Materialized Rankings / Comparison Views** — precomputed common rankings refreshed when the Base changes.
5. **Hot Cache + Semantic Cache** — reuse valid exact or semantically equivalent results while the Base is unchanged.
6. **Progressive Answer** — show a useful answer first, then deepen when necessary.
7. **Read Plane ≠ Research Plane** — customers consume intelligence; research agents maintain it separately.
8. **Agent policy** — more agents are not the first answer-query optimization. Add specialist Research Plane agents only when telemetry proves benefit. Approved roles: Corporate, Rules, Payout, Payments, Platforms, Availability, Scaling.
9. **Safe partial-answer rule** — `MISSING NON-MATERIAL → ANSWER NOW + FLAG GAP`.
10. **Answer lanes** — INSTANT-0 (<1 s engineering target), INSTANT-1 (1–3 s engineering target), FAST-1, TARGETED, DEEP. Targets are engineering goals, not contractual guarantees.
11. **Mandatory latency metrics** — Time to First Answer, Time to Full Answer, Cache Hit Rate, DB-only Answer Rate, External Research Rate, Database Roundtrips, Source Calls, p50/p95/p99, Known-Data Research Waste.
12. **Approved technical evolution** — Google Sheets remains the prototype operational Base but not the final query runtime. Approved path: normalized snapshot/index (JSON/SQLite/Parquet/memory) → later PostgreSQL + materialized views + Redis/cache + Jarvis API.

## Invariants

- No latency optimization may weaken Evidence Gates.
- Missing data never becomes negative evidence.
- Known data should not trigger repeated external research.
- Deep research must not block a safe answer that is already available.
- Read Plane and Research Plane remain separated.

## Approved implementation order

1. Jarvis Query Router v1
2. AIO Answer Index v1
3. Materialized Rankings / Comparison Views
4. Hot Cache + Semantic Cache
5. Known-Data Zero-Research Gate
6. Progressive Answer UI
7. Scale Research Agents only when telemetry supports it
8. Move query runtime to a dedicated production database only beyond the prototype stage

## Current state

**Implemented and active in the prototype on 2026-09-02.**  
Existing RLO-v1 remains active and complementary; this architecture primarily optimizes the user-answer path.

### Prototype implementation completed

- `Answer_Index` — query-ready index with 814 current firm/program records.
- `Materialized_Rankings` — 206 precomputed ranking rows.
- `Query_Router` — 11 active routing rules across INSTANT-0, INSTANT-1, FAST-1, TARGETED, DEEP and GATED.
- `Answer_Cache` — 8 initial semantic/result-pointer cache entries.
- `Answer_Latency_Metrics` — forward-only telemetry activated.
- `Known-Data Zero-Research Gate` — active on the answer path.
- Initial path test confirmed one bounded database read and zero external research calls for an already-materialized ranking query.

### Still outside the immediate prototype implementation

- Full Progressive Answer streaming in the final product UI.
- Migration of query runtime to PostgreSQL/Redis/Jarvis API.
- Automatic specialist-agent scaling beyond approved routing; remains telemetry-gated.

These remain approved future layers, but they are separate from the core prototype implementation now active.

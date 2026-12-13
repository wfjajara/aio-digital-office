# ADM-ARQ-001 — Official Master Document Architecture — AIO Money

## Document Control

| Field | Record |
|---|---|
| Project | AIO Money |
| Permanent code | `ADM-ARQ-001` |
| Family | Document Administration and Governance |
| Type | Master document architecture |
| Version | 1.1 |
| Baseline date | 2026-09-06 |
| Document status | **Approved and current** |
| Authority | **Highest document authority** |
| Subordinate control document | `ADM-REG-001` — Official Master Document Register |
| Subordinate historical document | `ADM-HIS-001` — Master History of Suggestions, Approvals and Decisions |
| Canonical format | Markdown |
| Materialization source | Rules already approved and recorded in the current `ADM-REG-001` |

## 1. Purpose

This Architecture defines the structure, hierarchy, permanent identity, states, dependencies, and governance rules of AIO Money's official document corpus. It does not replace the content of specific documents; it establishes how the corpus must be controlled and how authority conflicts must be resolved.

## 2. Document Authority Hierarchy

When a conflict exists, the approved order is:

1. an expressly approved decision recorded in an official governance instrument;
2. `ADM-ARQ-001` — Official Master Document Architecture;
3. `ADM-REG-001` — Official Master Document Register;
4. the specific canonical document for the subject;
5. the Master Index and document views;
6. operating guides, maps, and auxiliary artifacts;
7. research, drafts, and historical records without current authority.

An approved decision must not remain indefinitely only in conversational history: it must be recorded in the Master History and incorporated into the corresponding canonical document.

## 3. Permanent Identity

Permanent codes are stable. Title, folder, format, and version may change; a permanent code must never be reused for another object.

Controlled patterns: `ADM-XXX-NNN`, `DOC-00` through `DOC-17`, `GP-00` through `GP-99`, `VIS-TIPO-NNN`, `MAP-DOC-NN`, `GOV-MIN-YYYYMMDD-TOPIC`, and cross-cutting identifiers `M23` through `M54`.

## 4. Official Document Families

The corpus uses the official families `ADM`, `FND`, `PLN`, `OPE`, `TEC`, `DSG`, `DEF`, `FIS`, `NEG`, `INT`, `GOV`, `VAL`, `VIS`, `PES`, `ENT`, and `HIS`, with the purposes defined in the current Master Register.

## 5. Controlled States

### 5.1 Document status

`Proposed` · `Under review` · `Prepared for approval` · `Approved and current` · `Partially synchronized` · `Superseded` · `Revoked` · `Archived`.

### 5.2 Implementation status

`Not applicable` · `Designed` · `Planned` · `In implementation` · `Implemented` · `Validated`.

### 5.3 Synchronization status

`Synchronized` · `Review required` · `Update pending` · `Materialization pending` · `EN parity pending` · `Correctly archived`.

## 6. Canonical Corpus Structure

The current main sequence is `DOC-00` through `DOC-17`. The set includes foundation, planning, operations, technology, design, definitions, tax/wealth, monetization, decisions, and the Official Catalog of Components, Functions & Intelligence.

Official views use the codes `AIO-VIS-MAC-001`, `AIO-VIS-DET-002`, and `AIO-VIS-INV-003`. Maps are auxiliary derivatives and do not replace source documents.

## 7. Versioning and History Rule

Superseded versions must be preserved as history. A historical version must not be confused with the current source. A version increment must correspond to a real document change; artificial promotions without delta must be avoided.

## 8. Synchronization and Readback Rule

No official write is considered complete based only on the intention to write. After a canonical change, the persisted state must be reread and compared with the expected state. `SYNCED`, `CLOSED`, `PASS`, or equivalent gates may be emitted only after readback evidence compatible with the scope.

## 9. PT-BR ↔ Native English Rule

PT-BR remains the authority source for preparing and updating the English mirror. The EN version must preserve meaning, code, version, status, hierarchy, decisions, dependencies, and official terminology, using natural technical English rather than literal translation that changes the concept.

## 10. Formats and Representations

Markdown is the standard document format. HTML/PDF and other representations are derivatives when needed. Maps, diagrams, and views are auxiliary: they must remain traceable to the source document and source version.

## 11. Document Closure Gates

The document core must not be declared closed while a relevant canonical blocker exists, a required materialization is missing, a historical source is confused with the current source, or a critical divergence remains unclassified. Pending items explicitly outside a gate's scope must remain visible; they must never be erased or inferred as complete.

## 12. Governing Rule

> **We do not advance because the next step is technically possible. We advance because the previous step was built, tested, documented and, when applicable, validated.**

## 13. Version History

| Version | Date | Change | Status |
|---|---|---|---|
| 1.0 | 2026-09-06 | Initial materialization of the Official Master Document Architecture from approved rules | Superseded |
| 1.1 | 2026-09-06 | Controlled reconciliation with the current RMD: main sequence updated to `DOC-00`–`DOC-17`, preserving authority, identity, versioning, parity, and gates | **Approved and current** |

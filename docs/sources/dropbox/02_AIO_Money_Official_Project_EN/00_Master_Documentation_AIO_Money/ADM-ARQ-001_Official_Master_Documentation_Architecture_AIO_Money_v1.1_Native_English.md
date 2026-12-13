# ADM-ARQ-001 — Official Master Documentation Architecture — AIO Money

## Document Control

| Field | Record |
|---|---|
| Project | AIO Money |
| Permanent code | `ADM-ARQ-001` |
| Family | Documentary Administration and Governance |
| Type | Master documentation architecture |
| Version | 1.1 |
| Baseline date | September 6, 2026 |
| Documentary status | **Approved and current** |
| Authority | **Maximum documentary authority** |
| Subordinate control document | `ADM-REG-001` — Official Master Document Register |
| Subordinate historical document | `ADM-HIS-001` — Master History of Suggestions, Approvals and Decisions |
| Canonical format | Markdown |
| Materialization source | Rules already approved and recorded in the current `ADM-REG-001` |

## 1. Purpose

This Architecture defines the structure, hierarchy, permanent identity, states, dependencies, and governance rules of AIO Money's official documentary repository. It does not replace the content of topic-specific documents; it establishes how the repository must be controlled and how authority conflicts must be resolved.

## 2. Documentary Authority Hierarchy

In case of conflict, apply the approved order:

1. an expressly approved decision recorded in an official governance instrument;
2. `ADM-ARQ-001` — Official Master Documentation Architecture;
3. `ADM-REG-001` — Official Master Document Register;
4. the canonical document specific to the topic;
5. the Master Index and documentary views;
6. operational guides, maps, and auxiliary artifacts;
7. research, drafts, and historical records without current force.

An approved decision must not remain indefinitely only in conversational history: it must be recorded in the Master History and incorporated into the corresponding canonical document.

## 3. Permanent Identity

Permanent codes are stable. Title, folder, format, and version may change; a permanent code must never be reused for another object.

Controlled patterns: `ADM-XXX-NNN`, `DOC-00` through `DOC-17`, `GP-00` through `GP-99`, `VIS-TYPE-NNN`, `MAP-DOC-NN`, `GOV-MIN-YYYYMMDD-TOPIC`, and transversal identifiers `M23` through `M54`.

## 4. Official Documentary Families

The repository uses the official families `ADM`, `FND`, `PLN`, `OPE`, `TEC`, `DSG`, `DEF`, `FIS`, `NEG`, `INT`, `GOV`, `VAL`, `VIS`, `PES`, `ENT`, and `HIS`, with the purposes defined in the current Master Register.

## 5. Controlled States

### 5.1 Documentary status

`Proposed` · `Under review` · `Prepared for approval` · `Approved and current` · `Partially synchronized` · `Superseded` · `Revoked` · `Archived`.

### 5.2 Implementation status

`Not applicable` · `Designed` · `Planned` · `In implementation` · `Implemented` · `Validated`.

### 5.3 Synchronization status

`Synchronized` · `Review required` · `Update pending` · `Materialization pending` · `EN parity pending` · `Correctly archived`.

## 6. Canonical Repository Structure

The current main sequence is `DOC-00` through `DOC-17`. It includes foundation, planning, operations, technology, design, definitions, tax/patrimonial matters, monetization, decisions, and the Official Catalog of Components, Functions & Intelligence.

The official views use codes `AIO-VIS-MAC-001`, `AIO-VIS-DET-002`, and `AIO-VIS-INV-003`. Maps are auxiliary derivatives and do not replace source documents.

## 7. Versioning and History Rule

Superseded versions must be preserved as history. A historical version must not be confused with a current source. Version increments must correspond to real documentary change; artificial promotions without a delta must be avoided.

## 8. Synchronization and Readback Rule

No official write is considered complete merely because a write was intended. After a canonical change, the persisted state must be reread and compared with the expected state. `SYNCED`, `CLOSED`, `PASS`, or equivalent gates may be emitted only after readback evidence consistent with the scope.

## 9. PT-BR ↔ Native English Rule

PT-BR remains the authority source for preparing and updating the English mirror. The EN version must preserve meaning, code, version, status, hierarchy, decisions, dependencies, and official terminology, using natural technical English rather than literal translation that changes the concept.

## 10. Formats and Representations

Markdown is the standard documentary format. HTML/PDF and other representations are derivatives when needed. Maps, diagrams, and views are auxiliary and must remain traceable to the source document and source version.

## 11. Documentary Completion Gates

The documentary core must not be declared closed while a relevant canonical blocker remains, a mandatory materialization is missing, a historical source is confused with a current source, or a critical divergence remains unclassified. Pending items explicitly outside a gate's scope must remain visible and must never be erased or inferred as complete.

## 12. Master Rule

> **We do not move forward because the next step is technically possible. We move forward because the previous step was built, tested, documented, and, when applicable, validated.**

## 13. Version History

| Version | Date | Change | Status |
|---|---|---|---|
| 1.0 | September 6, 2026 | Initial materialization of the Master Documentation Architecture from approved rules | Superseded |
| 1.1 | September 6, 2026 | Controlled reconciliation with the current RMD: main sequence updated to `DOC-00`–`DOC-17`, preserving authority, identity, versioning, parity, and gates | **Approved and current** |

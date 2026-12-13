# Official Master Document Register — AIO Money

## Document Control

| Field | Record |
|---|---|
| Project | AIO Money |
| Permanent code | `ADM-REG-001` |
| Family | Documentation Administration and Governance |
| Type | Master register / canonical inventory |
| Version | 1.0 EN |
| Baseline date | 2026-08-26 |
| Documentary status | **Approved and current** |
| Implementation status | Immediate and active documentary application |
| Scope | Official PT-BR collection, EN parity, visual artifacts, governance, and cross-cutting architectures |
| Documentary authority | Superior to supporting inventories; subordinate to the Official Master Documentation Architecture |
| Superior document | `ADM-ARQ-001` — Official Master Documentation Architecture |
| Current owner | Founder and official owner of AIO Money |
| Canonical format | Markdown (`.md`) |
| Approval date | 2026-08-26 |
| Next review | After the first complete collection migration and synchronization |

## 1. Purpose

This Master Register is the central inventory and control of the official AIO Money collection. It identifies each documentary unit by permanent code, title, family, hierarchy level, authority, version, status, dependencies, jurisdiction, location, and synchronization or migration state.

It declares what exists, what is official, where it is located, which version prevails, which documents depend on others, what is only conceptually approved, what has already entered the canonical collection, and what still requires creation, update, validation, translation, or archiving.

## 2. Central Authority Rule

When sources conflict, the following precedence applies:

1. an expressly approved decision recorded in an official governance instrument;
2. Official Master Documentation Architecture;
3. Official Master Document Register;
4. the topic's specific canonical document;
5. Master Index and documentary views;
6. operational guides, maps, and supporting artifacts;
7. research, drafts, and historical records without current authority.

An approved decision must not remain indefinitely only in chat. It must be recorded in the Master History and incorporated into the appropriate canonical document.

## 3. Controlled States

### 3.1 Documentary status

| Status | Meaning |
|---|---|
| Proposed | Created as a suggestion without approval |
| Under review | In discussion or revision |
| Prepared for approval | Produced and awaiting content approval |
| Approved and current | Official source currently in force |
| Partially synchronized | File exists but does not yet include all applicable approved decisions |
| Superseded | A later canonical version exists |
| Revoked | Validity removed by formal decision |
| Archived | Preserved only as history |

### 3.2 Implementation status

| Status | Meaning |
|---|---|
| Not applicable | No direct technical implementation |
| Projected | Conceptually approved, not built |
| Planned | Included in a future roadmap phase |
| In implementation | Under construction |
| Implemented | Operating |
| Validated | Implemented and proven against defined criteria |

### 3.3 Synchronization state

| State | Meaning |
|---|---|
| Synchronized | Canonical content checked against applicable official decisions |
| Review required | File exists but requires a content audit |
| Update pending | A known later decision has not yet been incorporated |
| Materialization pending | Approved or required document does not yet exist independently |
| EN parity pending | English version absent or not verified |
| Correctly archived | Historical item separated from the current collection |

## 4. Official Document Families

| Code | Family | Purpose |
|---|---|---|
| `ADM` | Documentation Administration and Governance | Architecture, register, history, index, and collection control |
| `FND` | Product Foundation | Hypothesis, validation, and product contract |
| `PLN` | Planning and Control | Roadmap, scope, time, budget, and guided execution |
| `OPE` | Operations and Learning | Operational guides, learning, and terminology |
| `TEC` | Technology and Build | Technical notes, architecture, data, security, quality, and implementation |
| `DSG` | Design and Experience | Visual identity, interfaces, UX, and references |
| `DEF` | Canonical Definitions | Official AIO Money concepts, principles, and rules |
| `FIS` | Tax, Patrimonial, and Jurisdictional | Pilot case, global vision, RFU, tax matrix, and patrimony |
| `NEG` | Business, Monetization, and Ecosystem | Business model, revenue, distribution, and expansion |
| `INT` | Intelligence and Agents | AIP, Jarvis, models, agents, and decision support |
| `GOV` | Project Management and Governance | Minutes, decisions, risks, changes, owners, and cadence |
| `VAL` | Testing, Evidence, and Validation | Technical tests, metrics, interviews, and real validation |
| `VIS` | Views and Maps | Macro, inventory, detailed, and individual representations |
| `PES` | Research and Benchmarking | Sources, competitors, studies, and non-canonical materials |
| `ENT` | Deliverables and Exports | External outputs, presentations, PDFs, reports, and packages |
| `HIS` | Archive and History | Superseded versions, experiments, and non-current materials |

## 5. Permanent Code Structure

| Pattern | Use |
|---|---|
| `ADM-XXX-NNN` | Documentation architecture and control documents |
| `DOC-00` through `DOC-15` | Main foundational and expansion documents |
| `GP-00` through `GP-99` | Operational folder README guides |
| `VIS-TYPE-NNN` | General documentary views |
| `MAP-DOC-NN` | Map associated with a main document |
| `GOV-MIN-YYYYMMDD-TOPIC` | Dated decision minutes |
| `M23` through `M54` | Permanent identifiers for recognized cross-cutting architectures |

Codes are stable. Titles, folders, formats, and versions may change, but a permanent code must never be reused for another object.

## 6. Documentation Administration Records

| Code | Document | Level | Version/status | Canonical location | Synchronization |
|---|---|---:|---|---|---|
| `ADM-ARQ-001` | Official Master Documentation Architecture | 1 | Conceptually approved; autonomous 1.0 file pending | 00 — Master Documentation | Materialization pending |
| `ADM-REG-001` | Official Master Document Register | 2 | **1.0 — approved and current** | 00 — Master Documentation | PT-BR and EN files present |
| `ADM-HIS-001` | Master History of Suggestions, Approvals, and Decisions | 2 | Structure approved; file pending | 06 — Management & Governance | Materialization pending |
| `DOC-00` | Master Documentation Index | 3 | Current Drive version; revision required | 00 — Master Documentation | Update pending |
| `OPS-ENT-001` | 00 — START HERE — Official Project | 3 | Updated 2026-08-26 | Project root | Structurally synchronized |

## 7. Main Documents — 00 through 15

| Code | Canonical English Title | Family | Documentary status | Implementation | Jurisdiction | Synchronization |
|---|---|---|---|---|---|---|
| `DOC-00` | Master Documentation Index | ADM | Approved and current | N/A | Global | Update pending |
| `DOC-01` | Product Hypothesis | FND | Approved and current | Progressive validation | Global | Review required |
| `DOC-02` | Validation Script | FND/VAL | Approved and current | Planned/in execution by phase | Global | Review required |
| `DOC-03` | Product Description | FND | Approved and current | Phase 1 core projected | Global | Strategic update pending |
| `DOC-04` | Complete Roadmap — Evolution Strategy | PLN | Approved and current | Phase 1 current | Global | Later architectures pending |
| `DOC-05` | Complete MVP Checklist — Phase 1 | PLN | Approved and current | Applies to MVP build | Global | Review required |
| `DOC-06` | Time and Average Budget Forecast — 4 Phases | PLN | Approved and current | Progressive control | Brazil/BRL with global view | Review required |
| `DOC-07` | Complete Final Prompt | PLN/OPE | Approved and current | Current operational use | Global | Governance update pending |
| `DOC-08` | Complete Learning Guide | OPE | Approved and current | Progressive use | Global/PT-BR | Review required |
| `DOC-09` | Technical Dictionary | OPE/DEF | Approved and current | Continuous use | Global | Tax, patrimonial, AI, and governance glossary pending |
| `DOC-10` | Prototype Technical Notes | TEC | Approved and current | Projected for Phase 1 | Global | M37–M54 integration pending by horizon |
| `DOC-11` | Design References | DSG | Approved and current | Progressive application | Global | Review required |
| `DOC-12` | Official Definitions | DEF | Approved and current | Immediate conceptual application | Global | Later approved principles pending |
| `DOC-13` | Brazil Pilot Case | FIS | Approved; partially synchronized | Tax capability projected and progressive | Brazil | Priority update pending |
| `DOC-14` | Global Vision — Tax, Patrimonial & Traceability | FIS | Approved; partially synchronized | Projected and progressive | Multi-jurisdictional | Priority update pending |
| `DOC-15` | Business Model & Monetization Ecosystem | NEG | Approved; partially synchronized | Projected by phases | Global/localized | Local trust and support update pending |

## 8. Approved Content Requiring Canonical Incorporation

| ID | Approved content | Destination | State |
|---|---|---|---|
| `INC-001` | AIO Money as a global multi-market financial intelligence platform | 03, 12, 14 | Pending |
| `INC-002` | Invisible Complexity Rule | 03, 11, 12 | Pending |
| `INC-003` | Positioning without easy-money or profit promises | 03, 12, 15 | Pending |
| `INC-004` | AIO Money Origin Story | 03, 15 | Pending |
| `INC-005` | Continuous Traceability Rule | 12, 13, 14 | Pending |
| `INC-006` | Universal Financial Fact versus Tax Interpretation | 12, 13, 14 | Pending |
| `INC-007` | Financial history follows the person; tax interpretation follows residence by period | 12, 13, 14 | Pending |
| `INC-008` | Universal Financial Report — RFU | 09, 12, 14 | Pending |
| `INC-009` | Multi-Jurisdictional Tax Engine and Master Tax Matrix | 12, 14 | Pending |
| `INC-010` | Global Reporting and Tax & Patrimonial Traceability Center | 03, 14 | Pending |
| `INC-011` | Tax Snapshot | 09, 12, 13, 14 | Pending |
| `INC-012` | AIO Tax, Fiscal & Patrimonial Dictionary | 09, 12, 14 | Pending |
| `INC-013` | Multi-Market Trader Maturity Journey | 03, 08, 12 | Pending |
| `INC-014` | International Tax & Patrimonial Master Plan | 12, 14 | Pending |
| `INC-015` | Separation of nationality, migration residence, tax residence, and business jurisdiction | 09, 12, 14 | Pending |
| `INC-016` | AIO Academy Master Plan | 04, 08, 15 | Pending; future implementation |
| `INC-017` | AIO Specialist Network | 14, 15 | Pending; future implementation |
| `INC-018` | AIP/Jarvis as proactive performance intelligence | 03, 10, 12 | Pending; progressive implementation |
| `INC-019` | Prop Patrimonial Separation Rule | 12, 13, 14 | Pending |
| `INC-020` | Prop Firms: challenges, phases, costs, approval, received payouts, and ROI | 03, 12, 13 | Pending |
| `INC-021` | BRL, USD, GBP, USDT, and other currencies/crypto with fiscal conversion by period | 09, 12, 13, 14 | Priority pending |
| `INC-022` | Local-market trust, regional entities, support, and after-sales service | 15 | Priority pending |
| `INC-023` | Tax front documented now, implemented only after core stabilization | 04, 05, 13, 14 | Phase rule pending |
| `INC-024` | Mandatory universal document-control header | All canonical documents | Global migration pending |
| `INC-025` | Markdown as default file format; HTML/PDF only when explicitly requested | 00, 07, ADM-ARQ-001 | Immediate application |

## 9. Folder Guide Register

`GP-00`, `GP-01`, `GP-02`, `GP-03`, `GP-04`, `GP-05`, `GP-06`, and `GP-99` identify the eight official README folder guides. Their English counterparts were synchronized on 2026-08-26 in the corresponding English folders.

## 10. General Documentary Views

| Code | Document | Version | Status | Synchronization |
|---|---|---|---|---|
| `VIS-MAC-001` | Mind Map — Macro View — Documentation Architecture | v3 | Supporting representation | Update required after Register 1.0 |
| `VIS-INV-001` | Mind Map — Inventory View — Master List | v3 | Supporting representation | Update required after Register 1.0 |
| `VIS-DET-001` | Mind Map — Detailed View — Documentation Content | v3 | Supporting representation | Update required after migration |
| `VIS-GRD-001` | Individual Mind Maps — Reference Grid 00–15 | 1.0 | Supporting visual artifact | Preserve; review required |

## 11. Individual Maps — Documents 00 through 15

The sixteen `MAP-DOC-00` through `MAP-DOC-15` units are physically present in both language trees. Semantic updates remain pending for maps associated with later approved changes, especially 00, 03, 04, 07, 09, 10, and 12–15.

## 12. Materialized Governance

| Code | Document | Status | Location |
|---|---|---|---|
| `GOV-ATA-20260821-M29` | Decision Minutes — M29 Seven-Market Complexity Audit | Present in PT-BR and EN | 06 — Management & Governance |

## 13. Cross-Cutting Architectures — M23 through M54

M23–M54 are permanent cross-cutting records. They may be incorporated into one or more canonical documents without becoming independent primary files.

| IDs | Scope |
|---|---|
| `M23–M30` | Critical path, documentary health, universal template, hypothesis refutation, commercial commitment, product contract, seven-market audit, and multi-market performance mathematics |
| `M31–M36` | Benchmarking, RFU ontology, Brazil tax research, legal/operational/economic gates, unit economics, and AIO Jarvis |
| `M37–M45` | Data ingestion, scalability, revenue economics, data governance, security, lifecycle, support, experimentation, release/change/quality |
| `M46–M54` | Vendor risk, legal readiness, continuity, billing, internal governance, AI governance, fraud, internationalization/accessibility, and platform/API ecosystem |

M36 includes conversational, proactive, assisted operational, orchestration, memory, continuous improvement, contextual knowledge, decision support, personal goals, anomaly/risk, explainability, multi-agent, and life-event awareness sublayers.

## 14. Jurisdiction Control

| Scope | Rule |
|---|---|
| Global/universal | Record financial facts without rewriting history |
| Brazil | Apply Brazilian tax research and interpretation with professional validation where required |
| Multi-jurisdictional | Interpret according to tax residence and applicable period |
| Commercial localization | Adapt entity, support, communication, currency, and trust to the local market |
| PT-BR ↔ EN parity | Synchronize semantically, not merely literally |

## 15. Physical Location Control

The English official project mirrors the PT-BR structure: root entry point; 00 Master Documentation; 01 Mind Maps; 02 Research & Benchmarking; 03 Build — Phase 1; 04 Testing & Validation; 05 Deliverables & Exports; 06 Management & Governance; and 99 Archive & History. Language Governance controls PT-BR-to-EN mapping and translation records.

## 16. Initial Documentation Health

| Dimension | State |
|---|---|
| Existence of core 00–15 | Green |
| Folder structure and guides | Green |
| Official Master Documentation Architecture | Yellow — autonomous file pending |
| Master Register | Green — PT-BR and EN present |
| Master History | Red — autonomous file pending |
| Incorporation of recent decisions | Red — priority documents still require canonical updates |
| Standard document control | Red — global migration not complete |
| Maps and views | Yellow — present but require later semantic updates |
| PT-BR ↔ EN parity | Yellow — structure synchronized; canonical-content and visual audit continues |
| MVP implementation | Tracked separately under roadmap, checklist, testing, and validation |

## 17. Official Collection Regularization Plan

1. Materialize `ADM-ARQ-001` and `ADM-HIS-001`.
2. Update `DOC-00` to reference all central controls.
3. Apply the universal control header across canonical documents.
4. Prioritize canonical updates to documents 12–15, then propagate decisions to 03, 04, 07, 09, and 10.
5. Update Macro, Inventory, and Detailed Views after canonical documents.
6. Update individual maps only after their source documents.
7. Preserve superseded versions in Archive & History.

## 18. Completion Gates

The Register is fully operational only when the architecture and history files exist, all primary documents have permanent codes and universal headers, `INC-001` through `INC-025` have confirmed destinations and states, documents 12–15 are synchronized, documentary views are updated, PT-BR ↔ EN parity is audited, and no historical version is confused with a current source.

## 19. Revision Record

| Version | Date | Change | Authority |
|---|---|---|---|
| 1.0 EN | 2026-08-26 | English semantic parity edition: permanent codes, families, 00–15 inventory, guides, maps, M23–M54, incorporation matrix, health assessment, and regularization plan | **Approved and current by express decision of the official AIO Money owner** |

## 20. Final Declaration

This Register formalizes the transition from documentation organized mainly by names and folders to a collection governed by permanent identity, authority, dependencies, jurisdiction, versioning, synchronization, and decision traceability.

Conceptual approval of a feature, architecture, or future front does not automatically authorize construction. The executable priority remains Phase 1 — PWA, with a controlled functional core, correct mathematics, reliable data, testing, and validation with real users.

> **Mother Rule:** We do not advance because the next stage is technically possible. We advance because the previous stage was built, tested, documented, and, when applicable, validated.

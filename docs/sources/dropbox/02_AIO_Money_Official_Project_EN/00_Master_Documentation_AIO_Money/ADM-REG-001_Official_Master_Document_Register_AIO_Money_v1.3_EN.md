# Official Master Document Register — AIO Money

## Document control

| Field | Record |
|---|---|
| Project | AIO Money |
| Permanent code | `ADM-REG-001` |
| Family | Documentary Administration and Governance |
| Type | Master register / canonical inventory |
| Version | 1.3 |
| Baseline date | August 27, 2026 |
| Documentary status | **Approved and current** |
| Implementation status | Immediate and active documentary application |
| Scope | Official PT-BR repository, EN parity references, visual assets, governance and transversal architectures |
| Documentary authority | Superior to auxiliary inventories; subordinate to the Official Master Documentation Architecture |
| Superior document | `ADM-ARQ-001` — Official Master Documentation Architecture |
| Current owner | Founder and official person responsible for AIO Money |
| Canonical format of this issue | Markdown (`.md`) |
| Approval date | August 26, 2026 |
| Next review | At closure of cycle `GOV-UPD-20260827-001`, or earlier upon a structural change |

## 1. Purpose

This Master Register is the inventory and central control of AIO Money's official repository. It identifies every documentary unit by permanent code, title, family, hierarchical level, authority, version, status, dependencies, jurisdiction, location and synchronization or migration status.

It does not replace document content. It declares what exists, what is official, where it is located, which version prevails, its dependencies, what is only conceptually approved, what has already entered the canonical file, and what still requires creation, update, validation, translation or archiving.

## 2. Central authority rule

In case of conflict, use this order:

1. an expressly approved decision recorded in an official governance instrument;
2. Official Master Documentation Architecture;
3. Official Master Document Register;
4. the canonical document specific to the topic;
5. Master Index and documentary views;
6. operating guides, maps and auxiliary artifacts;
7. research, drafts and historical records without current force.

An approved decision must not remain indefinitely only in conversation history. It must be recorded in the Master History and incorporated into its corresponding canonical document.

## 3. Controlled states

### 3.1 Documentary status

| Status | Meaning |
|---|---|
| Proposed | Created as a suggestion, without approval |
| Under review | Under discussion or revision |
| Prepared for approval | Produced and awaiting content approval |
| Approved and current | Current official source |
| Partially synchronized | File exists, but approved decisions remain unincorporated |
| Superseded | A later canonical version exists |
| Revoked | Lost validity through formal decision |
| Archived | Preserved only as history |

### 3.2 Implementation status

| Status | Meaning |
|---|---|
| Not applicable | No direct technical implementation |
| Designed | Conceptually approved, not built |
| Planned | Included in an authorized future roadmap phase |
| In implementation | Under construction |
| Implemented | In operation |
| Validated | Implemented and proven against defined criteria |

### 3.3 Synchronization status

| Status | Meaning |
|---|---|
| Synchronized | Canonical content checked against applicable official decisions |
| Review required | File exists but requires a content audit |
| Update pending | A known later decision has not yet been incorporated |
| Materialization pending | Required or approved document lacks an autonomous file |
| EN parity pending | English version absent or unchecked |
| Correctly archived | Historical item separated from the current repository |

## 4. Official document families

| Code | Family | Purpose |
|---|---|---|
| `ADM` | Documentary Administration and Governance | Architecture, register, history, index and repository control |
| `FND` | Product Foundation | Hypothesis, validation and product contract |
| `PLN` | Planning and Control | Roadmap, scope, time, budget and directed execution |
| `OPE` | Operation and Learning | Operating guides, learning and terminology |
| `TEC` | Technology and Build | Technical notes, architecture, data, security, quality and implementation |
| `DSG` | Design and Experience | Visual identity, interfaces, UX and references |
| `DEF` | Canonical Definitions | AIO Money concepts, principles and official rules |
| `FIS` | Tax, Patrimonial and Jurisdictional | Pilot case, global vision, UFR, tax matrix and patrimony |
| `NEG` | Business, Monetization and Ecosystem | Business model, revenue, distribution and expansion |
| `INT` | Intelligence and Agents | PIA, Jarvis, models, agents and decision support |
| `GOV` | Project Management and Governance | Minutes, decisions, risks, changes, owners and cadence |
| `VAL` | Testing, Evidence and Validation | Technical tests, metrics, interviews and real validation |
| `VIS` | Views and Maps | Macro, inventory, detail and individual-map representations |
| `PES` | Research and Benchmarking | Sources, competitors and non-canonical studies |
| `ENT` | Deliverables and Exports | External outputs, presentations, PDFs, reports and packages |
| `HIS` | Archive and History | Superseded versions, experiments and non-current material |

## 5. Permanent-code structure

| Pattern | Use |
|---|---|
| `ADM-XXX-NNN` | Documentary architecture and control |
| `DOC-00` to `DOC-16` | Main documents of the foundation, expansion and decisions repository |
| `GP-00` to `GP-99` | Operating folder README guides |
| `VIS-TYPE-NNN` | General documentary views |
| `MAP-DOC-NN` | Map associated with a main document |
| `GOV-MIN-YYYYMMDD-TOPIC` | Dated minutes and decisions |
| `M23` to `M54` | Permanent identifiers of recognized transversal architectures |

Codes are stable. Title, folder, format and version may change; a permanent code must never be reused for another object.

## 6. Documentary-administration register

| Code | Document | Level | Authority | Version/status | Canonical location | Dependencies | Synchronization |
|---|---|---:|---|---|---|---|---|
| `ADM-ARQ-001` | Official Master Documentation Architecture — AIO Money | 1 | Maximum documentary | Conceptually approved; autonomous 1.0 file pending | 00 — Master Documentation | Architectural decisions approved Aug 26, 2026 | Materialization pending |
| `ADM-REG-001` | Official Master Document Register — AIO Money | 2 | Central repository control | **1.2 — approved and current** | Official Markdown file in 00 — Master Documentation | `ADM-ARQ-001` | PT-BR and EN v1.2 issued |
| `ADM-HIS-001` | Master History of Suggestions, Approvals and Decisions | 2 | Official historical record | Structure approved; file pending | 06 — Management & Governance | `ADM-ARQ-001`, minutes and decisions | Materialization pending |
| `DOC-00` | Master Documentation Index — AIO Money | 3 | Knowledge navigation and synthesis | Current Drive version; review required | 00 — Master Documentation | `ADM-ARQ-001`, `ADM-REG-001` | Update pending |
| `OPS-ENT-001` | START HERE — AIO Money — Official Project | 3 | Operational entry point | Updated Aug 26, 2026 | PT-BR project root | Folder guides, `DOC-00`, `ADM-REG-001` | Structurally synchronized |

## 7. Main-document register — 00 to 16

| Code | Canonical title | Family | Level | Documentary status | Implementation | Main dependency | Jurisdiction | Synchronization |
|---|---|---|---:|---|---|---|---|---|
| `DOC-00` | Master Documentation Index — AIO Money | ADM | 3 | Approved and current | N/A | `ADM-ARQ-001`, `ADM-REG-001` | Global | Update pending |
| `DOC-01` | Product Hypothesis — AIO Money | FND | 4 | Approved and current | Progressive validation | `DOC-00` | Global | Updated EN copy issued |
| `DOC-02` | Validation Script — AIO Money | FND/VAL | 4 | Approved and current | Planned/in execution by phase | `DOC-01` | Global | Review required |
| `DOC-03` | Product Description — AIO Money | FND | 4 | Approved and current | Phase 1 core designed | `DOC-01`, `DOC-02` | Global | Strategic definition update pending |
| `DOC-04` | Complete Roadmap — Evolution Strategy | PLN | 4 | Approved and current | Phase 1 current; others conditional | `DOC-01`–`DOC-03` | Global | Later architecture update pending |
| `DOC-05` | Complete MVP Checklist — Phase 1 | PLN | 4 | Approved and current | Applies to MVP build | `DOC-03`, `DOC-04` | Global | Review required; do not inflate MVP |
| `DOC-06` | Time and Average Budget Forecast — 4 Phases | PLN | 4 | Approved and current | Progressive control | `DOC-04`, `DOC-05` | Brazil/BRL, global vision | Review required |
| `DOC-07` | Complete Final Prompt | PLN/OPE | 4 | Approved and current | Current operational use | `DOC-03`–`DOC-06` | Global | Governance update pending |
| `DOC-08` | Complete Learning Guide | OPE | 4 | Approved and current | Progressive use | `DOC-04`, `DOC-07` | Global/PT-BR | Review required |
| `DOC-09` | Technical Dictionary | OPE/DEF | 4 | Approved and current | Continuous use | All technical documents | Global | Tax, patrimonial, AI and governance glossary pending |
| `DOC-10` | Prototype Technical Notes | TEC | 4 | Approved and current | Designed for Phase 1 | `DOC-03`–`DOC-05` | Global | M37–M54 update pending by horizon |
| `DOC-11` | Design References — AIO Money | DSG | 4 | Approved and current | Progressive application | `DOC-03`, approved visual concept | Global | Review required |
| `DOC-12` | Official Definitions — AIO Money | DEF | 4 | Approved and current | Immediate conceptual application | All canonical documents | Global | Later principles update pending |
| `DOC-13` | Brazil Pilot Case | FIS | 4 | Approved and current; partially synchronized | Progressive tax design | `DOC-12`, `DOC-14` | Brazil | Priority update pending |
| `DOC-14` | Global Vision — Tax, Patrimonial & Traceability | FIS | 4 | Approved and current | Progressive design | `DOC-03`, `DOC-12`, `DOC-13` | Multi-jurisdictional | v1.2 EN pending |
| `DOC-15` | Business Model & Monetization Ecosystem | NEG | 4 | Approved and current | Designed by phase | `DOC-03`, `DOC-04`, `DOC-14` | Global/localized | EN Markdown pending |
| `DOC-16` | Decisions Document — AIO Money | GOV | 3 | **1.2 — approved and current** | Immediate continuous documentary use | `DOC-00`, documents 01–15 and approved decisions | Global | PT-BR and EN v1.2 issued; DEC-026 through DEC-031 recorded; DEC-P01 resolved |

## 8. Approved content requiring canonical incorporation

| Control ID | Approved content | Destination documents | State |
|---|---|---|---|
| `INC-001` | AIO Money as a global multi-market financial intelligence platform | `DOC-03`, `DOC-12`, `DOC-14` | Update pending |
| `INC-002` | Invisible Complexity Rule | `DOC-03`, `DOC-11`, `DOC-12` | Update pending |
| `INC-003` | Positioning without easy-money or profit promises | `DOC-03`, `DOC-12`, `DOC-15` | Update pending |
| `INC-004` | AIO Money Origin Story | `DOC-03`, `DOC-15` | Update pending |
| `INC-005` | Continuous Traceability Rule | `DOC-12`, `DOC-13`, `DOC-14` | Update pending |
| `INC-006` | Universal Financial Fact versus Tax Interpretation | `DOC-12`, `DOC-13`, `DOC-14` | Update pending |
| `INC-007` | Financial history follows the person; interpretation follows tax residence by period | `DOC-12`, `DOC-13`, `DOC-14` | Update pending |
| `INC-008` | Universal Financial Report — UFR | `DOC-09`, `DOC-12`, `DOC-14` | Update pending |
| `INC-009` | Multi-Jurisdictional Tax Engine and Master Tax Matrix | `DOC-12`, `DOC-14` | Update pending |
| `INC-010` | Global Tax & Patrimonial Reporting and Traceability Center | `DOC-03`, `DOC-14` | Update pending |
| `INC-011` | Tax Snapshot | `DOC-09`, `DOC-12`, `DOC-13`, `DOC-14` | Update pending |
| `INC-012` | Tax, Fiscal & Patrimonial Dictionary | `DOC-09`, `DOC-12`, `DOC-14` | Update pending |
| `INC-013` | Multi-Market Trader Maturity Journey | `DOC-03`, `DOC-08`, `DOC-12` | Update pending |
| `INC-014` | International Tax & Patrimonial Master Plan | `DOC-12`, `DOC-14` | Update pending |
| `INC-015` | Separation of nationality, immigration residence, tax residence and business jurisdiction | `DOC-09`, `DOC-12`, `DOC-14` | Update pending |
| `INC-016` | AIO Academy Master Plan | `DOC-04`, `DOC-08`, `DOC-15` | Pending; future implementation |
| `INC-017` | AIO Specialist Network | `DOC-14`, `DOC-15` | Pending; future implementation |
| `INC-018` | PIA/Jarvis as proactive performance-intelligence layer | `DOC-03`, `DOC-10`, `DOC-12` | Pending; progressive implementation |
| `INC-019` | Prop Patrimonial Separation Rule | `DOC-12`, `DOC-13`, `DOC-14` | Update pending |
| `INC-020` | Prop Firms: challenges, stages, costs, approval, payouts and ROI | `DOC-03`, `DOC-12`, `DOC-13` | Update pending |
| `INC-021` | BRL, USD, GBP, USDT and other currency/crypto flows, with tax conversion by period | `DOC-09`, `DOC-12`, `DOC-13`, `DOC-14` | Priority update pending |
| `INC-022` | Local trust, entities, support and after-sales service by market | `DOC-15` | Priority update pending |
| `INC-023` | Tax front documented now but implemented only after core stabilization | `DOC-04`, `DOC-05`, `DOC-13`, `DOC-14` | Phase rule to incorporate |
| `INC-024` | Mandatory universal document-control header | All canonical documents | Global migration pending |
| `INC-025` | Markdown standard; HTML/PDF only by explicit request | `DOC-00`, `DOC-07`, `ADM-ARQ-001` | Immediate application |
| `INC-026` | Official inclusion of Document 16 — Decisions in the main sequence | `DOC-00`, `DOC-16`, `ADM-REG-001` | Incorporated here; other destinations updating |

## 9. Folder-guide register

| Code | Official visible title | Folder | Level | Status | Synchronization |
|---|---|---|---:|---|---|
| `GP-00` | README — Folder Guide — Master Documentation — AIO Money | 00 — Master Documentation | 5 | Updated Aug 26 | Structurally synchronized |
| `GP-01` | README — Folder Guide — Mind Maps — AIO Money | 01 — Mind Maps | 5 | Updated Aug 26 | Structurally synchronized |
| `GP-02` | README — Folder Guide — Research & Benchmarking | 02 — Research & Benchmarking | 5 | Updated Aug 26 | Structurally synchronized |
| `GP-03` | README — Folder Guide — Build — Phase 1 | 03 — Build — Phase 1 | 5 | Updated Aug 26 | Structurally synchronized |
| `GP-04` | README — Folder Guide — Testing & Validation | 04 — Testing & Validation | 5 | Updated Aug 26 | Structurally synchronized |
| `GP-05` | README — Folder Guide — Deliverables & Exports | 05 — Deliverables & Exports | 5 | Updated Aug 26 | Structurally synchronized |
| `GP-06` | README — Folder Guide — Management & Governance | 06 — Management & Governance | 5 | Updated Aug 26 | Structurally synchronized |
| `GP-99` | README — Folder Guide — Archive & History | 99 — Archive & History | 5 | Updated Aug 26 | Structurally synchronized |

The visible `README` prefix resolves the reading collision with `DOC-00`. Internal `GP-xx` codes are permanent controls and require no further file renaming.

## 10. General documentary views

| Code | Document | Version | Level | Status | Dependency | Synchronization |
|---|---|---|---:|---|---|---|
| `VIS-MAC-001` | Mind Map — Macro View — Documentation Architecture | v3 | 5 | Current auxiliary representation | `ADM-ARQ-001`, `DOC-00` | Update after Register v1.2 |
| `VIS-INV-001` | Mind Map — Inventory View — Master List | v3 | 5 | Current auxiliary representation | `ADM-REG-001`, `DOC-00` | Update after Register v1.2 |
| `VIS-DET-001` | Mind Map — Detailed View — Documentation Content | v3 | 5 | Current auxiliary representation | All canonical documents | Update after documentary migration |
| `VIS-GRD-001` | Individual Mind Maps — Reference Grid 00–16 | Update required | 6 | Auxiliary visual artifact | `MAP-DOC-00`–`MAP-DOC-16` | 00–15 grid preserved; expansion pending |

## 11. Individual-map register — documents 00 to 16

Maps `MAP-DOC-00` through `MAP-DOC-15` are physically present, last located on Aug 20, 2026. Maps 00–02, 05–06, 08 and 11 require semantic review. Maps 03–04, 07, 09–10 and 12 require updates. Maps 13–15 require priority updates. `MAP-DOC-16` — Decisions was not located and requires materialization after Document 16 stabilizes.

## 12. Materialized governance

`GOV-MIN-20260821-M29` — Decision Minutes: M29 Audit Completed is present and preserved in 06 — Management & Governance. It depends on M29 and the related technical documents.

## 13. Transversal architectures — M23 to M54

M23–M54 are permanent transversal records. They may be incorporated into one or more canonical documents without becoming independent main files.

| Range | Main units and dominant purpose | Consolidation state |
|---|---|---|
| M23–M29 | Critical Path; Inventory Health; Universal Template; Hypothesis Refutation; Commercial Commitment Ladder; Product Contract; Seven-Market Complexity Audit | Applicable now; mixed review, update and materialization states; M29 minutes issued |
| M30–M35 | Multi-Market Performance Mathematics; Benchmark Database; UFR Ontology; Brazil Tax Research; Legal/Operating/Economic Gates; Unit Economics | Detailed specifications and research remain open |
| M36 | AIO Jarvis / Personal Financial Intelligence Agent | Conceptual architecture approved; progressive future implementation |
| M37–M45 | Data Ingestion; Scale and Reliability; Profitability; Data Governance; Security; Customer Lifecycle; Support; Experimentation; Release Quality | Blueprints largely pending; minimum rules apply according to phase |
| M46–M54 | Vendor Risk; Regulatory Readiness; Continuity; Billing; Internal Governance; AI Governance; Fraud; Internationalization; Developer Platform | Designed for next or future horizons; dependent on maturity |

M36 permanently includes conversational, proactive, assisted-operational, orchestration, memory, product intelligence, contextual knowledge, decision-support, personal goals, anomaly/risk, explainability, multi-agent and life-event/context-awareness developments. Each retains its approved maturity and horizon.

## 14. Jurisdictional control

| Scope | Main documents/units | Rule |
|---|---|---|
| Global/universal | `DOC-01`–`DOC-12`, `DOC-14`–`DOC-16`, UFR | Record financial facts and decisions without rewriting history |
| Brazil | `DOC-13`, `M33` | Apply Brazilian tax research and professional validation where required |
| Multi-jurisdictional | `DOC-14`, `M47`, `M53` | Interpret according to tax residence and applicable period |
| Commercial localization | `DOC-15`, `M53` | Adapt entity, support, communication, currency and trust to the local market |
| PT-BR ↔ EN parity | Entire applicable official repository | Synchronize semantically, not merely literally |

## 15. Physical-location control

The PT-BR project root remains the operational entry point. Folder 00 holds canonical sources and master controls; 01 holds auxiliary views and maps; 02 research; 03 authorized Phase 1 build assets; 04 tests and evidence; 05 non-canonical exports; 06 minutes, decisions, risk and the Master History; and 99 superseded/non-current history. Existing guide files remain active. Historical versions must be preserved without automatic deletion.

## 16. Initial documentary health

| Dimension | State | Diagnosis |
|---|---|---|
| Existence of core 00–16 | Green | All 17 documents located |
| Document 14 identity | Green | Corrected to Document 14, v1.2 |
| Document 16 — Decisions | Green | Version 1.2 issued in PT-BR and EN; DEC-026 through DEC-031 recorded; DEC-P01 resolved |
| Folder structure and guides | Green | Active and present |
| Guide-number collision | Green | Resolved through README; `GP-xx` formalized |
| Master Documentation Architecture | Yellow | Approved; autonomous file absent |
| Master Register | Green | v1.2 approved and PT-BR/EN files issued |
| Master Decision History | Red | Autonomous file absent |
| Recent-decision incorporation | Red | Documents 03, 04, 07, 09, 10 and 12–15 require updates; 13–15 priority |
| Standard document control | Red | Global migration incomplete |
| Maps and views | Yellow | Present; must reflect Register and later updates |
| PT-BR ↔ EN parity | Yellow | Active synchronization cycle; remaining items explicitly tracked |
| MVP implementation | Separate | Governed by roadmap, checklist, testing and validation |

## 17. Official repository-regularization plan

### Priority 1 — Documentary governance

1. Master Register approved and current;
2. materialize `ADM-ARQ-001`;
3. materialize `ADM-HIS-001` and record approved decisions;
4. update `DOC-00` to reference all three central controls;
5. apply the universal control header to all canonical documents.

### Priority 2 — Content synchronization

1. update `DOC-13` with the latest Brazil Pilot definitions;
2. update `DOC-14` with complete control and global tax/patrimonial architecture;
3. update `DOC-15` with trust, entity and local-support strategy;
4. update `DOC-12` with every approved official principle and definition;
5. propagate decisions to Documents 03, 04, 07, 09 and 10 according to the incorporation matrix.

### Priority 3 — Representations and parity

1. update Macro, Inventory and Detailed Views;
2. update individual maps only after canonical documents;
3. audit and semantically synchronize English versions;
4. preserve old versions in 99 — Archive & History when superseded.

## 18. Completion gates

The Master Register is fully operational only when it is approved and saved in Master Documentation; `ADM-ARQ-001` and `ADM-HIS-001` are materialized; all main documents have permanent codes and universal headers; INC-001–INC-026 destinations and states are confirmed; priority Documents 12–15 are synchronized; documentary views are updated; PT-BR ↔ EN parity is audited or explicitly marked pending; and no historical version is mistaken for a current source.

## 19. Revision record

| Version | Date | Change | Authority |
|---|---|---|---|
| 1.0 | Aug 26, 2026 | Initial complete issue: permanent codes, families, inventory 00–15, guides, maps, M23–M54, incorporation matrix, documentary health and regularization plan | **Approved and current by express decision of the official AIO Money owner** |
| 1.1 | Aug 27, 2026 | Opened “AIO — update everything”; recorded EN lag; adopted `GOV-UPD-20260827-001`; preserved closure gates and prohibition on claiming 100% before full audit | **Approved for execution by express command of the official AIO Money owner** |
| 1.2 | Aug 27, 2026 | Expanded official sequence to 00–16; added `DOC-16` and `INC-026`; confirmed Document 15; corrected Document 14; updated map grid and documentary health | **Executed by express command of the official AIO Money owner** |
| 1.3 | Aug 29, 2026 | Updated `DOC-16` to v1.2; recorded DEC-026 through DEC-031; resolved DEC-P01; synchronized PT-BR/EN immediately | **Approved by express command of the official AIO Money owner** |

## 20. Open full-update cycle

| Field | Record |
|---|---|
| Cycle code | `GOV-UPD-20260827-001` |
| Origin command | “AIO — update everything” |
| Opening date | Aug 27, 2026 |
| State | Controlled execution |
| Scope | Documents 00–16, guides, governance, views, maps, derivatives and PT-BR ↔ EN parity |
| Confirmed lag | PT-BR versions updated Aug 26–27 while much of EN remained dated Aug 22 |
| Closure rule | Only after INC-001–INC-026 incorporation, universal control, bilingual parity and a final audit without critical divergence |

`GOV-UPD-20260827-001 — Official Full Update — AIO Money` controls this cycle. While any applicable document remains Update Pending, Review Required, Materialization Pending or EN Parity Pending, the repository must not be declared fully synchronized.

## 21. Final declaration

This Register formalizes the transition from documentation organized mainly by names and folders to a repository governed by permanent identity, authority, dependencies, jurisdiction, versioning, synchronization and decision traceability.

Conceptual approval of a feature, architecture or future front does not automatically authorize construction. The executable priority remains Phase 1 — PWA, with a controlled functional core, correct mathematics, reliable data, testing and validation with real users.

> **Master Rule:** we do not advance because the next stage is technically possible. We advance because the previous stage has been built, tested, documented and, when applicable, validated.


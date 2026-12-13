# 16 — Decisions Document — AIO Money

## Document Control

| Field | Definition |
|---|---|
| **Code** | `AIO-DEC-016` |
| **Document** | 16 — Decisions Document |
| **Type** | Historical register of approved decisions |
| **Jurisdiction** | Global |
| **Version** | 1.3 |
| **Base date** | August 27, 2026 |
| **Last documentary review** | August 30, 2026 |
| **Conceptual status** | Approved and in force |
| **Implementation status** | Immediate and continuous application |
| **Scope** | Entire AIO Money ecosystem |
| **Immediate application** | Register decisions already made throughout documents 00–16 |
| **Future application** | Continuous registration of new decisions |
| **Dependencies** | Documents 00–15 and approved decisions |
| **Superior document** | 00 — Master Index |
| **Concept owner** | AIO Money Project |
| **Approval authority** | Creator of AIO Money |
| **Canonical source** | `16-decisions.md` |
| **Protection rule** | Future decisions require explicit registration and approval |

### Version history

**Version 1.2 — 08/29/2026:** approved DEC-026 through DEC-031; resolved DEC-P01; established the Golden Dataset, import quarantine, numeric trust, security baseline and regulatory radar.

| Version | Date | Change | Status |
|---|---|---|---|
| 1.0 | 08/27/2026 | Initial creation of the Decisions Document | Superseded |
| 1.1 | 08/27/2026 | Consolidated review of documents 00–16, added governance decisions, updated pending decisions, and retained the First Value Action as pending | In force |

## 1. Purpose

This document preserves the official history of the choices that define AIO Money. It records approved decisions, their reasons, alternatives and impacts; maintains traceability; explains why choices were made; guides future decisions; and prevents approved choices from being forgotten or reinterpreted.

## 2. Registration rules

Every decision must contain a unique identifier, date, category, decision, rationale, impact and status. Alternatives and related documents are mandatory when applicable.

| Status | Meaning |
|---|---|
| Proposed | Awaiting analysis |
| Approved | Official decision currently in force |
| Superseded | Replaced by a later decision |
| Revoked | Cancelled without a direct replacement |
| Under review | Being reassessed |

## 3. Executive summary of the current state

| Aspect | Status on August 27, 2026 |
|---|---|
| Documentation reviewed | 17 documents, 00 through 16 |
| Approved and current documents | 17 |
| Decisions registered | 31 |
| Pending decisions | 5 |
| Recommended next action | Operational definition of the First Value Action |
| Next milestone | Build Phase 1 — PWA |

## 4. Product and scope decisions

### DEC-001 — Strategic definition of AIO Money

- **Date / category:** 08/24/2026 — Product.
- **Decision:** AIO Money is a global multimarket financial-intelligence platform that consolidates capital, transactions, performance and assets, transforming fragmented data into control, understanding, traceability and decision support.
- **Rationale:** Establish a durable product identity beyond a dashboard or transaction journal.
- **Impact:** Governs positioning, scope and all subsequent documents.
- **Status / documents:** Approved — 00 Master Index; 01 Product Hypothesis; 03 Product Contract; 12 Official Definitions.

### DEC-002 — Phase 1 as a PWA MVP

- **Date / category:** 08/24/2026 — Product and scope.
- **Decision:** Phase 1 is a Progressive Web App focused on validating the core value before broader expansion.
- **Rationale:** Reduce initial risk and keep the first executable scope testable.
- **Impact:** Advanced tax, wealth, educational and international layers remain architectural commitments, not automatic MVP scope.
- **Status / documents:** Approved — 02 Roadmap; 04 MVP Checklist; 05 Criteria; 06 Project Phase.

### DEC-003 — Seven official market families

- **Date / category:** 08/24/2026 — Product.
- **Decision:** The architecture supports seven initial market families: trading, betting, investments, cryptoassets, options, futures and Forex/international exchanges, including Prop Firm contexts where applicable.
- **Rationale:** Preserve the multimarket premise while maintaining a common financial core.
- **Impact:** Guides taxonomy, data model and validation scenarios.
- **Status / documents:** Approved — 01 Product Hypothesis; 03 Product Contract; 12 Official Definitions.

### DEC-004 — Master Rule

- **Date / category:** 08/24/2026 — Product governance.
- **Decision:** The project advances only after the previous stage has been built, tested, documented and, when applicable, validated.
- **Rationale:** Prevent premature expansion and undocumented work.
- **Impact:** Governs roadmap progression and phase approvals.
- **Status / documents:** Approved — 02 Roadmap; 04 MVP Checklist; 05 Criteria; 07 Final Prompt.

### DEC-005 — Control and intelligence, never profit promises

- **Date / category:** 08/24/2026 — Positioning.
- **Decision:** AIO Money is a management, control, organization, analysis and intelligence tool. It does not promise profit, guarantee performance or operate autonomously on behalf of the user.
- **Rationale:** Maintain responsible positioning and align expectations.
- **Impact:** Applies to product, marketing, AI and commercial language.
- **Status / documents:** Approved — 01 Product Hypothesis; 03 Product Contract; 12 Official Definitions; 15 Business Model.

### DEC-006 — Official documentation sequence 00–16

- **Date / category:** 08/27/2026 — Documentation.
- **Decision:** The official master sequence contains seventeen documents, codes 00 through 16, with the Decisions Document occupying code 16.
- **Rationale:** Provide a stable documentary architecture and remove numbering ambiguity.
- **Impact:** Master indexes, registers, maps and bilingual mirrors must follow 00–16.
- **Status / documents:** Approved — 00 Master Index; Master Document List; Official Master Register.

## 5. Technical and data decisions

### DEC-007 — Front-end stack

- **Date / category:** 08/24/2026 — Technology.
- **Decision:** Use Next.js, React, TypeScript and Tailwind CSS for the Phase 1 front end.
- **Rationale:** Strong ecosystem, component reuse, typing and rapid web/PWA delivery.
- **Impact:** Guides repository structure, development standards and deployment.
- **Status / documents:** Approved — 09 Technical Standards; 10 Prototype Technical Notes.

### DEC-008 — Supabase as the initial backend platform

- **Date / category:** 08/24/2026 — Technology and data.
- **Decision:** Use Supabase for the initial database, authentication and supporting backend services.
- **Rationale:** Accelerate validation while preserving relational data capabilities.
- **Impact:** Guides security, schema, access controls and environment configuration.
- **Status / documents:** Approved — 09 Technical Standards; 10 Prototype Technical Notes.

### DEC-009 — Vercel as the initial deployment platform

- **Date / category:** 08/24/2026 — Infrastructure.
- **Decision:** Use Vercel for the initial web/PWA deployment.
- **Rationale:** Close alignment with Next.js and fast, observable delivery.
- **Impact:** Defines initial CI/CD and hosting assumptions.
- **Status / documents:** Approved — 09 Technical Standards; 10 Prototype Technical Notes.

### DEC-010 — Prop Firm patrimonial separation

- **Date / category:** 08/25/2026 — Financial architecture.
- **Decision:** Nominal Prop Firm, challenge or funded-account capital is not automatically the user's own wealth. Challenge cost, nominal capital, account results, payout requested, payout receivable, payout received and amount incorporated into wealth remain separate.
- **Rationale:** Avoid overstating assets and preserve economic substance.
- **Impact:** Affects data model, reports, performance and tax/wealth layers.
- **Status / documents:** Approved — 12 Official Definitions; 14 Global Tax, Wealth & Traceability Vision.

### DEC-011 — Universal financial fact separated from tax interpretation

- **Date / category:** 08/25/2026 — Financial and tax architecture.
- **Decision:** Record what economically occurred before applying jurisdiction-specific tax interpretation.
- **Rationale:** Preserve facts across changes in law, residence and jurisdiction packages.
- **Impact:** Establishes the Universal Financial Report and tax-engine boundary.
- **Status / documents:** Approved — 12 Official Definitions; 14 Global Vision.

### DEC-012 — Continuous traceability

- **Date / category:** 08/25/2026 — Data governance.
- **Decision:** Every relevant financial fact must be born traceable, remain historically preserved and be connectable to documents, wealth impact and tax treatment.
- **Rationale:** Enable reconstruction, evidence and auditability.
- **Impact:** Requires event identifiers, source links, evidence and controlled corrections.
- **Status / documents:** Approved — 12 Official Definitions; 14 Global Vision.

### DEC-013 — Multi-currency and original-value preservation

- **Date / category:** 08/25/2026 — Financial architecture.
- **Decision:** Preserve original amount, asset/currency, conversion rate, date, source and converted amount rather than overwriting the original fact.
- **Rationale:** Maintain a defensible conversion trail.
- **Impact:** Governs event, quote, report and reconciliation models.
- **Status / documents:** Approved — 12 Official Definitions; 14 Global Vision.

## 6. Business-model decisions

### DEC-014 — SaaS with AIO Flex and fixed plans

- **Date / category:** 08/26/2026 — Business.
- **Decision:** Prioritize recurring SaaS revenue, combining progressive fixed plans with AIO Flex pricing based on real scale of use, including a floor, progressive bands and a monthly ceiling.
- **Rationale:** Align price with delivered value and user maturity.
- **Impact:** Guides pricing architecture, billing and plan evolution.
- **Status / documents:** Approved — 15 Business Model.

### DEC-015 — Seven-day free experience without a card

- **Date / category:** 08/26/2026 — Growth.
- **Decision:** Offer an initial seven-day experience without requiring a payment card, subject to abuse and eligibility controls.
- **Rationale:** Let users perceive multimarket value before subscribing and reduce friction.
- **Impact:** Affects onboarding, conversion measurement and commercial rules.
- **Status / documents:** Approved — 15 Business Model.

### DEC-016 — No percentage of user capital or results

- **Date / category:** 08/26/2026 — Ethics and monetization.
- **Decision:** AIO Money will not charge a percentage of the user's capital, gains or financial result as its default remuneration model.
- **Rationale:** Avoid conflicts of interest and incentives toward excessive risk.
- **Impact:** Protects positioning and limits monetization mechanisms.
- **Status / documents:** Approved — 15 Business Model.

### DEC-017 — Progressive local presence

- **Date / category:** 08/26/2026 — International expansion.
- **Decision:** Internationalization will follow validated demand, regulatory needs and operational capacity, progressively adding language, support, partnerships and, only when justified, local legal presence.
- **Rationale:** Build regional trust without prematurely multiplying legal structures.
- **Impact:** Guides internationalization and local communication.
- **Status / documents:** Approved — 15 Business Model.

### DEC-018 — Master Revenue Catalog

- **Date / category:** 08/26/2026 — Business.
- **Decision:** Maintain a Master Revenue Catalog for every revenue source, including code, responsible unit, audience, value proposition, charging method, recurrence, planned phase, costs, risks, approval authority, metrics, suspension/termination criteria and official status.
- **Rationale:** Preserve monetization traceability and governance.
- **Impact:** Guides economic and commercial management.
- **Status / documents:** Approved — 15 Business Model.

## 7. Design and experience decisions

### DEC-019 — Iron Mountain Concept

- **Date / category:** 08/25/2026 — Design.
- **Decision:** The official visual concept is Iron Mountain Concept, Version 1: strength, structure, resilience, security, broad vision, progress, stability and sophistication, expressed through a dark background, points of light and organized layers.
- **Rationale:** Communicate intelligence, precision, trust and control.
- **Impact:** Guides color, typography, atmosphere and visual identity.
- **Status / documents:** Approved — 11 Design References.

### DEC-020 — Invisible Complexity

- **Date / category:** 08/25/2026 — Design and experience.
- **Decision:** Technical, financial, tax and reporting complexity remains behind the scenes; the user experience remains simple, progressive and understandable.
- **Rationale:** Users should not need to understand the architecture to use the product.
- **Impact:** Guides interface, navigation, language and onboarding.
- **Status / documents:** Approved — 03 Product Contract; 11 Design References; 12 Official Definitions.

### DEC-021 — Understanding hierarchy: View → Explanation → Evidence → Action

- **Date / category:** 08/25/2026 — Design and experience.
- **Decision:** Lead users through overview, explanation, supporting evidence and possible action.
- **Rationale:** Preserve simplicity without removing depth or traceability.
- **Impact:** Guides progressive disclosure and information architecture.
- **Status / documents:** Approved — 10 Prototype Technical Notes; 11 Design References.

## 8. Governance and process decisions

### DEC-022 — Source-of-truth hierarchy

- **Date / category:** 08/24/2026 — Governance.
- **Decision:** In a conflict, authority follows: founder instruction; formally approved decisions; Product Contract; phase checklist; roadmap and criteria; technical documentation; code; AI assumptions.
- **Rationale:** Prevent code or technical assumptions from replacing product authority.
- **Impact:** Governs conflict resolution.
- **Status / documents:** Approved — 07 Complete Final Prompt.

### DEC-023 — AI autonomy levels

- **Date / category:** 08/24/2026 — Governance.
- **Decision:** Level 1 covers safe, approved operational actions; Level 2 requires consultation for scope, architecture, data, security, schedule or cost; Level 3 requires express approval for deletion, migration, production, paid services or phase changes.
- **Rationale:** AI supports the founder but does not decide sensitive matters alone.
- **Impact:** Governs founder–AI interaction.
- **Status / documents:** Approved — 07 Complete Final Prompt; 08 Learning Guide.

### DEC-024 — Mandatory AI delivery format

- **Date / category:** 08/24/2026 — Governance.
- **Decision:** Every completed increment reports outcome, scope, changes, decisions, tests/evidence, founder test instructions, pending items/risks, schedule/cost impact and recommended next step.
- **Rationale:** Standardize handoff and make approval evidence complete.
- **Impact:** Governs delivery communication.
- **Status / documents:** Approved — 07 Complete Final Prompt.

### DEC-025 — Creation of Document 16

- **Date / category:** 08/27/2026 — Governance.
- **Decision:** Create the Decisions Document under code 16, containing DEC-001 through DEC-024 and pending decisions DEC-P01 through DEC-P06.
- **Rationale:** Materialize the concept already approved in the Master List and preserve decision history.
- **Impact:** Establishes an official historical register of decisions.
- **Status / documents:** Approved — 00 Master Index; Master Document List.


## 8.1. Decisions approved in version 1.2

### DEC-026 — First Value Action Contract

| Field | Record |
|---|---|
| **Date** | August 29, 2026 |
| **Category** | Product, Validation and Experience |
| **Decision** | The MVP First Value Action is the flow in which, within five minutes, the user records initial capital, enters one transaction and sees balance, net result, costs and ROI by market and in aggregate. |
| **Completion criteria** | Automatic calculation; separated fees and costs; preserved original currency; understandable result; completion without an external spreadsheet. |
| **Rationale** | Convert the product vision into an operational, observable and testable outcome. |
| **Impact** | Resolves DEC-P01 and unlocks the initial-indicator definition under DEC-P02. |
| **Status** | Approved and in force |
| **Related documents** | 01 — Product Hypothesis; 03 — Product Contract; 04 — Roadmap; 05 — MVP Checklist |

### DEC-027 — AIO Multimarket Golden Dataset

| Field | Record |
|---|---|
| **Date** | August 29, 2026 |
| **Category** | Quality, Data and Testing |
| **Decision** | Create an official, versioned and permanent set of fictional scenarios with inputs and expected results across all seven markets, multiple currencies, transfers, Prop Firms, fees, duplicates, incomplete data and edge cases. |
| **Minimum rule** | Maintain at least three scenarios per market plus cross-market, multi-currency and wealth-separation cases. |
| **Rationale** | Protect formulas, detect regressions and prevent a fix in one market from breaking another. |
| **Impact** | Becomes required evidence for changes to the mathematical and financial core. |
| **Status** | Approved — immediate application in MVP preparation |
| **Related documents** | 05 — MVP Checklist; 09 — Technical Dictionary; 10 — Technical Notes |

### DEC-028 — Import Quarantine Area

| Field | Record |
|---|---|
| **Date** | August 29, 2026 |
| **Category** | Data Architecture and Integrations |
| **Decision** | Every future import follows Import → Preview → Map → Validate → Detect duplicates → Confirm. No file or integration may change official balances before confirmation. |
| **Rationale** | Protect the internal model from inconsistent external formats and prepare CSV, API, broker and Open Finance integrations. |
| **Impact** | Enters the MVP architecture; interface depth remains subordinate to validated scope. |
| **Status** | Approved — architectural for the MVP |
| **Related documents** | 03 — Product Contract; 05 — MVP Checklist; 10 — Technical Notes |

### DEC-029 — AIO Numeric Trust Standard

| Field | Record |
|---|---|
| **Date** | August 29, 2026 |
| **Category** | Product, Data and Accessibility |
| **Decision** | Relevant indicators must expose original value and currency, presentation currency, formula, fees, quotation date and source, last update and data condition: confirmed, estimated, simulated or incomplete. |
| **Accessibility** | Gains and losses may not depend exclusively on green and red; equivalent signs, icons or text must be used, with WCAG 2.2 AA as the target. |
| **Rationale** | Increase trust, explainability and accessibility without transferring unnecessary complexity to users. |
| **Impact** | Requirement for the Phase 1 visual and mathematical core. |
| **Status** | Approved — MVP application |
| **Related documents** | 03 — Product Contract; 05 — MVP Checklist; 10 — Technical Notes; 11 — Design References |

### DEC-030 — Financial Security Baseline before the Pilot

| Field | Record |
|---|---|
| **Date** | August 29, 2026 |
| **Category** | Security, Data and Governance |
| **Decision** | Before the first real users, the MVP must demonstrate per-user data isolation, object-level authorization, import protection, resource limits, sensitive-change audit trail, credential protection and a cross-user access-attempt test using fictional users. |
| **Rationale** | The product handles sensitive financial data and cannot validate value at the cost of isolation or integrity. |
| **Impact** | Creates a mandatory gate before the real pilot. |
| **Status** | Approved — pilot blocker |
| **Related documents** | 04 — Roadmap; 05 — MVP Checklist; 09 — Technical Standards; 10 — Technical Notes |

### DEC-031 — Regulatory Horizon Register

| Field | Record |
|---|---|
| **Date** | August 29, 2026 |
| **Category** | Tax, Regulatory and Internationalization |
| **Decision** | Create a versioned architectural radar containing jurisdiction, rule or standard, official source, effective date, affected events, fields to preserve, future impact, analysis status and professional-validation need. |
| **Scope rule** | The register does not implement the Tax Engine or expand the MVP; it anticipates preservation requirements and avoids future redesign. |
| **Rationale** | Progressively prepare the product for developments such as CARF and other multi-jurisdictional obligations. |
| **Impact** | Future documentary and architectural application with no Phase 1 tax execution. |
| **Status** | Approved — future architecture |
| **Related documents** | 12 — Official Definitions; 13 — Brazil Pilot Case; 14 — Global Tax Vision; 15 — Business Model |

## 9. Pending decisions

> **Version 1.2 update:** DEC-P01 was resolved by DEC-026. DEC-P02 through DEC-P06 remain pending.

| ID | Decision | Context | Status | Next action |
|---|---|---|---|---|
| DEC-P02 | Initial MVP indicators | Select Phase 1 dashboard indicators | Pending | Immediate |
| DEC-P03 | Numeric non-functional targets | Define performance, response-time and availability targets | Pending | During construction |
| DEC-P04 | Final screen inventory | Consolidate the complete Phase 1 screen map | Pending | During construction |
| DEC-P05 | Final prices | Officialize values after market validation | Pending | Post-validation |
| DEC-P06 | Refund policy | Define cancellation and refund rules | Pending | Pre-launch |

## 10. Superseded decisions

No decision has been revoked. DEC-P01 was resolved by DEC-026. Document version 1.1 was superseded by version 1.2 while preserving the history of previously registered decisions.

## 11. Version 1.1 approval history

| Field | Record |
|---|---|
| **Decision** | Creation and approval of Decisions Document 16, version 1.1 |
| **Approver** | Founder of AIO Money |
| **Date** | August 27, 2026 |
| **Status** | Approved and in force |
| **Impact** | Formal historical register established and documentary analysis 00–16 consolidated |

## 12. Recommended next action

With the First Value Action defined by DEC-026, the official next actions are:

1. specify the initial MVP indicators — DEC-P02;
2. materialize the AIO Golden Dataset — DEC-027;
3. incorporate DEC-028 through DEC-030 into the Checklist and Technical Notes without expanding functional scope;
4. create the Regulatory Horizon Register as a future architectural artifact — DEC-031.

## 13. Version 1.2 approval record

| Field | Record |
|---|---|
| **Decision** | Approval of DEC-026 through DEC-031 and resolution of DEC-P01 |
| **Approver** | Founder of AIO Money |
| **Date** | August 29, 2026 |
| **Version** | 1.2 |
| **Status** | Approved and in force |

---

## 14. Consolidated update — August 30, 2026

### DEC-032 — AIO Intelligence MVP specifications in 8 blocks
**Status:** Approved and current.

The AIO Intelligence MVP structure is formally established in eight blocks: Intelligence MVP Specification; Operational Database; Evidence Store / Provenance; Automated Intelligence Pipeline; Agent System; integration with the AIO Market Knowledge Graph; AIO Intelligence Control Center; and Observability, Governance & Cost Control. The first implementation must follow a **Prop-First** approach.

### DEC-033 — Eight preparatory deliverables before heavy coding
**Status:** Approved and current.

The following are official: AIO Intelligence Product Contract; MVP Definition; System Architecture; Data Model; Evidence & Provenance Standard; Agent Specification; Roadmap + MVP Checklist; Cost & Infrastructure Model.

### DEC-034 — Official AIO Intelligence product evolution
**Status:** Approved and current.

Official path: **Level 0 — Lab → Level 1 — AIO Prop Intelligence Executable MVP → Level 2 — AIO Intelligence Internal Control Center → Level 3 — API + MCP → Level 4 — AIO Prop Intelligence Web → Level 5 — AIO Intelligence Platform.** Associated principle: **engine first, interface second**.

### DEC-035 — International Corporate, Tax and IP Architecture for the AIO Ecosystem
**Status:** Approved as future work.

The future workstream for international corporate, tax, contractual and intellectual-property structuring is approved and should be activated when commercial validation justifies it, with lawful planning and professional validation in the applicable jurisdictions.

### DEC-036 — 9th Monetization Engine: AIO Academy
**Status:** Approved and current.

AIO Academy officially joins the monetization architecture through courses, training, workshops, community, mentoring, B2B education and future certification, without focusing on generic trading courses or profit promises.

### DEC-037 — Institutional positioning of AIO Academy
**Status:** Approved and current.

Official formulation: **“AIO Academy — education for financial, operational and professional development across the multimarket ecosystem.”**

### DEC-038 — AIO Continuous Multimarket Learning Principle
**Status:** Approved and current.

Official principle: **“Continuous learning oriented to multimarket development.”** Education should track the user's real complexity and must not induce unnecessary complexity.

### DEC-039 — AIO Multimarket Maturity Model
**Status:** Conceptually approved; future implementation.

Baseline progression: **Understand → Operate → Organize → Integrate → Analyze → Manage → Evolve**, treating maturity as multidimensional rather than relying only on generic beginner/intermediate/advanced trader labels.

### DEC-040 — AIO Contextual Learning Layer
**Status:** Conceptually approved; outside the initial MVP.

A future contextual-learning layer integrated with AIO Money/AIO Academy is approved, providing educational guidance based on the user's real development context, for example when starting to operate in a new market.

### DEC-041 — AIO Knowledge-to-Product Pipeline
**Status:** Approved and current.

Official flow: **Discovery → Evidence → Knowledge → Application → Validation → Methodology → Content → Education → Product.** Knowledge that is still immature must not be prematurely converted into a course, training program or commercial offer.

### DEC-042 — AIO Intelligence Quality Gate
**Status:** Approved and current.

Progression between AIO Intelligence levels depends on objective minimum criteria for quality, reliability, stability, evidence and maturity; “finishing” a stage does not automatically authorize advancement.

### DEC-043 — AIO Intelligence FinOps
**Status:** Approved and current.

Costs must be measured from the MVP onward by agent, model, tool, queries, calls, duration, outcome and quality, making it possible to understand cost per operation, verification and intelligence capability.

### DEC-044 — Unit Economics by Monetization Engine
**Status:** Approved and current.

Each engine must be evaluated by revenue, variable cost, margin, CAC, retention, scalability, human dependence, risk and required capital.

### DEC-045 — AIO Monetization Readiness Gates
**Status:** Approved and current.

Official baseline states: **CONCEPT → RESEARCH → VALIDATED → READY → ACTIVE → SCALE.** An engine identified in the monetization map is not automatically considered ready for commercial activation.

### DEC-046 — AIO Revenue Independence Matrix
**Status:** Approved and current.

Each revenue source must formally record what it may fund and what it may never influence. No commercial revenue may buy, alter or protect a score, evidence, methodology, risk classification or editorial conclusion.

### DEC-047 — AIO Portfolio Governance
**Status:** Approved and current.

A central portfolio-governance layer is established for the AIO Ecosystem, with baseline states: **IDEA → RESEARCH → APPROVED CONCEPT → SPECIFIED → BUILDING → VALIDATING → OPERATIONAL → COMMERCIAL → SCALE → SUNSET.** Its purpose is to separate conceptual richness from an obligation to build immediately and to guide prioritization, investment and retirement when appropriate.

## 15. Version 1.3 approval record

| Field | Record |
|---|---|
| **Decision** | Consolidation of decisions DEC-032 through DEC-047 |
| **Approver** | Founder of AIO Money |
| **Date** | August 30, 2026 |
| **Version** | 1.3 |
| **Status** | Approved and current |

---

**End of document — 16 — Decisions Document — AIO Money — Version 1.3**

# DPF Adaptive Checklist Engine — Generation Specification v1.0

**Document ID:** DPF-ADAPTIVE-ENGINE-001
**Version:** 1.0
**Parent baseline:** AI Digital Product Master Checklist v1.1.0 — CEO approved
**Authority:** CEO / DPF Master System
**Status:** Approved for implementation; operational automation and independent QA remain pending.

# 1. Purpose

Define the deterministic process for deriving a product-specific checklist from the DPF Universal Requirement Applicability Matrix. The generator must preserve mandatory global controls, evaluate conditional triggers, add product-specific controls, and maintain full traceability.

# 2. Input profile required for each product

Before generation, collect and validate:

- Product ID, name, type and portfolio placement.
- Internal/commercial purpose and business model.
- Problem, target users, buyer and user journeys.
- Jurisdictions and operating markets.
- Data categories, sensitivity, volume, retention and data flows.
- Technology stack, integrations, infrastructure and vendors.
- AI models, agents, tools and autonomy requested.
- Product complexity, criticality, risk and reversibility.
- Lifecycle stage, deployment state and expected scale.
- Financial exposure, budget envelope and recurring costs.
- Existing evidence, decisions, architecture and current implementation.
- Product owner role, QA reviewer and CEO gates.
If a field is unknown, preserve it as UNKNOWN and request investigation only where the missing information changes applicability or risk. Do not infer a safe value.

# 3. Requirement selection algorithm

For every canonical global requirement from DPF Universal Requirement Applicability Matrix:

1. Read the requirement, domain, global applicability, rationale, conditional trigger, priority, owner role, evidence expectation, review trigger and source version.
1. Evaluate the actual product profile against the trigger.
1. MANDATORY: always inherit; never omit or downgrade.
1. CONDITIONAL: include as applicable when the trigger is met; otherwise record NOT APPLICABLE for that product with a specific rationale and supporting context. The global source remains CONDITIONAL.
1. RECOMMENDED: include as a recommendation unless a reasoned product-specific decision excludes it.
1. OPTIONAL: include only when useful or requested; it must not create a mandatory compliance gap.
1. NOT APPLICABLE: carry the rationale and traceability; never use it to conceal an unmet mandatory requirement.
1. Add product-specific requirements from product type, jurisdiction, data, business model, technology, AI/agent use, customer journey, operational risk and lifecycle stage.
1. Detect duplicates and conflicts; preserve source IDs and record the resolution.
1. Assign product-specific owner, priority, acceptance criteria, dependencies, test method, evidence type and review trigger.
1. Keep applicability, approval, execution and verification as separate fields.
1. Save a generation run ID, timestamp, source baseline and profile snapshot.
# 4. Mandatory safeguards

- No mandatory global requirement may be removed, hidden or downgraded.
- A product-specific exception to a mandatory requirement requires explicit CEO decision, documented scope, rationale, risk acceptance and expiry/review date.
- The generator cannot approve spending, contracts, production changes, legal positions or permission escalation.
- The generator cannot mark a task implemented, tested or verified.
- Missing context triggers UNKNOWN / investigation, not optimistic assumption.
- The generator cannot give agents new permissions.
- Re-generation must preserve prior checklist snapshots and history; do not overwrite previous generated editions.
- Changes in product profile or global baseline trigger impact analysis and a new version.
- Source version must be retained on every generated item.
# 5. Output structure

For each product, create:

- Product profile snapshot.
- Checklist generation run record.
- Product-specific checklist with global requirement ID, title, source version, applicability, rationale, conditional trigger, approval state, execution state, verification state, priority, owner, acceptance criteria, dependencies, evidence, reviewer and review trigger.
- Added product-specific requirements.
- Explicit unknowns and investigation tasks.
- Summary by applicability class and by execution/verification state.
- Lifecycle-stage views and prioritized remediation plan.
- CEO decision requests and reserved gates.
# 6. Storage model

Operational output register:
DPF Product-Specific Checklist Register — Notion database.

Current data source:


Global source register:
DPF Universal Requirement Applicability Matrix — Global Requirement Register.

Current global source:


The current output register stores the global requirement ID and name as text for traceability. A native database relation can be added later after the connector's relation schema support is validated. Do not claim relational integrity before that work is completed.

# 7. Generation states

- PROFILE_INCOMPLETE
- READY_FOR_GENERATION
- GENERATION_IN_PROGRESS
- GENERATED_DRAFT
- AWAITING_PRODUCT_OWNER_REVIEW
- AWAITING_CEO_GATE (only for reserved decisions)
- APPROVED_FOR_EXECUTION
- SUPERSEDED (historical snapshot retained)
# 8. Re-generation triggers

- Global checklist version changes.
- Product scope, features or target user changes.
- New country, market or legal jurisdiction.
- New data category, data flow or sensitivity.
- New AI model, agent, tool, permission or autonomy level.
- New integration, infrastructure or vendor dependency.
- Lifecycle transition or material risk change.
- Security incident, production incident or QA finding.
- Cost, scale or business-model change.
# 9. Implementation boundary

This specification and the Notion output register are created. This does not prove a live event-driven automation, API workflow, scheduled job or production engine exists. Until such automation is implemented and tested, generation is a controlled assisted workflow using this specification and the register.

# 10. Acceptance tests

- Mandatory inheritance: all global MANDATORY requirements appear in every product checklist.
- Conditional positive: a matching trigger includes the requirement.
- Conditional negative: absent trigger results in a product-specific N/A rationale, not silent deletion.
- Recommended: appears as recommendation and does not inflate mandatory compliance.
- Optional: does not create a mandatory gap.
- Unknown profile: no unsupported inference; records UNKNOWN.
- Product-specific addition: new requirement includes owner, criterion, priority and evidence.
- Version lineage: each item preserves source baseline and generation run.
- Re-generation: creates a new snapshot and preserves old one.
- Permissions: no permission escalation or reserved action is performed.
- Status integrity: no automatic completion or QA pass.
- Duplicate detection: duplicate source records are excluded from canonical generation and flagged for remediation.
# 11. Current implementation state

- Global source register: populated with 92 intended checklist requirements; initial interrupted batch created duplicate records that are flagged NONCANONICAL for exclusion. A query allowance limit currently prevents a final SQL reconciliation in this session.
- Product-specific output register: database created.
- Generator specification: documented here.
- Automated generation runtime: NOT IMPLEMENTED / NOT VERIFIED.
- Product-specific checklists for the live portfolio: NOT YET GENERATED.
- Independent QA: APPROVED TO EXECUTE; not yet completed.
# 12. Product profile intake register

The product context is captured in Untitled. Nine initial portfolio/module profile shells were registered with UNKNOWN fields explicitly preserved and Generation Status = Not Started. All nine are marked Incomplete; none is eligible for definitive generation until its authoritative profile is recovered and validated.

The output register remains Untitled.

# 13. Updated execution boundary

150 intended global requirement entries have been created in the source matrix across the initial and supplemental population runs. Duplicate rows from the interrupted first write are flagged NONCANONICAL and the synthetic matrix test record is flagged QA_ONLY. A final database-wide count and uniqueness reconciliation is pending because the Notion Query Data Source allowance was exhausted. No claim of complete reconciliation or full automated generation is made.


# Cross-Module Contracts & Handoff Matrix v1.0

**Status:** DOCUMENTED DESIGN BASELINE — SCHEMAS AND RUNTIME VALIDATION PENDING

## Principles
1. Modules communicate through documented, versioned APIs, events, or explicit user-mediated handoffs.
2. Each module remains authoritative for its own domain records and business rules.
3. A request, recommendation, event, or successful API response does not grant approval for a reserved action.
4. The Central Orchestrator coordinates cross-module execution only after authorization and scope checks. Jarvis cannot bypass it.
5. Every contract defines producer, consumer, purpose, payload classification, authorization, idempotency, failure behavior, audit evidence, compatibility, and owner.
6. No direct database coupling or shared database is assumed. No Neon connection is authorized.
7. Missing identity, invalid scope, denied permission, expired approval, or incompatible schema must fail closed.

> **Current authority and handoff rule (2026-12-05):** AIO Hub retains institutional authority for mandates, policies, approvals, control boundaries and traceability. M01 maintains the functional catalog and coordination metadata. AG-ORCH may prepare scoped logical work requests and handoff plans; it is not a verified native dispatcher or runtime. Until OpenBot P0.2 is cleared and dispatch behavior is verified, dispatch remains manual/supervised. M04 / an authorized operator owns operational execution and its records. Paperclip is the CEO-approved strategic selection for the operational control plane / dispatcher role when formally designated; it is not yet technically homologated or activated. Dispatch remains manual/supervised until the applicable gates are completed and separately authorized. Jarvis is approved corporate assistance; it may prepare, analyze, recommend and route requests, but does not approve reserved decisions or autonomously dispatch/execute. No request, event or successful API response grants permission by itself.


## Handoff matrix

| Producer → Consumer | Purpose | Minimum handoff | Gate |
|---|---|---|---|
| Innovation & Research → Decision Intelligence | Opportunity/research dossier | sources, confidence, date, assumptions, risks | Provenance; no automatic decision |
| Decision Intelligence → Business & Portfolio | Decision package | options, value, risk, dependencies, recommendation | CEO approval for reserved decisions |
| Business & Portfolio → Financial & Resource Intelligence | Resource analysis | initiative ID, allocation proposal, horizon, assumptions | Analysis only; no commitment |
| Financial & Resource Intelligence → Business & Portfolio | Financial assessment | estimates, scenarios, constraints, confidence | Advisory; budget requires approval |
| Growth & Market Intelligence → Product Factory | Product/market brief | segment, problem, evidence, positioning, channel assumptions | No automatic launch or spend |
| Product Factory → Product Lifecycle & Quality | Product candidate | product/version, scope, dependencies, provenance, limitations | Quality acceptance gate |
| Product Lifecycle & Quality → Digital Ops | Operational release package | accepted version, tests, runbook, rollback, owner, environment | Separate deployment authorization |
| Digital Ops → AIO Hub | Operational status/result | workflow ID, state, timestamps, evidence, escalation | Hub displays; Digital Ops owns record |
| AIO Hub → Digital Ops | Operational request | requester, target, action, scope, approval ref, expiry, idempotency | Orchestrator and policy authorization |
| Agent Ecosystem → Security & Risk | Agent review request | agent ID, owner, capabilities, tools, data scope | Registration grants no permission |
| Security & Risk → Agent Ecosystem | Control assessment | findings, controls, disposition, review date | Assessment is not runtime enforcement |
| Integration & Tool Center → Security & Risk | Connector review | provider, scopes, data flows, secret handling | Explicit authorization |
| Security & Risk → Integration & Tool Center | Connector control decision | approved scopes, restrictions, evidence, expiry | No connection before authorization |
| Second Brain → Decision Intelligence | Knowledge retrieval | query context, source IDs, filtered excerpts, provenance | Permissions enforced; no source mutation |
| Customer & Partner Experience → Domain modules | Request routing | subject ID, request type, consent context, correlation ID | Minimum data; domain owns transaction |

## Logical message envelope (not an implemented schema)
Each request/event should define: contract ID/version, message ID, producer/consumer module, timestamp, correlation/causation IDs, actor identity/type, tenant/workspace scope where applicable, purpose, data classification, payload, authorization/approval reference, idempotency key for side-effecting commands, expiry/deadline, and evidence references.

## Message semantics
- **Command:** requests an action; requires authentication, authorization, scope validation, idempotency, and approval checks.
- **Event:** announces a fact already occurred; it is not permission for another action.
- **Query:** requests information; source permissions and minimization apply.
- **Decision record:** records an authorized decision; recommendation is not approval.

## Failure behavior
Reject or quarantine unknown versions, invalid producer identity, missing authorization, expired approval, unauthorized data class, conflicting duplicate command keys, or invalid ownership. Retries must not duplicate side effects. Failures require traceable errors and escalation.

## Activation gates
Require accountable module owner, approved schema, compatibility policy, data classification, authorization mapping, positive/negative tests, idempotency/retry tests, audit/observability evidence, security review where relevant, and explicit activation approval.

**Result:** conceptual handoffs documented; concrete schemas, APIs/events, tests, and runtime enforcement NOT IMPLEMENTED / NOT VERIFIED.

## Current-precedence qualification — INT-ARCH-05 — 2026-12-06

The initial Principle 4 and handoff-matrix gate wording that assigns cross-module execution coordination or dispatch to a “Central Orchestrator” records a conceptual/proposed target-state model. It is not evidence of an implemented or active dispatcher and must not be read as a current operational capability.

Current precedence is: AIO Hub is the institutional authority for mandates, policies, contracts, approvals, controls, and traceability; M01 maintains the Functional Catalog and Module Coordination; AG-ORCH provides logical coordination and prepares scoped handoffs only; M04 Digital Ops / authorized operators execute approved operational work and own execution records. No native dispatcher, scheduler, worker, or runtime is verified. Dispatch remains manual/supervised. Paperclip is strategically selected and approved, but technical homologation and activation remain HOLD / NOT COMPLETED.

Accordingly, the “Orchestrator and policy authorization” entry in the handoff matrix describes a proposed target-state gate, not an active dispatch service. Until a future implementation is separately homologated, tested, verified, and explicitly authorized, any operational handoff requires the applicable approval evidence and manual/supervised dispatch by an authorized operator.

This qualification is append-only. It preserves the original design baseline and does not implement schemas, APIs, events, runtime behavior, permissions, integrations, or deployment.

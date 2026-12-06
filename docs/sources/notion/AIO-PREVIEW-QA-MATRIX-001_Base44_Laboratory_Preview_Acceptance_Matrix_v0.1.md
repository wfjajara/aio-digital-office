# AIO-PREVIEW-QA-MATRIX-001 — Base44 Laboratory Preview Acceptance Matrix — v0.1

**Record ID:** AIO-PREVIEW-QA-MATRIX-001
**Version:** v0.1 — laboratory test specification
**Related checkpoint:** AIO-LAB-CHECKPOINT-001
**Target artifact:** AIO Digital Office — Premium Prototype
**App ID:** `6aed1a8ffd540df7ba6d60b2`
**Target commit:** `d046bef5d589c8c497f1b6d08993dd64e3d16712`
**State:** TEST SPECIFIED; EXECUTION BLOCKED BY BASE44 MONTHLY MESSAGE PAYWALL.

## 1. Purpose and rules

This matrix decomposes the previous over-broad test into small, independent laboratory scenarios. It tests only the current preview. It does not authorize production deployment, external integration, commercial activation, tenant provisioning, payment, or changes to app security settings.

Use only demonstration data. Do not create, update, or delete business records. Do not treat demo KPIs as real telemetry. Record screenshots or test-run readbacks only when available. A click without a confirmed rendered page is NOT VERIFIED.

## 2. Route inventory — 14 official modules

All 14 module entries were confirmed in `src/data/modules.js`. The detail route is `/modulos/:slug`.

### Route acceptance criteria — each module

- Direct URL `/modulos/<slug>` resolves to the correct module, not PageNotFound.
- Visible title matches the official module name.
- Visible ordinal matches `NN de 14`.
- Sidebar marks the corresponding module as active.
- Page shows the demonstration-data label.
- Previous/next navigation is correct where applicable; M01 has no previous module and M14 has no next module.
- No route displays another module's title or data.
- Capture exact result and evidence for each of the 14 routes independently.
## 3. ANOA — four pillar scenarios

Base route: `/anoa`. Detail route: `/anoa/:area`.

Additional ANOA acceptance:

- `/anoa` displays the four areas and the “not module 15” positioning.
- Each detail page returns to `/anoa`.
- The page states that external tenants are not provisioned, model integrations are not connected, billing/real cost measurement is inactive, and no operation is activated.
- No real model/provider request is made.
## 4. JARVIS Corporate — scripted demo scenario

**Scenario ID:** JARVIS-DEMO-01

Steps:

1. Open JARVIS Corporate from the dashboard.
1. Confirm the opening message identifies the environment as a demonstration.
1. Send the exact message: `Leitura executiva do dia`.
1. Confirm a response appears in the conversation.
1. Confirm the response is one of the local scripted replies and that the interface displays the disclaimer that no AI is connected and no real operation is executed.
1. Close the dock and confirm the dashboard remains available.
Acceptance:

- Dock opens and closes.
- Input accepts text and submit action adds user and assistant messages.
- Response is generated locally by `jarvisRespond` in `src/data/jarvis.js`.
- No external LLM call is expected or permitted in this test.
- Do not report this as live AI or a connected agent.
## 5. Authentication and session boundary

**Scenario ID:** AUTH-LAB-01

Read-only source metadata currently shows custom auth enrolled, username/password login enabled, and MFA policy `off`. All five main product routes were discovered with `requires_auth=false`; public settings read as `public_without_login`.

Test only what the current preview exposes:

- Login page renders.
- Register, forgot-password, and reset-password pages render without changing account settings.
- Do not create a permanent user, change MFA policy, configure SSO, or alter auth methods.
- Record whether protected routes are actually protected; do not infer security from the existence of login/MFA pages.
- If the flow requires account creation, external email, or settings change, stop and record BLOCKED rather than proceeding.
## 6. Suggested small-run decomposition

The previous unauthenticated test tried to cover 14 module pages, four ANOA areas, and JARVIS in one run and exhausted its step budget. Use this decomposition when the free test-agent allowance is available:

1. ROUTE-SMOKE-A — M01–M05.
1. ROUTE-SMOKE-B — M06–M10.
1. ROUTE-SMOKE-C — M11–M14.
1. ANOA-PILLARS — four separate pillar routes.
1. JARVIS-DEMO-01 — open, send, response, close.
1. AUTH-LAB-01 — login/session pages and protection boundary, without permanent account creation.
Run one test at a time. Capture run ID, app commit, route, role, start/end time, status, credits charged, goal result, report issues, and exact evidence. If a run is blocked by paywall or out-of-credits, record BLOCKED and do not retry through paid options.

## 7. Execution state

Prior unauthenticated run `6aed1fc81d8cd6abbfe251a5` remains FAILED / GOAL_NOT_ACCOMPLISHED and must not be promoted to PASS. It was incomplete and charged 2.3 credits. Authenticated test flow `6aed2070d1b8e556bf2f54a3` remains registered but unrun. A subsequent run request was rejected before creation by the monthly message paywall.

## 8. Release and cost guard

- No upgrade, credit top-up, paid plan, or paid tool.
- No code changes or checkpoint creation.
- No merge, deployment, public release, or production operation.
- No external integration, real tenant, billing, or model connection.
- Resume interactive tests only when the free test-agent path is actually available; recheck workspace credits and the builder message limit separately.
**Completion definition:** This matrix is a test specification only. It does not claim any route, page, authentication flow, or JARVIS interaction is TESTED or VERIFIED.


# Ecosystem Portal — Master Architecture & Foundation Specification v0.1 — Working Draft

**Document ID:** ECO-PORTAL-SPEC-001
**Version:** 0.1 — WORKING DRAFT
**Date:** 2026-10-31
**Status:** CEO APPROVED TO SPECIFY; NOT YET TECHNICALLY RATIFIED
**Parent:** AIO Digital Office & Hub — Separation, Restructuring & Operationalization Master Plan v1.0 — 2026-10-31
**Architecture draft:** AIO-DO-HUB-ADR-002 — Ecosystem Portal, Office and Hub Domain Separation v0.1 — Draft for Technical Review

# 1. Product purpose

Ecosystem Portal is the unified entry point and navigation layer for the ecosystem. It provides one central user identity/login experience and presents authorized applications without merging their domains, data, ownership, authorization rules or lifecycles.

Initial applications:

- AIO Digital Office — organizational/business environment.
- Hub — shared technical platform and Hub Console for users with technical privileges.
The Portal is not a third operational backend and does not become the canonical store for Office or Hub business/execution records.

# 2. Approved identity and authentication capabilities

The CEO approved the following functional requirements:

1. Identity Core — central user identity and account lifecycle.
1. Single login (SSO experience) — one central sign-in through the Portal.
1. Authentication — secure identity validation.
1. MFA — multifactor authentication.
1. Access recovery — secure account recovery and credential reset.
1. Session management — issue, refresh, expire, revoke and terminate sessions.
1. Application identity handoff — establish a secure context for Office and Hub.
These are approved functional requirements. Identity provider, protocol, credential store, MFA method/provider, session/token architecture, cloud, region and implementation remain open technical decisions.

# 3. Authentication is not authorization

Mandatory rules:

- Authentication confirms the user identity; it does not grant all application permissions.
- Portal shows only applications for which the user has an entitlement.
- Office independently authorizes each office, company, business unit, project and resource.
- Hub independently authorizes technical console access, service roles, agent operations and privileged controls.
- Direct URL/API access must enforce the same server-side authorization as Portal navigation.
- A shared login or session never implies equal permissions across Office, Hub or different offices.
- Deny by default; missing/ambiguous identity or scope fails closed.
- Privileged actions require stronger controls and explicit approval where policy requires.
# 4. Portal functional modules

## 4.1 Identity Core

- User identity lifecycle and unique subject identifier.
- Account status: invited, pending verification, active, suspended, recovery, locked, deactivated.
- Identity attributes and verified contact channels.
- Authentication factors and recovery methods.
- Account linking policy and duplicate identity handling.
## 4.2 Authentication & MFA

- Central sign-in/sign-out.
- MFA enrollment, challenge, recovery and factor replacement.
- Risk-based step-up authentication for privileged actions, subject to security review.
- Brute-force protection, rate limits and suspicious sign-in handling.
- Secure logout and revocation propagation.
## 4.3 Access Management

- Application entitlements (Portal, Office, Hub and future apps).
- Office/tenant/resource scope grants.
- Technical privileged roles for Hub.
- Role and permission review, grant/deny/revoke, expiry and delegation.
- Separation of duties and approval for privileged access.
- Access history and audit.
## 4.4 Application Registry

- Application ID, name, purpose, owner, domain, route, version, lifecycle and health metadata.
- Access policy reference and required entitlement.
- Environment labels (development/test/pilot/production).
- Dependency and contract references.
- No route is considered available merely because it is registered.
## 4.5 Portal Home & Navigation

- Personalized home.
- AIO Digital Office tile.
- Hub tile only when the user has the required technical entitlement.
- Future authorized application tiles.
- Clear descriptions of each environment and its status.
- Return-to-Portal navigation and selected application context.
- Availability/maintenance status must not be confused with authorization.
## 4.6 Session & Context Management

- Session creation, refresh, timeout and revocation.
- Device/session visibility and logout controls.
- Secure context handoff to Office and Hub.
- Context binds user, application, tenant/office, requested resource, purpose, policy version and trace correlation.
- Prevent session fixation, replay and cross-application token misuse.
- Revoke/expire application sessions when central identity or entitlement is revoked.
## 4.7 Audit & Access Logs

- Sign-in success/failure.
- MFA enrollment/challenge/recovery.
- Session creation/revocation/expiry.
- Application visibility and access attempts.
- Entitlement changes and approval references.
- Privileged access review and security incidents.
- Logs must avoid exposing passwords, secrets, tokens or unnecessary personal data.
## 4.8 Portal Administration

- User/account administration.
- Application registry and navigation configuration.
- Entitlement assignment/revocation.
- Access review and privileged role governance.
- Authentication monitoring and incident response.
- All administrative changes require traceable actor, reason, approval and readback.
# 5. Security, privacy and resilience

- Least privilege and deny-by-default.
- MFA for privileged access; exact assurance level to be defined by Security & Risk.
- Secure recovery resistant to account takeover.
- Short-lived credentials and controlled refresh/revocation, subject to protocol design.
- CSRF/XSS/session protection and secure transport/storage.
- Rate limiting, anomaly detection and audit.
- Privacy minimization, retention and jurisdiction-aware handling.
- Portal failure must not bypass Office/Hub authorization.
- Office/Hub must remain secure if Portal navigation is unavailable; no unauthenticated or cached-authorization bypass.
- No shared secret/token is exposed to the browser beyond what the selected architecture safely requires.
# 6. Application integration requirements

- Separate, versioned identity handoff contract for Portal→Office and Portal→Hub.
- Office and Hub validate issuer, audience, signature, expiry, subject, context and entitlement independently.
- Application authorization must be re-evaluated at the resource/effect boundary.
- Correlation IDs connect Portal access events with Office/Hub audit traces without exposing secrets.
- Entitlement revocation and session termination have defined propagation behavior and maximum delay.
- Future applications must register and implement their own authorization boundary before appearing as accessible.
# 7. Acceptance criteria

1. One central login can authenticate a valid user to the Portal.
1. MFA enrollment and challenge work for required user groups.
1. Recovery flows do not permit account takeover or privilege bypass.
1. A user sees only entitled applications.
1. Office and Hub reject unauthorized direct URL/API requests even if a Portal tile or stale session exists.
1. Office permissions and Hub technical privileges are independent.
1. Office selection and resource scope are explicit and cannot be escalated by client-side context manipulation.
1. Central logout/revocation invalidates applicable sessions according to a defined and tested propagation target.
1. Access, recovery, MFA, session and entitlement changes are auditable.
1. Failure of identity/context validation fails closed.
1. No credential, token or personal data is logged or exposed unnecessarily.
1. New applications can be added through a versioned registry and contract without merging their data domains.
# 8. Dependencies and open decisions

- CTO design review of identity architecture and token/session handling.
- Security & Risk threat model for account recovery, MFA, privileged access, session revocation and application handoff.
- Legal/privacy review for identity data retention and jurisdictions.
- Choose identity provider/protocol only after comparative evaluation and explicit approvals.
- Define user groups, privileged roles, office entitlements and access-review cadence.
- Define service-level objectives for sign-in, revocation and recovery.
- Define test environment and test identities before any integration.
- No paid service, vendor, credentials, provisioning, external integration or production deployment is authorized by this specification.
**State:** WORKING DRAFT CREATED; functional concept approved; technical provider/protocol not selected; CTO/SECURITY review pending; implementation NOT STARTED; tests NOT RUN; verification pending.

# White Label & Multi-Tenant — requisito arquitetural obrigatório (CEO decision 2026-10-31)

**Normative status:** CEO APPROVED — MANDATORY ARCHITECTURAL REQUIREMENT. This capability must be designed into the foundation and contracts; it is not a later optional retrofit.

The platform is intended for internal operation and future commercial licensing/distribution to multiple customer organizations. The provider retains responsibility for and control of the core architecture, shared technology, security standards, supported extension points and platform evolution. Each customer receives an independently administered, tenant-isolated environment and may configure its brand and permitted settings within contracted entitlements and supported product boundaries.

Mandatory cross-cutting requirements:

- Distinguish customer, tenant, brand, office, legal entity, business unit and commercial operation as separate modeled concepts.
- Enforce tenant isolation and server-side authorization across UI, APIs, direct URLs, exports, background jobs, storage, search, caches, queues, analytics, logs, backups and support tools.
- Support customer-scoped administration, roles, offices and permitted organizational records without granting provider-only or cross-tenant access.
- Support controlled brand identity, themes, colors, typography, images, components and verified custom domains without changing core business logic, security notices or authorization.
- Enforce contracted module/feature entitlements and license rights server-side, with auditable effective dates and reconciliation.
- Provide versioned contracts, compatibility checks, controlled upgrades, staged rollout and recovery/rollback evidence.
- Define customer data provenance, export, retention, deletion, portability, closure and exit processes.
- Separate customer-facing administration from provider Platform Administration and from Hub technical administration.
- Treat subscription, billing, payments and commercial terms as separate controlled domains requiring CFO/legal approval and explicit authorization for financial side effects.
- Maintain traceability for tenant lifecycle, brand/domain configuration, entitlements, privileged support access, releases and material administrative changes.
The detailed capability specification is maintained in AIO Platform Productization & White Label Architecture v0.1.

**Boundary:** This requirement authorizes architectural design, detailed specification, backlog decomposition and gated implementation planning. It does not itself authorize customer contracts, sales launch, pricing, spending, vendors, hiring, credentials, provisioning, external integrations, customer-data processing, deployment or production customer onboarding. CTO, Security & Risk, CFO, COO/Operations, Legal/Privacy and QA reviews remain required.

## Portal-specific responsibilities and requirements

- Resolve the customer/tenant context and select the correct branded entry experience only after trusted identity and tenant membership validation.
- Support customer-specific product name, logo, favicon, approved assets, theme and verified domain at the Portal presentation layer.
- Present only applications and environments for which the authenticated user has valid tenant-scoped entitlements; Portal visibility is not authorization.
- Preserve independent authentication context, Office authorization and Hub technical authorization.
- Prevent host-header/domain confusion, tenant enumeration and cross-tenant session/context leakage.
- Ensure custom domains are ownership-verified, securely routed and revocable.
- Keep Portal as entry/navigation and identity experience, not the canonical store for Office business records, Hub runtime state, subscriptions or customer data.
- Do not merge Office and Hub into one customer-facing operational interface merely because a customer has one sign-in.
## Ecosystem Integration master reference — White Label requirement

The cross-system contract and boundary specification for this mandatory White Label capability is maintained in Ecosystem Integration — Architecture & Contracts Master Specification v0.1. This document and the linked integration master must be reconciled together; neither supersedes the other system's domain ownership.

## Technical reconciliation addendum — White Label requirements

The canonical cross-document allocation and acceptance register is maintained in AIO-WL-TRACE-001 — Four Master Reconciliation & Stage 8 Requirements Traceability v0.1.

**Portal-owned requirements:** WLR-003, WLR-006, WLR-008, WLR-009, WLR-010, WLR-011, WLR-017, WLR-019 and WLR-022.

**Normative boundary:** Portal owns the human identity/authentication entry experience, application registry, authorized navigation and trusted context handoff. Portal may render tenant-specific branding and resolve verified domains, but Portal navigation/tenant selection does not authorize Office or Hub resources. Office and Hub independently validate identity, tenant membership, entitlement and resource authorization.

**Integration constraints:** Tenant/customer/brand/Office/legal entity are distinct; customer domain binding requires proof and secure routing; entitlement UI visibility is not enforcement. Portal is not the source of truth for Office records, Hub runtime state or billing.

## Referência de execução documental — Fases 1–8 / Stage 1 e Stage 8 — 2026-11-24

A especificação Portal integra o pacote **AIO-DO-HUB-DOC-PACK-001**, no Master Plan AIO-DO-HUB-SEP-001. F3/F4/F6/F7/F8 documentam arquitetura, identidade/autenticação, navegação, contexto confiável, contratos, dependências e preparação de entrega. A relação com Stage 1 (Portal Foundation) e Stage 8 (White Label) está mapeada sem confundir suas numerações.

Portal é entrada/navegação e experiência de autenticação; autenticação não equivale a autorização. Portal não é SoR de Office, runtime Hub ou billing. Branding/domínio/tenant requerem verificação e enforcement nos domínios de destino.

**Estado:** DOCUMENTAÇÃO REFERENCIADA; provedor/IdP/domínio, provisionamento, integrações, testes de isolamento e produção não são declarados. Fonte: pacote Fases 1–8 e AIO-WL-TRACE-001.


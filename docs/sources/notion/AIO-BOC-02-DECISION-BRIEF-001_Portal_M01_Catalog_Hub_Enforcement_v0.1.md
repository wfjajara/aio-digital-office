# AIO-BOC-02-DECISION-BRIEF-001 — Portal, M01 Catalog & Hub Enforcement v0.1

**ID:** AIO-BOC-02-DECISION-BRIEF-001
**Version:** 0.1 — Documentary Candidate
**Status:** DRAFT FOR CEO / CTO / SECURITY REVIEW — NOT RATIFIED — NOT IMPLEMENTED
**Source:** AIO-BOUNDARY-DECISION-REGISTER-001 / BOC-02
**Baseline:** AIO-BOUNDARY-OWNERSHIP-CLOSURE-001 v0.1

## 1. Decision to prepare

Define the boundary between Ecosystem Portal navigation, M01 institutional module/capability catalog, and Hub access enforcement.

**Security principle proposed:** a visible route, menu item, deep link or loaded screen is never, by itself, authorization to access data or execute an action.

This brief does not authorize changes to authentication, MFA, routes, grants, security settings, code or production.

## 2. Problem and risk

Potential responsibilities:

- Portal: navigation and presentation;
- M01: institutional catalog of modules/capabilities;
- Hub Runtime: contextual authorization and enforcement;
- M06: security requirements and assurance;
- M08: technical connector metadata;
- domain modules: protection of their operations and records.
If UI is treated as access control, direct URL/API access may bypass menus. If catalog and enforcement are duplicated, stale or conflicting state may improperly allow or hide operations. A frontend route does not prove an authorized or secure backend.

## 3. Candidate responsibility model

This is a logical proposal, not evidence that current runtime implements these controls.

## 4. Alternatives

**A — Portal presents; M01 catalogs; Hub enforces (candidate recommendation):** Portal consumes catalog metadata; M01 owns functional catalog; Hub Runtime evaluates each protected action; modules retain domain controls and SoRs. Requires versioning, cache/revocation rules and clear contracts.

**B — M01 catalog/API, Portal thin consumer:** M01 exposes discovery API; Portal presents it; Hub Runtime still enforces. Reduces duplicate catalog but makes navigation dependent on M01 API availability/versioning.

**C — Distributed domain catalogs with M01 aggregation:** modules own local metadata; M01 aggregates institutional projection; Portal consumes it; Hub enforces. Requires owner/SoR per attribute, projection rules, conflict resolution and freshness guarantees.

Non-binding recommendation: A or B. Choose C only with evidence of need and a ratified aggregation contract. In every option, enforcement is independent of presentation.

## 5. Conceptual discovery and authorization flow

```plain text
Authenticated user (identity source unresolved under BOC-03)
  -> Ecosystem Portal requests catalog metadata
  -> M01 provides functional catalog/projection
  -> Portal presents navigation for user experience
  -> User requests protected action
  -> Hub Runtime validates identity + tenant + resource + action
     + capability + grant + policy + context
       -> DENY / INDETERMINATE: no execution; record reason
       -> ALLOW: invoke domain module
  -> Domain module validates its boundary and records business result
```

Catalog cache is not authorization cache. Protected operations require valid policy/context and applicable revocation. Failure behavior must be defined by action class; do not assume fail-open.

## 6. Candidate logical SoR map — actual systems UNKNOWN

Do not treat M01 catalog as SoR for identity, tenant, contract, entitlement or grants. Do not name a vendor/system without verifiable inventory.

## 7. Required security test cases — all NOT TESTED

Tests require authorized environment, test identities/fixtures and separate approval. They are not executed in this documentary phase.

## 8. Candidate RACI — no appointments made

R=Responsible, A=Accountable, C=Consulted, I=Informed. Candidate roles only; no appointments made.

## 9. Missing evidence and dependencies

Required: route and endpoint inventory; M01 catalog schema and owner; identity/session and tenant SoRs; grant/entitlement model; policy lifecycle/versioning; server-side enforcement evidence; access audit trail; tenant-isolation tests; cache invalidation and revocation rules; independent QA.

Current status: NOT LOCATED / UNKNOWN, NOT VERIFIED or OPEN. No evidence inferred from this brief.

Dependencies: BOC-01, 03, 05, 06, 18, 19; IF-01/02/03/05/06; TECH-01..06.

## 10. Questions for decision

1. Does CEO/CTO ratify that navigation and route visibility are UX, never authorization?
1. Does M01 own the functional catalog with Portal as consumer, or is there evidence for distributed aggregation?
1. Is Hub Runtime the enforcement authority for protected actions, with contextual checks at module boundaries?
1. Who are the named accountable owners for Portal, M01 catalog, Runtime and M06 policy?
1. What real SoRs exist for identity, tenant, grants, entitlement, policy, enforcement and audit?
1. Which actions require synchronous revalidation, and what is safe behavior during service unavailability?
1. Which negative tests are mandatory before any VERIFIED status?
## 11. Decision fields — intentionally unresolved

- Decision ID:
- Selected alternative: NOT DECIDED
- CEO decision / date / evidence:
- CTO ratification / date / evidence:
- Security review / date / evidence:
- Named Portal owner / mandate:
- Named M01 owner / mandate:
- Named Runtime owner / mandate:
- Named Security owner / mandate:
- SoR inventory / proof:
- Cache/revocation/failure policy:
- Exceptions and conditions:
- Status: OPEN
- Implementation authorization: NOT GRANTED
## 12. Closure criteria

BOC-02 can close only after decision ratification by competent authorities; explicit Portal/catalog/enforcement boundaries; named owners and mandates; proven real SoRs; server-side contextual enforcement for protected operations; execution and independent review of T02-01..12 in an authorized environment; tested cache/revocation/failure behavior; and evidence readback. Approval of this brief does not authorize authentication/MFA, grant, code, integration or deployment changes.

## 13. Preservation

AIO-M01–M14 preserved; no M15. BOC-02 remains CONFLICT / OPEN. BOC-01/03/05/06/18/19 remain open. IF-01..17 remain draft/open. Base44 laboratory remains HOLD. No code, integrations, spending, paid services, deployment or production activity performed. This is a new append-only documentary artifact.

## Adendo de disposição CEO — APPROVE_ALTERNATIVE_A — 2026-11-23

**Decisão institucional recebida:** BOC02-CEO-DEC-001 — APPROVE_ALTERNATIVE_A, vinculada exclusivamente a este brief v0.1.

**Fronteiras funcionais aprovadas:**

- **Ecosystem Portal:** apresentação, menu, rotas e navegação; uma rota visível ou deep link não concede acesso.
- **M01:** Catálogo Funcional e Coordenação de Módulos por mandato CEO-ratificado; publica metadados funcionais e referências de navegação, sem conceder permissão.
- **Hub Platform Runtime:** fronteira lógica técnica para resolução de contexto, policy/enforcement e autorização de ações protegidas; instância, IdP, policy SoR e PEP/PDP reais permanecem UNKNOWN.
- **M06:** requisitos, threat model, avaliação e assurance; não é automaticamente IdP, Policy Engine ou Credential Custodian.
- **M08:** catálogo técnico de ferramentas/conectores e metadados; não concede credenciais/grants.
- **Módulos de domínio:** mantêm autoridade sobre recursos e SoRs próprios.
- **AIO Hub:** capacidade transversal institucional de inteligência, comando, controle e coordenação; não se confunde com M01, Portal, Hub Console ou Runtime.
**O que não foi aprovado:** owners/mandatos individuais; SoRs reais; identity/session provider; tenant/membership registry; grants; policy engine; enforcement em servidor; schemas/interfaces técnicas; cache/revogação/failure policy; T02-01..12; testes; implementação, integração, autenticação/MFA, grants ou deploy.

**Estado de fechamento:** BOC-02 direção institucional APPROVED; brief continua DRAFT / NOT TECHNICALLY RATIFIED; BOC-02 permanece OPEN até ratificação CTO/Architecture, Security independente, owners, SoRs, evidência de enforcement server-side e execução/revisão autorizada de T02-01..12. Implementation authorization NONE.

**Fontes:** Untitled; AIO-BOC-DECISION-RESPONSE-REGISTER-001 — Decision Response Capture v0.1; ARQ-001 — Arquitetura Consolidada do AIO Digital Office — v1.0.

**Estados:** APPROVED — direção institucional; DOCUMENTED — adendo; IMPLEMENTED — somente documentação; TESTED — não executado; VERIFIED — readback pendente; SYNCED — não realizado.


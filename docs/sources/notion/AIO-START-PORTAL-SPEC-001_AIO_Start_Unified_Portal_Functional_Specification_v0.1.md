# AIO-START-PORTAL-SPEC-001 — AIO Start & Unified Portal Functional Specification v0.1

**Document ID:** AIO-START-PORTAL-SPEC-001
**Status:** DRAFT FOR CEO / TECHNICAL REVIEW
**Phase:** Laboratory — documentation and acceptance design
**Date:** 2026-11-05

## 1. Purpose

Define the unified entry experience and portal structure for AIO Digital Office, connecting AIO Start, CEO Global Dashboard, Office Dashboard, Hub Console, the official 14-module architecture, ANOA, JARVIS Corporate, and a Central Project Workspace.

This is a functional/documentary specification. It does not assert that these capabilities are implemented, tested, or operational.

## 2. Governing product principle

> The user does not need to understand AIO to start using AIO. AIO must understand what the user wants to build and guide the user through the appropriate path.

AIO Start is a transversal experience and coordination layer. It is **not a fifteenth module** and does not change the ownership or boundaries of AIO-M01 through AIO-M14.

## 3. Product and architectural boundaries

- AIO Digital Office is the integrated product and executive/business environment.
- The portal is the unified access and navigation experience.
- AIO Start is the guided intake and project-initiation experience.
- CEO Global Dashboard presents portfolio/ecosystem-level decision context.
- Office Dashboard presents business, initiative, project, and organizational work context.
- Hub Console presents technical policy, orchestration, workflow, execution, and trace context.
- The 14 modules remain integrated capabilities, not 14 independent applications.
- ANOA remains a transversal AI Observability, AI Operations, AI Evaluation, and AI Governance capability/platform; its four pillars do not become new AIO modules.
- JARVIS Corporate remains an assistant experience, with its actual runtime capability clearly disclosed. The current Base44 prototype uses scripted local responses; it must not be represented as a live LLM connection.
- Central Project Workspace is the user's work surface for initiative/project status, deliverables, evidence, dependencies, approvals, and next actions.
## 4. Target information architecture

1. Ecosystem Portal / sign-in and authorized application entry.
1. CEO Global Dashboard.
1. AIO Digital Office Workspace:
- AIO Start
- Office Dashboard
- Central Project Workspace
- 14 module capability surfaces
- ANOA
- JARVIS Corporate
1. Hub Console:
- policy decisions
- execution requests and approvals
- workflow state and results
- execution traces and technical evidence
Navigation and visibility must respect identity, tenant context, role, entitlement, and technical policy. A visible navigation item is not proof of authorization.

## 5. AIO Start — functional capabilities

### 5.1 Unified intake

Primary prompt: **“O que vamos construir hoje?”**

Supported entry intents:

- Tenho uma ideia.
- Quero criar um produto.
- Quero construir um negócio.
- Quero iniciar um serviço ou operação.
- Quero continuar um projeto.
- Quero pesquisar ou validar uma oportunidade.
- Descrever livremente.
The system must accept natural-language input and must not require the user to select an AIO module.

### 5.2 Idea Engine

Capture the user's original description and preserve it as source material. Produce a structured interpretation with:

- problem/opportunity;
- intended audience;
- desired outcome;
- proposed value;
- assumptions and unknowns;
- constraints and dependencies;
- evidence supplied by the user.
The interpretation must remain distinguishable from the original user statement.

### 5.3 Business / Product Classification

Classify the initiative as one or more of:

- business;
- product;
- service;
- platform;
- ecosystem;
- project;
- research/validation initiative;
- operational improvement.
Rules:

- A business may contain multiple products and services.
- A product may exist independently or belong to a business.
- A project is work performed to create or change something; it is not automatically a business or product.
- An initiative is the intake/coordination unit and may lead to one or more projects.
- Classification confidence and unresolved ambiguity must be visible; uncertain classification must be marked for user confirmation.
### 5.4 Unified Blueprint

Generate a proposed blueprint containing:

- objective and success outcome;
- problem, audience, and value proposition;
- business/product/service model where applicable;
- scope and non-scope;
- functional capabilities;
- required resources and skills;
- risks, assumptions, and dependencies;
- milestones and deliverables;
- evidence and validation plan;
- candidate module involvement;
- decisions requiring CEO approval.
Blueprint is a proposal until explicitly approved. Approval of a blueprint does not authorize spending, contracts, external integrations, production deployment, or commercial activation.

### 5.5 Project Orchestrator

Map approved work to the relevant modules and responsible capability owners. The user should not need to choose modules manually.

Orchestration must:

- preserve module boundaries and declared ownership;
- expose dependencies and blockers;
- separate business approval from technical policy authorization;
- create proposed tasks and execution requests with traceable IDs;
- require human approval for reserved decisions and high-impact actions;
- never treat missing/unknown state as consent;
- avoid duplicate work and preserve prior evidence.
### 5.6 Central Project Workspace

Display, at minimum:

- initiative/project identity and classification;
- current phase and status;
- approved blueprint version;
- deliverables and their evidence;
- tasks, owner/responsible role, dependencies, and blockers;
- decisions and approvals;
- technical execution state where applicable;
- next immediate action;
- completion criteria;
- executable command when a command is appropriate.
Use explicit lifecycle states: PROPOSED, PENDING_APPROVAL, APPROVED, IMPLEMENTED, TESTED, VERIFIED, BLOCKED, RETURNED_FOR_REVISION, and CLOSED. Do not collapse these states into a generic “done”.

## 6. Dashboard responsibilities

### 6.1 CEO Global Dashboard

Purpose: strategic control and reserved decision-making across the ecosystem.

Candidate content:

- portfolio and venture overview;
- strategic priorities and major initiatives;
- decisions awaiting CEO;
- material risks and exceptions;
- resource and financial summaries, with provenance and freshness;
- ecosystem maturity with evidence-based scoring;
- cross-project dependencies and critical blockers;
- approvals and decision history.
The dashboard must distinguish sourced facts, calculated indicators, estimates, and demo data. No synthetic KPI may be presented as a live business fact.

### 6.2 Office Dashboard

Purpose: day-to-day business and organizational oversight.

Candidate content:

- active initiatives and projects;
- deliverables and milestones;
- team/agent work queues;
- business process status;
- customer/partner work only when appropriately authorized and legally/commercially enabled;
- quality and acceptance status;
- open decisions and escalations;
- evidence and next actions.
### 6.3 Hub Console

Purpose: technical governance and execution visibility.

Candidate content:

- policy decisions: ALLOW / DENY / INDETERMINATE;
- execution requests and their approval prerequisites;
- workflow state and technical results;
- execution traces/correlation IDs;
- capability grants and scope;
- technical limits, isolation, and security events;
- retries and reconciliation state.
Hub must not approve strategy, budgets, contracts, or CEO-reserved business decisions. A business approval is not, by itself, a technical execution authorization.

## 7. Reconciliation with the official 14 modules

This mapping is a functional allocation proposal for the portal experience. It does not ratify technical contracts, modify module specifications, or resolve existing architecture conflicts.

## 8. Cross-cutting experiences

### 8.1 ANOA

ANOA is presented as one integrated capability with four pillars:

1. AI Observability
1. AI Operations
1. AI Evaluation
1. AI Governance
Acceptance must verify that each pillar renders and that navigation between them preserves the ANOA context. The current prototype's local/demo data must be labeled as such. Live telemetry, model integrations, tenant operations, billing, and customer-facing commercial functions remain outside this phase unless separately authorized.

### 8.2 JARVIS Corporate

The portal may expose JARVIS as an assistant entry point. In the current prototype, JARVIS is scripted/local. Acceptance must verify the dock opens, accepts a message, and displays its scripted response, while the UI clearly avoids claiming live model connectivity. Live model integration is a separate future gate.

## 9. Core user journeys

### Journey A — Start a new idea

1. User opens AIO Start.
1. User describes the idea in natural language.
1. Idea Engine preserves the original and creates a structured interpretation.
1. Classification is proposed with uncertainty visible.
1. Unified Blueprint is generated.
1. User reviews and approves or returns it for revision.
1. Orchestrator proposes tasks and module routing.
1. Central Project Workspace displays the initiative, dependencies, evidence, and next action.
### Journey B — Create a product

1. User selects or describes product intent.
1. System distinguishes product from business and project.
1. Blueprint identifies product capabilities, audience, packaging, risks, and validation.
1. M05 and other relevant modules are proposed based on need.
1. UPRDF-specific P0/ADR gates remain visible and unresolved where applicable.
1. No commercial distribution or production deployment occurs from blueprint approval alone.
### Journey C — Continue an existing project

1. User selects an existing project.
1. System retrieves its latest approved state and evidence.
1. It preserves unresolved decisions and blockers.
1. It identifies the next authorized action.
1. It proposes or executes only actions inside the current authorization boundary.
1. Workspace records the result and readback evidence.
### Journey D — Executive oversight

1. CEO opens Global Dashboard.
1. Dashboard presents cross-portfolio status and reserved decisions.
1. Selecting a project opens its workspace.
1. Selecting a technical execution item opens Hub Console evidence.
1. Business approval and technical authorization remain separately visible.
## 10. Functional acceptance criteria

All criteria below begin as **NOT TESTED**. Source-code presence or a visual preview alone does not constitute acceptance.

### Acceptance result vocabulary

- NOT TESTED — no execution evidence.
- PASS — criterion met with recorded evidence.
- FAIL — criterion executed and not met.
- BLOCKED — execution prevented by an identified dependency or platform restriction.
- NOT APPLICABLE — reason documented and approved for that test cycle.
A failed or incomplete test must not be upgraded to PASS. A preview render does not prove route coverage, authenticated behavior, data integrity, or runtime integration.

## 11. Laboratory implementation sequence

1. **Phase L1 — Specification and traceability:** this document, route map, module crosswalk, acceptance criteria.
1. **Phase L2 — Portal shell and navigation:** unify entry points and navigation in a controlled prototype.
1. **Phase L3 — AIO Start interaction prototype:** intake, classification, blueprint preview, explicit approval state.
1. **Phase L4 — Workspace prototype:** project status, evidence, dependencies, decisions, and next action.
1. **Phase L5 — Dashboard reconciliation:** CEO, Office, and Hub views with correct data ownership and provenance.
1. **Phase L6 — QA execution:** 14 module routes, ANOA four pillars, JARVIS, authentication boundaries, and AIO Start journeys.
Each phase requires its own evidence and exit criteria. This sequence is a proposed laboratory plan, not a declaration that implementation is authorized under every platform condition.

## 12. Current constraints and preserved state

- Preserve the existing Base44 prototype and its current source checkpoint.
- Base44 currently reports a monthly message-limit paywall. No code edits or test-agent retries while that gate persists.
- No paid credits, subscription upgrades, paid services, or trials.
- No production deployment or commercial activation.
- No new external integrations or external configuration.
- No change to authentication, MFA, routes, or app data without a separate scoped authorization.
- Existing Base44 source inspection confirmed 14 module slugs, route patterns, four ANOA pillar slugs, and a scripted/local JARVIS implementation. These are source-inspection findings, not complete runtime acceptance.
- Prior unauthenticated test run was failed/incomplete; authenticated run was not executed. Neither is accepted as PASS.
- The nominal unused monthly credit balance does not override the separate message-limit paywall.
- No new code changes, credits, or external side effects are part of this specification.
## 13. Open decisions and dependencies

Preserve, do not silently resolve:

- CEO-02 remains RETURN_FOR_REVISION; legal/commercial review deferred for the laboratory.
- CEO-03 through CEO-10 remain undecided unless separately ratified.
- TECH-01 through TECH-12 remain pending technical ratification.
- LEG-01 through LEG-06 remain deferred/pending.
- IF-RECON-01 through IF-RECON-14 remain OPEN/PROPOSED.
- UPRDF FIND-UPRDF-001 through FIND-UPRDF-008 remain OPEN.
- UPRDF ADR-001 through ADR-010 remain OPEN.
- The distinction between institutional AIO-M01 and shared Hub Platform Runtime remains a proposal requiring ratification.
- Licensing, billing, tenant lifecycle, customer rights, commercial distribution, and production routing remain isolated from the laboratory prototype.
- Current Notion integration readback may confirm page content while native verification remains unverified; do not claim cryptographic or workspace-native verification.
## 14. Source and traceability references

- AIO architecture baseline ARQ-001 v1.0: ARQ-001 — Arquitetura Consolidada do AIO Digital Office — v1.0
- AIO 14-module maturity audit: AIO DIGITAL OFFICE — 14-Module Maturity Audit 002 — 2026-11-04
- Global interface reconciliation AIO-IF-RECON-001: AIO-IF-RECON-001 — Global Interface Contract Reconciliation — v0.1 Draft
- CEO authority matrix AIO-AUTH-MATRIX-001: AIO-AUTH-MATRIX-001 — Authority Decision Matrix — v0.1 Draft
- CEO authority review AIO-AUTH-REVIEW-001: AIO-AUTH-REVIEW-001 — Ratification Readiness Review — v0.1 Draft
- Laboratory checkpoint AIO-LAB-CHECKPOINT-001: AIO-LAB-CHECKPOINT-001 — Current Laboratory State & Preview QA Readiness — v0.1
- Preview acceptance matrix AIO-PREVIEW-QA-MATRIX-001: AIO-PREVIEW-QA-MATRIX-001 — Base44 Laboratory Preview Acceptance Matrix — v0.1
- CEO-02 laboratory authorization record: AIO-CEO-DECISION-LOG-002 — CEO-02 & Laboratory Phase Authorization — v0.1
## 15. Immediate next action

**Action:** retain this specification as a reviewable laboratory baseline; when the Base44 message-limit gate is no longer active, begin with a small, non-production portal-shell validation and execute acceptance tests in evidence-bearing batches.

**Responsible:** AI technical/product lead prepares and executes within the authorized laboratory boundary; CEO retains reserved approvals.

**Completion criteria:** specification readback; all acceptance criteria assigned an initial NOT TESTED state; open decisions preserved; no code, credits, integrations, commercial activation, or deployment changed.

**Executable command:**

```plain text
/aio continue-laboratory
--next-phase portal-shell-validation-when-platform-unblocked
--use AIO-START-PORTAL-SPEC-001-v0.1
--preserve-14-module-boundaries
--run-acceptance-tests-in-evidence-batches
--require-readback-and-test-records
--preserve-open-decisions
--no-paid-services
--no-commercial-activation
--no-production-deployment
--no-unapproved-external-side-effects
--evidence-first
```

---

## 16. Deliberação do CEO — aprovação e autorização do AIO Start

**Data da deliberação:** 2026-11-07
**Autoridade:** CEO — manifestação expressa nesta conversa
**Registro:** decisão append-only; preserva as seções e versões anteriores.

### 16.1. Decisão

O CEO declarou expressamente que deseja o AIO Start como parte central da experiência AIO e que o considera **APROVADO E AUTORIZADO**.

**Decisão registrada:**

- **AIO Start — APPROVED.**
- **AIO Start — AUTHORIZED FOR CONTROLLED LABORATORY IMPLEMENTATION** na próxima atualização do protótipo HTML/Base44.
- AIO Start permanece uma experiência transversal de entrada, compreensão da intenção, estruturação da iniciativa e encaminhamento; não constitui M15 e não altera as fronteiras dos 14 módulos oficiais.
### 16.2. Escopo autorizado

A autorização abrange a implementação laboratorial, no protótipo não produtivo, das capacidades descritas nesta especificação:

1. Entrada unificada com a pergunta “O que vamos construir hoje?” e opções de intenção, inclusive descrição livre.
1. Captura e preservação da declaração original do usuário.
1. Idea Engine para estruturar problema/oportunidade, público, resultado desejado, valor, hipóteses, desconhecidos, restrições, dependências e evidências fornecidas.
1. Classificação proposta da iniciativa (business, product, service, platform, ecosystem, project, research/validation ou operational improvement), com incertezas visíveis e confirmação do usuário quando necessária.
1. Geração de Unified Blueprint com objetivo, escopo, valor, capacidades, recursos, riscos, dependências, marcos, entregáveis, plano de evidências e decisões reservadas ao CEO.
1. Encaminhamento/orquestração propostos para capacidades e módulos pertinentes, preservando fronteiras, dependências, bloqueios e necessidade de aprovações humanas.
1. Central Project Workspace em modo de protótipo, apresentando estado, blueprint, entregáveis, tarefas, responsáveis, dependências, bloqueios, decisões, evidências e próxima ação.
1. Jornada A — iniciar uma nova ideia — conforme seção 9 desta especificação.
1. Critérios AIO-ACC-001 a AIO-ACC-013 como critérios de aceitação do AIO Start e do seu fluxo imediato de workspace/orquestração.
### 16.3. Condições e limites

A autorização é para **protótipo laboratorial controlado**, não para operação real.

- Preservar o protótipo e o histórico existentes; alterações devem ser rastreáveis.
- Usar dados sintéticos/de demonstração durante desenvolvimento e QA, salvo autorização posterior específica.
- Não sobrescrever a declaração original do usuário com interpretações geradas.
- Blueprint gerado permanece PROPOSED até aprovação explícita e vinculada à versão.
- Aprovação de blueprint não autoriza gasto, contrato, compra, crédito pago, integração externa, comunicação com terceiros, ativação comercial ou produção.
- Não conectar serviços externos, LLMs, provedores, contas, dados reais ou integrações nesta autorização.
- Não alterar autenticação, MFA, permissões ou configurações externas.
- Não realizar deploy, publicação pública ou ativação comercial.
- Não usar serviços pagos, upgrades, trials ou créditos pagos. A execução fica condicionada à disponibilidade do caminho laboratorial gratuito já existente; se houver paywall ou custo, interromper e solicitar nova decisão.
- Preservar os 14 módulos oficiais e os limites institucionais entre Portal, AIO Start, Office, Hub Console e runtime.
- ANOA, JARVIS e demais experiências transversais permanecem sujeitas aos seus próprios estados e autorizações; esta decisão não os aprova por associação.
### 16.4. O que esta decisão não aprova

Esta deliberação **não** representa aprovação integral de todo o documento AIO-START-PORTAL-SPEC-001. Permanecem em revisão, salvo decisão expressa separada:

- todos os detalhes dos CEO Global Dashboard, Office Dashboard e Hub Console;
- autenticação, identidade, sessão, MFA, autorização e políticas;
- ratificação de contratos técnicos e interfaces;
- agentes ativos, grants, delegações e execução autônoma;
- integração real com modelos, telemetria, billing ou provedores;
- operação multi-tenant real, clientes, licenciamento e direitos comerciais;
- produção, deploy, publicação, comercialização e operação externa.
A especificação combinada mantém seu estado geral de revisão para esses demais componentes. O estado aprovado aplica-se ao **escopo AIO Start descrito nesta seção 16**.

### 16.5. Estado e próximo passo

**Ação imediata:** incluir o AIO Start no pacote de atualização da próxima versão laboratorial do HTML/Base44, preservando as condições acima.

**Responsável:** agente técnico AIO, dentro do escopo laboratorial autorizado.

**Critério de conclusão:** fluxo AIO Start implementado no protótipo; fonte original preservada; classificação e blueprint distinguíveis de propostas aprovadas; gates humanos visíveis; critérios de aceitação testados com evidências; nenhuma ação externa ou produtiva.

**Comando de referência:**

```plain text
/aio base44-update
--scope aio-start
--use AIO-START-PORTAL-SPEC-001-section-16
--implement-in-controlled-laboratory-prototype
--preserve-original-user-input
--preserve-14-module-boundaries
--require-explicit-blueprint-approval
--prepare-evidence-for-ACC-001-through-ACC-013
--synthetic-demo-data-only
--no-paid-services
--no-external-integrations
--no-real-llm-connection
--no-production-deployment
--no-commercial-activation
--no-neon
--stop-if-platform-paywall-or-cost
```

**Histórico:** esta seção registra a deliberação posterior do CEO e qualifica o status anterior de DRAFT somente para o escopo AIO Start. Não apaga nem reescreve o histórico anterior nem promove os demais componentes do portal a aprovados.

## 17. Protótipo HTML integrado — v0.8.0 — 2026-11-07

**Origem:** solicitação expressa do CEO para gerar uma nova versão HTML do AIO Digital Office destinada a posterior publicação manual no Base44, após o binário v0.7.4 não ter sido localizado.

**Artefato criado nesta sessão:**

- Arquivo: `aio-digital-office-prototype-v0.8.0.html`
- Versão declarada no HTML: `0.8.0`
- Tamanho: `41.403 bytes`
- SHA-256 calculado sobre os bytes do arquivo gerado: `e19090a9c48d0820d368e1c4667bc4912142feaf7aac471514e1c307001ad568`
- Natureza: novo protótipo independente; não é recuperação, cópia ou reconstrução byte a byte do v0.7.4.
### 17.1 Escopo incluído

- Shell responsivo do AIO Digital Office em modo de laboratório.
- Visão geral demonstrativa.
- AIO Start com captura da declaração original, intenções, classificação proposta, blueprint local demonstrativo e encaminhamento sugerido sem dispatch.
- Project Workspace demonstrativo na memória da sessão.
- Diretório dos 14 módulos oficiais, preservando IDs e fronteiras.
- ANOA com quatro pilares, explicitamente marcados como demonstrativos/não conectados.
- JARVIS Corporate com respostas roteirizadas locais, sem LLM.
- Hub Console demonstrativo, sem enforcement ou execução.
- Dados sintéticos e avisos explícitos de ausência de autenticação real, persistência, runtime, integrações e produção.
### 17.2 Limites de implementação

- A estruturação do AIO Start usa regras locais simples; não é geração por IA conectada.
- O workspace não persiste dados após recarregar a página.
- JARVIS não chama LLM, não consulta fontes reais e não executa operações.
- ANOA não recebe telemetria real nem aplica políticas.
- O Hub Console não concede permissões, executa dispatch ou registra traces reais.
- Nenhuma autenticação, conector, conta, credencial, permissão ou serviço externo foi criado ou alterado.
- O arquivo foi gerado para posterior avaliação e publicação manual. Não foi enviado, sincronizado ou implantado no Base44.
- A publicação no Base44 não está autorizada por associação; qualquer operação que altere o app deve ser deliberada separadamente e respeitar o estado atual de erro/paywall já registrado.
### 17.3 Verificações realizadas

Verificações estáticas de fonte confirmaram:

- documento HTML com doctype e idioma pt-BR;
- versão 0.8.0;
- presença do fluxo AIO Start;
- 14 módulos declarados;
- quatro pilares ANOA;
- aviso de JARVIS sem conexão LLM;
- ausência de referências a scripts externos e folhas de estilo externas;
- presença dos IDs essenciais para as interações previstas.
**Não executado:** renderização em navegador, testes de interação reais, acessibilidade prática, integração Base44, build, deploy, publicação ou homologação visual.

### 17.4 Estado

- Artefato HTML v0.8.0: **GENERATED**.
- Verificações estáticas: **PASS** no escopo dos checks listados.
- Browser render: **NOT TESTED**.
- Integração Base44: **NOT TESTED / NOT SYNCED**.
- Publicação: **NOT DEPLOYED**.
- Aprovação da nova versão como baseline oficial: **PENDING CEO REVIEW**.
A nova versão não altera nem apaga o histórico documental do v0.7.4. O v0.7.4 permanece como artefato histórico não recuperado; o v0.8.0 é uma nova criação com hash próprio.

## 14. Internationalization architecture reference — Phase 01

The portal and all of its surfaces must follow the global English-first and native i18n architecture documented in AIO-LANG-STD-001 — English-First Engineering & Localization Standard v1.0, including its Phase 01 blueprint.

For this portal specification, the current CEO-commanded initial locale scope is `en-US` and `pt-BR`; `es-ES`, `fr-FR`, and `de-DE` are future locale candidates, not initial-release requirements. The global language selector must be available on login and all portal/module pages. CEO commands and approvals remain accepted in Brazilian Portuguese. The portal must use canonical English source strings and separate reviewed localization catalogs.

This reference is a documentary requirement only. It does not modify the prototype, authorize code changes, or claim implementation, testing, verification, or synchronization.

## 18. Phase 02 — Site baseline and i18n readiness result

The read-only audit was recorded in AIO-LANG-STD-001 — English-First Engineering & Localization Standard v1.0, section 14.

**Result:** PARTIALLY INSPECTED; implementation readiness NOT ESTABLISHED.

- The connected Base44 app was identified as AIO Digital Office — Premium Prototype. Its current status readback returned `error` with version `e259f3b6dc64d570391b19da61e719cad3e97d00`; it is not READY.
- The Base44 app listing reports `git_remote_source=s3`; no GitHub source link was established.
- `wfjajara/aio-hub` was identified as a separate private Hub architecture/governance repository, not as the verified portal frontend source.
- The current canonical portal source, branch, frontend framework, i18n dependency, complete login/page inventory, and current language strings remain unresolved.
- Direct read-only Base44 file inspection is gated behind the Builder plan. No upgrade or purchase was attempted. The exact HTML v0.8.0 file was not available for byte-level inspection in this phase.
- Historical source-inspection route findings are retained as historical evidence only; they are not upgraded to current verification.
**Status:** DOCUMENTED / APPENDED. No code changes, tests, deployment, external integrations, or synchronization occurred. Phase 02 acceptance remains OPEN pending a free read-only source path and recovery of the exact portal artifact.

## 19. Phase 03 — Canonical portal source recovery result

**Date:** 2026-11-07
**Status:** PARTIAL — canonical frontend source NOT IDENTIFIED.
**Execution mode:** read-only source inspection; append-only documentation; no code/configuration changes, Base44 builder actions, upgrades, trials, deployment, integrations, external sync, or Neon.

### 19.1 Recovery findings

The exact `aio-digital-office-prototype-v0.8.0.html` artifact remains recorded in section 17 as a newly generated standalone HTML prototype:

- Declared version: `0.8.0`.
- Recorded size: **41,403 bytes**.
- Previously calculated SHA-256: `e19090a9c48d0820d368e1c4667bc4912142feaf7aac471514e1c307001ad568`.
The file bytes were not recovered from accessible Project files/Library, Dropbox search/inventory, or GitHub during Phase 03. The historical SHA-256 and size were not independently revalidated in this phase.

### 19.2 Separate GitHub Phase 1 prototype

A separate standalone HTML prototype was recovered from `wfjajara/aio-hub` — branch `feat/unified-portal-modular-workspace-v1`:

- Head commit: `84cd144f660ff3cbc6d17a3ba639c06742a84893`.
- Source: `prototypes/unified-portal/index.html`.
- Size: **22,186 bytes**.
- Git blob SHA-1: `cfd10e7c065bef2a10335da9a44b08ebf50a2628`.
- HTML title: `AIO Digital Office — Unified Portal Prototype v1.0`; document language `pt-BR`.
- Inline HTML/CSS/JavaScript; no framework/package manifest or build configuration found in the inspected branch tree.
This is a separate Phase 1 prototype, not proven to be the v0.8.0 artifact or the source connected to Base44. The feature branch comparison against `main` returned diverged, six commits ahead and one behind; no merge/update was performed.

The branch validation report records static checks, while browser rendering, accessibility, runtime interactions, screenshots, and independent CTO review remained unverified or pending. No Phase 03 runtime tests were run.

### 19.3 Base44 provenance limitation

Current Base44 readback remains `status=error`, version identifier `e259f3b6dc64d570391b19da61e719cad3e97d00`. The app listing reports `git_remote_source=s3`; no GitHub source linkage was established. Direct source inspection requires Builder plan access, so no upgrade or trial was attempted and no content-level comparison was possible.

### 19.4 Conclusion and next action

**Canonical frontend source for the current Base44 portal: NOT IDENTIFIED.**

The latest recorded HTML artifact is v0.8.0, but its bytes remain unavailable for independent verification. The GitHub feature branch contains a distinct recoverable prototype and must remain classified as a candidate artifact, not as the canonical Base44 source.

Next action: recover the exact v0.8.0 file from the originating generated-file attachment or the user's preserved local copy. Then verify bytes, SHA-256, embedded version, and source structure; compare it read-only with the GitHub prototype. Base44 comparison remains blocked until a free read-only source-inspection path exists.

**State:** source inspection and documentary recovery only. No implementation, testing, deployment, external integration, or synchronization occurred. CEO review is required before any implementation or publication phase.

## 20. Follow-up recovery audit — v0.8.0 artifact location (2026-11-07)

**Trigger:** CEO clarified that the assistant generated the v0.8.0 artifact and must own its recovery; the user should not be asked to locate or upload an assistant-generated file.

### Expanded search performed

- Current conversation file inventory: no attached files.
- Full Library HTML inventory: all pages scanned; no file named `aio-digital-office-prototype-v0.8.0.html`, no AIO Digital Office portal HTML matching the recorded artifact, and no matching 41,403-byte HTML artifact.
- Dropbox: exact filename, filename fragment, SHA-256, and broad AIO Digital Office / Unified Portal searches returned no file results.
- Dropbox recent root activity: scanned the first 200 activity events; no matching portal/prototype artifact event appeared.
- GitHub `wfjajara/aio-hub`: recursive trees inspected across all 15 currently listed branches. No branch contains `aio-digital-office-prototype-v0.8.0.html`. Only `feat/unified-portal-modular-workspace-v1` contains the distinct `prototypes/unified-portal/index.html` candidate (22,186 bytes; blob SHA-1 `cfd10e7c065bef2a10335da9a44b08ebf50a2628`).
- Existing Notion section 17 records v0.8.0 filename, 41,403-byte size, and SHA-256 `e19090a9c48d0820d368e1c4667bc4912142feaf7aac471514e1c307001ad568`, but this is metadata/provenance documentation, not the file payload.
### Finding and accountability

**The exact v0.8.0 file is NOT PRESENT in the currently accessible conversation files, Library, Dropbox search results, or any inspected GitHub branch. Its original generated-file attachment/path was not preserved in the accessible record.** The previously recorded SHA-256 cannot be independently verified without the original bytes.

This is a recovery failure in the assistant's artifact handling, not a user action or user omission. Do not ask the CEO to search for or re-upload the file.

### Safe recovery disposition

- Keep the historical v0.8.0 record and its hash unchanged, marked as historically recorded but currently unrecovered.
- Do not mislabel the separate GitHub v1.0 prototype as v0.8.0.
- If a replacement is needed, create a clearly new successor artifact from the recovered GitHub prototype plus the approved portal specification and English-first/i18n standard. Give it a new version and SHA-256; do not claim byte-for-byte recovery or overwrite the historical v0.8.0 record.
- Any publication to Base44 or Básico 44 remains a separate action and is not performed by this recovery audit.
**Phase status:** expanded location audit DOCUMENTED; exact original artifact NOT RECOVERED; no code changes, upload, overwrite, deployment, or external synchronization.

## 21. Requisito de navegação — menus laterais esquerdo e direito

**Origem:** solicitação expressa do CEO nesta conversa, em 2026-11-06.
**Status do requisito:** APPROVED — preferência funcional/visual explicitamente solicitada.
**Status de implementação:** NOT CONFIRMED.
**Status de teste/verificação:** NOT TESTED / NOT VERIFIED.

### 21.1 Comportamento requerido

O portal deve oferecer a mesma estrutura de navegação lateral tanto no lado esquerdo quanto no lado direito:

- O menu deve poder ser expandido e recolhido por um controle de alternância.
- No estado recolhido, devem permanecer visíveis somente os ícones.
- No estado expandido, devem aparecer ícones e nomes/labels.
- A sequência e a hierarquia dos itens devem ser idênticas nos dois lados.
- O usuário deve poder escolher a apresentação à esquerda ou à direita, preservando o mesmo comportamento de abrir/recolher.
- A interação de clicar no controle/ícone de alternância deve abrir ou fechar o menu conforme o estado atual, sem perda de contexto ou dos itens de navegação.
### 21.2 Limites e evidência atual

- O requisito foi solicitado para o protótipo AIO Digital Office no Base44.
- As solicitações anteriores para menu esquerdo, menu direito e alternância foram aceitas pelo Builder como início de processamento, mas não há evidência conclusiva de conclusão do build nem de validação visual/funcional.
- O estado mais recente do widget informa erro de construção. A hipótese de esgotamento de créditos foi levantada pelo CEO, mas a causa exata não foi confirmada pelo retorno disponível.
- Não comprar plano, não contratar serviço, não realizar upgrade e não consumir créditos adicionais fora da autorização já concedida para uso dos créditos existentes.
- Não publicar nem fazer deploy por associação a este requisito.
### 21.3 Critério de aceitação

O requisito somente poderá ser marcado como IMPLEMENTED após readback do Builder/artefato mostrando os dois posicionamentos e o comportamento descrito. Marcar como TESTED e VERIFIED somente após interação real e evidência visual/funcional dos estados expandido/recolhido em ambos os lados. Até lá, manter como APPROVED / IMPLEMENTATION NOT CONFIRMED / NOT TESTED.

**Próxima ação:** quando houver capacidade gratuita disponível, retomar a atualização do protótipo a partir deste requisito, sem alterar a sequência dos itens nem remover o menu do lado oposto.

## 22. Registro de recuperação documental — Base44 CEO Global Dashboard

**Data da verificação:** 2026-11-07
**Escopo:** leitura somente; recuperação estrutural e reconciliação de evidências.
**Restrições respeitadas:** sem restauração de checkpoint, sem edição do Builder, sem sobrescrita, sem publicação/deploy e sem ativação operacional.

### Evidências verificadas

- O aplicativo Base44 `6aed1a8ffd540df7ba6d60b2` mantém status `error` na versão/commit `51b4422eb6d1f077541d0ca1249d790ebf6e0ddb`.
- Existe checkpoint anterior com preview `ready`: `6aed1d4d4573b3f5f31e12a1`, criado em 2026-11-06 00:20:29 UTC, commit `d046bef5d589c8c497f1b6d08993dd64e3d16712`, nome “Reconstruir AIO Digital Office com portal unificado e nova interface”.
- O inventário de checkpoints também registra três checkpoints posteriores:
- `6aee80dcb1e8e62a10a74a07` — atualização do portal sucessor v1.1.0, commit `a09206443f2eb28593808e1b293719b8d6f5cc2e`;
- `6aee8170d19977b4e7e46b32` — compactação do seletor de idioma, commit `bb5aa17ca2f09baf00811ff77696267bfb1618b6`;
- `6aee81cccf33c4c377254005` — recolhimento do menu lateral, commit `51b4422eb6d1f077541d0ca1249d790ebf6e0ddb`.
- A leitura do arquivo de rotas `App.jsx` no checkpoint anterior confirmou a rota principal para `ExecutiveDashboard` e rotas para `HubConsole`, `ModulePage` (com slug dinâmico) e `AnoaPlatform` (incluindo áreas). Isso comprova a presença dessas entradas de navegação naquele checkpoint, mas não comprova a aceitação funcional de cada tela.
- O histórico do Builder registra que a solicitação de menu recolhível alterou `Sidebar.jsx`, `OfficeLayout.jsx` e os catálogos de idioma PT/EN. O histórico registra também uma compilação local Vite com `exit=0` e a presença da classe CSS de largura recolhida. Isso é evidência de compilação local, não de preview Base44 funcional nem de teste de interação no navegador.
- O checkpoint mais recente não tem `preview_status` registrado no inventário consultado. O status geral atual do aplicativo continua `error`.
### Resultado da comparação

- **Estrutura anterior recuperável:** SIM — existe checkpoint anterior identificado e com preview `ready`; ele permanece preservado.
- **CEO Global Dashboard:** PRESENÇA ESTRUTURAL CONFIRMADA no checkpoint anterior pela rota principal para `ExecutiveDashboard`.
- **Hub Console:** PRESENÇA ESTRUTURAL CONFIRMADA no checkpoint anterior pela rota `/hub`.
- **14 módulos:** PRESENÇA DE SUPERFÍCIE DINÂMICA CONFIRMADA pela rota `/modulos/:slug`; a cobertura de todos os 14 slugs e o conteúdo de cada módulo não foram reexecutados nesta auditoria.
- **ANOA:** PRESENÇA ESTRUTURAL CONFIRMADA pelas rotas `/anoa` e `/anoa/:area`.
- **JARVIS Corporate:** permanece requisito da especificação; sua presença e interação no checkpoint anterior não foram confirmadas nesta leitura de rotas.
- **Regressões comprovadas:** NENHUMA até este ponto. O erro atual e a diferença de commits não provam, por si só, que o dashboard ou seus dados foram removidos.
- **Regressões ainda não classificadas:** comparação completa, arquivo a arquivo, entre o checkpoint anterior e o checkpoint mais recente. A resposta da API de árvore de arquivos excedeu o limite de leitura retornado nesta sessão; portanto, não é correto afirmar que todas as regressões foram identificadas.
### Status de recuperação

- Recuperação documental e inventário de checkpoints: **IMPLEMENTED**.
- Preservação do checkpoint anterior: **VERIFIED** pelo inventário de checkpoints.
- Comparação integral de código e inventário completo de regressões: **BLOCKED / INCOMPLETE**.
- Restauração no Base44: **NOT EXECUTED** — proibida pelo escopo `--no-overwrite` e `--no-new-builder-edits`.
- Testes de navegador e critérios de aceitação AIO-ACC-001–025: **NOT TESTED**; permanecem sem PASS nesta auditoria.
### Próxima ação autorizável

Continuar a comparação somente por leitura, obtendo evidência granular dos arquivos do checkpoint anterior e do estado atual. Se a plataforma não fornecer leitura granular sem iniciar alterações ou consumir créditos, parar e apresentar a matriz de diferenças pendentes para decisão do CEO. Nenhum checkpoint deve ser restaurado sem autorização específica posterior.

## 23. Resultado da comparação granular — CEO Global Dashboard e superfícies do portal

**Data:** 2026-11-07
**Método:** leitura somente dos dois checkpoints e do sandbox de código atual; nenhuma mutação do app.
**Limite de evidência:** a API de árvore de arquivos dos checkpoints retornou resposta truncada em 24.024 caracteres. A comparação integral arquivo a arquivo não pôde ser concluída. O código do sandbox atual foi lido por endpoints de leitura; seu `src/App.jsx` corresponde estruturalmente ao `App.jsx` extraído do checkpoint atual.

### 1. CEO Global Dashboard — regressão estrutural confirmada

- Checkpoint anterior `6aed1d4d4573b3f5f31e12a1`: `App.jsx` importava `ExecutiveDashboard` e o apresentava na rota raiz `/`.
- Checkpoint atual `6aee81cccf33c4c377254005`: `App.jsx` importa `CeoDashboard` e apresenta essa tela na rota `/ceo`; a rota raiz `/` agora abre `Overview`.
- No sandbox atual, `src/pages/CeoDashboard.jsx` tem 456 caracteres e apenas delega a renderização a `ConceptPage`, com três cartões conceituais: Visão do portfólio, Decisões do CEO e Riscos e bloqueios. Não contém KPIs, listas de portfólio, painéis de indicadores, dados de projetos ou visualizações executivas próprias.
- O arquivo antigo `ExecutiveDashboard` não existe no inventário do sandbox atual (`file_not_found`). O conteúdo integral do arquivo antigo não pôde ser recuperado da resposta truncada do checkpoint anterior.
**Classificação:** REGRESSÃO ESTRUTURAL CONFIRMADA — substituição do componente/rota executiva e simplificação da implementação atual. A quantidade exata de conteúdo removido da tela antiga permanece NÃO DETERMINADA, pois o código antigo não foi recuperado integralmente.

### 2. Office Dashboard e Hub Console

- Ambos possuem rotas próprias (`/office` e `/hub`).
- Ambos são implementados como páginas genéricas `ConceptPage` com três cartões e textos conceituais.
- Não há evidência no código lido de filas reais, dados operacionais, rastros de execução, indicadores conectados ou integrações.
**Classificação:** PRESENÇA DE SUPERFÍCIE CONFIRMADA; IMPLEMENTAÇÃO FUNCIONAL/OPERACIONAL NÃO COMPROVADA.

### 3. Catálogo dos 14 módulos

- `src/data/modules.js` contém exatamente 14 IDs distintos, M01–M14, e 14 slugs.
- `/modulos` abre o catálogo; `/modulos/:slug` resolve o módulo pelo slug.
- Cada página de módulo mostra cinco áreas conceituais definidas no catálogo.
- O código declara expressamente que o catálogo é conceitual, sem dados operacionais ou integrações.
**Classificação:** 14/14 REGISTROS E ROTA DINÂMICA CONFIRMADOS NO CÓDIGO ATUAL. Navegação visual de cada rota e critérios de aceitação permanecem NÃO TESTADOS no navegador.

### 4. ANOA — quatro pilares

O código de `AnoaPlatform.jsx` apresenta exatamente:

1. AI Observability
1. AI Operations
1. AI Evaluation
1. AI Governance
A própria tela e as traduções descrevem a ANOA como conceitual e declaram que não há telemetria ao vivo, integração de modelos ou operação de clientes conectada.

**Classificação:** 4/4 PILARES PRESENTES NO CÓDIGO; FUNCIONALIDADE E INTEGRAÇÕES NÃO IMPLEMENTADAS/VERIFICADAS.

### 5. JARVIS Corporate

- Rota `/jarvis` e página `JarvisCorporate.jsx` presentes.
- A página contém título, subtítulo e um painel de texto conceitual.
- O texto declara que nenhum LLM ou runtime de agentes está conectado e que nenhuma mensagem é enviada a serviço externo.
**Classificação:** PRESENÇA CONCEITUAL CONFIRMADA; AGENTE/RUNTIME NÃO IMPLEMENTADO.

### 6. Navegação e seletor de idioma

- A navegação atual está implementada em `Sidebar.jsx`, posicionada à esquerda pelo `OfficeLayout.jsx`; o estado recolhido reduz a coluna para 76 px e oculta os rótulos.
- Não foi encontrado componente de navegação lateral direita no inventário atual; o requisito de opção esquerda/direita permanece NÃO IMPLEMENTADO/CONFIRMADO.
- `TopBar.jsx` contém seletor compacto de idioma com abreviações e seta; PT/EN estão presentes nos catálogos lidos.
**Classificação:** MENU ESQUERDO RECOLHÍVEL PRESENTE NO CÓDIGO; MENU DIREITO AUSENTE; seletor compacto presente no código. Interações não foram testadas no navegador.

### 7. Matriz consolidada

### 8. Limitações e estado de validação

- O status do app continua `error`, versão `51b4422eb6d1f077541d0ca1249d790ebf6e0ddb`.
- A resposta completa da árvore de arquivos de cada checkpoint excede o limite de leitura retornado; portanto, ainda não existe diff integral de todos os arquivos.
- Nenhuma interação foi testada em navegador nesta fase.
- Os 25 critérios de aceitação continuam NOT TESTED.
- Nenhum checkpoint foi restaurado, nenhum arquivo foi alterado, nenhum Builder edit foi iniciado e nenhum deploy foi executado.
### 9. Decisão técnica recomendada — ainda não executada

Preservar os checkpoints. Preparar uma proposta de recuperação do CEO Global Dashboard que recoloque a visão executiva rica como tela principal do CEO, sem confundi-la com Overview, e mantenha as 14 rotas, ANOA e JARVIS. Separar a decisão sobre menu lateral direito. Submeter a proposta e a matriz de arquivos pendentes à aprovação do CEO antes de qualquer restauração ou edição.

## 14. AIO Visual Atlas — Portal Section Functional Specification v0.1

**Document ID:** AIO-DO-VISUAL-ATLAS-PORTAL-SPEC-001
**Status:** DOCUMENTED — DRAFT FOR CEO / TECHNICAL REVIEW
**Date:** 2026-11-15
**Parent specification:** AIO-START-PORTAL-SPEC-001 v0.1
**Product boundary:** AIO Atlas — transversal capability; not a new module and not a separate application.

### 14.1 Purpose and approved positioning

Define how the ten-material **AIO Digital Office — Visual Atlas** is exposed inside the existing AIO Digital Office portal, reusing its application shell, sidebar and client-side route navigation.

This section applies the CEO-approved conceptual positioning in AIO-DO-ADR-ATLAS-001: AIO Atlas is a transversal visual intelligence and navigation capability, usable at Global, Module and Project levels. The current scope is specifically the **Global / AIO Digital Office project-level Atlas experience containing ten official materials**. It does not authorize implementation.

### 14.2 Placement and navigation model

**Proposed portal placement:** a single navigation entry named **Visual Atlas**, within the existing AIO Digital Office workspace navigation. It must not appear as a fifteenth module, a separate application, or a competing dashboard.

**Proposed route identifier:** `/visual-atlas` (candidate only; technical route name remains subject to review against the existing router and route conventions).

**Navigation behavior:**

- Sidebar entry opens the Atlas landing/menu view.
- The menu lists all ten materials in official numerical order, 01 through 10.
- Selecting a material opens its detail view within the same portal shell.
- The material detail view provides Menu, Anterior and Próximo controls.
- Numerical navigation is circular: Material 01 → Anterior → Material 10; Material 10 → Próximo → Material 01.
- Menu always returns to the ten-material index.
- Navigation is deterministic client-side routing/state. A normal menu or previous/next click must not require a new LLM generation or an external API request.
- Direct URL/deep-link access to a material should resolve to the same material view, subject to the portal's existing access controls.
### 14.3 Official material catalogue

The following titles and order are fixed by the AIO Visual Atlas navigation decision and must be used exactly:

The portal must consume one canonical catalogue definition (e.g. typed configuration/data object) for menu labels, route IDs, sequence and previous/next relationships. Do not duplicate the sequence independently across ten page components.

### 14.4 Screens and components

**A. Atlas landing/menu**

- Page heading: “AIO Digital Office — Visual Atlas”.
- Short purpose statement.
- Ten selectable material entries/cards in numerical order.
- Each entry displays number, official title and current material state (e.g. DOCUMENTADO, PROPOSTO, PENDENTE, NÃO VERIFICADO), only when supported by the canonical material record.
- Compact selector for **Executivo / Detalhado**. Default: Executivo.
- Selection of a material preserves the selected mode.
**B. Material detail**

- Breadcrumb: AIO Digital Office / Visual Atlas / Material NN.
- Material number and official title.
- Mode selector at the beginning of the content.
- Executive or Detailed content body, based on the selected mode.
- Visible status/provenance indicator and source references where available.
- Footer navigation with three distinct actions: Menu, Anterior, Próximo.
- On mobile, controls remain reachable without requiring horizontal scrolling.
**C. Mode behavior**

- **Executivo:** purpose, executive synthesis, relevant decisions, current state, material blockers/dependencies and next action.
- **Detalhado:** full structured specification, components, relationships, flows, sources, decisions, dependencies, risks, evidence, acceptance criteria, pending items, limitations and history.
- Switching mode must not change the material, its status, source or navigation position.
- No automatic image generation. If a material has no approved/available image, render its documented structured content; do not fabricate an image or imply one exists.
### 14.5 Content and data model

Each material record should expose, at minimum:

- stable material ID (e.g. `AIO-DO-VA-01`);
- number and official title;
- route slug;
- executive content reference;
- detailed content reference;
- status and status date, where evidenced;
- source-document references and last-reviewed date;
- optional approved visual asset reference;
- previous and next material IDs, derived from the single ordered catalogue.
Content should be stored/loaded locally with the application where practical for this prototype, or from an explicitly approved content source. Runtime must not depend on a Notion API call for every menu or previous/next click. Notion remains the documentary source of record; any content export into the prototype must preserve source links, version and freshness metadata. No external integration is authorized by this specification.

### 14.6 Reuse of existing portal shell

The inspected Base44 prototype is a Vite + React application and already contains a persistent desktop sidebar and route-based navigation. The implementation design should reuse:

- existing application shell and sidebar/navigation conventions;
- existing router and layout components;
- existing typography, spacing, theme and responsive patterns;
- existing access-control behavior, without changing authentication or permissions.
Do not create a second shell, separate app, duplicate dashboard, or a parallel navigation framework. The existing Architecture page (seven conceptual layers) is not the ten-material Visual Atlas and must remain distinct.

### 14.7 Performance requirements

- Menu should render from the local catalogue without model generation or network round-trip.
- Previous/next navigation should use client-side routing and locally available material data.
- Avoid fetching all detailed content merely to render the menu; load detailed material content on demand or use a prebuilt local bundle with lazy rendering where suitable.
- Avoid repeated parsing/recomputation of the same catalogue on every navigation.
- Preserve browser back/forward behavior and direct links.
- Show a lightweight loading state only when a material payload genuinely requires asynchronous loading.
- Performance targets are **proposed and not yet baselined**: menu usable within 500 ms and previous/next transition within 300 ms on the agreed test device/environment. These targets require technical review and repeatable measurement; they are not current performance claims.
### 14.8 Accessibility, responsiveness and resilience

- Keyboard-operable menu items and navigation controls.
- Visible focus state and accessible names for icon-only controls.
- Semantic heading hierarchy and sufficient contrast.
- Responsive layout for desktop, tablet and mobile.
- On small screens, use a compact list/card layout; avoid forcing the user to scroll horizontally.
- Unknown or missing material content must show an explicit “conteúdo não disponível / fonte pendente” state, never invented content.
- Broken source reference or stale content must be surfaced as a provenance warning.
- If a route is invalid, provide a safe return to the Atlas menu.
- The portal must not claim a material is IMPLEMENTED, TESTED, VERIFIED or OPERACIONAL based only on its presence in the menu.
### 14.9 Security and authority boundaries

- Reuse the portal's existing authenticated session and access policy; this specification does not authorize auth/MFA changes.
- A visible Atlas menu item is not proof of authorization.
- Material content must preserve source ownership and existing access restrictions.
- No edit, approval, publishing, integration, external dispatch or execution control is added by this navigation feature.
- The CEO remains the final approval authority for reserved decisions.
- No telemetry, analytics vendor, external API, paid service, subscription, credit purchase or data sharing is introduced by this scope.
### 14.10 Functional acceptance criteria — Atlas portal

All criteria begin **NOT TESTED**.

**Result vocabulary:** NOT TESTED, PASS, FAIL, BLOCKED, NOT APPLICABLE. No PASS may be inferred from source presence or a screenshot alone.

### 14.11 Non-scope and explicit exclusions

This specification does not authorize:

- source-code modification or Base44 builder edits;
- deployment, publication or commercial activation;
- new app creation or new module creation;
- authentication, MFA, role or permission changes;
- external integrations, APIs, telemetry or synchronization;
- paid plans, upgrades, trials, credits or spending;
- editing canonical Atlas material content or changing its approved navigation order;
- automatic image generation;
- replacement of Notion as documentary source of record.
### 14.12 Dependencies and implementation gate

Before any implementation proposal:

1. Reconcile the current Base44 source version with the last preserved source checkpoint and branch history.
1. Reconfirm platform readiness and establish whether the previous error/paywall condition is understood and cleared; a status value of `ready` alone does not prove billing or preview availability.
1. Review the actual router, sidebar, content conventions and existing portal shell in the current source.
1. Review this specification and acceptance criteria with the CEO/technical authority.
1. Confirm that the proposed work can be completed within the zero-cost/free-credit constraint. Stop if a paid gate, credit prompt or upgrade is required.
The prior read-only inspection reported Base44 status `ready`, active branch `main`, and no dedicated ten-material Visual Atlas route in the files reviewed. That finding supports further documentary design only; it does not establish preview functionality, full checkpoint reconciliation, or implementation readiness.

### 14.13 Current state and next gate

- CEO approval to prepare this specification: **APPROVED**.
- Functional specification: **DOCUMENTED** upon this append and readback.
- Technical review: **PENDING**.
- CEO approval of the detailed design for implementation: **PENDING**.
- Implementation: **NOT STARTED / NOT AUTHORIZED by this document**.
- Functional testing: **NOT TESTED**.
- Verification and deployment: **NOT PERFORMED**.
**Next immediate action:** present this specification for CEO review and collect any required corrections. Only after explicit approval of the implementation scope should a separate implementation authorization be considered.

## 15. Technical/documentary review — correction register v0.1.1

**Review date:** 2026-11-15
**Reviewer:** AI technical/documentation review
**Scope:** read-only reconciliation of section 14 against the current Base44 source inventory and relevant approved AIO Atlas decisions.
**Status:** REVIEW COMPLETED — CORRECTIONS DOCUMENTED; NOT IMPLEMENTED.

### 15.1 Current source evidence rechecked (read-only)

Base44 application: AIO Digital Office — Premium Prototype
App ID: `6aed1a8ffd540df7ba6d60b2`

- Latest status query returned `ready`; version identifier `b85d0e497df5ac2b1e3f196a9f4c8381a11e1a83`; active branch was previously read as `main`.
- Current `src/App.jsx` uses React Router and an `OfficeLayout` route shell. Its declared routes include `/`, `/start`, `/ceo`, `/office`, `/hub`, `/modulos`, `/modulos/:slug`, `/projetos`, `/anoa`, `/noa`, `/jarvis`, and `/arquitetura`. No `/visual-atlas` route is present in this file.
- `src/components/office/navItems.js` is the shared navigation catalogue used by the desktop sidebar and mobile menu; no Visual Atlas item is present.
- Desktop `Sidebar.jsx` renders all `NAV_ITEMS`.
- `MobileMenu.jsx` also renders all `NAV_ITEMS`; `TopBar.jsx` mounts this menu on small screens.
- `MobileNav.jsx` renders only entries with `shortKey`. The Visual Atlas should not be added to this bottom quick-navigation strip by default; the full mobile menu is the consistent mobile access point unless a separate UX decision changes that.
- `TopBar.jsx` uses a route-to-breadcrumb map and falls back to Overview for unrecognized paths. A future Atlas route needs an explicit breadcrumb mapping.
- Localization is provided by `src/lib/i18n.jsx` and separate `pt.js` / `en.js` catalogs (pt-BR and en-US). The navigation entry and Atlas interface require complete translations in both catalogs.
- `OfficeLayout.jsx` already provides the responsive shell, desktop sidebar, top bar, mobile menu and bottom quick-navigation.
- No source files were edited. No Builder action, preview interaction, test-agent run, deployment, integration, paid feature, credit purchase or configuration change was performed.
**Platform limitation:** `ready` is the current Base44 status response only. It does not prove the cause of the earlier error/paywall, that preview interactions work, or that the source checkpoint/history is reconciled. Do not remove those gates on this evidence alone.

### 15.2 Corrections required in section 14 before implementation planning

### 15.3 Corrected technical design direction

Subject to CEO approval of the implementation scope:

1. Add one shared navigation item to `src/components/office/navItems.js`, without adding a fifteenth module or changing the official module catalogue.
1. Add one Atlas menu route and one parameterized material route using the existing React Router and `OfficeLayout`; the exact route shape must be finalized against the router before implementation. `/visual-atlas` remains a candidate, not a frozen technical requirement.
1. Reuse the existing desktop Sidebar and full MobileMenu automatically through `NAV_ITEMS`. Do not add it to the bottom MobileNav quick links unless separately approved.
1. Add breadcrumb resolution in `TopBar.jsx`.
1. Add complete pt-BR and en-US labels/content metadata in the existing locale/content conventions.
1. Keep the ten-item catalogue in one local, versioned data definition. Derive previous/next from its order rather than hard-coding ten separate navigation rules.
1. Keep menu and previous/next transitions client-side; material content can be bundled or lazily imported locally. No LLM call, Notion API call, or external integration is required for ordinary navigation.
1. Preserve the seven-layer Architecture page as a distinct page; the ten-material Visual Atlas must not replace it.
1. Do not add telemetry, analytics, new auth rules, role changes, new databases, integrations, paid dependencies or deployment steps.
### 15.4 Revised performance acceptance approach

The earlier numeric targets (500 ms menu / 300 ms transition) are **WITHDRAWN AS ACCEPTANCE THRESHOLDS** pending baseline. They may be reconsidered after measurement design.

Initial measurable criteria:

- Menu and previous/next are resolved from the local app catalogue/content, with no LLM generation and no application API/Notion network request per click.
- Record cold and warm menu opening and material-to-material transition times separately.
- Record device, browser, app build/version, cache condition and network condition.
- Run at least five repetitions per scenario; report median and range.
- Compare against a baseline captured under the same conditions. If no trustworthy pre-change baseline exists, report absolute post-implementation measurements only and do not claim percentage improvement.
### 15.5 Content readiness and traceability gate

Before packaging the ten materials, prepare a separate inventory with ten rows and these fields:

- material number and official title;
- canonical Notion source/page;
- source version and last-reviewed date;
- Executive content: AVAILABLE / PARTIAL / MISSING;
- Detailed content: AVAILABLE / PARTIAL / MISSING;
- known unresolved decisions, blockers or stale evidence;
- approved visual asset reference, if any;
- proposed snapshot version/date.
No material content should be invented or silently reconstructed from the title. Missing or conflicting canonical sources remain explicit blockers for that material.

### 15.6 Revised acceptance and regression coverage

Keep VAT-ACC-001 through VAT-ACC-014 as functional criteria, with the corrections above. Reclassify VAT-ACC-015 as a release/change-control gate.

Add:

- **VAT-ACC-016 — Existing route regression:** all current portal routes remain reachable and retain their prior route targets.
- **VAT-ACC-017 — Shared navigation regression:** desktop Sidebar and full MobileMenu expose the Atlas entry; bottom MobileNav remains unchanged unless explicitly approved.
- **VAT-ACC-018 — Breadcrumb regression:** Atlas menu and material routes display the correct breadcrumb, not the Overview fallback.
- **VAT-ACC-019 — Locale coverage:** all Atlas labels and material metadata render correctly in pt-BR and en-US.
- **VAT-ACC-020 — Source freshness:** each displayed material state and content reference matches its declared canonical source/snapshot metadata.
- **VAT-ACC-021 — Performance trace:** no model generation or application API/Notion request for menu and adjacent navigation; timing evidence captured under a documented test setup.
All new criteria begin NOT TESTED.

### 15.7 Review outcome and current gate

- Documentary review of section 14: **COMPLETED**.
- Current source read-only recheck: **COMPLETED** for the files listed in §15.1.
- Corrections identified: **DOCUMENTED** in this addendum.
- Source files changed: **NO**.
- Base44 Builder edits / deployment / integrations: **NONE**.
- Paid services / credit purchase: **NONE**.
- Functional runtime tests: **NOT TESTED**.
- Full source checkpoint reconciliation: **PENDING**.
- Ten-material content-readiness inventory: **PENDING**.
- Technical review/ratification: **PENDING**.
- CEO approval of implementation scope: **PENDING**.
**Next documentary action:** apply these corrections to a clean specification revision (v0.1.1) and prepare the ten-material content-readiness inventory. This remains documentary work only. No implementation, code modification, integration or deployment is authorized by this review.

## 16. AIO Visual Atlas — Portal Section Functional Specification v0.1.1 — consolidated revision — 2026-11-16

**Document ID:** AIO-DO-VISUAL-ATLAS-PORTAL-SPEC-001
**Revision:** v0.1.1
**Supersedes for current review:** §14 v0.1 as the consolidated working revision; §14 and §15 remain preserved as history and review evidence.
**Status:** DOCUMENTED — CONSOLIDATED DRAFT FOR TECHNICAL REVIEW; NOT IMPLEMENTATION-AUTHORIZED.
**Approval basis:** CEO approval to incorporate REV-001..REV-010 and VAT-ACC-016..021. This approval covers the documentary corrections and this revision, not implementation, Builder edits, deployment, integrations or spending.

### 16.1 Purpose, boundary and placement

The AIO Visual Atlas is a transversal AIO Digital Office capability for visual intelligence and navigation across Global, Module and Project levels. This portal delivery is one **AIO Digital Office / Global-level instance** containing the ten official materials listed in §16.3. It must not hard-code the broader transversal AIO Atlas to only these ten materials.

Expose one entry named **Visual Atlas** inside the existing AIO Digital Office workspace. It is not a fifteenth module, a separate application, a duplicate dashboard or a replacement for the existing seven-layer Architecture page.

### 16.2 Existing portal shell and navigation integration

The implementation proposal must reuse the existing Vite + React shell, React Router, `OfficeLayout`, shared navigation catalogue and responsive components already present in the inspected Base44 prototype.

- Add the Atlas item once to the shared `NAV_ITEMS` definition. The existing desktop Sidebar and full MobileMenu consume that list.
- Do not add the Atlas to the bottom MobileNav quick links by default; keep that compact strip unchanged unless separately approved.
- Add explicit breadcrumb resolution in `TopBar.jsx` for both the Atlas menu and material detail routes. Atlas routes must never silently fall back to the Overview breadcrumb.
- Reuse existing authentication/access behavior without changing permissions, roles or login policy.
- `/visual-atlas` remains a candidate route, not a frozen requirement. Final route shape and parameterized material route must be reconciled against the router immediately before any separately authorized implementation.
### 16.3 Canonical material catalogue

The following catalogue is authoritative for this portal instance and must remain in natural numeric order:

A single local, versioned catalogue must supply number, stable ID, official title, route slug, source reference, content state, and order. Derive Anterior/Próximo from this ordered catalogue; do not maintain ten independent navigation maps. Circular boundaries are 01 Anterior → 10 and 10 Próximo → 01. Editorial production priority is separate and must never affect navigation order.

### 16.4 Views and interaction

**Atlas menu**

- Heading: AIO Digital Office — Visual Atlas; short purpose statement.
- Exactly ten entries in numerical order, with number, official title and an evidence-backed content state.
- Compact Executivo/Detalhado selector; default is Executivo.
- Do not preload or display full detailed bodies merely to render the menu.
**Material detail**

- Breadcrumb: AIO Digital Office / Visual Atlas / Material NN.
- Material number, official title, mode selector at the beginning, source/provenance metadata and selected content body.
- Footer actions: Menu, Anterior and Próximo.
- Direct links and browser back/forward must resolve to the same material identity.
- Controls must remain reachable on mobile without horizontal scrolling.
**Modes**

- Executivo: purpose, executive synthesis, relevant decisions, current material state, blockers/dependencies and next action.
- Detalhado: full available structured specification, components, relationships, flows, sources, decisions, dependencies, risks, evidence, acceptance criteria, pending items, limitations and history.
- Initial mode is Executivo. Preserve the selected mode during in-app navigation between the ten materials. Persistence across browser restart, accounts or devices is outside this scope and must not be added without separate approval.
- Switching mode must not change material identity, source or status.
- No automatic image generation. Use only approved, available visual assets; otherwise render documented structured content and disclose missing assets.
### 16.5 Content model, provenance and snapshot policy

Each material record must carry:

- stable material ID, number, official title and route slug;
- Executive and Detailed content availability states (AVAILABLE / PARTIAL / MISSING);
- canonical Notion source/page, source section or artifact ID, source version and source date/last-reviewed date when known;
- content state (AVAILABLE / INCOMPLETE / STALE / UNAVAILABLE) and its evidence/date;
- unresolved decisions, blockers and stale/conflicting references;
- optional approved visual asset reference;
- snapshot version and snapshot build/review date.
Notion remains the documentary source of record. For this prototype, content delivery is a **manually prepared, versioned application snapshot**. There is no live Notion API integration, automatic/background sync, external call or continuous synchronization in this scope. Every snapshot must retain source identifiers, source versions/dates and review metadata. A menu entry does not prove content completeness.

Missing or conflicting source material must remain explicit; do not reconstruct content from a title or silently promote an old snapshot. A source state, project tracking status and execution state are separate fields and must never be inferred from one another:

- **Content state:** AVAILABLE / INCOMPLETE / STALE / UNAVAILABLE.
- **Tracking status:** EM ANDAMENTO / AGUARDANDO TERCEIRO / AGUARDANDO MINHA DECISÃO / BLOQUEADO / CONCLUÍDO.
- **Decision/execution state:** PROPOSTO / AGUARDANDO APROVAÇÃO / APROVADO / IMPLEMENTADO / TESTADO / VERIFICADO / SINCRONIZADO.
### 16.6 Localization, accessibility and responsive behavior

- Complete interface strings, all ten official material titles, content-state labels and metadata labels must be available in both existing locales: pt-BR and en-US.
- No raw translation keys, fallback-only labels or partially translated Atlas screen may be accepted.
- Reuse the current locale provider and locale selector; do not create a parallel language system.
- Menu, cards/links and footer controls must be keyboard-operable, have visible focus, semantic headings and accessible names.
- Reuse the existing responsive shell. Desktop, tablet and mobile must not introduce horizontal overflow; the full mobile menu is the mobile entry point.
- Invalid routes provide a safe return to the Atlas menu. Missing/stale content and broken sources produce explicit provenance warnings, never invented content.
### 16.7 Performance requirements and measurement

Numeric targets of 500 ms for the menu and 300 ms for adjacent transitions are **withdrawn as acceptance thresholds** until a reproducible baseline and environment are defined.

Initial architectural acceptance:

- Menu and Anterior/Próximo resolve from the local catalogue/content.
- No LLM generation, Notion API request or application API round-trip is required for ordinary menu or adjacent navigation.
- Detailed content may be bundled locally or loaded lazily from the application snapshot; no external request is required for ordinary navigation.
- Browser back/forward and direct links remain functional.
Measurement protocol after separately authorized implementation:

- Measure cold and warm menu opening and material-to-material transitions separately.
- Record device, browser, application build, cache condition, network condition and date.
- Perform at least five repetitions per scenario; report median and range.
- Compare against a trustworthy baseline under identical conditions. If no trustworthy pre-change baseline exists, report post-change absolute values only; do not claim percentage improvement.
### 16.8 Security, governance and exclusions

Reuse current portal authentication and access rules. Do not add edit, approval, publishing, dispatch or execution controls. No auth/MFA/role/permission changes, telemetry, analytics, new database, external API, integration, synchronization, paid dependency, subscription, trial, credit purchase, spending, production activation or deployment is included.

The CEO remains final authority for reserved decisions. No code, Base44 Builder, source file, checkpoint, integration, deployment or publication may be changed under this documentary specification. Stop if any paid gate, upgrade or credit requirement appears.

### 16.9 Acceptance criteria — consolidated

All functional criteria begin **NOT TESTED**. A PASS requires the evidence stated; source presence or a screenshot alone is insufficient.

Allowed result vocabulary: NOT TESTED / PASS / FAIL / BLOCKED / NOT APPLICABLE. No criterion is considered passed at specification stage.

### 16.10 Dependencies and gates before implementation

1. Reconcile current Base44 source version, branch and preserved checkpoint/history.
1. Reconfirm platform readiness and understand the earlier error/paywall condition; status `ready` alone is insufficient evidence.
1. Reinspect the actual router, shell, navigation, locale and content conventions against the then-current source.
1. Complete and review the ten-material content-readiness inventory in §16.11.
1. Obtain technical review/ratification and a separate explicit CEO authorization for the exact implementation scope.
1. Confirm zero-cost/free-credit execution. Stop if paid gate, upgrade, trial or credit purchase is required.
### 16.11 Ten-material content-readiness inventory — documentary snapshot

**Inventory source:** canonical page AIO Digital Office — Atlas Visual do Projeto — Escopo e Registro v1.0. This is a first-pass documentary inventory, not a validated content export. The canonical page contains historical and successor sections; section labels, material identity and menu position have inconsistencies in some historical entries. The portal snapshot must use the official catalogue in §16.3, not copy ambiguous historical numbering.

**Readiness interpretation:** the canonical source page and documentary material for all ten entries were located, but Executive and Detailed portal payloads are both marked PARTIAL because no normalized, versioned, reviewed application snapshot has been assembled. This does not mean the source material is absent. It means portal-packaging readiness is not yet established. No content should be silently treated as AVAILABLE or final.

### 16.12 Review outcome and current state

- CEO approval to incorporate REV-001..REV-010 and VAT-ACC-016..021: **APPROVED**.
- Consolidated specification v0.1.1: **DOCUMENTED** in this section.
- Ten-material readiness inventory: **DOCUMENTED — FIRST PASS / PARTIAL**.
- Notion write: COMPLETED; section 16 content found in subsequent page readback. Native Notion verification metadata remains `unverified`; do not represent this as platform-verified.
- Technical ratification: **PENDING**.
- CEO approval of implementation scope: **PENDING**.
- Base44 source/code/Builder/checkpoint changed: **NO**.
- Functional tests: **NOT TESTED**.
- Deployment/integrations/external sync: **NOT PERFORMED**.
- Paid services/credits: **NONE USED**.
**Next documentary gate:** technical review of v0.1.1 and resolution of the source identity/version gaps in the ten-material inventory. This is still documentary preparation; implementation, code changes, deployment and integrations remain outside the authorization granted here.

## 17. Implementação inicial e evidências do Visual Atlas no portal — 2026-11-15

**Decisão de origem:** autorização explícita do CEO para implementar a primeira atualização no protótipo Base44, resolver o empacotamento do inventário e executar testes, sob custo zero. Deploy, publicação, integrações externas e créditos pagos não autorizados.

**IMPLEMENTADO — Base44**

- Aplicação existente: AIO Digital Office — Premium Prototype; app `6aed1a8ffd540df7ba6d60b2`, branch `main`.
- Rota `/visual-atlas`; item no catálogo compartilhado `NAV_ITEMS`; breadcrumb explícito; traduções pt-BR/en-US.
- Dois arquivos novos: `src/data/visualAtlas.js` (snapshot normalizado dos dez materiais) e `src/pages/VisualAtlas.jsx` (interface).
- Menu 01–10, deep links por query parameter, modo Executivo/Detalhado, anterior/próximo cíclicos, proveniência e pendências. MobileNav inferior não recebeu atalho novo.
- Snapshot local manual; nenhum round-trip a Notion/LLM/API externa por clique.
**TESTES**

- `npm run build`: PASS.
- `npm run lint`: PASS.
- Teste estático de contrato: PASS para dez IDs, campos essenciais, rota, menu, breadcrumb, i18n e MobileNav.
- `npm run typecheck`: FAIL, 149 erros TypeScript reportados em arquivos diferentes de `VisualAtlas.jsx`; sem baseline anterior, não atribuir causalidade global.
- Preview Base44: abertura retornou success=true.
- Interação real completa: NOT TESTED; a sessão não disponibilizou controle do navegador para clicar e percorrer os fluxos.
- Checkpoint criado: `6afa7c27ccbc2fedd0c10df0`; commit `e399ee282663d95382db8055b284f643b95e643c`.
**INVENTÁRIO**
O snapshot normalizado dos dez materiais foi implementado. A prontidão de empacotamento para navegação foi resolvida, mas limitações de conteúdo/decisão continuam explicitamente marcadas por material; não promover aprovações nem fechar gates por causa da implementação do portal. A tabela detalhada de estados, fontes e gaps foi acrescentada ao registro canônico Visual Atlas §98.

**CUSTO E FRONTEIRAS**
Alteração direta no código, sem créditos do Builder AI, compras, upgrades, deploy, publicação, integrações externas ou mudança de autenticação/permissões. A aplicação retornou `ready`; isso não é publicação.

**VERIFICAÇÃO NATIVA NOTION**
Foi tentado marcar esta página como `verified` por `update_verification`; a operação foi rejeitada com `validation_error`. A documentação da integração informa que a verificação nativa exige Business/Enterprise, exceto páginas em wiki; esta página é uma página comum na base privada Documents. Nenhum upgrade foi tentado. O estado nativo continua unverified; readback textual é uma evidência separada.

**PENDÊNCIAS**

1. Teste interativo completo no preview (menu, dez materiais, modos, navegação cíclica, deep links, browser back/forward, responsividade, Sidebar/MobileMenu e idiomas).
1. Diagnosticar os erros TypeScript do projeto em escopo separado.
1. Resolver decisões editoriais e gates específicos ainda abertos nos materiais.
1. Não iniciar deploy/publicação ou integrações sem decisão específica futura.
**Estado:** IMPLEMENTED no protótipo; BUILD/LINT e teste estático TESTED/PASS; interação NOT TESTED; TYPECHECK FAIL; Notion native verification BLOCKED; deploy não executado; SYNCED não declarado.

## 18. AIO Solution Launcher — arquitetura candidata de acesso rápido e execução — 2026-11-17

**Origem:** solicitação e aprovação explícita do CEO para investigar o acesso rápido às Skills/soluções, incluindo o menu `/` do ChatGPT, e definir uma arquitetura centralizada sem duplicar Skills ou procedimentos.

**Estado:** PROPOSTA DOCUMENTAL / AGUARDANDO DECISÃO DO CEO. Esta seção documenta a investigação e a arquitetura recomendada; não autoriza criação de nova Skill, configuração de ChatGPT, instalação de plugin, desenvolvimento, integração ou publicação.

### 18.1 Objetivo do usuário

Oferecer um ponto central de descoberta e acionamento de tudo que está sendo criado no ecossistema: Skills, métodos, ferramentas, agentes, módulos, workflows, prompts, aplicações e soluções. O usuário deve poder localizar uma capacidade pelo nome/alias, compreender sua finalidade e iniciar a ação com o menor número de passos possível, sem depender de memorizar IDs, comandos ou onde cada artefato foi criado.

### 18.2 Descobertas confirmadas sobre ChatGPT/OpenAI — 2026-11-17

1. A documentação oficial do Help Center informa que ChatGPT Skills estão disponíveis para usuários elegíveis de Business, Enterprise, Healthcare e Edu, sujeitos às configurações do workspace e à disponibilidade do produto. A conta atual do CEO é Free; portanto, não se deve planejar a instalação de uma ChatGPT Skill standalone como capacidade disponível nesta conta neste momento.
1. A documentação de Skills indica que Skills standalone são suportadas no aplicativo ChatGPT desktop, Codex CLI e extensão IDE. Skills incluídas em Plugins podem ser usadas em Chat e Work na web, desktop e mobile, conforme disponibilidade/eligibilidade do produto.
1. A documentação do aplicativo desktop informa que Skills habilitadas podem aparecer no menu de comandos `/`. A documentação também descreve invocação explícita de Skills, mas os marcadores variam entre superfícies/documentos; não assumir que o comportamento de desktop se aplica ao Android.
1. A referência de comandos slash consultada é especificamente para o aplicativo desktop. Não foi encontrada confirmação oficial de cadastro livre de comandos slash personalizados pelo usuário no ChatGPT Android.
1. A documentação de Custom Prompts os marca como deprecated e descreve `/prompts:nome` para Codex CLI/IDE, não como mecanismo geral de atalhos personalizados no ChatGPT mobile.
1. A documentação do Free tier informa que contas pessoais Free não podem criar/publicar novos GPTs. GPT personalizado não é, portanto, a alternativa operacional disponível para este caso.
1. A Skill Notion AIO-UAA-SK-001 é um objeto Notion e não é automaticamente instalada ou publicada como ChatGPT Skill. A habilitação no Notion comprova disponibilidade na camada Notion/MCP configurada, não sua presença no menu ChatGPT.
**Fontes oficiais consultadas:**

- Skills in ChatGPT — OpenAI Help Center
- Build skills — ChatGPT Learn
- Slash commands — ChatGPT Learn
- Custom Prompts — ChatGPT Learn
- ChatGPT Free Tier FAQ — OpenAI Help Center
**Limite:** disponibilidade de produto pode variar por conta, workspace, plataforma e rollout. Nenhuma interface do aplicativo Android do CEO foi alterada ou testada nesta investigação.

### 18.3 Arquitetura recomendada — um registro central, múltiplos destinos

Adotar como conceito de trabalho o **AIO Solution Launcher** (nome candidato, ainda não ratificado), integrado à experiência AIO Start / Unified Portal e apoiado por um registro central de capacidades.

- **Camada de descoberta:** diretório central pesquisável e organizado por finalidade, projeto/frente e tipo de solução. Deve ser a porta de entrada do usuário.
- **Camada de registro/governança:** manter AIO-SKILL-CATALOG-001 como catálogo de governança das Skills; AIO-DOC-INDEX-001 como índice documental do AIO Digital Office; e cada especificação/página/Skill como fonte canônica do seu conteúdo. O Launcher referencia essas fontes, não as copia nem substitui seus registros.
- **Camada de acionamento:** cada item aponta para o mecanismo realmente disponível: invocação de Skill ChatGPT, Skill/agent Notion-MCP, comando natural no ChatGPT, aplicação/portal, workflow ou documento. Não declarar que um link abre/executa uma ação se ele apenas abre uma página.
- **Camada de execução:** a execução continua subordinada à autorização, às permissões, aos gates e aos critérios da fonte canônica. O Launcher não concede aprovação nem amplia autoridade.
- **Camada de continuidade:** cada item mantém link para fonte canônica, checkpoint, versão, estado de disponibilidade e próxima ação. Evitar comandos ou instruções duplicados em diferentes Skills.
O Launcher deve ser uma superfície de navegação/acesso do portal e não um novo módulo do AIO Digital Office, uma nova Skill operacional ou uma segunda implementação dos métodos já existentes.

### 18.4 Registro mínimo de cada atalho/capacidade

Cada entrada do diretório deve conter:

### 18.5 Comportamento esperado ao clicar

1. Se houver mecanismo nativo de execução disponível na plataforma e na conta, o item deve encaminhar para ele.
1. Se houver apenas uma página/documentação, o clique deve abrir a fonte canônica e mostrar a frase de acionamento pronta para copiar; isso é acesso rápido, não execução automática.
1. Se a capacidade não estiver disponível na plataforma atual, informar isso e oferecer o caminho manual autorizado, sem simular execução.
1. Se a execução exigir aprovação, mostrar o gate antes de qualquer ação.
1. Um clique não deve executar ações destrutivas, externas, pagas ou de produção sem a autorização específica correspondente.
### 18.6 Aplicação inicial — AIO-UAA-SK-001

- **Entrada do Launcher:** AIO-UAA-SK-001 — Universal Accelerator Operation & Continuity.
- **Aliases:** UAA; UA; Acelerador Universal; AIO Universal Accelerator.
- **Frase de acionamento atual:** “Executar UAA” ou “Aplicar o Acelerador Universal”.
- **Fonte normativa:** ARQ-002 — AIO Universal Accelerator v2.1.
- **Skill Notion:** AIO-UAA-SK-001 v1.0 — abrir página canônica.
- **Estado ChatGPT:** não instalada como ChatGPT Skill; não aparece comprovadamente no menu `/` da conta/plataforma atual.
- **Uso atual:** acionar por linguagem natural no ChatGPT e consultar a Skill canônica Notion/MCP quando disponível no contexto/conexão. A invocação por linguagem natural não equivale a um comando slash registrado.
- **Próximo teste elegível:** somente quando houver uma superfície ChatGPT Skills/Plugin efetivamente disponível para a conta, verificar invocação explícita, menu e comportamento em mobile antes de declarar acesso nativo.
### 18.7 Plano por etapas — sem duplicação

- **Etapa 1 — DOCUMENTADA:** investigação de recursos oficiais e proposta desta arquitetura.
- **Etapa 2 — AGUARDANDO DECISÃO:** ratificar nome, escopo e localização canônica do Launcher; preferir reaproveitar a arquitetura AIO Start / Unified Portal e os registros existentes, em vez de criar um catálogo concorrente.
- **Etapa 3 — AGUARDANDO DECISÃO:** após ratificação, preparar o inventário inicial dos atalhos existentes, começando pelas capacidades de uso frequente e incorporando referências sem duplicar suas fontes.
- **Etapa 4 — FUTURA / CONDICIONAL:** validar mecanismos de acesso rápido do ChatGPT quando a conta/plataforma oferecer o recurso. Não criar uma segunda Skill UAA; se houver suporte nativo, instalar ou referenciar a mesma fonte/procedimento, mantendo Notion como fonte normativa.
- **Etapa 5 — FUTURA / AUTORIZAÇÃO SEPARADA:** qualquer desenvolvimento/alteração do portal, plugin, integração ou automação requer escopo e autorização específicos, com verificação de custo Free e gates técnicos.
### 18.8 Estados e limites desta investigação

**Conclusão:** a arquitetura recomendada é um único AIO Solution Launcher como porta de entrada central, referenciando Skills e soluções canônicas existentes. Para a conta Free/Android atual, a experiência de execução deve permanecer por linguagem natural e acesso por links enquanto o acesso nativo a Skills/atalhos do ChatGPT não estiver comprovadamente disponível. Não criar uma Skill duplicada nem prometer execução por clique antes de validar a plataforma.

## 18.9 Decisão do CEO e início da implementação documental — 2026-11-17

**Decisão:** APROVADO pelo CEO. O CEO aprovou explicitamente o AIO Solution Launcher como arquitetura central de descoberta e acesso e autorizou ação imediata para colocá-lo em prática.

**Escopo autorizado nesta etapa:** implementar o registro central documental inicial, reaproveitando AIO Start & Unified Portal, AIO-SKILL-CATALOG-001, AIO-DOC-INDEX-001 e fontes canônicas existentes. Não criar uma Skill operacional duplicada nem substituir catálogos ou procedimentos existentes.

**Registro central criado:** AIO-SOLUTION-LAUNCHER-REG-001 — Registro Central de Soluções v0.1.

**Inventário inicial:** seis entradas priorizadas (AIO Universal Accelerator, AIO Skill Factory, Visual Atlas Operation & Continuity, Balanced Workspace & Repository Operations, Agent Capability & Role Inventory e Evidence Inventory & Provenance), além de referências aos catálogos e ao índice mestre. Cobertura explicitamente PARTIAL; a lista não é exaustiva.

**Plano atualizado:**

1. **Etapa 1 — DOCUMENTADA:** pesquisa de capacidades, restrições de acesso e arquitetura.
1. **Etapa 2 — APROVADA:** decisão do CEO registrada em 2026-11-17.
1. **Etapa 3 — IMPLEMENTADA PARCIALMENTE:** registro central documental v0.1 criado com seis entradas iniciais; expansão do inventário continua.
1. **Etapa 4 — EM ANDAMENTO:** readback do registro, conferência dos links e validação estrutural.
1. **Etapa 5 — FUTURA / CONDICIONAL:** validação de mecanismos nativos do ChatGPT quando disponíveis para a conta/plataforma; não presumir menu `/` ou invocação nativa no plano Free/Android.
1. **Etapa 6 — NÃO AUTORIZADA NESTA DECISÃO:** desenvolvimento de interface no portal, alteração de aplicação, plugin, integração, automação, publicação ou deploy. Exige escopo e autorização específicos, além de verificação de custo Free e gates técnicos.
**Comportamento obrigatório:** cada entrada deve indicar o mecanismo real de acesso. Abrir uma página ou copiar uma frase não equivale a execução automática. Clique ou acesso não concede aprovação, permissão ou autoridade. A execução continua subordinada às fontes canônicas, aos gates e à decisão do CEO.

**Estados desta atualização:**

- APPROVED: arquitetura e início da implementação documental aprovados pelo CEO.
- IMPLEMENTED: registro documental inicial criado; interface/aplicação ainda não implementada.
- TESTED: testes funcionais dos acionamentos não executados.
- VERIFIED: readback do registro central e dos links será reportado separadamente após conferência.
- SYNCED: nenhuma sincronização externa ou automática realizada.
**Responsável:** agente de apoio documental. CEO mantém autoridade final.
**Prazo:** não definido.
**Critério de conclusão da primeira entrega:** registro central acessível, conteúdo persistido, links canônicos conferidos e limites de acesso/execução explícitos.
**Histórico:** este adendo atualiza o status operacional da proposta registrada nas seções 18.1–18.8. O texto anterior permanece preservado como histórico da fase de investigação e decisão pendente; a decisão de 2026-11-17 e este plano passam a reger a continuidade.

## 18.10 Readback e conferência da primeira entrega — 2026-11-17

**Resultado:** VERIFICADO — readback pós-criação do AIO-SOLUTION-LAUNCHER-REG-001 concluído.

- Título e identidade do registro recuperados.
- Seis entradas LCH-001 a LCH-006 recuperadas.
- Cobertura PARTIAL e backlog de expansão recuperados.
- Estados APPROVED, IMPLEMENTED, TESTED, VERIFIED e SYNCED recuperados sem colapsar seus significados.
- Sete páginas de origem relacionadas às seis entradas foram abertas por fetch; títulos e identidades corresponderam aos destinos registrados.
- A página do registro foi aberta no painel do Notion.
**Limite da verificação:** isso confirma persistência documental, estrutura e correspondência das páginas de origem. Não comprova que cada frase de acionamento execute a Skill, que cada destino esteja acessível em todas as plataformas, nem que exista interface de aplicação funcional.

**Estados atualizados da primeira entrega:**

- APPROVED: sim.
- IMPLEMENTED: sim — diretório documental inicial criado.
- TESTED: não — testes funcionais dos acionamentos não executados.
- VERIFIED: sim — readback e conferência documental concluídos em 2026-11-17.
- SYNCED: não — nenhuma sincronização externa/automática realizada.
## 18.11 Expansão do inventário central e gate de créditos Base44 — 2026-11-17

**Decisão:** CEO aprovou a expansão do inventário para além das seis entradas iniciais e autorizou condicionalmente o uso de créditos gratuitos Base44 disponíveis, sem compra de créditos, upgrade, trial ou gasto. Se não houver saldo gratuito suficiente, a construção visual deve aguardar o próximo ciclo de renovação confirmado.

**Registro atualizado:** AIO-SOLUTION-LAUNCHER-REG-001 — Registro Central de Soluções v0.1.

**Expansão documental registrada:**

- 29 Skills habilitadas no Notion, com páginas recuperadas individualmente.
- 14 módulos oficiais AIO Digital Office, referenciados no Registro Mestre 14M.
- Papéis, cadeiras e capacidades de agentes, preservando a distinção entre função documental e instância ativa.
- Workflows e processos documentados, incluindo fluxo UAA, Finding-to-Remediation-to-Reaudit e GCES.
- Ferramentas MCP expostas e catálogo de 89 tipos de conectores Base44; leitura da aplicação retornou 0 conectores conectados.
- Metadados do AIO Digital Office — Premium Prototype: estado ready, não publicado, agentes/funções vazios, nenhum workflow retornado e somente entidade User no esquema consultado.
**Gate Base44:** consulta em 2026-11-17 retornou limite mensal 25 e uso 21,6; saldo aritmético estimado 3,4. A consulta não confirmou renovação diária. Não iniciar Builder AI enquanto não houver saldo gratuito suficiente confirmado. A autorização condicional não autoriza top-up, upgrade, trial, gasto ou publicação.

**Estados da expansão:**

- APPROVED: sim.
- IMPLEMENTED: sim — inventário documental expandido.
- TESTED: testes funcionais dos acionamentos não executados; leituras de workflows/conectores foram realizadas.
- VERIFIED: sim — readback do Launcher confirmou 29 Skills, 14 módulos e as seções de agentes, workflows, ferramentas e crédito.
- SYNCED: não — nenhuma integração foi conectada nem sincronização configurada.
- Cobertura: PARTIAL; faltam reconciliação por projeto e autenticação efetiva de ferramentas expostas.
**Próximo passo:** concluir a reconciliação documental de agentes, workflows e ferramentas por projeto; depois, avaliar a implementação visual quando o saldo gratuito Base44 for confirmado. A aplicação visual não foi alterada nesta etapa.

## 18.12 Decisão do CEO — Launcher nativo e experiências interna/cliente — 2026-11-17

**Decisão:** o CEO aprovou expressamente que o AIO Solution Launcher seja uma funcionalidade nativa do AIO Digital Office, acessível pelo AIO Hub, e não um site, portal ou aplicação independente. A plataforma principal permanece o AIO Digital Office; o AIO Hub é o ambiente central de operação e navegação.

**Estrutura funcional aprovada do AIO Hub:**

- Dashboard — visão geral e acompanhamento.
- AIO Solution Launcher — descoberta e acesso central às soluções.
- Agentes — catálogo, capacidades e acesso conforme identidade e permissões comprovadas.
- Workflows — processos, fluxos e execução, distinguindo procedimentos documentais de automações reais.
- Módulos e Produtos — acesso às capacidades e produtos do ecossistema.
- Governança — decisões, aprovações, auditorias, riscos e controles.
- Frentes e Soluções Conectadas — navegação contextual para frentes, soluções e fontes canônicas.
**Duas experiências obrigatórias, sobre uma mesma plataforma:**

1. **Visão interna — Administração AIO:** destinada à administração e construção do ecossistema. Poderá apresentar soluções em construção, Skills internas, agentes administrativos, ferramentas, governança, auditorias, controles, dependências e informações operacionais internas. A exposição continua condicionada a identidade, papel, escopo e permissões.
1. **Visão do cliente — Operação:** apresenta somente produtos, módulos, serviços e agentes contratados ou expressamente autorizados para aquele cliente. Não expõe automaticamente Skills internas, agentes administrativos, ferramentas de construção, auditorias internas, dados de outros clientes ou informações confidenciais do AIO.
**Regras de arquitetura e segurança:**

- Uma plataforma principal e uma experiência integrada; não criar um segundo site independente para o Launcher.
- Separar navegação e apresentação de execução: abrir um item não significa executar automaticamente sua capacidade.
- Aplicar autenticação, autorização granular, menor privilégio e isolamento entre clientes/tenants.
- Manter fontes canônicas federadas; o Launcher indexa e direciona, sem duplicar integralmente procedimentos, dados ou registros.
- Preservar a Universal Tool Freedom: interfaces e contratos provider-neutral, soluções substituíveis e portabilidade.
- A experiência do cliente deve ser configurável por contrato, produto, módulo, serviço, agente e permissões efetivamente concedidas.
- A estrutura interna do AIO não deve ser imposta ao cliente como requisito de navegação; apresentar somente o que for relevante e autorizado para sua operação.
**Escopo desta aprovação:** decisão arquitetural e documental. Não autoriza construção visual, alteração técnica do app Base44, implementação de autenticação/RBAC/multi-tenancy, conexão de integrações, ativação de agentes, publicação, deploy, produção, comercialização ou gastos. Essas etapas exigem gates e autorizações próprios. A construção visual permanece futura/condicional à confirmação de créditos gratuitos suficientes e aos demais critérios aplicáveis.

**Estados:**

- APPROVED: sim — decisão expressa do CEO em 2026-11-17.
- IMPLEMENTED: aditivo documental a inserir nas especificações canônicas existentes.
- TESTED: não — nenhuma implementação ou teste funcional realizado.
- VERIFIED: pendente de readback pós-gravação.
- SYNCED: não realizado.
**Responsável:** apoio de arquitetura/documentação. **Autoridade final:** CEO. **Prazo:** não definido.
**Critério de conclusão documental:** esta decisão constar nas especificações do Portal, no registro do Launcher e na arquitetura do AIO Hub, com readback confirmando o conteúdo e os limites de implementação.

### Readback pós-gravação — 2026-11-17

**VERIFIED:** fetch/readback confirmou a presença deste aditivo, da estrutura integrada ao AIO Hub, das duas experiências (Administração AIO e Operação do Cliente), dos requisitos de segregação e dos limites de implementação. O readback confirma persistência e conteúdo textual; não comprova implementação técnica, testes funcionais ou sincronização externa.

**Estados consolidados desta decisão:** APPROVED — sim, pelo CEO; IMPLEMENTED — sim, aditivo documental append-only nos três documentos; TESTED — não, sem implementação/teste runtime; VERIFIED — sim, readback pós-gravação dos três documentos; SYNCED — não realizado.

## Adendo de precedência — AIO Start, Portal, AIO Hub, M01 e Hub Platform — 2026-11-23

Esta especificação v0.1 permanece **DRAFT FOR CEO / TECHNICAL REVIEW**. Sua arquitetura funcional de AIO Start, Portal, CEO/Office Dashboards e Hub Console continua como referência documental; não prova implementação, autenticação real, runtime, policy enforcement, dispatch ou traces.

### 1. Fronteiras vigentes

- **AIO Start:** experiência transversal de intake/orientação e coordenação de iniciativas; não é M15 nem módulo adicional.
- **Ecosystem Portal:** entrada, apresentação e navegação; visibilidade de menu/rota não concede autorização.
- **AIO Hub:** capacidade transversal institucional do AIO Digital Office para inteligência organizacional, comando, controle e coordenação.
- **M01:** Catálogo Funcional e Coordenação de Módulos por mandato CEO-ratificado; o rótulo histórico oficial permanece até decisão separada de nomenclatura.
- **Hub Platform:** domínio técnico compartilhado; **Hub Platform Runtime** é a fronteira lógica técnica para contexto, policy/enforcement, execução e traces, ainda sem instância/SoRs concretos comprovados.
- **Hub Console:** superfície de administração técnica da Hub Platform; não é AIO Hub nem Portal.
- **Project Orchestrator / orchestration in AIO Start:** coordenação funcional de iniciativas, mapeamento de módulos, dependências, handoffs e preparação de solicitações. Não é scheduler/dispatcher nem motor operacional. Uma única autoridade efetiva de scheduling/dispatch por Run permanece obrigatória.
- **Motores operacionais:** especializados e substituíveis; não são selecionados por esta especificação.
### 2. Correção da referência histórica à ratificação

A seção histórica que afirma que a distinção entre M01 institucional e Hub Platform Runtime “remains a proposal requiring ratification” foi supersedida quanto à **direção institucional/funcional** pelas decisões CEO BOC01-CEO-DEC-001 e BOC02-CEO-DEC-001 — APPROVE_ALTERNATIVE_A, e CEO-M01-MANDATE-DEC-001. A distinção AIO Hub/M01/Portal/Hub Platform Runtime está documentalmente aprovada no escopo dessas decisões.

Permanece pendente a **ratificação técnica** de ADR-002, owners/mandatos, SoRs, IdP/issuer, policy engine, instância/runtime, contratos, evidências e gates BOC/TECH. Não transformar aprovação institucional em autorização técnica.

### 3. Estados e limites

AIO Start/Portal e Hub Console continuam superfícies funcionais propostas; o protótipo Base44/HTML e suas verificações estáticas históricas não equivalem a implementação integrada, browser QA, autenticação real, runtime conectado ou produção. A versão oficial do portal, restauração/edição Base44, publicação e integração permanecem dependentes de decisão e autorização próprias.

**Fontes:** ARQ-001 — Arquitetura Consolidada do AIO Digital Office — v1.0; AIO-BOC-DECISION-RESPONSE-REGISTER-001 — Decision Response Capture v0.1; Untitled.

**Estados:** DOCUMENTED — adendo de precedência; VERIFIED — readback pendente; IMPLEMENTED — somente documentação; TESTED — não executado; SYNCED — não realizado.

## Adendo de correção — catálogo único e precedência de navegação — 2026-11-25

**Registro de referência:** AIO-DO-VISUAL-ATLAS-CATALOG-001, §127.2 e §127.3 da fonte canônica.
**Estado:** DOCUMENTALMENTE ALINHADO; especificação funcional ainda em revisão, sem implementação.

### Catálogo e precedência

O catálogo oficial de dez materiais, seus IDs estáveis, títulos, destinos documentais, posições de navegação e relações Anterior/Próximo é mantido exclusivamente em §127.2 da página AIO Digital Office — Atlas Visual do Projeto — Escopo e Registro v1.0.

O Portal Spec não deve manter uma segunda lista editável nem copiar uma ordem independente para cada componente. A tabela existente em §14.3 é uma representação derivada para leitura e deverá ser reconciliada com o catálogo único antes de qualquer implementação.

### Regra obrigatória

- Navegação: 01 → 02 → 03 → 04 → 05 → 06 → 07 → 08 → 09 → 10.
- Produção: 01 → 02 → 06 → 07 → 03 → 04 → 05 → 08 → 09 → 10, somente para planejamento editorial.
- Menu e rotas usam ID estável; posição de produção nunca altera rota, título, anterior ou próximo.
- Destino documental de cada item é a seção correspondente (§9–§18) na página canônica. Deep links individuais não estão confirmados; não fabricar URLs.
- A rota geral `/visual-atlas` continua candidata. Não declarar rotas individuais implementadas.
- A navegação circular é 01 anterior → 10 e 10 próximo → 01.
### Precedência histórica

A sequência de §21 e os registros NAV-001/NAV-002 de 2026-11-15 que indicavam 01, 02, 06, 07, 03, 04, 05, 08, 09, 10 estão SUPERSEDIDOS para navegação pela decisão §96, de 2026-11-16, e pela consolidação §127. Nenhum registro histórico deve ser apagado; referências antigas devem ser identificadas como supersedidas.

### Limite de estado

Esta correção atualiza a especificação documental. Não altera Base44, código, rotas, menus de runtime, integração, deploy ou publicação. Testes de clique/regressão no portal continuam não realizados nesta ação.

## Adendo de esclarecimento arquitetural — hierarquia AIO Atlas / Visual Atlas / Menu — 2026-11-25

**Registro:** AIO-DO-ATLAS-HIERARCHY-001
**Autoridade:** CEO — aprovação expressa em 2026-11-25
**Estado:** APPROVED — esclarecimento de posicionamento e nomenclatura
**Modo:** documental, append-only; preserva versões e decisões anteriores.

### 1. Decisão e terminologia obrigatória

Ficam separados três níveis, que não são produtos concorrentes nem três sistemas independentes:

1. **Capacidade transversal — Inteligência Visual e Navegação (referência histórica: “AIO Atlas”).** É a capacidade arquitetural compartilhada do AIO Digital Office, fora dos 14 módulos. O rótulo “AIO Atlas” é um identificador histórico/arquitetural dessa capacidade; não deve ser apresentado como produto, aplicativo, módulo, dashboard ou ambiente independente.
1. **Instância documental — AIO Digital Office — Visual Atlas.** É a instância concreta em uso nesta frente: conjunto de dez materiais visuais/documentais, com fontes canônicas, evidências, estados e navegação. É o nome que deve ser usado na experiência e na comunicação operacional com o CEO.
1. **Interface — Menu de Navegação do Visual Atlas.** É somente a interface de acesso aos dez materiais e aos controles Menu / Anterior / Próximo. Não é produto, instância separada, fonte de dados ou camada de autoridade.
### 2. Para que a capacidade transversal foi originalmente concebida

A decisão ADR-001 de 2026-11-09 criou a capacidade transversal para evitar que cada módulo ou projeto desenvolvesse seu próprio mecanismo duplicado de visualização, descoberta e navegação. O conceito previa três escalas reutilizáveis:

- Global: visão do ecossistema e das relações gerais.
- Módulo: visão contextual de um módulo, suas capacidades, processos e documentos.
- Projeto: visão documental e de evidências de um projeto.
A intenção era reutilizar uma capacidade comum, preservando as fontes canônicas e os limites de cada domínio. O registro ADR-001 citou o Atlas Visual do AIO Prop Intelligence como exemplo de aplicação no nível Projeto. Essa referência histórica não significa que exista hoje uma plataforma AIO Atlas independente, nem autoriza criar outras instâncias. Nesta frente, a instância concreta em uso é o **AIO Digital Office — Visual Atlas**.

### 3. Hierarquia oficial

```plain text
AIO DIGITAL OFFICE
└── Capacidade transversal: Inteligência Visual e Navegação
    └── Identificador arquitetural histórico: “AIO Atlas”
        └── Instância documental desta frente:
            AIO Digital Office — Visual Atlas
            ├── Material 01
            ├── Material 02
            ├── Material 03
            ├── Material 04
            ├── Material 05
            ├── Material 06
            ├── Material 07
            ├── Material 08
            ├── Material 09
            └── Material 10
                └── Interface: Menu de Navegação
                    ├── Abrir material
                    ├── Menu
                    ├── Anterior
                    └── Próximo
```

A interface é uma parte da experiência da instância, não um nível institucional adicional. Os dez materiais são conteúdos/destinos documentais; não são dez módulos.

### 4. Regras obrigatórias para todos os documentos e diagramas desta frente

- Mostrar a capacidade transversal como componente/capacidade estratégica transversal, fora da caixa/lista dos 14 módulos.
- Mostrar o **AIO Digital Office — Visual Atlas** como instância documental dessa capacidade no contexto do AIO Digital Office.
- Mostrar o menu como interface/índice de navegação subordinado ao Visual Atlas.
- Não desenhar “AIO Atlas” como produto independente, aplicativo autônomo, módulo M15, dashboard, sistema de registro ou quarto domínio.
- Não usar “AIO Atlas”, “Visual Atlas” e “Menu” como sinônimos.
- Em títulos de interface, menus e comunicação operacional, usar **Visual Atlas** ou **AIO Digital Office — Visual Atlas**. Reservar “AIO Atlas” para referências históricas/arquiteturais à capacidade transversal.
- Quando um diagrama exigir concisão, usar: **Capacidade transversal → Instância: Visual Atlas → Interface: Menu**.
- Preservar os nomes, IDs, destinos e conteúdo dos dez materiais; esta decisão não os renomeia nem os altera.
- A capacidade transversal é reutilizável em tese; qualquer nova instância Global, de Módulo ou de outro Projeto exige contexto, fonte canônica e autorização próprios. Não presumir que essas instâncias estejam implementadas.
### 5. Limites de autoridade e execução

A capacidade não possui fonte canônica concorrente, não altera dados de origem, não aprova decisões, não executa processos, não orquestra agentes e não substitui Portal, dashboards, Hub Console ou sistemas-fonte. Sua função é apresentar, contextualizar e navegar informações autorizadas, com proveniência e estado explícitos.

### 6. Estado

- Hierarquia conceitual e terminologia: **APPROVED** pelo CEO em 2026-11-25.
- Atualização documental: autorizada e registrada por adendos append-only.
- Diagramas gráficos existentes: não redesenhados nesta ação; regra de representação estabelecida para revisão/atualização documental subsequente.
- Implementação de produto/app/runtime: não autorizada.
- Testes e sincronização: não declarados.
**Critério de conclusão documental:** ADR, arquitetura, fonte do Visual Atlas, Skill operacional e Portal Spec devem convergir para esta hierarquia e não apresentar o AIO Atlas como produto independente.

## AIO-DO-VISUAL-ATLAS-NAV-001 — Experiência Integrada de Navegação — 2026-11-25

**Origem:** Problema 05 identificado pelo CEO e aprovado para resolução documental em 2026-11-25.
**Prioridade:** IMPORTANTE.
**Escopo:** especificação funcional da experiência integrada do AIO Digital Office — Visual Atlas.
**Modo:** documental, append-only. Implementação reservada a fase posterior.

### 1. Problema e objetivo

O menu conversacional atual permite abrir materiais por comandos, mas isso não comprova uma aplicação com navegação persistente, continuidade entre visitas, busca, histórico de visualização ou atualização automática. A experiência futura deverá funcionar como uma interface única e coerente, sem depender de comandos de conversa para cada deslocamento.

O objetivo é transformar o acesso aos dez materiais em uma experiência navegável e contextual, preservando as fontes canônicas e as regras de autorização, proveniência e validade documental já aprovadas.

### 2. Hierarquia e limites

- Capacidade transversal: Inteligência Visual e Navegação (referência histórica: “AIO Atlas”).
- Instância documental: **AIO Digital Office — Visual Atlas**.
- Interface subordinada: **Menu de Navegação do Visual Atlas**.
- Os dez materiais continuam sendo destinos/conteúdos documentais da mesma instância; não são dez módulos ou aplicações.
- O Visual Atlas é uma camada de apresentação e navegação, não uma nova fonte de verdade, sistema de registro, orquestrador, autoridade de aprovação ou cópia soberana dos documentos.
- A fonte original permanece soberana. A interface deve apresentar referências e conteúdo somente dentro das permissões efetivas da fonte.
### 3. Modelo funcional da experiência futura

**3.1 Estrutura persistente**

- Cabeçalho persistente com identidade “AIO Digital Office — Visual Atlas”, contexto do escritório/projeto ativo e controles globais.
- Navegação lateral ou painel de índice persistente, recolhível, com os dez materiais na ordem canônica 01–10.
- Área principal de conteúdo para o material selecionado.
- Breadcrumbs que mostrem o caminho de contexto autorizado, sem revelar metadados de recursos não autorizados.
- Controles consistentes de Menu, Anterior e Próximo; navegação circular 01↔10 conforme catálogo canônico.
- Estado visual inequívoco do material ativo e indicação de carregamento, erro ou indisponibilidade.
**3.2 Retorno ao contexto**

- Ao sair de um material para busca, menu ou outro destino e retornar, preservar o contexto de navegação quando ainda autorizado: material, seção/âncora e posição de leitura, quando tecnicamente viável.
- Oferecer “Continuar de onde parei” e “Voltar ao resultado anterior” apenas quando houver estado válido e autorização atual.
- Mudança de escritório, projeto, identidade ou permissão invalida a restauração automática do contexto anterior até nova autorização.
- Não usar histórico ou cache como prova de permissão.
**3.3 Histórico de visualização**

- Prever área “Recentes” com materiais efetivamente abertos, data/hora da última visualização e ponto de retorno disponível.
- Separar histórico pessoal de histórico compartilhado; o padrão proposto é pessoal e vinculado à identidade autenticada.
- Registrar somente metadados mínimos necessários à continuidade. Não copiar conteúdo dos documentos para o histórico.
- Respeitar retenção, privacidade, segregação entre escritórios/projetos e autorização por recurso.
- Histórico indisponível ou não autorizado não deve impedir a navegação normal.
**3.4 Busca**

- Busca global nos dez materiais e, somente quando houver contrato e autorização próprios, em metadados/conteúdo das fontes vinculadas.
- Resultados devem indicar material, seção, trecho permitido e estado documental da fonte, com navegação direta ao ponto autorizado.
- Filtros e sugestões não podem revelar existência, títulos, contagens ou metadados de recursos sem autorização.
- Distinguir “nenhum resultado”, “busca parcial”, “fonte não consultada”, “acesso negado” e “serviço indisponível”; não converter falha em resultado vazio.
- A busca não altera nem substitui a fonte original.
**3.5 Atualização e validade**

- Distinguir atualização da interface, atualização do índice e atualização da fonte original.
- A experiência poderá verificar fontes ao abrir/atualizar um material e apresentar estado por fonte conforme AIO-DO-VISUAL-ATLAS-FRESHNESS-001.
- “Atualização automática” futura deverá ser especificada por fonte, evento, frequência/TTL, owner, autorização, custo, falha, observabilidade e mecanismo de revogação.
- Não exibir selo global “atualizado”; não prometer tempo real ou sincronização contínua sem evidência.
- Sem contrato, conexão e autorização técnica, manter atualização manual/sob demanda e declarar a última consulta conhecida.
### 4. Estados de interface e tratamento de erros

A interface deverá prever, no mínimo:

- **CARREGANDO:** solicitação em andamento, sem apresentar conteúdo antigo como atual.
- **DISPONÍVEL:** material carregado e autorização válida.
- **SEM RESULTADOS:** consulta concluída sem correspondências autorizadas.
- **RESULTADOS PARCIAIS:** parte das fontes não pôde ser consultada; indicar a limitação sem expor itens protegidos.
- **ACESSO NEGADO:** resposta genérica, sem confirmar existência ou ausência do recurso.
- **INDETERMINADO:** autorização não comprovada; fail-closed.
- **FONTE INDISPONÍVEL:** fonte ou serviço não respondeu; permitir tentar novamente sem fallback permissivo.
- **DESATUALIZADO / VALIDADE INDETERMINADA:** apresentar estado da fonte e horário da última consulta, sem selo global.
- **CONFLITO DE VERSÃO:** interromper afirmações dependentes da fonte conflitante e apontar necessidade de reconciliação.
- **SESSÃO EXPIRADA:** solicitar autenticação novamente, sem restaurar conteúdo protegido antes de revalidar permissões.
- **ERRO DE NAVEGAÇÃO / DESTINO NÃO RESOLVIDO:** oferecer retorno seguro ao menu, sem inventar rota ou confirmar recurso protegido.
- **ERRO DE REDE / TEMPO ESGOTADO:** permitir nova tentativa e preservar contexto apenas se isso não comprometer segurança ou validade.
Mensagens ao usuário devem ser claras e acionáveis, mas genéricas quando detalhes puderem revelar a existência de recursos. Logs técnicos, quando futuramente autorizados, devem ter acesso segregado e não podem vazar metadados para usuários não autorizados.

### 5. Critérios de aceite documental para a fase de implementação

1. O usuário consegue percorrer os dez materiais em uma interface única, com menu persistente e Anterior/Próximo coerentes com o catálogo canônico.
1. O usuário consegue retornar ao material, seção e contexto anterior quando a sessão e a autorização ainda forem válidas.
1. Existe especificação de histórico pessoal de visualização, com minimização de dados, retenção e segregação definidas.
1. A busca diferencia ausência de resultados de falha, acesso negado, indisponibilidade e resultado parcial.
1. Cada resultado de busca e cada abertura respeitam autorização por recurso/atributo e a autoridade da fonte original.
1. Os estados de validade documental são exibidos por fonte, sem selo global de atualização.
1. Falhas de fonte, autorização, rede ou sessão operam em fail-closed e não expõem conteúdo ou metadados protegidos.
1. A interface não cria cópia soberana, rota inventada, integração presumida ou promessa de atualização contínua.
1. A hierarquia Capacidade transversal → Instância Visual Atlas → Interface Menu permanece explícita.
1. Os dez IDs, nomes, ordem e destinos continuam vinculados ao catálogo canônico §127.2.
### 6. Referência “Blend Clubs”

O CEO indicou “Blend Clubs” como referência de consistência para a experiência. A busca realizada nas fontes Notion consultadas não localizou uma especificação, URL ou registro que identifique precisamente essa referência. O nome fica preservado como referência fornecida, mas seus padrões visuais/funcionais não são presumidos nem copiados nesta especificação. A comparação detalhada dependerá da identificação da referência exata na fase de design.

### 7. Relação com o Portal Spec\n\nO Portal Spec deve tratar o Visual Atlas como uma experiência integrada subordinada ao AIO Digital Office. O catálogo de materiais permanece centralizado na fonte canônica; o Portal Spec não deve criar uma segunda lista editável, rotas independentes não verificadas ou uma implementação paralela. Os requisitos desta especificação deverão ser incorporados ao detalhamento de UX/rotas somente em fase posterior autorizada.\n\n### 8. Fases e limites de autorização

- **Fase atual — especificação documental:** aprovada e autorizada. Inclui requisitos, estados, critérios de aceite e alinhamento das fontes documentais.
- **Fase posterior — design detalhado/protótipo:** não iniciada nesta atualização; deverá respeitar os requisitos aqui registrados e a governança vigente.
- **Fase posterior — implementação, integração, persistência, busca indexada, atualização automática e testes:** não autorizada por esta decisão. Exige escopo técnico, contratos, owners, segurança, custos/entitlements e autorização específica do CEO.
- Não alterar Portal, Base44, código, rotas, runtime, integrações ou produção nesta etapa.
### 9. Estados desta atualização

- **APPROVED:** resolução documental e especificação da experiência aprovadas pelo CEO em 2026-11-25.
- **DOCUMENTED:** adendo append-only registrado nesta etapa.
- **IMPLEMENTED:** não implementado em aplicação/runtime.
- **TESTED:** não testado tecnicamente.
- **VERIFIED:** readback pós-gravação confirmado em 2026-11-25; o registro AIO-DO-VISUAL-ATLAS-NAV-001 e seus requisitos principais foram recuperados nesta página.
- **SYNCED:** não realizado; nenhuma sincronização ou integração foi configurada.
**Próxima ação documental:** manter esta especificação como requisito canônico da navegação do Visual Atlas e, quando a fase de design for autorizada, produzir o desenho de telas/fluxos e a matriz de estados sem iniciar implementação.

## Adendo de reconciliação — entrada, retomada e coordenação funcional — 2026-11-26

**Origem:** reconciliação documental aprovada pelo CEO em 2026-11-26; ver AIO-IF-RECON-001 — Global Interface Contract Reconciliation — v0.1 Draft e Jornada Funcional do Usuário — AIO Digital Office — RASCUNHO v0.3 — 2026-11-22.

1. **Caminhos de entrada vigentes:** (a) selecionar uma oportunidade do catálogo; ou (b) apresentar uma ideia própria. O modelo histórico de três caminhos registrado no MPRF não deve ser apresentado como a experiência de entrada atual nos pontos em que conflitar com esta decisão mais recente.
1. **Retomada:** continuar uma iniciativa/projeto já existente significa reabrir seu Client Workspace e preservar contexto, documentos, decisões, entregáveis, evidências e histórico. Não constitui uma terceira rota de entrada.
1. **Projeto externo previamente estruturado:** importação ou incorporação como rota autônoma não está aprovada; exige decisão específica do CEO. Materiais existentes podem ser considerados como contexto/evidência dentro de uma das duas rotas vigentes, sem criar identidade ou dossiê duplicado.
1. **Project Orchestrator (§5.5):** interpretar como coordenação funcional da iniciativa — mapear capacidades, módulos, dependências e handoffs, preparando solicitações rastreáveis. Não é scheduler, dispatcher ou motor operacional. A autoridade operacional de orquestração pertence à ferramenta especializada selecionada (Paperclip), dentro de políticas, grants e aprovações aplicáveis; Hub Platform mantém policy enforcement e execução técnica. AIO Hub conserva autoridade institucional transversal.
1. **Limites:** este adendo é documental. Não ratifica a especificação v0.1, não seleciona IdP/SoR, não prova UX, runtime, integração ou dispatch e não autoriza implementação, testes, publicação ou produção.
**Estados:** APPROVED — direção atual de dois caminhos e semântica de retomada; DOCUMENTED — este adendo após gravação/readback; IMPLEMENTED — somente atualização documental; TESTED — não; VERIFIED — readback textual confirmado em 2026-11-26; SYNCED — não declarado.

## Reconfirmação do CEO — autonomia técnica e continuidade sem microaprovações — 2026-11-27

**Status:** APPROVED — confirmação explícita do CEO nesta conversa; reforça e consolida as diretrizes de autonomia e delegação técnica já registradas em 2026-11-23 e 2026-11-26.

- Em qualquer tarefa definida e autorizada, o assistente deve recuperar o contexto e executar a maior sequência técnica/documental viável na mesma sessão, até concluir o escopo ou encontrar uma barreira real.
- Não solicitar ao CEO comandos repetidos de continuidade, nem interromper a cada etapa com “continuar”, “avançar”, “próxima etapa” ou aprovação de rotina.
- O assistente assume análise, investigação, escolha técnica, ferramentas, arquitetura, implementação autorizada, testes autorizados, correções, documentação, verificação e registro de evidências.
- Não transferir ao CEO escolhas de linguagem, framework, biblioteca, comando, método ou detalhe técnico. Apresentar recomendação principal em linguagem de negócio e explicar impactos, riscos e benefícios.
- O CEO permanece autoridade humana final para estratégia, prioridades, decisões institucionais e ações reservadas. Escalar somente quando houver decisão/autoridade real necessária, risco que exija aceitação, recurso pago, contrato, credencial, acesso/permissão, integração externa, compartilhamento, publicação, deploy, ação destrutiva/irreversível ou gate específico ainda não autorizado.
- Quando uma dependência estiver bloqueada, isolar apenas essa parte, registrar a razão e prosseguir com todas as tarefas independentes que continuem autorizadas e seguras.
- A continuidade automática não amplia o escopo nem revoga restrições de projeto, incluindo modo manual/documental, exclusão do Neon, gates P0, ausência de autorização para produção e proibição de ações destrutivas sem autorização específica.
- Entregar resultado consolidado, evidências e estados APPROVED / IMPLEMENTED / TESTED / VERIFIED / SYNCED distintos. Não alegar conclusão sem readback ou evidência adequada.
**Fonte:** confirmação expressa do CEO nesta conversa em 2026-11-27: não exigir ações repetidas de continuidade; conduzir a tarefa ao máximo possível numa sessão; o trabalho técnico é responsabilidade do assistente; o CEO decide e aprova/rejeita apenas as matérias que lhe competem.

## Correção de destino — registro operacional inserido por engano — 2026-11-27

A seção imediatamente anterior intitulada “Reconfirmação do CEO — autonomia técnica e continuidade sem microaprovações — 2026-11-27” foi inserida nesta página por engano de identificação do destino. Ela não pertence à especificação AIO Start & Unified Portal e não deve ser interpretada como requisito, decisão ou alteração desta especificação.

O texto foi preservado por append-only e não foi removido. Seu destino canônico correto é o Agent Operating Guide: Untitled. A regra já está registrada nas diretrizes globais desse Guide; a confirmação desta conversa será registrada lá.

## Corrigendum — Project Orchestrator e precedência OpenBot First — 2026-11-29

A frase do item 4 do adendo de 2026-11-26 que atribui a autoridade operacional de orquestração à ferramenta especializada selecionada (Paperclip) fica SUPERADA na leitura corrente pela decisão CEO OpenBot First de 2026-11-27.

- Project Orchestrator (§5.5) continua sendo coordenação funcional da iniciativa: mapear capacidades, módulos, dependências e handoffs, preparando solicitações rastreáveis. Não é scheduler, dispatcher nem motor operacional.
- OpenBot é a primeira plataforma/host a avaliar na fase atual; P0.2 permanece BLOCKED por insuficiência de least-privilege/enforcement no ambiente examinado. Agentes AIO permanecem HOLD/BLOCKED para criação, configuração e habilitação.
- O dispatch permanece manual/supervisionado até evidência local de comportamento nativo seguro e persistente.
- Paperclip passa a ser interpretado como control/run layer futuro, condicionado a necessidade comprovada, avaliação local e autorização específica; não está instalado/integrado/ativo.
- AIO Hub conserva autoridade institucional; Hub Platform mantém policy enforcement e execução técnica; Portal permanece entrada, apresentação e navegação, sem autoridade de autorização.
Este corrigendum altera somente a leitura operacional da frase de 26/11; não altera os dois caminhos de entrada, a retomada de Client Workspace, o MPRF, a jornada, o escopo do Portal ou os limites de autorização.

### Readback pós-gravação — Project Orchestrator / OpenBot First — 2026-11-29

Fetch posterior confirmou a presença do corrigendum e a substituição de precedência da frase de 26/11. VERIFIED: readback textual; os dois caminhos de entrada e a retomada de Client Workspace permanecem inalterados; nenhum dispatch nativo, agente ou integração foi testado/ativado.


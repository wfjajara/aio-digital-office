# DPF — Adaptive Master Checklist & Requirement Applicability System v1.0

**Document ID:** DPF-CHECKLIST-001
**Version:** 1.0
**Status:** CEO APPROVED — DOCUMENTED BASELINE
**Authority:** DPF Master System & Governance v1.0

# 1. Purpose

Define the global checklist and the adaptive engine that generates a tailored checklist for each digital product, project or internal module. A product-specific checklist is never a disconnected or competing standard.

# 2. Adaptive checklist architecture

Three layers:

1. Global Master Checklist: shared baseline of universal requirements.
1. Adaptive Requirement Applicability Engine: classifies each global requirement against the product context.
1. Product-Specific Checklist: inherits all applicable global requirements and adds justified product-specific requirements.
The checklist adapts to product type, purpose, users, business model, complexity, technology, jurisdiction, data sensitivity, risk, lifecycle stage, dependencies and operating model.

# 3. Applicability classification

APPROVED is a separate decision state, not an applicability class.

# 4. Separate control dimensions

For every requirement record:

- Applicability classification.
- Approval state and approving authority.
- Execution state: Not Started, In Progress/Partial, Completed, Blocked.
- Verification state: Not Verified, QA Passed, Failed, Revalidation Required.
- Evidence references and freshness.
- Owner role, dependencies, risk, priority and change history.
A requirement can be approved but not implemented; implemented but not tested; tested but not independently verified.

# 5. Global requirement domains

The checklist must cover, when applicable:

1. Product purpose, problem, users and value proposition.
1. Market research, competition and demand validation.
1. Business model, monetization and investment feasibility.
1. Product scope, requirements, UX and accessibility.
1. Architecture, engineering, data and integrations.
1. AI models, agents, orchestration and automation.
1. Identity, permissions, privacy and security.
1. Reliability, resilience, backup and disaster recovery.
1. Testing, independent QA and release management.
1. Operations, support, customer success and service quality.
1. Finance, cost, revenue, margin and unit economics.
1. Analytics, observability, KPIs and decision intelligence.
1. Documentation, change control and knowledge reuse.
1. Legal, regulatory, contractual and jurisdictional review.
1. Lifecycle, portfolio, pause, resume and exit governance.
1. Autonomy and scalability assessment.
# 6. Adaptive engine workflow

1. Capture the product profile.
1. Classify product and operating context.
1. Select applicable global requirements.
1. Evaluate conditional triggers.
1. Add product-specific requirements.
1. Record N/A justifications and recommendations.
1. Assign owner roles, priorities and dependencies.
1. Define acceptance criteria and required evidence.
1. Generate stage-specific work packages.
1. Reassess when scope, features, technology, market, risk, jurisdiction or lifecycle changes.
The engine may recommend changes but cannot silently remove mandatory requirements or approve reserved exceptions.

# 7. Idea Lab-specific checklist profile

The DPF Idea Lab Central is an internal AIO Digital Office module. Its specific checklist must include:

- Idea intake and unique identity.
- Source, submitter/owner role and timestamp.
- Problem, target user, proposed value and evidence.
- Classification, tags, duplicates and related ideas.
- Feasibility, market/reference research and uncertainty.
- Strategic fit and portfolio impact.
- Cost, expected value and investment gate.
- Priority, dependencies and risk.
- CEO decision and decision rationale.
- Conversion to an authorized project/product only after approval.
- Lifecycle, maturity, compliance and evidence.
- Audit trail, access controls, retention and data quality.
- Agent roles, autonomy envelope and escalation rules.
- Scalability, capacity, reliability and operating cost.
- Seven Standard Work control moments.
- Continuity record for every material action.
# 8. Priority and remediation

Use P0 Emergency, P1 High, P2 Medium, P3 Low. Priority must be justified by impact, urgency, likelihood, dependencies and exposure. Group work by dependency and avoid parallelizing excessive remediation that increases risk.

# 9. Acceptance and evidence

Every checklist item must have a testable acceptance criterion and evidence expectation. Evidence may include inspected code, test results, execution traces, logs, readback, hash/integrity checks, screenshots with context, QA reports and verified integration results. A screenshot alone does not prove functionality.

# 10. Retrospective audit integration

The Portfolio Retrospective Audit & Project Compliance Program uses the applicable global checklist version to assess existing projects. It produces:

- Project identification and historical record.
- Current status and maturity.
- Compliance report and matrix.
- Non-compliance and gap register.
- Risk and blocker register.
- Adaptive regularization checklist.
- Prioritized remediation roadmap.
- Evidence and verification register.
- Final compliance assessment.
Do not repeat work already evidenced as completed and verified. Revalidate old evidence when freshness or applicability is uncertain.

# 11. Completion formula

Verified compliance = (applicable requirements completed and verified / total applicable requirements) × 100.

Declared completion without verification may be reported separately, never substituted for verified compliance. N/A items are excluded only when justified and traceable. Unverified applicable items remain in the denominator.

# 12. Change governance

Each product records the exact global checklist version and its product-specific derivative. Global changes trigger impact analysis; they do not silently rewrite existing project baselines. CEO approval is required for reserved exceptions and material changes to mandatory policy.

**Current disposition:** checklist architecture and rules documented. A functioning adaptive engine, project checklists, QA automation and cross-project synchronization require separate implementation evidence.

# Canonical document links and synchronization

- Master authority: DPF — Digital Product Factory Master System & Governance v1.0
- Adaptive checklist: DPF — Adaptive Master Checklist & Requirement Applicability System v1.0
- Technical and operational architecture: DPF — Technical & Operational Architecture v1.0
- Idea Lab module charter: DPF Idea Lab Central — Official Internal Module Charter & Operational Register v1.0
The Master System governs the other documents. The Checklist operationalizes global requirement applicability and retrospective compliance. The Architecture defines the operating and technical boundaries. The Idea Lab charter defines the internal module and its live intake register.

# Operational Universal Requirement Applicability Matrix

The live global register is maintained here:

This register is the structured source for global requirement definitions and applicability decisions. Each project-specific checklist must retain the source requirement ID/version. The retrospective audit reads the same applicability, approval, execution and verification dimensions; no item is considered compliant merely because it is approved or marked completed without verification.

# Version history and current baseline

This v1.0 document is preserved as a historical baseline. The current complete consolidated edition is Untitled. The v1.1 edition incorporates later approved requirements and is the current reference for new product-specific checklist derivation.

# Current implementation references — 01/11/2026

The CEO approved complete population of the global requirement matrix, automatic generation of product-specific checklists, and independent QA.

- Current approved content baseline: Untitled.
- Global requirement source: DPF Universal Requirement Applicability Matrix — Global Requirement Register.
- Product-specific output register: Untitled.
- Generator specification: DPF Adaptive Checklist Engine — Generation Specification v1.0.
- Independent QA plan: DPF Independent QA — Matrix & Adaptive Checklist System Test Plan v1.0.
The generator runtime is not yet implemented; product-specific checklists have not yet been generated for live portfolio products; independent QA sign-off remains pending. Duplicate rows are flagged NONCANONICAL and retained for audit. Final matrix reconciliation is pending because the workspace query allowance was reached.

## UAA — reconciliação quantitativa e crosswalk do Global Requirement Register — 2026-11-24

**Fontes lidas:** AI Digital Product Master Checklist v1.1 (baseline documental aprovada por decisão CEO registrada nesta página-fonte em 19/11/2026); DPF Universal Requirement Applicability Matrix — Global Requirement Register (visualização Default, duas páginas, 176 registros); DPF Adaptive Checklist Engine — Generation Specification v1.0; decisão CEO de 13/11/2026 sobre soberania de memória e portabilidade.

### 1. Resultado quantitativo adjudicado

A leitura paginada da visualização Default retornou 176 registros (100 + 76). A classificação por conteúdo e correspondência de títulos produziu:

**Reconciliação:** 125 + 24 + 1 = **150 requisitos canônicos**; 25 duplicatas reais + 1 registro QA_ONLY = 26 registros não normativos; 150 + 26 = 176 registros físicos. O total de 150 pretendidos está reconciliado por classificação documental e crosswalk; nenhum registro foi apagado, alterado ou arquivado.

### 2. As 25 duplicatas reais — pares confirmados

Os registros abaixo repetem exatamente o título de um requisito canônico já existente:

### 3. Crosswalk das 24 entradas únicas marcadas incorretamente

Os 24 registros não têm outro título idêntico no registro e correspondem a controles substantivos da Checklist v1.1. O mapeamento abaixo identifica a seção-fonte para rastreabilidade:

### 4. Disposição e limites de alteração

- A marcação inicial DUPLICATE_NONCANONICAL é válida para os 25 pares exatos listados na seção 2, mas não para os 24 registros únicos da seção 3.
- O ID 202 permanece canônico conforme a decisão CEO de 13/11/2026; sua nota contextual não é uma marcação de duplicata do próprio registro.
- O ID 51 permanece QA_ONLY e fora do total normativo.
- **Não foram alteradas propriedades, títulos, tags, estados ou páginas de requisito.** A correção de marcações existentes requer alteração de propriedades no banco e fica registrada como ação documental posterior, preservando os valores originais/histórico até autorização específica para a alteração.
- A Checklist v1.1 está aprovada como baseline documental. Esta reconciliação não aprova aplicabilidade por produto, execução, implementação, teste, QA independente, checklist derivada ou release.
- A consulta SQL estava indisponível por limite de uso do workspace; a reconciliação foi realizada pela visualização Default paginada, sem SQL. A visualização retornou todas as 176 linhas (has_more=false na segunda página).
### 5. Resultado N3

- **DOCUMENTED:** crosswalk quantitativo e classificação 150 + 25 duplicatas reais + 1 QA_ONLY.
- **VERIFIED:** leitura de 176 linhas em duas páginas; correspondência exata dos 25 pares; 24 entradas únicas mapeadas às seções da Checklist v1.1; leitura da decisão CEO que ratifica a baseline v1.1.
- **IMPLEMENTED:** nenhuma alteração no banco ou runtime.
- **TESTED:** nenhuma validação técnica; o registro QA_ONLY permanece apenas como evidência histórica.
- **SYNCED:** não realizado.
**Próxima ação documental:** preparar correção append-only das propriedades dos 24 registros indevidamente marcados, preservando os valores originais em trilha de auditoria; não apagar nem arquivar qualquer linha. A correção das propriedades permanece separada deste crosswalk e não foi executada nesta rodada.

## UAA — execução da correção das 24 marcações indevidas — 2026-11-24

**Autorização:** autorização explícita do CEO recebida nesta conversa em 2026-11-24 para corrigir as 24 propriedades, preservando integralmente o histórico.

**Resultado:** 24/24 registros globais atualizados com sucesso, usando o identificador de página de cada linha da database. A única propriedade alterada em cada registro foi **Product-Specific Notes**. A marcação incorreta foi substituída por nota de reconciliação que registra a seção correspondente da Checklist v1.1, a condição de requisito único e a referência ao registro de reconciliação onde o marcador anterior permanece preservado.

**IDs corrigidos:** REQ-52, REQ-56, REQ-57, REQ-58, REQ-62, REQ-67, REQ-69, REQ-70, REQ-74, REQ-75, REQ-76, REQ-78, REQ-81, REQ-82, REQ-83, REQ-86, REQ-87, REQ-88, REQ-89, REQ-96, REQ-99, REQ-102, REQ-103 e REQ-108.

**Preservação:** nenhuma linha foi apagada, arquivada ou recriada. Requirement ID, título, Applicability, Approval State, Execution State, Verification State, Domain, Priority, Owner Role, Evidence Summary, Evidence URL, Source Version e demais propriedades não foram alteradas. O marcador original exato — “DUPLICATE_NONCANONICAL — duplicate row created during interrupted initial batch. Exclude from canonical matrix counts and checklist generation. Retained, not deleted, to preserve audit trace.” — permanece transcrito neste histórico para auditoria. Os 25 pares de duplicatas reais e o registro QA_ONLY permanecem inalterados.

**Readback:** fetch individual pós-gravação confirmou a nota RECONCILED 2026-11-24 nos 24/24 registros (8 + 8 + 8). Este readback verifica presença textual das propriedades, não auditoria independente nem integridade criptográfica.

**Limitação:** a ferramenta Query Data Source estava sem allowance de rows/SQL nesta sessão. Nenhuma tentativa de trial ou upgrade foi iniciada. A correção e o readback foram concluídos por atualização e fetch individual das 24 páginas.

### Estados

- APPROVED: autorização do CEO para a correção das 24 propriedades.
- DOCUMENTED: crosswalk e trilha de correção registrados nesta página.
- IMPLEMENTED: 24 propriedades Product-Specific Notes corrigidas.
- TESTED: nenhum teste técnico/runtime executado ou necessário para esta correção documental.
- VERIFIED: readback individual 24/24 confirmado; sem verificação independente.
- SYNCED: não realizado.
## Adendo — Requisitos de intake e composição de equipes (DPF / AIO Capability & Team Composition)

**Data:** 2026-11-24
**Estado:** DOCUMENTADO; requisitos adaptativos candidatos à aplicação conforme tipo de produto, serviço, negócio ou demanda de cliente.

Adicionar ao domínio de requisitos globais, quando aplicável:

- Demand intake e classificação do solicitante, cliente, produto, projeto e tipo de entrega.
- Decomposição em capabilities independentes de fornecedor e critérios de aceite por entregável.
- Consulta a Capability Registry, Agent Registry, Squad Catalog e Tool Catalog.
- Reuso, detecção de duplicidade e justificativa para criação de novas especialidades.
- Validação de identidade, versão, escopo, licença, dependências, permissões, custos e evidências.
- Composição proporcional à fase, risco, escopo e prazo; não presumir equipe fixa por cliente.
- Segregação de dados, contexto, código, documentos e segredos entre clientes e projetos.
- Definição de owner, interfaces, handoffs, ambiente/room candidato e dispatcher único por Run.
- Aprovação antes de grants, atribuição, execução, integração ou compromisso externo.
- Registro de gaps confirmados, gaps de evidência e itens não aplicáveis com justificativa.
A aplicabilidade segue as classes MANDATORY, CONDITIONAL, RECOMMENDED, OPTIONAL e NOT APPLICABLE já definidas nesta baseline. A inclusão desta lista não torna todos os itens obrigatórios para todo produto; o DPF Adaptive Requirement Applicability Engine determina aplicabilidade e justifica exceções.


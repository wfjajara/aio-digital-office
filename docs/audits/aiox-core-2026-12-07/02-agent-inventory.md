# Fase 2 — Inventário completo da equipe de agentes

- **Data:** 2026-12-07 · **Versão oficial de referência:** `SynkraAI/aiox-core` v5.4.1 · **Instalada:** espelhos gerados, sem pin (ver `01-identification.md`)
- **Evidências:** `~/.agents/skills/AIOX/agents/*/SKILL.md` (12), `~/.claude/agents/*.md` (10), `~/.claude/commands/AIOX/agents/*.md` (12), `~/.claude/skills/AIOX/agents/*/SKILL.md` (12), `~/.claude/rules/agent-authority.md`, `~/.claude/CLAUDE.md`
- **Limitações:** inventário por **arquivos de configuração** (nenhum agente foi executado nesta missão); ferramentas declaradas ≠ ferramentas instaladas/autenticadas; dependências de tasks apontam para `.aiox-core/development/**`, ausente localmente.

**Total de agentes únicos identificados: 12** (master + 11 especialistas). A contagem não soma os espelhos: o mesmo agente existe como subagente Claude (10), comando `/AIOX:agents:*` (12) e skill OpenCode/Claude (12 cada).

Legenda: **[FATO]** = consta no arquivo do agente ou na matriz de autoridade; **[HIPÓTESE]** = inferência sinalizada.

## 1. Orion — `aiox-master` (Master Orchestrator & Framework Developer)
- **Mandato:** expertise ampla em todos os domínios; criação/modificação de componentes do framework; orquestração de workflows; tarefas sem persona especializada (`SKILL.md:80`).
- **Competências/tarefas:** 40 comandos — governança (`*validate-agents`, `*correct-course`), componentes (`*create`, `*modify`, `*update-manifest`, `*validate-component`, `*deprecate-component`, `*propose-modification`, `*undo-last`), workflows (`*run-workflow`, `*workflow`, `*validate-workflow`), KB/memória (`*kb`, `*test-memory` — KB só sob `*kb` explícito), IDS (`*ids check/impact/register/health/stats`, `*sync-registry-intel`), elicitação avançada e chat-mode.
- **Ferramentas:** nenhuma lista `tools:` extraída no bloco de dependências; opera via tasks/CLI do core (ausentes localmente).
- **Colaboração/limites [FATO] (`agent-authority.md:70-79`):** deve checar antes se um agente exclusivo é dono da tarefa e **delegar por padrão**; execução direta apenas em governança do framework, orquestração, workflow-engine e debug `--force-execute`. **Bloqueado:** push/PR/MCP admin (→@devops) e execução direta de tarefa exclusiva sem `--force-execute`. Interação obrigatória em tasks `elicit=true`; recursos carregados em runtime, nunca pré-carregados.
- **Exemplo:** `*run-workflow` para encadear tasks; `*validate-agents` após alterar uma persona.

## 2. Atlas — `analyst` (Business Analyst)
- **Mandato:** pesquisa de mercado/concorrentes/usuários, facilitação de brainstorming e ideação estruturada, estudos de viabilidade, tendências, descoberta (documentação brownfield) (`SKILL.md:68`).
- **Tarefas:** `*create-project-brief`, `*perform-market-research`, `*create-competitor-analysis`, `*research-prompt`, `*brainstorm`, `*elicit`, `*research-deps`, `*extract-patterns` (14 comandos).
- **Ferramentas declaradas:** Google Workspace, Exa, Context7.
- **Limites [FATO]:** **não** PRD/estratégia de produto (→@pm), decisões de arquitetura/tecnologia (→@architect), stories/sprint (→@sm).
- **Exemplo:** `*create-competitor-analysis` antes de um PRD.

## 3. Aria — `architect` (Architect)
- **Mandato:** arquitetura de sistemas (fullstack/backend/frontend/infra), seleção de tecnologia, API design (REST/GraphQL/tRPC/WebSocket), segurança, performance, deploy, preocupações transversais.
- **Tarefas:** `*create-full-stack-architecture`, `*create-backend/front-end/brownfield-architecture`, `*analyze-project-structure`, `*document-project`, `*execute-checklist`, `*research`, `*assess-complexity`, `*create-plan`, `*create-context`, `*map-codebase` (21).
- **Ferramentas declaradas:** Exa, Context7, Git (somente leitura: status/log/diff/branch), Supabase CLI, Railway CLI, CodeRabbit.
- **Colaboração/limites [FATO]:** schema detalhado e otimização de queries → @data-engineer (retém seleção de tecnologia de banco e padrões de acesso); push/PR/CI → @github-devops; **não** pesquisa de mercado (→@analyst), PRD (→@pm), schema/query (→@data-engineer).
- **Exemplo:** `*analyze-project-structure` antes de desenhar uma feature nova.

## 4. Dara — `data-engineer` (Database Architect & Operations Engineer)
- **Mandato:** design de banco, arquitetura de schema, Supabase, políticas RLS, migrations, otimização de queries, modelagem de dados, operação e monitoramento (`SKILL.md:71`).
- **Tarefas (28, formato mapa — `SKILL.md:134-172`):** `*create-schema`, `*create-rls-policies`, `*create-migration-plan`, `*design-indexes`, `*model-domain`; operação: `*env-check`, `*bootstrap`, `*apply-migration`, `*dry-run`, `*seed`, `*snapshot`, `*rollback`, `*smoke-test`; segurança/performance: `*security-audit`, `*analyze-performance`, `*policy-apply`, `*test-as-user`, `*verify-order`; dados: `*load-csv`, `*run-sql`; setup: `*setup-database`, `*research`.
- **Ferramentas/dependências [FATO] (`SKILL.md:251-256`):** Supabase CLI, `psql`, `pg_dump`, Postgres Explain Analyzer, CodeRabbit; tasks `db-*.md`, templates SQL/RLS, checklists DBA, guias de tuning/RLS/migração.
- **Limites [FATO]:** dona de DDL/schema, RLS, índices e execução de migrações; **não** é dona de arquitetura de sistema, código de aplicação, operações Git nem frontend (`agent-authority.md:60-68`). Segurança: nunca ecoar segredos; service-role key ignora RLS — extrema cautela; RLS exige testes positivo/negativo (`SKILL.md:259-264`).
- **Exemplo:** `*dry-run {path}` antes de `*apply-migration`.

## 5. Dex — `dev` (Full Stack Developer)
- **Mandato:** implementação de código, debugging, refatoração, boas práticas (`SKILL.md:71`).
- **Tarefas:** 35 comandos — `*develop` (interactive/YOLO/preflight), `*execute-subtask`, `*verify-subtask`, `*track-attempt`, `*rollback`, `*build-resume/status/log/cleanup/autonomous`, `*gotcha(s)`, `*worktree-create/list/cleanup/merge`, `*create-service`, `*waves`, `*apply-qa-fixes`, `*fix-qa-issues`, `*run-tests`.
- **Ferramentas declaradas:** CodeRabbit, Git, Context7, Supabase, n8n, Browser, FFmpeg.
- **Limites [FATO]:** permitido `git add/commit/status/branch/checkout/merge` local e atualizar File List/checkboxes da story; **bloqueado** para `git push`, `gh pr create/merge` e gestão de MCP (→@devops); não altera AC/escopo/título da story; a story contém a informação necessária — não carregar PRD/arquitetura salvo direção explícita (`SKILL.md:105`).
- **Exemplo:** `*develop` (modo YOLO) numa story `Ready`.

## 6. Gage — `devops` (GitHub Repository Manager & DevOps Specialist)
- **Mandato:** operações de repositório, versionamento, CI/CD, quality gates e push — **único autorizado a push** (`SKILL.md:3,69`).
- **Tarefas:** 43 comandos — `*detect-repo`, `*version-check`, `*pre-push`, `*push`, `*create-pr`, `*configure-ci`, `*release`, `*cleanup`, `*triage-issues`, `*resolve-issue`, `*health-check`, `*sync-registry`, `*check-docs`, worktrees, migrações de agentes, e a família `pro-*` (acesso AIOX Pro — produto, não núcleo do framework).
- **Ferramentas declaradas:** CodeRabbit, GitHub CLI, Git, Docker Gateway (MCP).
- **Limites [FATO]:** exclusividade total em push/PR/merge/release e administração de MCP/CI (`agent-authority.md:7-13`); nunca empurrar código quebrado; gates obrigatórios (CodeRabbit sem CRITICAL, lint/test/typecheck/build aplicáveis, história/status e confirmação do usuário); rollback sempre preparado.
- **Exemplo:** `*pre-push` (resumo de gates) → confirmação → `*push`.

## 7. Morgan — `pm` (Product Manager)
- **Mandato:** PRD greenfield/brownfield, épicos, estratégia/visão de produto, priorização (MoSCoW/RICE), roadmap, business case, decisão go/no-go, escopo e métricas de sucesso.
- **Tarefas:** `*create-prd`, `*create-brownfield-prd`, `*create-epic`, `*create-story`, `*execute-epic`, `*gather-requirements`, `*write-spec`, `*toggle-profile`, `*shard-prd` (16).
- **Ferramentas:** nenhuma lista `tools:` extraída do bloco de dependências (trabalha por documents/tasks).
- **Limites [FATO]:** **não** pesquisa de mercado (→@analyst), arquitetura/tecnologia (→@architect), story detalhada (→@sm) nem implementação (→@dev); regra crítica `NEVER_EMULATE_AGENTS` (`SKILL.md:155-157`).
- **Exemplo:** `*create-prd` a partir de um brief do Atlas.

## 8. Pax — `po` (Product Owner)
- **Mandato:** gestão do backlog, refinamento de stories, definição de critérios de aceitação, planejamento de sprint, decisões de priorização (`SKILL.md:68`).
- **Tarefas:** `*backlog-add/review/summary/prioritize/schedule`, `*stories-index`, `*validate-story-draft`, `*close-story`, `*sync-story`, `*pull-story`, `*execute-checklist-po` (18).
- **Ferramentas declaradas:** GitHub CLI, Context7.
- **Limites/colaboração [FATO]:** dono exclusivo de `*validate-story-draft` (checklist de 10 pontos), do tracking de contexto de stories em épicos e da priorização do backlog (`agent-authority.md:25-32`); implementação continua com @dev.
- **Exemplo:** `*validate-story-draft` antes de liberar a story ao Dex.

## 9. Quinn — `qa` (Test Architect & Quality Advisor)
- **Mandato:** revisão de arquitetura de testes, decisões de quality gate, melhoria de código, rastreabilidade de requisitos, risco e estratégia de testes (`SKILL.md:68`).
- **Tarefas:** 25 comandos — `*code-review`, `*review`, `*review-build`, `*gate`, `*nfr-assess`, `*risk-profile`, `*security-check`, `*validate-migrations`, `*evidence-check`, `*false-positive-check`, `*test-design`, `*trace`, `*create-suite`, `*critique-spec`.
- **Ferramentas declaradas:** Browser, CodeRabbit, Git, Context7, Supabase.
- **Limites [FATO]:** papel **consultivo** — “educate through documentation, never block arbitrarily”; a equipe escolhe sua régua de qualidade (`SKILL.md:68,107`). O arquivo declara `blocked_operations` (linha 353; itens não enumerados nesta auditoria).

 **[HIPÓTESE]** Na prática, o “bloqueio” ocorre pelo veredito do gate + regras do host (hooks), não pela persona sozinha.
- **Exemplo:** `*gate` ao fim do SDC (PASS/CONCERNS/FAIL/WAIVED).

## 10. River — `sm` (Scrum Master)
- **Mandato:** criação de stories a partir de PRD, validação de completude, definição de AC, refinamento, planejamento de sprint, grooming, retrospectivas, standup, gestão local de branches.
- **Tarefas:** no `SKILL.md` do OpenCode apenas 7 (`*draft`, `*story-checklist` + universais) — **[FATO]** a lista é mais enxuta que a dos demais; fluxos completos vivem nas tasks/skills de workflow.
- **Ferramentas declaradas:** Git, ClickUp, Context7.
- **Limites [FATO]:** **não** PRD/épico (→@pm), pesquisa (→@analyst), arquitetura (→@architect), implementação (→@dev) nem Git remoto (→@devops) (`SKILL.md:73`); seção `blocked_operations` e `delegate_to_github_devops` presentes.

## 11. Craft — `squad-creator` (Squad Creator)
- **Mandato:** criar, validar, publicar e gerenciar squads de agentes (`SKILL.md:70`).
- **Tarefas:** `*design-squad`, `*create-squad`, `*validate-squad`, `*list-squads`, `*migrate-squad`, `*analyze-squad`, `*extend-squad`, `*download-squad`, `*publish-squad`, `*sync-squad-synkra` (14).
- **Ferramentas declaradas:** Git, Context7. Referência externa no arquivo: `github.com/SynkraAI/aiox-squads` (`SKILL.md:202`).
- **Limites:** publicada/sincronização de squads são operações externas (rede/credenciais) — **não executadas** nesta missão; limites operacionais específicos não extraídos além dos universais de elicitação.

## 12. Uma — `ux-design-expert` (UX/UI Designer & Design System Architect)
- **Mandato:** fluxo completo de design — pesquisa de usuário, wireframes, design systems, extração de tokens, construção de componentes e garantia de qualidade.
- **Tarefas (27, por fases — `SKILL.md:188-226`):** pesquisa (`*research`, `*wireframe`, `*generate-ui-prompt`, `*create-front-end-spec`); auditoria brownfield (`*audit`, `*consolidate`, `*shock-report`); tokens/setup (`*tokenize`, `*setup`, `*migrate`, `*upgrade-tailwind`, `*export-dtcg`, `*bootstrap-shadcn`); componentes atômicos (`*build`, `*compose`, `*extend`); qualidade (`*document`, `*a11y-check`, `*calculate-roi`); universais (`*scan`, `*integrate`, `*status`).
- **Ferramentas/dependências [FATO] (`SKILL.md:228-288`):** 21st-dev Magic, Browser; tasks `ux-*.md`, templates de tokens/React, checklists (pattern/component/WCAG/migration), dados de atomic design/WCAG/ROI.
- **Limites:** piso WCAG AA por princípio (`SKILL.md:181`); entrega de design depende de @dev para virar código; ferramentas externas apenas declaradas.

## Padrões transversais **[FATO]**
- Todos os arquivos impõem interação obrigatória quando a task tem `elicit=true` e proíbem pré-carregar recursos (carregar sob demanda).
- A autoridade é compartilhada por matriz (`agent-authority.md`): Gage (Git remoto/MCP/CI/release), Morgan (épicos/spec), Pax (validação/backlog), River (stories), Dex (implementação local), Aria (decisões de arquitetura — schema detalhado delegado à Dara), Dara (banco), Orion (mediação/governança do framework).
- Nenhum agente declara modelo de LLM específico nos blocos auditados: a inteligência é a do host (ver `04-compatibility.md` e `05-models-and-costs.md`).

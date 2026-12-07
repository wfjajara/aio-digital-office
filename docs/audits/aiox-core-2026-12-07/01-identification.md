# Fase 1 — Identificação da instalação do AIOX Core

- **Data:** 2026-12-07 · **Versão oficial de referência:** `SynkraAI/aiox-core` v5.4.1 (latest release via GitHub API) · **Versão instalada:** indeterminada (ver §3)
- **Evidências:** `~/.claude/CLAUDE.md`, `~/.claude/{agents,commands,rules,hooks}`, `~/.agents/skills/AIOX/agents/*/SKILL.md`, `~/.config/opencode/*`, saídas `--version`, GitHub API pública
- **Limitações:** sem download/checkout do core oficial (missão somente-leitura); sem leitura de arquivos de credenciais; diff arquivo-a-arquivo contra o oficial não executado.

## 1. Nome oficial e origem

**[FATO]** O framework se apresenta como **Synkra AIOX** — “AI-Orchestrated System for Full Stack Development” — com meta-orquestrador, agentes especialistas, constituição, fronteiras L1–L4 entre framework e projeto e CLI própria (`aiox`), conforme `~/.claude/CLAUDE.md` (seções Core Framework, Constitution, Framework Structure).

## 2. Repositório oficial

**[FATO]** A busca pública retornou **`SynkraAI/aiox-core`** como repositório principal (público; descrição ainda diz “Core Framework v4.0”; homepage indicada `github.com/allfluence/aios-core`; tópicos: agents, ai, claude, cli, framework, nodejs, orchestration, typescript). Búsqueda adicional localizada apenas um hit interno nos espelhos: `github.com/SynkraAI/aiox-squads` em `~/.agents/skills/AIOX/agents/squad-creator/SKILL.md:202` — repositório de squads, distinto do core.

## 3. Versão instalada — não há pin verificável

**[FATO]** Não foi localizado nesta máquina: executável `aiox` no `PATH`, diretório `.aiox-core/` (busca recursiva até profundidade 4 na home), nem manifesto de versão do core nos espelhos auditados.

Rótulos encontrados (não confundir com release do framework):
- Todos os 12 `SKILL.md` do OpenCode trazem bloco `autoClaude:` com `version: '3.0'` — metadado de **empacotamento/migração** das skills, não versão do AIOX Core.
- O `~/.claude/CLAUDE.md` fecha-se como “Synkra AIOX Claude Code Configuration **v2.0**” — versão da **configuração local do Claude**, não do core.
- A API oficial indica latest release **`v5.4.1`** (2026-08-15; fixes de dependências/empacotamento).

**[HIPÓTESE]** Os espelhos derivam de um snapshot anterior do core convertido por um gerador “ACORE-Codex”. **[RECOMENDAÇÃO]** Tratar a versão instalada como **desconhecida** até haver um checkout pinado com hash.

## 4. Diretórios de instalação (distribuídos, sem fonte única)

| Superfície | Caminho | Conteúdo **[FATO]** |
|---|---|---|
| Claude Code — agentes | `~/.claude/agents/` | 10 arquivos (`aiox-analyst` … `aiox-ux`); **sem** master nem squad-creator nesse diretório |
| Claude Code — comandos | `~/.claude/commands/AIOX/agents/` | 12 arquivos (todos os agentes, incl. master/squad-creator) |
| Claude Code — skills de agentes | `~/.claude/skills/AIOX/agents/` | 12 pastas `*/SKILL.md` |
| Claude Code — regras/hooks | `~/.claude/rules/` (11), `~/.claude/hooks/` (5, incl. `synapse-engine.cjs`) | Governança carregada por contexto (`paths:`) |
| Claude Code — skills de workflow | `~/.claude/skills/` (17 entradas) | `full-sdc`, `develop-story`, `review-story`, `validate-story-draft`, `close-story`, `apply-qa-fixes`, `aiox-commit`, `checklist-runner`, `coderabbit-review`, `tech-search`, `architect-first`, `mcp-builder`, `skill-creator`, `synapse`, `wave-execute`, `orca-cli` |
| OpenCode — skills AIOX | `~/.agents/skills/AIOX/agents/*/SKILL.md` | 12 skills geradas (`ACORE-Codex-AGENT-SKILL: generated`, fonte `.aiox-core/development/agents/*.md`) |
| OpenCode — config | `~/.config/opencode/opencode.jsonc` | Apenas `$schema` — nenhum modelo/provider/MCP pinado ali |
| Projetos do ecossistema | `aio-digital-office` (este repo) | **Sem** `.aiox-core/`; sem `docs/stories/`; apenas artefatos próprios anteriores (governança própria, runner de sync) |
| Codex | `~/.codex/skills/` | Apenas `.system` — nenhuma skill AIOX instalada no Codex |

## 5. Licença

**[FATO]** O endpoint `LICENSE` do repo oficial devolve texto em estilo MIT (copyright 2025 B dogs Code, LLC — obra original BMAD Method — e 2025 Synkra AI Inc. — obra derivativa), com adendo: marcas BMAD **não** são licenciadas. A classificação automática do GitHub é `Other / NOASSERTION` (não detecta SPDX limpo). **[RECOMENDAÇÃO]** Revisão jurídica antes de distribuir derivados, squads ou binários; **[FATO]** nenhuma cópia de `LICENSE` do AIOX foi localizada nos espelhos locais (só licenças de skills de terceiros).

## 6. Estado atual da instalação

**[FATO]** Instalação **parcial e espelhada**: personas, regras, comandos e skills estão presentes; a árvore executável do core (`.aiox-core/core/**`, `.aiox-core/development/{tasks,templates,checklists,workflows,data}/**`, `bin/aiox.js`) **não foi localizada**. Consequências diretas:

- Comandos `*` funcionam como instruções de prompt carregadas pelo host, não como CLI determinística.
- Tasks nomeadas nas dependências (ex.: `create-doc.md`, `dev-develop-story.md`, templates `architecture-tmpl.yaml`) não têm alvo local — o agente improvisa ou usa skills-ponte de `~/.claude/skills`.
- `aiox graph`/`aiox doctor` (documentados em `~/.claude/CLAUDE.md`) são **inexequíveis** sem o CLI.
- O Synapse tem skill, comandos (`~/.claude/commands/synapse/`: 9 arquivos) e hooks no Claude, mas seu engine é declarado em `.aiox-core/core/synapse/` — **ausente/inverificável** no estado atual.

## 7. Dependências técnicas

| Dependência | Situação **[FATO]** |
|---|---|
| Hosts/agentes | Claude Code 2.1.337, OpenCode v2.4.5, Codex CLI 0.150.1, Orca 1.4.292 instalados |
| Git/GitHub | `git` e `gh` presentes; `origin` = `wfjajara/aio-digital-office` |
| Node/Python | Presentes (Node via nvm4w/bun p/ OpenCode; Python do sistema + `.venv` do repo) |
| CodeRabbit | **Ausente** (binário não localizado no WSL na checagem anterior) — gates de review ficam manuais |
| MCP (Docker Toolkit) | Documentado como desenho (`mcp-usage.md`: Playwright/desktop-commander diretos; EXA/Context7/Apify via docker-gateway), mas **sem** `mcpServers` localizado nos settings inspecionados — ativação não comprovada |
| Code-intel (opcional) | Documentado com fallback gracioso em `~/.claude/CLAUDE.md`; provider não inventariado nesta missão |
| Serviços por agente | Supabase CLI, ClickUp, Google Workspace, Railway, 21st-dev, n8n etc. são **declarados** nas dependências; instalação/credenciais não auditadas (fora do escopo sem consumo) |

## 8. Documentação disponível

**[FATO]** Localmente: `~/.claude/CLAUDE.md` (constituição resumida, agentes, comandos, estrutura L1–L4, graph/code-intel), as 11 regras em `~/.claude/rules/`, e os próprios `SKILL.md` (cada um contém activation-instructions, comandos e guia rápido). Não foi localizado um manual/versão pinada do core; a constituição formal (`.aiox-core/constitution.md`) é citada pela config, mas o arquivo não está presente nos caminhos buscados.

## 9. Diferenças vs. versão oficial

**[FATO]** Não verificáveis por diff nesta missão (download/checkout violaria o modo somente-leitura). Diferenças estruturais observáveis:

1. **Empacotamento**: oficial = monorepo core versionado (latest v5.4.1); local = espelhos gerados multiplataforma (Claude agents/commands/skills + OpenCode skills) sem a árvore-fonte.
2. **Versões nominais desencontradas**: oficial v5.4.1 (release) / descrição “v4.0”; skills `autoClaude 3.0`; config Claude “v2.0”.
3. **Execução**: oficial pressupõe CLI `aiox` + tasks/templates; local executa por prompt do host (Claude/OpenCode), com hooks formais apenas no Claude.

**[RECOMENDAÇÃO]** Antes de qualquer adoção: checkout pinado do core em repo-piloto isolado, `aiox doctor`, e diff publicado contra os espelhos atuais — decisão registrada como ADR no repo de governança.

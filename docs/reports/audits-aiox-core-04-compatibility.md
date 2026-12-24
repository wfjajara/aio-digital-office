# Fase 4 — Compatibilidade com ambientes

- **Data:** 2026-12-07 · **Versão oficial de referência:** `SynkraAI/aiox-core` v5.4.1 · **Instalada:** espelhos gerados, sem pin
- **Evidências:** versões de CLI (`opencode v2.4.5`, `orca 1.4.292`, `claude 2.1.337 (Claude Code)`, `codex-cli 0.150.1`; `gemini` e `aiox` **não encontrados** no `PATH`), `~/.claude/`, `~/.agents/skills/AIOX/`, `~/.codex/skills/` (apenas `.system`), `~/.config/opencode/opencode.jsonc`, variáveis `ORCA_*`/`OPENCODE*` da sessão atual.
- **Limitações:** classificação por evidência local (arquivos/versões/presença), sem executar um agente em cada host; “compatível” aqui significa *a persona carrega e é seguida*, não certificação do fornecedor.

Legenda: **Oficial** = superfície desenhada/gerida para o ambiente · **Experimental/integrado** = funciona via adaptação localizada · **Parcial** = núcleo reutilizável, recursos dependentes ausentes · **Não comprovado** = sem evidência suficiente.

| Ambiente | Classificação | Evidência local | Recursos que dependem do ambiente | Lacunas |
|---|---|---|---|---|
| **Claude Code** 2.1.337 | **Oficial / nativo** (mais forte) | `~/.claude/CLAUDE.md` é literalmente a configuração do framework para Claude (“Claude Code Configuration v2.0”); subagentes em `agents/`, comandos `/AIOX:agents:*`, regras com `paths:`, hooks (`synapse-engine.cjs`, `enforce-git-push-authority.cjs`) | Hooks (`UserPromptSubmit` do Synapse), carregamento contextual de regras, slash commands, skills | Mesmo no Claude falta o checkout `.aiox-core` do projeto; tasks/templates seguem ausentes. Credenciais existem (`~/.claude/.credentials.json`) — **não lidas** |
| **OpenCode** v2.4.5 | **Integrado via skills geradas — parcial** | 12 `SKILL.md` em `~/.agents/skills/AIOX/agents/` com cabeçalho `ACORE-Codex-AGENT-SKILL: generated` e fonte `.aiox-core/development/agents/*.md`; `~/.config/opencode/opencode.jsonc` contém só `$schema` | Sistema de skills do harness, ferramentas (read/edit/bash/web) e seleção de modelo do OpenCode | Sem tasks/templates do core, comandos `*` são interpretados pelo modelo; enforcement por hook do Claude não se aplica |
| **Orca** 1.4.292 | **Hospedeiro comprovado (não é o AIOX)** | CLI presente; sessão atual dentro de terminal Orca (dezenas de `ORCA_*`, incl. `ORCA_TERMINAL_HANDLE`); repos/worktrees/sessões geridos pelo Orca em auditorias anteriores | Workspaces, worktrees, panes, browser embutido, automações do Orca | Orca não executa personas AIOX por si: ele hospeda os CLIs (OpenCode/Claude/Codex) que as executam |
| **Codex CLI** 0.150.1 | **Parcial / experimental — não comprovado ponta a ponta** | Binário presente (`login`, `mcp`, `review`, `app-server`, `agents` no `--help`); `~/.codex/skills/` contém apenas `.system` — **nenhuma skill AIOX instalada**; os `SKILL.md` do OpenCode trazem o selo “ACODEX/ACORE-Codex”, sugerindo que esse formato foi *gerado para* consumo tipo Codex | Sessões/app-server e MCP próprios do Codex | **[HIPÓTESE]** As personas (Markdown) são portáveis ao Codex, mas não há evidência de ativação AIOX nele neste ambiente |
| **GitHub Copilot** | **Não comprovado** | Nenhuma extensão Copilot localizada em `~/.vscode/extensions` na varredura anterior; `gh extension list` sem extensões relevantes | Editor/ambiente Copilot (chat/agents) | Personas são texto portável **[HIPÓTESE]**, mas não há instruções customizadas AIOX localizadas para Copilot |
| **Gemini CLI** | **Não instalado** | Comando `gemini` não encontrado no `PATH`; ocorrências de “Gemini” nos arquivos são o signo do Dara (falso positivo) | — | Compatibilidade apenas teórica (arquivos Markdown) |
| Outros runtimes vistos no disco (Grok, Hermes) | **Não comprovado** | Worktrees/clones `[observados em auditorias anteriores do disco]` | — | Sem evidência de integração AIOX; fora do escopo de certificação desta missão |

## O que depende do ambiente (síntese)

- **Só no Claude Code:** hooks (`UserPromptSubmit`, push-authority), regras contextuais por `paths:`, slash commands `/AIOX:agents:*`, subagentes nativos e o Synapse como desenhado.
- **Só no OpenCode:** skills em `~/.agents/skills`, ferramentas próprias da sessão (file/shell/web/subagentes), roteamento de modelos/provedores do harness.
- **Só no Orca:** worktrees, panes, sessões paralelas e automações de workspace; o AIOX entra *dentro* dessas sessões via OpenCode/Claude.
- **Portável em tese (Markdown):** as personas em si — mas portabilidade de prompt **não** é compatibilidade certificada, sobretudo para enforcement (gates, hooks, bloqueios).

**[RECOMENDAÇÃO]** Declarar oficialmente matriz de suporte interna assim: Claude Code = referência}; OpenCode = suportado via skills geradas; Codex = experimental até haver instalação+smoke test; Copilot/Gemini = fora de escopo até evidência contrária.

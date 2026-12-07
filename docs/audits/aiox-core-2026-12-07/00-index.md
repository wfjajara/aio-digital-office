# Missão 001 — Auditoria do AIOX Core: índice e sumário executivo

- **Data:** 2026-12-07
- **Objeto:** instalação do AIOX Core disponível neste ambiente Orca/OpenCode e seu potencial de incorporação ao AIO Digital Office
- **Repositório de destino:** `wfjajara/aio-digital-office` (branch isolada `docs/aiox-core-audit-2026-12-07`)
- **Versão oficial de referência (consultada):** `SynkraAI/aiox-core` — última release pública `v5.4.1` (2026-08-15, GitHub API). A descrição do repositório ainda diz “Core Framework v4.0” (metadado defasado).
- **Versão instalada local:** **indeterminada / sem pin** — não há checkout `.aiox-core`, CLI `aiox` ou manifesto de versão. Há espelhos gerados (metadado de empacotamento `autoClaude '3.0'` nos skills; config global do Clauderotulada v2.0), que **não** são versão de release do framework.
- **Origem das evidências:** arquivos locais listados no índice de evidências ao final; API pública do GitHub para `SynkraAI/aiox-core` (search, `LICENSE`, `releases/latest`); inspeção somente-leitura de CLIs instaladas (`opencode`, `orca`, `claude`, `codex`, `gh`, `git`).
- **Limitações da auditoria:** somente leitura; nenhum workflow foi executado de ponta a ponta; nenhum checkout/diff contra o core oficial foi feito (exigiria download/instalação); credenciais não foram lidas; saldos/limites de provedores de modelo **não** foram auditados; Paperclip avaliado apenas documentalmente (não instalado); custos apenas qualitativos.

## Como ler este relatório

- **[FATO]** — afirmação sustentada por arquivo/comando citado.
- **[HIPÓTESE]** — inferência plausível, não comprovada.
- **[RECOMENDAÇÃO]** — proposta para decisão do CEO; nada aqui foi executado.

## Sumário executivo

1. **[FATO]** Não existe instalação canônica do AIOX Core neste ambiente: nenhum diretório `.aiox-core/` (busca na home até profundidade 4), nenhum executável `aiox` no `PATH`. Existem **espelhos gerados** em dois hosts: ~12 personas AIOX como skills do OpenCode (`~/.agents/skills/AIOX/agents/*/SKILL.md`, cabeçalho `ACORE-Codex-AGENT-SKILL: generated`) e uma configuração global do Claude Code (`~/.claude/`: 10 subagentes, 12 comandos, 12 skills-agente, 11 regras, hooks).
2. **[FATO]** Foram inventariados **12 agentes distintos** (master + 11 especialistas). Suas personas carregam comandos, dependências e limites ricos, mas as tasks/templates/checklists referenciados apontam para `.aiox-core/development/**`, **ausente** localmente. O AIOX opera hoje como camada de prompt/método sobre Claude Code/OpenCode — não como runtime autônomo.
3. **[FATO]** A autoridade de push/PR/MCP/CI é exclusiva do `@devops` por regra (`~/.claude/rules/agent-authority.md`); há hook de enforcement no Claude (`enforce-git-push-authority.cjs`), porém nenhum enforcement técnico equivalente foi localizado no OpenCode — lá, a fronteira é convenção de prompt.
4. **[FATO]** OpenBot está **pausado** por desenho do próprio bridge (webhook de specs pausado até formato/acesso serem confirmados). Paperclip **não está instalado** nem foi testado; a auditoria documental prévia no repositório (REL-001) não recomenda adoção como autoridade central.
5. **[RECOMENDAÇÃO]** Não incorporar ainda como framework central. Sequência: decisão de versão/licença → piloto isolado com core pinado → medir uma story SDC real → só então padronizar. Orca permanece bancada; OpenCode, executor primário; governança final, o AIO Digital Office (ADRs/gates/CEO).

## Índice de documentos desta auditoria

| Arquivo | Conteúdo | Fase da missão |
|---|---|---|
| [01-identification.md](01-identification.md) | Identificação: nome, origem, versão, diretórios, licença, estado, dependências, docs, diff vs. oficial | Fase 1 |
| [02-agent-inventory.md](02-agent-inventory.md) | Inventário completo dos 12 agentes (mandato, comandos, ferramentas, colaborações, limites, exemplos) | Fase 2 |
| [03-capabilities.md](03-capabilities.md) | Mapa das 15 capacidades do framework: funcionamento, requisitos, limites | Fase 3 |
| [04-compatibility.md](04-compatibility.md) | Compatibilidade com Claude Code, OpenCode, Codex, Copilot, Gemini, Orca e outros | Fase 4 |
| [05-models-and-costs.md](05-models-and-costs.md) | Provedores/modelos suportados, seleção, dependências, custos e alternativas | Fase 5 |
| [06-application-and-comparison.md](06-application-and-comparison.md) | Aplicação ao AIO Digital Office e comparação AIOX × Orca × OpenCode × OpenBot × Paperclip | Fases 6–7 |
| [07-recommended-architecture.md](07-recommended-architecture.md) | Arquitetura recomendada, diagrama, anti-duplicação, reaproveitar vs. construir | Fase 8 |
| [08-risks-and-next-steps.md](08-risks-and-next-steps.md) | Riscos, limitações, plano de próximos passos priorizado e checklist de aprovação | Fase 9 |

## Índice de evidências (fontes primárias consultadas)

- `~/.claude/CLAUDE.md` — constituição resumida, regras de fronteira L1–L4, comandos documentados (`aiox graph`, `aiox doctor`).
- `~/.claude/agents/*.md` (10 arquivos), `~/.claude/commands/AIOX/agents/*.md` (12), `~/.claude/skills/AIOX/agents/*/SKILL.md` (12).
- `~/.claude/rules/{workflow-execution,agent-authority,mcp-usage}.md` — workflows SDC/QA Loop/Spec Pipeline/Brownfield; matriz de delegação; governança MCP.
- `~/.claude/hooks/` — `synapse-engine.cjs`, `synapse-wrapper.cjs`, `enforce-git-push-authority.cjs` (existência verificada; conteúdo não executado).
- `~/.agents/skills/AIOX/agents/*/SKILL.md` (12) — espelhos OpenCode com cabeçalho `ACORE-Codex-AGENT-SKILL: generated` e fonte `.aiox-core/development/agents/*.md`.
- `~/.config/opencode/opencode.jsonc` (apenas `$schema`) e `package.json` (`@opencode-ai/plugin 1.18.23`).
- `~/.codex/skills/` — apenas `.system` (nenhuma skill AIOX instalada no Codex).
- Saídas somente-leitura de CLI: `--version` de `opencode` (v2.4.5), `orca` (1.4.292), `claude` (2.1.337), `codex` (0.150.1); `codex --help`; `opencode auth list` (apenas nomes de provedores); buscas por diretórios `.aiox-core` e executável `aiox` (ausentes).
- `wfjajara/gpt-openbot-bridge:README.md` — contrato do bridge OpenBot.
- `docs/sources/notion/REL-001_Auditoria_documental_e_t_cnica_do_Paperclip_para_o_AIO_Digital_Office_v0.1.md` — auditoria documental prévia do Paperclip (não executada nesta missão).
- GitHub API pública: search `SynkraAI/aiox-core`, `LICENSE`, `releases/latest` (v5.4.1).

**Restrições respeitadas nesta entrega:** nenhum arquivo-fonte do AIOX foi modificado; nenhum documento institucional preexistente deste repositório foi alterado (esta pasta é nova); sem merge, sem publicação na `main`, sem deploy, sem PR e sem alteração de configuração/credenciais. A única escrita é esta pasta de relatórios.

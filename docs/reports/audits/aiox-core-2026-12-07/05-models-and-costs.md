# Fase 5 — Modelos de IA, provedores e custos

- **Data:** 2026-12-07 · **Versão oficial de referência:** `SynkraAI/aiox-core` v5.4.1 · **Instalada:** espelhos gerados, sem pin
- **Evidências:** `~/.config/opencode/opencode.jsonc` (apenas `$schema`), `~/.config/opencode/package.json` (`@opencode-ai/plugin 1.18.23`), `opencode auth list`, ausência de chaves `model` nos settings do Claude inspecionados, `--help` do Codex.
- **Limitações:** nenhuma chamada de modelo foi feita para esta auditoria (além da própria sessão); saldos, planos e preços **não** foram consultados; arquivos de credenciais **não** foram lidos.

## Princípio central **[FATO]**

Nos arquivos do AIOX auditados **não há model ID fixado**: personas, tasks e gates são independentes de modelo. A seleção de modelo/provedor acontece no **hospedeiro** (OpenCode/Claude Code/Codex), não no framework. Não confundir: o custo do AIOX é, na prática, o custo do(s) modelo(s) e serviços plugados no host.

## Provedores e modelos observáveis neste ambiente

| Superfície | O que foi verificado | Seleção de modelo | Custo/limite |
|---|---|---|---|
| OpenCode v2.4.5 (hospedeiro desta sessão) | `opencode auth list` exibiu **DeepSeek (API key — stored)**; `opencode.jsonc` não fixa `model`/`provider`; config traz só o plugin SDK | Sessão/configuração do OpenCode fora do AIOX; subagentes do harness podem declarar modelo por chamada | API paga por token do provedor configurado (DeepSeek, no caso verificado); tetos = os da conta |
| Claude Code 2.1.337 | Credenciais do Claude presentes (não lidas); settings inspecionados sem chave `model` localizada | Perfil/conta Anthropic do usuário | Assinatura/consumo Anthropic — **não auditado** |
| Codex CLI 0.150.1 | Subcomandos `login`/`logout`/`mcp`/`review`/`exec` no help; auth não inspecionada | Conta OpenAI/Codex do usuário | Plano/API OpenAI — **não auditado** |
| Copilot | Sem instalação/config localizada (§4) | — | Não avaliável |
| Gemini CLI | Não instalado | — | Não avaliável |

## Recursos que dependem de modelos/serviços específicos

- **Qualidade de execução das personas:** loops longos (SDC completo, Spec Pipeline COMPLEX, Brownfield 10 fases) multiplicam chamadas — modelos mais fracos degradam justamente os gates (validação 10 pontos, critique ≥4.0) que dependem de julgamento.
- **CodeRabbit:** serviço externo de review citado nas personas de arquiteto/devops/Dara — binário **ausente**; se contratado, é custo de ferramenta, não do core.
- **MCPs externos (desenho):** EXA (busca), Context7 (docs), Apify (scraping) via Docker Gateway e Playwright/desktop-commander — APIs/serviços com planos e limites próprios; ativação **não comprovada** nesta sessão (ver `03-capabilities.md` #14).
- **AIOX Pro:** a documentação do Synapse (`~/.claude/skills/synapse/SKILL.md:21`) declara o engine open-core em `aiox-core` e a **memória como recurso feature-gated em `aiox-pro`**; o Gage ainda expõe comandos `pro-*` (grant/reset/validação de acesso). Existência de entitlement **não** foi auditada.
- **GitHub Actions:** o workflow de sync deste repo (cron **diário** quando na `main`) consome minutos de Actions — custo operacional do projeto, não do AIOX.

## Alternativas gratuitas

**[FATO]** Nos arquivos auditados **não há** oferta de modelo gratuito do AIOX nem pin de provedor gratuito. **[HIPÓTESE]** Por ser agnóstico, o framework pode rodar sobre modelos locais/gratuitos **se o hospedeiro os suportar e o CEO os configurar** — o OpenCode, por desenho, aceita múltiplos provedores via login. Nesta máquina, porém, o único provedor verificado no `auth list` foi uma **API key paga (DeepSeek)**; nenhum modelo local/gratuito foi comprovado ativo. Não presumir “custo zero” sem um teste de fumaça dedicado (fora do escopo somente-leitura).

## Matriz de dependências pagas prováveis

| Dependência | Tipo de custo | Evidência |
|---|---|---|
| Tokens de LLM (DeepSeek via OpenCode; Anthropic/OpenAI via Claude/Codex) | Por consumo/plano | `opencode auth list`; CLIs instalados; credenciais presentes mas não lidas |
| AIOX Pro (memória do Synapse) | Assinatura/produto — preço não verificado | `synapse/SKILL.md:21,69`; comandos `pro-*` do Gage |
| CodeRabbit | Assinatura (se contratado) | Ausente localmente; citado como gate nas personas |
| MCPs externos (EXA/Apify/…) | APIs meteradas prováveis | Desenho em `mcp-usage.md`; ativação não comprovada |
| GitHub Actions | Minutos de CI | Workflow de sync com cron diário neste repo |
| Infra local (máquina, energia, Docker) | Operacional | Hosts rodando localmente (Orca/OpenCode/Claude/Codex) |

**[RECOMENDAÇÃO]** Antes de escalar: política de roteamento (modelo por papel/tarefa), teto de custo por story/squad (análogo aos budgets/hard-stops documentados para o Paperclip na REL-001) e um inventário de credenciais *por nome* (sem valores) mantido em `environment.yml`/secret manager — nunca em prompt ou commit.

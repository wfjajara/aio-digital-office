# Fases 6–7 — Aplicação ao AIO Digital Office e comparação de ferramentas

- **Data:** 2026-12-07 · **Versão oficial de referência:** `SynkraAI/aiox-core` v5.4.1 · **Instalada:** espelhos gerados, sem pin
- **Evidências:** `02-agent-inventory.md` (nesta pasta), `~/.claude/rules/workflow-execution.md`, `wfjajara/gpt-openbot-bridge:README.md`, `docs/sources/notion/REL-001_Auditoria_documental_e_t_cnica_do_Paperclip_para_o_AIO_Digital_Office_v0.1.md`, auditorias anteriores deste repositório (`docs/governance/architecture-repository-review-2026-12-07.md`)
- **Limitações:** Paperclip avaliado **somente documentalmente** (não instalado/executado); OpenBot avaliado pelo README do bridge (rotina pausada — comportamento de runtime não observado).

Legenda: **[FATO]** evidência citada · **[HIPÓTESE]** inferência sinalizada · **[RECOMENDAÇÃO]** proposta.

## Parte A — Potencial de aplicação no AIO Digital Office (Fase 6)

| Frente de trabalho | Aproveitamento imediato (com o que está instalado) | Exige adaptação/instalação |
|---|---|---|
| Engenharia de software | Dex + SDC via skills-ponte (`develop-story`, `full-sdc`); gates do Quinn; worktrees via Orca | Core pinado + tasks em `.aiox-core/development/tasks/`; `docs/stories/` por repo |
| Desenvolvimento de produtos digitais | Morgan (PRD/épicos), Pax (validação 10pt), River (stories), Uma (UX/design system) como método de prompt | Artefatos formais (PRD/epic/story) versionados; decisão de owners M01–M14 (pendente na governança) |
| Auditoria de repositórios | **[FATO]** Já executado nesta sessão: inventários REST, revisão arquitetural, checklist e este relatório — com Aria/Quinn/Gage em modo leitura | Nada crítico; CodeRabbit elevaria a revisão automatizada |
| Arquitetura de sistemas | Aria + ADRs; `*analyze-project-structure`, `*create-plan`, `*map-codebase` (este último depende de script do core) | Ratificar ADR 0004 do sync (Proposed) e fechar pendências G2/G3 já mapeadas na revisão 2026-12-07 |
| Documentação técnica | `*document-project`, checklist de links, snapshots governados de Notion/Dropbox já existentes no repo | Separar com clareza fonte externa (Notion) × snapshot Git × doc autoral (risco já mapeado: 246 arquivos gerados ≈13,9 MB) |
| DevOps | Gage exclusivo (gates→push), `gh`/Git presentes, higiene de branches | CLI `aiox` + core para `doctor/graph`; CodeRabbit; proteção de `main` |
| QA e testes | Quinn consultivo + `review-story`/`apply-qa-fixes`/`checklist-runner` | CI de testes no repo (hoje ausente); suíte do runner de sync ampliada (mocked providers) |
| Desenvolvimento de agentes | Craft (squads), Orion (`validate-agents`, componentes), Synapse (contexto, no Claude) | Core completo + definição de quais squads são produto AIO vs. ferramenta interna |
| Manutenção de projetos | Backlog/stories do Pax/River; `close-story`; waves do Dex | Processo SDC formal por repo (stories, gates, rastreabilidade) |
| Automação de processos | Hooks do Claude (push-authority/Synapse), automações do Orca (externo), cron de sync já existente | Decidir onde a automação *deve* disparar: host, CI ou agente externo (OpenBot) — sem duplicar gatilhos |

**Separação de camadas [FATO]:** Orca, OpenCode, Claude Code, GitHub, CodeRabbit, MCPs, provedores de modelo e o próprio OpenBot/Paperclip são **tecnologia externa**; o “proprietário” AIO é o conjunto de personas/tasks/gates e, no domínio do produto, os 14 módulos e suas fronteiras (ADR 0001/0002). O runner de sincronização deste repo é código **do projeto**, não do core.

## Parte B — Comparação funcional (Fase 7)

| Solução | Finalidade | Responsabilidade central | Capacidades-chave observadas | Sobreposições | Integração possível |
|---|---|---|---|---|---|
| **AIOX Core** | Framework metodológico de agentes (personas, tasks, workflows, gates) | *Como* o trabalho é conduzido e quem pode fazer o quê | 12 agentes; SDC/QA Loop/Spec Pipeline/Brownfield; constituição; Synapse | Sobrepõe-se em “orquestração” a Orca (sessões) e Paperclip (tarefas) — em camadas distintas | Roda *dentro* de Claude/OpenCode/Codex; specs podem alimentar OpenBot |
| **Orca** | Bancada desktop de desenvolvimento multiagente | Workspaces, worktrees, terminais, browser, editor, diffs; hospeda sessões de agentes **[FATO local]** | CLI `orca`, repos registrados, env `ORCA_*` | Com Paperclip: gestão de sessões/workspaces; com OpenCode: terminal/edição | Hospeda OpenCode/Claude/Codex; não define personas nem gates |
| **OpenCode** | Harness/CLI de agente de codificação | Ferramentas de arquivo/shell/web, skills, modelos, subagentes | v2.4.5 local; skills geradas AIOX carregáveis (esta sessão) | Com AIOX: executa as personas como skills; com Orca: é um dos agentes hospedados | Host primário prático das personas fora do Claude |
| **OpenBot** | Executor externo de agentes disparado por *specs* versionadas | Receber evento assinado `agent.spec.updated` via webhook e processar no model provider configurado (`gpt-openbot-bridge:README.md:3-5,22-23`) | Validação de JSON, assinatura HMAC, dedup (200/202 = aceito, não concluído) | Com Paperclip/adapters: é *destino de execução*, não control plane | Bridge GitHub→webhook já pronto; **rotina pausada** até formato/acesso de escrita no repo serem confirmados (README:18-20) |
| **Paperclip** | Control plane operacional auto-hospedado para organizações de agentes — **só documental** (REL-001) | Organizar agentes/runtimes externos: tarefas, hierarquia, aprovações, custos, rotinas, conexões, auditoria; spikes em adapters Claude Code/Codex/process/HTTP | Organograma, checkout atômico de tarefas, heartbeats/rotinas, budgets com hard stops, activity log, MCP gateway, export/import (REL-001 §§2–3) | **Alta** com AIO Hub/NOA/Orquestrador: tarefas, hierarquia, aprovações, custos e trilha de auditoria disputam a mesma autoridade | Adapters para CLIs externos — integração *possível*, **não instalada/testada**; a REL-001 recomenda **não** adotar como autoridade central: no máximo componente auxiliar sob envelope do AIO, após gates de segurança/compatibilidade/custo |

**[FATO]** Paperclip (REL-001): open-source auto-hospedado (licença MIT registrada no documento), referência v2026.1117.0, stack React/Node/Express/PostgreSQL; não é modelo de IA nem framework de inteligência de agentes — organiza agentes/runtimes externos. A auditoria prévia concluiu: valor como referência/componente restrito (aderência maior em M01/M03/M04/M08), **não** substituto de módulos AIO; permissões aditivas sem camada de deny diferem do princípio fail-closed do AIO; há advisories críticos/históricos a reconciliar por versão; telemetria anônima por padrão a confirmar. Estados declarados no próprio REL-001: DOCUMENTADO, **não TESTADO/IMPLEMENTADO** — e assim segue nesta missão.

**Conclusão comparativa [RECOMENDAÇÃO]:** tratar como camadas complementares com donos distintos — AIOX (método) dentro de OpenCode/Claude (execução), sobre Orca (bancada), versionado no GitHub; OpenBot como *consumidor externo* de specs; Paperclip, quando muito, como *operador* subordinado — nunca como segundo CEO/board nem segundo orquestrador.

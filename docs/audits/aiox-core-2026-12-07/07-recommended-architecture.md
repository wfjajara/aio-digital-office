# Fase 8 — Arquitetura recomendada para o ecossistema

- **Data:** 2026-12-07 · **Versão oficial de referência:** `SynkraAI/aiox-core` v5.4.1 · **Instalada:** espelhos gerados, sem pin
- **Evidências:** `01-identification.md` a `06-application-and-comparison.md` (nesta pasta); `~/.claude/rules/agent-authority.md`; REL-001 (Paperclip, documental); `gpt-openbot-bridge:README.md`
- **Limitações:** proposta de arquitetura (domínio de decisão do CEO), não uma implantação executada; qualquer piloto exige autorização específica e gates próprios.

Legenda: **[FATO]** base observada · **[RECOMENDAÇÃO]** desenho proposto · **[HIPÓTESE]** benefício não comprovado.

## Diagrama da arquitetura recomendada

```mermaid
flowchart TD
    CEO["CEO — autoridade final"] --> GOV["Governança AIO Digital Office<br/>ADRs, gates G0–G5, contratos, SoRs"]
    GOV --> AIOX["AIOX Core pinado<br/>personas · tasks · workflows · constituição"]
    AIOX --> ORCA["Orca (bancada local)<br/>workspaces, worktrees, terminais"]
    ORCA --> OC["OpenCode (executor primário)<br/>ferramentas, modelos, subagentes"]
    ORCA -.-> CC["Claude Code (alternativo nativo)<br/>hooks/Synapse quando couber"]
    OC --> GH["GitHub (repos, PRs, Actions)<br/>push/PR somente via @devops"]
    CC --> GH
    AIOX -.-> BRIDGE["gpt-openbot-bridge<br/>specs JSON → webhook assinado"]
    BRIDGE --> OB["OpenBot (executor externo)<br/>pausado até gate próprio"]
    PAPER["Paperclip (candidato futuro)<br/>operacional, dentro do envelope AIO"] -.->|adapters, se aprovado| OC
    GOV -.->|envelope de delegação| PAPER
```

## Decisões recomendadas

| Pergunta | Recomendação | Fundamento |
|---|---|---|
| Ambiente de desenvolvimento | **Orca** como bancada (já em uso: worktrees/terminais/sessões) | **[FATO]** Sessão atual e histórico do ecossistema rodam nele; é a camada de workspace, não de método |
| Framework de agentes | **AIOX Core pinado** (versão/commit registrados em ADR), instalado por repo sob fronteiras L1–L4 | **[FATO]** Hoje há espelhos dessincronizáveis sem fonte única; pin + `aiox doctor` resolvem a proveniência |
| Executor primário | **OpenCode** (flexibilidade de modelos/skills); Claude Code como alternativa nativa quando hooks/regras do AIO forem requisito | **[FATO]** Personas já carregam no OpenCode via skills geradas; Claude tem a superfície mais completa (hooks/regras), mas amarra ao ecossistema Anthropic |
| Ambiente de execução | CLIs dos agentes + GitHub Actions; automações do Orca só para conveniência local | Sem daemon AIOX próprio localizado |
| Control plane operacional | Curto prazo: **Orca + GitHub + master/PM nas sessões**. Paperclip **somente** como candidato a plano operacional *dentro* do envelope do AIO Hub/NOA, após gates da REL-001 | **[FATO documental]** REL-001 desaconselha adoção direta como autoridade; equivalência de permissões não demonstrada |
| Autoridade de governança | **CEO + repo `aio-digital-office`** (ADRs, gates, traceabilidade), com a Constituição AIOX subordinada como política interna de método | Evita segundo CEO/board em Paperclip/OpenBot/Orca |

## Anti-duplicação (um dono por função)

| Função | Dono recomendado | Não duplicar em |
|---|---|---|
| Decisão de arquitetura/produto e gates | AIO Digital Office (ADRs/CEO) | Paperclip (board operacional), OpenBot (specs) |
| Personas, workflows e gates de processo | AIOX Core pinado | Prompts avulsos por repo; espelhos manuais |
| Workspaces/worktrees/terminais | Orca | Paperclip workspaces como fonte de verdade |
| Execução de código/ferramentas/modelos | OpenCode (primário) / Claude Code (nativo) | “Agentes” paralelos inventados por repo |
| Versionamento, PR e CI | GitHub + Gage (push exclusivo) | Push direto por qualquer agente; automação sem PR |
| Inventário/identidade de agentes | NOA/AIO Hub (futuro, SoR único) | Registry do Paperclip como SoR |
| Execução externa de specs | OpenBot (quando despausado, com spec schema validado) | Cron local duplicando o webhook |
| Custos por agente | Orçamento no plano operacional (futuro Paperclip/M10) | Planilhas paralelas por executor |

## Reaproveitar de soluções externas vs. construir

**Reaproveitar [RECOMENDAÇÃO]:** GitHub (versionamento/CI), Orca (workspaces), OpenCode/Claude (execução/modelos), CodeRabbit (review, após instalar/avaliar), MCPs sob governança do Gage, e — só após piloto com gates — adapters Paperclip para CLIs externos.

**Construir (diferencial AIO) [RECOMENDAÇÃO]:** módulos e contratos M01–M14, matriz de autoridade P0–P4/L0–L5 com PDP/PEP próprio, NOA (registro/lifecycle/elegibilidade de agentes), ANOA (observabilidade/assurance transversal), memória/Second Brain, e a política de sync/documentação já governada neste repo. **Não construir:** segundo task-board, scheduler/heartbeat genérico, dashboard de sessões ou connection manager — funções que o Paperclip já entrega documentalmente; se o piloto falhar nos gates, construir apenas o mínimo com contrato explícito.

**[HIPÓTESE]** Se o piloto do Paperclip passar nos gates (advisories reconciliados por versão, fail-closed equivalente, telemetria desligável, custos com hard-stop), ele reduz trabalho operacional de dispatch/acompanhamento; sem isso, o custo é duplicidade de autoridade — exatamente o risco que a REL-001 sinalizou.

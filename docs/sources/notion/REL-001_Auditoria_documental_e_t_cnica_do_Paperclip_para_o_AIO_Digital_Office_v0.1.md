# REL-001 — Auditoria documental e técnica do Paperclip para o AIO Digital Office — v0.1

[NS-ID]        REL-001
[NS-VERSAO]    v0.1
[NS-ESTADO]    rascunho — auditoria em andamento
[NS-DONO]      CEO — autoridade final; agente documental — pesquisa e registro
[NS-ORIGEM]    ChatGPT GPT-6 | 2026-11-23T19:26:00-04:00 | 86247e07
[NS-SUBSTITUI] —
[NS-ONDE]      03 — AIO DIGITAL OFFICE > MATURIDADE & AUDITORIAS DO OFFICE
[NS-HASH]      SHA-256 primeiros 8 KB do corpo: c7da3f6745e1cd3bda2cf5e138926ca15e2f16e3b546ec307330cbecb1392e7a

# REL-001 — Auditoria documental e técnica do Paperclip para o AIO Digital Office — v0.1

**Objeto:** paperclipai/paperclip
**Data de corte:** 2026-11-23
**Estado:** EM ANDAMENTO — avaliação documental e leitura estática; sem execução do software.

## 1. Escopo e método

Auditoria exclusivamente documental/técnica, baseada no Agent Operating Guide v0.0.6, fontes canônicas do AIO recuperadas no Notion, repositório oficial, README, arquitetura, autenticação, permissões, segredos, custos, changelog e avisos públicos do GitHub.

Não foram executados instalação, build, testes, scans, análise dinâmica, pentest, conexão, integração, deploy ou operação. Leitura documental não comprova comportamento efetivo em runtime.

## 2. Identificação e arquitetura

Paperclip é uma plataforma open-source self-hosted que se posiciona como control plane para organizações de agentes de IA. Não é um modelo de IA nem um framework para construir a inteligência dos agentes. Organiza agentes/runtimes externos, tarefas, hierarquia, aprovações, custos, rotinas, conexões e auditoria.

**Versão de referência:** changelog oficial lista `v2026.1117.0`, publicada em 2026-11-17, como release mais recente na data de corte. A release contém 1.586 commits desde `2026.1110.0-beta.0`. O branch `master` pode divergir; avaliação posterior deve fixar tag/commit.

**Licença:** MIT. Open-source não significa custo total zero.

**Stack:** React 19/Vite, Node.js 24.11+, Express 5/TypeScript, PostgreSQL 17 ou PGlite embarcado, Drizzle ORM, Better Auth e adaptadores. Adaptadores documentados incluem Claude Code CLI, Codex CLI, process e HTTP/webhook; adaptadores customizados são possíveis.

O desenho separa plano de controle e execução: UI, API REST, banco, adaptadores, heartbeats, execução pelo agente via API e registro de runs/sessões/logs/custos. Capacidades incluem organograma misto humano/agente, tarefas com dependências e checkout atômico, artefatos, workspaces, sandboxes, rotinas, plugins, MCP Tool Gateway, conexões, segredos, aprovações, orçamento, activity log e export/import de organizações.

## 3. Segurança, identidade e governança

### Autenticação e implantação

- `local_trusted` não exige login e trata chamadas como operador local; o modo padrão limita o bind a loopback. Modos `authenticated + private` e `authenticated + public` exigem login. O modo local confiável não deve ser exposto em LAN/Internet.
### Identidade e permissões

- Agentes podem usar JWTs curtos por execução ou API keys persistentes. Há papéis, grants explícitos, escopos e permissões para agentes, tarefas, ferramentas, conexões, runtime e auditoria.
- A release 2026-1117 registra correções recentes para impedir bypass de ações board-only, escopo indevido de ferramentas e vazamento de dados entre empresas.
- RBAC/grants não demonstram equivalência com AIO P0–P4, L0–L5, SoD, aprovação específica do CEO, PDP/PEP independente e Kill Switch.
### Segredos

- Segredos podem ser criptografados em repouso e injetados no processo consumidor. Após a entrega, Paperclip não garante que o agente não os leia/copie/exfiltre.
- Redação de logs mascara valores exatos, mas não é uma fronteira de segurança.
### Conectores, MCP e conteúdo externo

- O gateway admite políticas Allowed / Ask first / Off. O threat model exige deny-by-default, mediação completa, revogação failure-closed, limites por recurso e conteúdo externo tratado como não confiável.
- Conectores, webhooks, plugins, egress e runtimes aumentam a superfície de ataque e podem produzir efeitos externos.
- Há avisos públicos de segurança, incluindo vulnerabilidades históricas críticas/altas publicadas em abril e julho de 2026. Não se afirma que a versão atual permaneça vulnerável: falta mapear cada advisory à versão corrigida.
### Telemetria e privacidade

- README declara telemetria anônima habilitada por padrão; escopo, destinos, retenção e eventos precisam ser confirmados antes de usar dados do AIO.
## 4. Custos e viabilidade gratuita

MIT e auto-hospedagem podem evitar taxa SaaS, mas não eliminam custos de máquina, energia, armazenamento, backup, manutenção, conectividade, modelos, APIs, provedores, sandboxes e serviços conectados. Heartbeats, tarefas, comentários e execuções podem gerar cobrança de tokens diretamente pelos provedores. O sistema registra custos, alertas e hard stops, mas pode haver custos estimados, não precificados ou pendentes. Custo zero operacional permanece NÃO VERIFICADO.

## 5. Compatibilidade preliminar com AIO

**Fronteiras a preservar:** CEO é autoridade humana final; NOA administra o domínio de agentes; Orquestrador Central continua autoridade única de coordenação; Jarvis é assistente; ANOA é observabilidade/avaliação/governança transversal; módulos AIO mantêm suas fontes de verdade, permissões e contratos.

## 6. Riscos preliminares

## 7. Conclusão preliminar

Paperclip é tecnicamente relevante como plataforma de controle e gestão operacional de equipes de agentes. Tem aderência em orquestração, execução, organização, permissões, tarefas, custos, conectores e auditoria.

A sobreposição com AIO Hub, NOA, Digital Ops, Security & Risk, Integration & Tool Center e ANOA é substancial. A adoção direta poderia duplicar autoridades, registros e controles. Não deve ser tratado como substituto do AIO nem como fonte de verdade organizacional sem contratos e decisões explícitas.

**Recomendação preliminar:** manter em avaliação documental. Não instalar, integrar, conceder credenciais, ativar conectores, executar agentes ou utilizar em produção. Se houver continuidade, avaliar papel restrito e não autoritativo, sem segundo orquestrador e sem transferir o SoR do NOA/AIO.

## 8. Pendências para completar

1. Fixar tag/commit `v2026.1117.0` e reconciliar branch.
1. Mapear cada Security Advisory à versão afetada e corrigida.
1. Examinar permissões, trust presets, aprovações e enforcement.
1. Examinar isolamento de adapters, sandbox, filesystem, egress e execução local/remota.
1. Examinar API, MCP Gateway, plugins, rotinas, webhooks e conexões.
1. Examinar backup/restore, export/import, retenção e integridade dos logs.
1. Examinar telemetria, privacidade, armazenamento e requisitos operacionais.
1. Comparar contratos com NOA, Orquestrador, ANOA e M08.
1. Elaborar score documental por domínio; sem score técnico sem teste autorizado.
1. Consolidar decisão de compatibilidade para deliberação do CEO.
## 9. Estados e limites

- **APPROVED:** auditoria documental/técnica solicitada; adoção não aprovada.
- **DOCUMENTED:** relatório v0.1 registra escopo e achados preliminares.
- **IMPLEMENTED:** somente criação deste registro, se confirmada.
- **TESTED:** não executado; sem instalação, testes, scans ou runtime.
- **VERIFIED:** pendente de readback; leitura do documento não é certificação técnica.
- **SYNCED:** não realizado.
- **Responsável:** agente documental pela pesquisa; CEO por decisões reservadas.
- **Critério de conclusão:** resolver pendências com fontes rastreáveis, explicitar limitações, concluir matriz de compatibilidade e apresentar recomendação sem ultrapassar escopo documental.
- **Próxima ação:** continuar auditoria estática de segurança, permissões, APIs, adapters, rotinas, telemetria, custos e recuperação.
## 10. Fontes externas

- Repository / README: https://github.com/paperclipai/paperclip
- Architecture: https://github.com/paperclipai/paperclip/blob/master/docs/start/architecture.md
- Deployment: https://github.com/paperclipai/paperclip/blob/master/docs/deploy/overview.md
- Authentication: https://github.com/paperclipai/paperclip/blob/master/docs/api/authentication.md
- Secrets: https://github.com/paperclipai/paperclip/blob/master/docs/deploy/secrets.md
- Roles and permissions: https://github.com/paperclipai/paperclip-docs/blob/main/docs/administration/roles-and-permissions.md
- Connections threat model: https://github.com/paperclipai/paperclip/blob/master/doc/connections/SECURITY-THREAT-MODEL.md
- Costs: https://github.com/paperclipai/paperclip-docs/blob/main/docs/guides/day-to-day/costs.md
- Releases: https://github.com/paperclipai/paperclip/releases
- Changelog v2026.1117.0: https://www.paperclip.inc/changelog/v2026.1117.0/
- Security policy: https://github.com/paperclipai/paperclip/blob/master/SECURITY.md
- Security advisories: https://github.com/paperclipai/paperclip/security/advisories
## ADENDO 001 — Reconciliação inicial de Security Advisories — 2026-11-23

A consulta direta à lista de Security Advisories do repositório identificou avisos Critical/High relacionados a RCE, autorização, isolamento entre empresas e execução local.

### Interpretação e limite

- Os três primeiros avisos declaram versões corrigidas em 2026.416.0; a release de referência v2026.1117.0 é posterior. Isso é evidência de correção publicada, não prova de que o binário/tag foi testado nesta auditoria.
- Para GHSA-x8hx-rhr2-9rf7, o código atual master mostra shouldEnablePrivateHostnameGuard habilitado quando deploymentExposure=private e deploymentMode é local_trusted ou authenticated; server/src/app.ts aplica o middleware. server/src/config.ts resolve local_trusted como private. O advisory, porém, continua sem versão corrigida declarada.
- Nenhum PoC foi executado, nenhuma instância foi instalada e nenhum teste de regressão foi realizado.
- Requisito de avaliação futura: fixar o commit/tag exato da release, verificar o histórico do middleware e os testes correspondentes, e manter a análise em leitura estática até autorização separada para testes.
**Impacto para a avaliação AIO:** risco de autorização/isolamento entre empresas permanece material até a versão exata e as correções serem reconciliadas; modo local confiável não deve ser considerado seguro por pressuposto. A adoção continua NÃO APROVADA.

**Fontes primárias:**

- https://github.com/paperclipai/paperclip/security/advisories/GHSA-68qg-g8mg-6pr7
- https://github.com/paperclipai/paperclip/security/advisories/GHSA-47wq-cj9q-wpmp
- https://github.com/paperclipai/paperclip/security/advisories/GHSA-3xx2-mqjm-hg9x
- https://github.com/paperclipai/paperclip/security/advisories/GHSA-x8hx-rhr2-9rf7
- https://github.com/paperclipai/paperclip/blob/master/server/src/app.ts
- https://github.com/paperclipai/paperclip/blob/master/server/src/config.ts
**Estados:** DOCUMENTADO — adendo de reconciliação; TESTADO — não executado; VERIFICADO — readback pendente; SYNCED — não realizado.

## ADENDO 002 — Permissões, conexões, segredos e custos — 2026-11-23

### 1. Modelo de autorização

A documentação versionada para v2026.1117.0 descreve quatro papéis humanos por empresa (Owner, Admin, Operator, Viewer), grants explícitos e uma camada superior de instance admin. Agentes e humanos passam pelo mesmo permission engine, mas a hierarquia organizacional de agentes é separada do modelo de autorização.

Achados relevantes:

- Owner e Admin compartilham quase todos os grants; Owner mantém users:manage_permissions.
- Operator é o papel padrão de convites e possui grants amplos: criar/configurar agentes, criar skills, gerenciar conexões e runtime, usar/admin ferramentas, convidar pessoas e atribuir tarefas.
- A documentação declara que grants são aditivos: não existe camada de deny; grants explícitos persistem após mudança de papel. Isso aumenta a importância de reconciliação de grants e revogação explícita.
- Alguns grants são explicit-only; outros são implícitos por papel. Instance admin pode administrar todas as empresas.
- Agentes standard-trust podem escrever em issues que conseguem ler; limites de confiança, responsible-user e isolamento entre empresas são camadas adicionais. O limite de cross-issue writes é documentado como enforcement a partir de 2026-08-11; não foi testado nesta auditoria.
- Local trusted trata chamadas como board operator; não oferece login humano e, por isso, não deve ser confundido com identidade individual/SoD verificável.
**Comparação AIO:** não há equivalência demonstrada entre esse modelo e a matriz AIO P0–P4/L0–L5, segregação de funções, aprovação CEO por ação/objeto/validade e PDP/PEP independente. O modelo aditivo sem deny é uma diferença material para o princípio fail-closed do AIO.

### 2. Conexões e superfície de execução

O threat model de conexões define como requisitos: deny-by-default, mediação completa em cada chamada, revogação failure-closed, limites por recurso, validação de ownership/tenant, quarentena de novas ações de escrita e conteúdo externo sempre não confiável. Também exige verificação de assinatura/deduplicação para webhooks e filtros de recursos para provedores amplos.

Risco residual explicitamente declarado pelo próprio projeto:

- plugin workers são código runtime confiável, não um sandbox rígido;
- servidores MCP remotos são superfícies de supply chain e prompt injection;
- escopos OAuth do provedor podem ser mais amplos que os filtros internos do Paperclip;
- autorização precisa ser aplicada no servidor central, não delegada ao plugin.
Esses requisitos são tecnicamente positivos, mas constituem threat model/requisitos documentados; não equivalem a prova de que todas as rotas, plugins, adapters e versões os cumprem.

### 3. Segredos

Segredos são criptografados em repouso e resolvidos/injetados no processo consumidor imediatamente antes da chamada. O projeto declara que não consegue garantir sigilo depois que o valor chega ao agente, sandbox ou host remoto. Portanto, qualquer segredo vinculado a um agente deve ser tratado como disponível para esse agente e suas ferramentas subsequentes.

### 4. Custos e hard stops

O guia de custos afirma que cada heartbeat, tarefa e comentário pode gerar chamadas de modelo e cobrança direta do provider. Paperclip registra uso/custos e oferece:

- orçamento mensal por empresa;
- orçamento mensal por agente;
- orçamento lifetime por projeto;
- alerta em 80% e pausa automática em 100%;
- bloqueio de novas execuções quando há custo pendente ou uso sem preço confiável (padrão);
- reserva por execução opcional, desativada por padrão.
Limites e ressalvas:

- custo sem preço não é tratado como zero;
- alguns valores são estimados e aparecem separados dos valores reportados;
- contas/subscrições podem não ser atribuídas a um agente ou projeto específico;
- orçamento por agente e empresa é mensal em USD; orçamento por projeto é lifetime;
- a documentação informa que o setup flow não configura cap automaticamente para cada agente; políticas precisam ser criadas explicitamente.
- custos de provider, assinatura, infraestrutura e operação continuam existindo mesmo com licença MIT e auto-hospedagem.
**Comparação AIO:** há valor como mecanismo de budget control de agentes, mas não substitui M10/IO Coach, reconciliação de faturas, custo imputado/compartilhado, orçamento de portfólio, alocação global de recursos e métricas de valor do AIO.

### 5. Avaliação consolidada deste adendo

- Compatibilidade funcional: ALTA em tarefas, conexões, autorização, audit e custos de agentes.
- Compatibilidade de governança: PARCIAL / NÃO DEMONSTRADA.
- Adequação como autoridade organizacional ou SoR do AIO: NÃO RECOMENDADA.
- Uso como componente auxiliar: somente hipótese para futura avaliação, com NOA, Orquestrador, ANOA e M08 preservados como autoridades/SoRs definidos pelo AIO.
**Fontes primárias:**

- https://github.com/paperclipai/paperclip-docs/blob/main/docs/administration/roles-and-permissions.md
- https://github.com/paperclipai/paperclip/blob/master/doc/connections/SECURITY-THREAT-MODEL.md
- https://github.com/paperclipai/paperclip/blob/master/docs/deploy/secrets.md
- https://github.com/paperclipai/paperclip-docs/blob/main/docs/guides/day-to-day/costs.md
- https://github.com/paperclipai/paperclip/blob/master/docs/deploy/overview.md
- https://github.com/paperclipai/paperclip/blob/master/docs/api/authentication.md
**Estados:** DOCUMENTADO — adendo; TESTADO — não executado; VERIFICADO — readback pendente; SYNCED — não realizado.

## ADENDO 003 — Escopo funcional, roadmap, observabilidade e matriz dos 14 módulos AIO — 2026-11-23

### 1. Escopo funcional confirmado pelo README e arquitetura

Paperclip é um control plane abrangente, com:

- organograma e gestão de agentes;
- objetivos, projetos, tarefas, dependências e checkout atômico;
- heartbeats e rotinas por cron/API/webhook;
- execução por adapters e workspaces, com sandbox opcional conforme provedor;
- aprovações, revisão de tarefas, revisões de configuração e rollback;
- skills, avaliações de agentes e feedback;
- apps, conexões, MCP Tool Gateway e plugins;
- custos, budgets e hard stops;
- activity log, arquivos, artefatos e export/import de organizações.
O README o descreve como plataforma que organiza runtimes externos, e declara explicitamente que não é um framework de agentes. A arquitetura documenta quatro camadas principais: React UI, Express REST API, PostgreSQL/PGlite e adapters.

### 2. Memória, observabilidade e telemetria

- O roadmap do README marca Memory / Knowledge como item em andamento (🟡), não como capacidade concluída. Portanto, não substitui AIO Second Brain nem ORB.
- OpenTelemetry é opt-in e, conforme README, instrumenta traces do servidor; Sentry também é opt-in. Não há evidência de equivalência com ANOA como plataforma transversal de observabilidade, operações, avaliação, governança e visão de portfólio.
- Telemetria anônima de uso está habilitada por padrão. O README declara que não coleta dados pessoais, conteúdo de issues, prompts, caminhos de arquivos ou segredos; referências de repositórios privados são hasheadas com salt por instalação. Há opt-out por PAPERCLIP_TELEMETRY_DISABLED=1, DO_NOT_TRACK=1 ou config.
- A política declarada é positiva, mas a auditoria não capturou tráfego nem inspecionou runtime; a implementação real e a lista completa de eventos não foram verificadas.
### 3. Matriz de compatibilidade — os 14 módulos AIO

### 4. Sistemas transversais

- ANOA: sobreposição parcial em activity logs, runs, custos e traces opcionais; ANOA permanece superior em escopo AIO e não deve ser substituída.
- SMA: não há equivalência demonstrada; Paperclip não prova ser sistema transversal de relacionamento/coordenação com o alcance definido para SMA.
- ORB: não substitui Second Brain global; Memory / Knowledge está no roadmap.
- Jarvis: interface de chat e agentes não equivale ao assistente AIO nem à sua política de encaminhamento.
- AIO Hub: Paperclip tem grande abrangência de controle operacional, mas isso torna a duplicação de autoridade mais provável, não menos.
### 5. Conclusão de encaixe

A maior aderência de Paperclip está em M01, M03, M04 e M08, seguida de M06, M09, M10 e M11. Nos demais módulos, a aderência é indireta ou baixa. O valor potencial é de referência funcional ou componente auxiliar restrito; a substituição de módulos AIO não é recomendada.

**Fontes primárias:**

- https://github.com/paperclipai/paperclip/blob/master/README.md
- https://github.com/paperclipai/paperclip/blob/master/docs/start/architecture.md
- https://github.com/paperclipai/paperclip/blob/master/docs/deploy/overview.md
**Estados:** DOCUMENTADO — matriz e achados adicionados; TESTADO — não executado; VERIFICADO — readback pendente; SYNCED — não realizado.

## ADENDO 004 — Deployment, adapters, isolamento e recuperação — 2026-11-23

### 1. Implantação e requisito operacional

A documentação define três perfis:

- local_trusted: sem login, bind loopback, destinado a uma única pessoa em máquina local;
- authenticated + private: login obrigatório, para rede privada/VPN/Tailscale/LAN;
- authenticated + public: login obrigatório e URL pública explícita.
O README e o guia de deployment recomendam local_trusted apenas para experimentação local e authenticated para acesso remoto. Local_trusted trata as requisições como operador local; isso não fornece identidade individual nem SoD para o AIO.

A stack documentada exige Node.js 24.11+, pnpm 9.15+ para desenvolvimento, React/Vite, Express/TypeScript, PostgreSQL 17 ou PGlite embarcado e adaptadores. O banco embarcado simplifica o uso inicial, mas não resolve sozinho backup completo, alta disponibilidade ou operação de produção.

### 2. Execução de agentes e isolamento

- Paperclip separa control plane e execution plane; adapters iniciam/chamam runtimes externos.
- O README afirma que, por padrão, execuções podem ocorrer no host; ambientes remotos/sandbox dependem de configuração e plugins/provedores.
- O adapter process executa comandos arbitrários na mesma máquina do Paperclip. A documentação indica que ele não aparece no seletor normal da UI, mas pode ser configurado por API ou importação de organização.
- Adapters CLI herdam as permissões do usuário do sistema operacional que executa o servidor; cwd/env determinam o que o processo acessa.
- A documentação de adapters classifica essa superfície como alto risco e recomenda limites de rede, timeouts e evitar flags de bypass de permissões/aprovações/sandbox.
- Sandboxes externos podem fornecer isolamento forte, inclusive Kubernetes com políticas de rede e Kata/Firecracker, mas dependem de infraestrutura e configuração próprias; não são garantidos pelo modo self-hosted básico.
**Parecer:** a existência de sandbox não significa que toda execução esteja isolada. Para o AIO, execução no host sem contenção comprovada é impeditivo para qualquer uso com agentes autônomos ou credenciais reais.

### 3. Banco, backup e recuperação

- PostgreSQL/PGlite é o armazenamento de estado; o banco embarcado persiste entre reinicializações.
- Backups lógicos automáticos são documentados como habilitados por padrão, aproximadamente a cada 60 minutos, retenção de 30 dias no guia atual.
- O backup lógico cobre schemas de banco, journal de migrations e schemas de plugins, mas não inclui uploads em disco local, workspaces, arquivos de armazenamento nem a chave mestra local de segredos.
- Para recuperação completa com provider local_encrypted, database e master.key precisam ser preservados juntos. A chave padrão fica em ~/.paperclip/instances/default/secrets/master.key.
- Um backup gravado com sucesso não prova restauração funcional. O mapa de operações do próprio projeto distingue backup e restore e recomenda verificar restauração em alvo descartável separado.
- A auditoria não criou backup, não restaurou dados e não testou disaster recovery.
**Parecer:** há recursos úteis de backup, mas a recuperação integral depende de múltiplos caminhos de dados e de verificação operacional. Não equivale a um plano de continuidade/recuperação AIO validado.

### 4. Consequências para AIO

1. Local_trusted não atende governança multiagente com identidade individual.
1. Execução padrão no host e process adapter podem ampliar o impacto de prompt injection, bug de autorização ou agente comprometido.
1. Sandboxing forte exige configuração/infraestrutura adicional e avaliação de custo.
1. Backup de banco não é backup completo; segredo e workspace exigem preservação adicional.
1. O modo de deployment e a configuração de adapters devem ser considerados parte do threat model, não simples preferências técnicas.
### 5. Pendências específicas

- Fixar release/tag/commit e confirmar os defaults efetivos de deployment, backup e secrets para essa tag.
- Revisar cada adapter estável e experimental, identificando execução no host, SSH, remote runner e sandbox.
- Revisar configuração de filesystem, rede/egress, permissões do processo e flags de bypass.
- Reconciliar backup de banco, armazenamento, workspaces e chave mestra; verificar restore somente com autorização específica e em destino descartável.
- Mapear o isolamento de plugin workers e ambientes no modo self-hosted sem serviços pagos.
**Fontes primárias:**

- https://github.com/paperclipai/paperclip/blob/master/docs/deploy/overview.md
- https://github.com/paperclipai/paperclip/blob/master/docs/start/architecture.md
- https://github.com/paperclipai/paperclip/blob/master/docs/adapters/overview.md
- https://github.com/paperclipai/paperclip/blob/master/docs/adapters/creating-an-adapter.md
- https://github.com/paperclipai/paperclip-docs/blob/main/docs/reference/adapters/sandbox-providers.md
- https://github.com/paperclipai/paperclip-docs/blob/main/docs/reference/adapters/process.md
- https://github.com/paperclipai/paperclip/blob/master/doc/database-backups.md
- https://github.com/paperclipai/paperclip/blob/master/docs/deploy/secrets.md
**Estados:** DOCUMENTADO — adendo; TESTADO — não executado; VERIFICADO — readback pendente; SYNCED — não realizado.

## ADENDO 005 — Aprovações, autoridade humana e política de ações — 2026-11-23

### 1. Aprovações documentadas

Paperclip documenta gates para contratação de agentes, estratégia inicial do CEO agente e ações de ferramenta configuradas como Ask first. O board operator pode aprovar, rejeitar ou solicitar revisão. A decisão fica registrada em activity log.

### 2. Limites de autoridade

- O board operator pode criar agentes diretamente pela UI, contornando o fluxo de aprovação de contratação.
- O board operator pode pausar, retomar, terminar agentes, reatribuir tarefas e ajustar budgets.
- A documentação de approvals permite que um humano ou automação autorizada pelo board decida por CLI.
- O modelo de board não prova identidade única do CEO humano do AIO, nem aprovação exclusiva do CEO para toda ação material.
- No modo local_trusted, chamadas são tratadas como operador local, sem autenticação individual.
### 3. Política de ações de conectores

A documentação de action permissions informa que ações ativas de uma conexão nova começam em Allowed, inclusive escritas e ações destrutivas. Ask first exige aprovação humana por chamada; Off bloqueia a ação. Isso exige configuração deliberada de cada conexão/ação.
O threat model exige deny-by-default e ausência de acesso de agente até existir caminho explícito de perfil/binding/policy. A combinação das duas regras precisa ser avaliada no fluxo real: conexão ativa Allowed não deve ser confundida com autorização automática de todo agente, mas, uma vez concedido o caminho de acesso, ações podem permanecer Allowed sem aprovação por chamada.

### 4. Comparação com AIO

- AIO: CEO humano é autoridade final; decisões reservadas não podem ser delegadas implicitamente.
- Paperclip: board operator tem amplos poderes; existem fluxos de aprovação, mas também caminhos diretos de administração.
- AIO: segregação de funções, aprovação por objeto/ação/escopo/validade e trilha de evidência são requisitos de governança.
- Paperclip: oferece papéis/grants e activity log, mas não foi demonstrada equivalência com a matriz AIO, nem enforcement de aprovação exclusiva do CEO.
### 5. Parecer

Compatibilidade de workflow de aprovação: PARCIAL.
Compatibilidade com autoridade exclusiva do CEO AIO: NÃO DEMONSTRADA.
Adoção sem política externa AIO: NÃO RECOMENDADA.
Qualquer uso futuro teria de impedir caminhos de bypass, reduzir privilégios padrão, configurar ações destrutivas para Ask first ou Off e manter autorização final sob controle do AIO.

**Fontes primárias:**

- https://github.com/paperclipai/paperclip-docs/blob/main/docs/guides/day-to-day/approvals.md
- https://github.com/paperclipai/paperclip-docs/blob/main/docs/connectors/action-permissions.md
- https://github.com/paperclipai/paperclip/blob/master/docs/guides/board-operator/approvals.md
- https://github.com/paperclipai/paperclip/blob/master/docs/api/approvals.md
**Estados:** DOCUMENTADO — adendo; TESTADO — não executado; VERIFICADO — readback pendente; SYNCED — não realizado.

## ADENDO 006 — Fixação da release e reconciliação de defaults — 2026-11-23

### 1. Versão auditada como referência

A release foi fixada em v2026.1117.0, publicada em 2026-11-18, commit curto c0f1328. O release informa 1.366 commits em master após essa tag. Portanto:

- v2026.1117.0 é a baseline desta auditoria;
- código em master posterior não é evidência de comportamento da release;
- documentação em main/master só é atribuída à release quando seu frontmatter/commit ou arquivo versionado confirma a versão;
- testes de runtime permanecem fora do escopo.
### 2. DNS rebinding — correção da classificação anterior

A inspeção do código da própria tag v2026.1117.0 confirma:

- server/src/app.ts importa e aplica privateHostnameGuard;
- shouldEnablePrivateHostnameGuard retorna true para deploymentExposure=private e deploymentMode local_trusted ou authenticated;
- server/src/config.ts resolve deploymentExposure=private quando deploymentMode=local_trusted;
- o middleware compara Host, bind e dados do socket e rejeita hostnames não permitidos.
Assim, existe mitigação de código na release contra a classe de DNS rebinding descrita em GHSA-x8hx-rhr2-9rf7. O advisory público ainda lista Patched versions: None. Classificação corrigida: **MITIGAÇÃO PRESENTE NA TAG — METADADO DO ADVISORY NÃO RECONCILIADO — EFICÁCIA NÃO TESTADA**. Não classificar como vulnerabilidade confirmadamente aberta nem como correção formalmente encerrada sem regressão e reconciliação do advisory.

### 3. Defaults observados no código da release

- local_trusted resolve exposure=private e bind default para 127.0.0.1.
- authDisableSignUp tem fallback false; o cadastro não é desabilitado por padrão, salvo configuração explícita.
- secretsStrictMode deriva do arquivo/env e, sem override, é true quando deploymentMode=authenticated; em local_trusted o fallback é false.
- companyDeletionEnabled tem fallback true em local_trusted e false em authenticated.
- databaseBackupEnabled tem fallback true; intervalo fallback 60 minutos; databaseBackupRetentionDays tem fallback 7 dias.
- O guia de backup consultado descreve 30 dias como padrão. O fallback de 7 dias em config.ts e o padrão de 30 dias na documentação indicam que o valor efetivo pode depender do arquivo produzido no onboarding. Não foi executado onboarding nem lido config gerado.
### 4. Consequências de configuração para AIO

- Se algum dia houver avaliação em modo autenticado, desabilitar cadastro aberto explicitamente e exigir política de convite/identidade apropriada.
- Não usar local_trusted em host compartilhado ou acessível por processos não confiáveis; não oferece identidade individual, SoD nem strict secrets por padrão.
- Não depender do default de backup: definir retenção explicitamente e preservar banco, arquivos, workspaces e chave mestra.
- Company deletion e demais poderes do board precisam de proteção operacional independente.
### 5. Limite da reconciliação

A leitura estática da tag confirma presença de funções e middleware, não comprova que o serviço compilado está livre de bypasses. Nenhum teste unitário, teste de integração, PoC, scan ou runtime foi executado. A discrepância do GHSA e a diferença de retenção permanecem itens documentais abertos.

**Fontes fixadas na release:**

- https://github.com/paperclipai/paperclip/releases/tag/v2026.1117.0
- https://github.com/paperclipai/paperclip/blob/v2026.1117.0/server/src/app.ts
- https://github.com/paperclipai/paperclip/blob/v2026.1117.0/server/src/config.ts
- https://github.com/paperclipai/paperclip/blob/v2026.1117.0/server/src/middleware/private-hostname-guard.ts
- https://github.com/paperclipai/paperclip/blob/v2026.1117.0/docs/deploy/overview.md
- https://github.com/paperclipai/paperclip/blob/v2026.1117.0/docs/deploy/secrets.md
- https://github.com/paperclipai/paperclip/blob/v2026.1117.0/docs/adapters/overview.md
**Estados:** DOCUMENTADO — reconciliação da tag; TESTADO — não executado; VERIFICADO — readback pendente; SYNCED — não realizado.

## ADENDO 007 — Síntese executiva e estado da auditoria — 2026-11-23

### 1. Parecer por dimensão

### 2. Conclusão recomendada até aqui

**Não recomendar adoção como plataforma central do AIO Digital Office.** O Paperclip tem valor técnico real e merece ser mantido como referência comparativa, mas sua missão já coincide com parte importante do AIO Hub/Orquestrador, NOA, Digital Ops e Integration & Tool Center. A adoção direta duplicaria control plane, hierarquia, permissões, rotinas, custos e trilhas de auditoria.

Uma hipótese futura de componente auxiliar só poderia ser reavaliada se:

1. AIO mantiver autoridade única e fonte de verdade em AIO Hub/Orquestrador e NOA;
1. Paperclip não criar um segundo CEO/board autoritativo;
1. políticas AIO controlarem grants, conectores, credenciais, egress e aprovações;
1. execuções ocorrerem em sandbox isolado e verificável, não no host compartilhado;
1. custo total e dependências forem demonstrados;
1. backup/restore e auditoria forem compatíveis com os requisitos AIO.
Essa hipótese não está aprovada e não autoriza instalação, teste ou integração.

### 3. Estado operacional

- Pesquisa documental e leitura estática: EM ANDAMENTO.
- Relatório REL-001 v0.1: DOCUMENTADO e lido de volta.
- Adendos 001–006: DOCUMENTADOS e lidos de volta.
- Registro de escritas NS-LOG-DE-INGESTAO: atualizado e lido de volta.
- Instalação/implementação: NÃO REALIZADA.
- Testes, scans, pentest e runtime: NÃO REALIZADOS.
- Integração/credenciais/deploy: NÃO REALIZADOS.
- Sincronização externa: NÃO REALIZADA.
- Adoção: NÃO APROVADA.
### 4. Trabalho ainda necessário para encerrar a auditoria documental/estática

1. Revisar a matriz completa de permissões e serviços de autorização na tag exata.
1. Reconciliar os testes automatizados existentes para auth, tenant isolation, connectors, runtime e backup, sem executá-los.
1. Revisar APIs e contratos de integração, MCP, plugins, rotinas e webhooks na tag exata.
1. Revisar a configuração de ambientes, execução no host, sandbox, filesystem e egress.
1. Conferir telemetria, storage, logs, export/import e backup na tag exata.
1. Fazer inventário documental de dependências/licenças e manutenção/supply chain.
1. Reconciliar cada advisory com a tag e os commits corretivos, inclusive a divergência do GHSA de DNS rebinding.
1. Fechar a matriz dos 14 módulos e sistemas transversais com evidências e nível de confiança.
1. Emitir parecer final e submeter a recomendação ao CEO.
**Critério de conclusão:** todos os itens acima devem ter evidência ou ser explicitamente classificados como não verificáveis sem teste/execução; nenhum item pode ser silenciosamente marcado como resolvido.

**Próxima ação imediata:** continuar a inspeção estática da tag v2026.1117.0, começando por autorização/tenant isolation e APIs de integração. Manter o escopo sem implementação.

## ADENDO 008 — Autorização, isolamento multiempresa, API/MCP e plugins — 2026-11-23

### 1. Autorização central e isolamento entre empresas

A leitura estática da tag `v2026.1117.0` confirma um serviço central `server/src/services/authorization.ts` com atores `board`, `agent` e `none`; contexto de empresa; memberships; grants por principal; escopos de chaves; trust presets; decisões explícitas de allow/deny e motivos auditáveis.

Achados específicos na implementação:

- Para atores agente, a decisão verifica a presença de agentId, compara o companyId do ator com o companyId do recurso e recarrega o agente no banco confirmando que ele pertence à mesma empresa. Divergências retornam `deny_company_boundary`.
- Chaves de escopo `skill_test` e `task_bridge` recebem restrições próprias; ambas são impedidas de administrar conexões.
- Para atores humanos, as decisões consultam membership ativo e grants; o papel Viewer é excluído de ações privilegiadas como wake, runtime management, leitura de segredos e gestão de filas de decisão.
- Rotas de agentes e do Tool Gateway também aplicam `assertCompanyAccess`; algumas rotas aplicam verificações adicionais de papel/grant.
- A autenticação por JWT de agente documentada exige agent ID e company ID coerentes, agente existente e não terminado/não pendente; o escopo de empresa é aplicado depois da autenticação.
**Exceções e riscos preservados:**

- `local_implicit`/local trusted e instance admin possuem caminhos privilegiados próprios. Local trusted não oferece identidade individual equivalente a uma sessão autenticada e não atende, por si só, segregação de funções ou aprovação exclusiva do CEO AIO.
- A implementação possui defaults simples por membership em determinadas ações, além de grants explícitos e trust presets. Portanto, não basta mapear os nomes dos papéis: a matriz AIO precisa ser comparada ação por ação, recurso por recurso e por origem de autenticação.
- A leitura estática não prova ausência de bypass em todas as rotas nem eficácia de isolamento em runtime.
**Parecer parcial:** há mecanismos reais de isolamento por empresa e autorização central na tag. Isso reduz a incerteza em relação à ausência total de controle, mas não comprova equivalência com AIO P0–P4/L0–L5, PDP/PEP independente, SoD e aprovação reservada ao CEO. Compatibilidade: PARCIAL / NÃO EQUIVALENTE DEMONSTRADA.

### 2. API e contratos do Tool Gateway

A rota `server/src/routes/tool-gateway.ts` mostra:

- Gestão de gateways nomeados sob `/companies/:companyId/tools/gateways`, protegida por `connections:gateway`, `tools:admin` e acesso à empresa.
- Criação, alteração e revogação de tokens com validação de schema e checagem de autorização.
- Criação de sessões MCP com companyId, agentId e runId; quando o chamador é agente, companyId/agentId/runId são derivados do ator autenticado, e não livremente escolhidos no corpo.
- Revogação de sessão com verificação de empresa e, para agente, escopo vinculado a agentId/runId.
- Endpoints de listagem e chamada de ferramentas exigem token de sessão do gateway; o protocolo MCP nomeado exige bearer token.
O serviço central de autorização também diferencia operações de administração de conexão e restringe credenciais de teste/task bridge. A rota, entretanto, não é evidência suficiente de que cada conector upstream respeite o menor privilégio no provedor externo; os escopos OAuth/API do provedor continuam sendo uma fronteira separada.

**Parecer parcial:** desenho de API com validação e autorização por empresa visível no código. Ainda falta inventário completo de rotas sensíveis e reconciliação de cada contrato com os controles AIO.

### 3. MCP, políticas e pontos de enforcement

A implementação do gateway expõe protocolo JSON-RPC/MCP para listar ferramentas e executar chamadas por gateway nomeado. As rotas de administração exigem autorização de gestão; sessões são associadas a empresa, agente e execução; tokens possuem revogação.

A evidência do código consultado confirma a existência desses pontos de enforcement, mas não permite afirmar que toda chamada MCP em qualquer adapter/runtime passa obrigatoriamente pelo gateway. O próprio desenho separa gateway nomeado de outras formas de MCP configuradas diretamente no runtime/adaptador. Configuração MCP no host/runtime pode, portanto, representar caminho diferente daquele mediado pelo gateway.

**Risco AIO:** exigir como condição de qualquer hipótese futura que ferramentas externas de agentes sejam mediadas por uma política AIO verificável, com inventário de caminhos diretos, tokens, grants, revogação e trilha de auditoria. Não considerar “MCP disponível” equivalente a “MCP governado”.

### 4. Plugins e isolamento de processo

A leitura de `plugin-loader.ts`, `plugin-worker-manager.ts` e `plugin-tool-registry.ts` na tag confirma:

- Um worker de processo separado por plugin, com comunicação JSON-RPC por stdio/IPC e recuperação de falhas.
- Handlers host-worker construídos por plugin e condicionados às capabilities declaradas no manifesto.
- Configuração de plugin por empresa; o bootstrap do worker começa vazio e recebe configuração da empresa por caminho controlado.
- Na atualização, novas capabilities que não existiam no manifesto anterior são detectadas e bloqueiam a atualização até aprovação administrativa.
- O ambiente do worker não herda integralmente `process.env`; é construído com variáveis controladas, com repasse seletivo de credenciais para drivers de sandbox reconhecidos e sob condições de origem confiável.
- O dispatcher valida parâmetros contra o schema declarado e encaminha a ferramenta ao worker correspondente.
**Limite crítico:** processo separado e ambiente reduzido fornecem isolamento de falha e redução de exposição de variáveis; não demonstram sandbox de segurança do sistema operacional. A função de spawn observada usa `child_process.fork`, sem evidência no trecho inspecionado de namespace/container, usuário de sistema distinto, seccomp ou filesystem/network sandbox aplicado ao worker genérico. Plugins locais são, portanto, código confiável dentro da fronteira operacional do host; o isolamento forte precisa ser comprovado por mecanismo externo e configuração específica.

### 5. Testes automatizados existentes — inventário parcial

O `package.json` da tag declara suites/comandos para Vitest (`test`, `test:run`, modos general/serialized), runner acceptance, Playwright E2E, smoke de MCP fixtures e smoke de gateways/adapters. Isso comprova que há infraestrutura de testes automatizados no repositório, não que os testes passaram na release ou que cobrem integralmente cada fronteira desta auditoria.

Nesta etapa não foi possível reconciliar com evidência suficiente a lista completa dos arquivos de teste específicos de autorização multiempresa, permissões, Tool Gateway, MCP e plugin worker para a tag fixada. Nenhum teste foi executado. O inventário nominal e a associação teste → requisito → rota/serviço continuam ABERTOS.

### 6. Matriz de conclusão desta etapa

### 7. Próxima ação

Continuar a inspeção estática com foco em: (a) localizar e mapear os testes da tag para autorização, isolamento, gateways, MCP e plugins; (b) seguir o caminho completo de uma chamada de ferramenta do adapter até o serviço e o provedor externo; (c) mapear grants e defaults efetivos de agentes recém-criados versus agentes existentes; (d) identificar quais caminhos MCP podem operar sem o gateway; (e) conferir capability gates e limites do worker de plugin.

**Critério de conclusão:** cada requisito deve estar ligado a arquivo/linha/commit e, quando existente, a teste automatizado específico; lacunas sem evidência devem permanecer explicitamente NÃO VERIFICADAS. Não executar testes, scans, instalação ou runtime.

**Estados:** DOCUMENTADO — esta inspeção estática; TESTADO — não executado; IMPLEMENTADO — nenhuma implementação do Paperclip; VERIFIED — evidências de código consultadas e conteúdo do ADENDO 008 confirmado por readback em 2026-11-23; SYNCED — não realizado.

### Fontes primárias fixadas na tag

- authorization.ts — v2026.1117.0
- agents.ts — v2026.1117.0
- tool-gateway.ts — v2026.1117.0
- tool-gateway service — v2026.1117.0
- plugin-loader.ts — v2026.1117.0
- plugin-worker-manager.ts — v2026.1117.0
- plugin-tool-registry.ts — v2026.1117.0
- package.json — v2026.1117.0
- Authentication reference
## ADENDO 009 — Inventário e matriz de testes automatizados de segurança — 2026-11-23

### 1. Método e integridade do escopo

- Referência consultada: tag `v2026.1117.0`.
- Commit confirmado pela árvore Git da tag: `c0f132898d2a2677312d8c72096187b27a3d9a38`.
- Árvore consultada: endpoint Git Trees recursivo; 15.932 entradas.
- A listagem identificou 1.161 arquivos de teste sob `server/src/__tests__`; 207 desses nomes de arquivo correspondem a termos amplos de segurança/autorização/tenant/empresa/gateway/MCP/plugin/segredo/token/conector/acesso. Esses números são triagem por caminho/nome, não contagem de testes de segurança únicos nem medida de cobertura.
- Foram abertos e inspecionados os conteúdos dos testes selecionados abaixo, sempre na tag fixada.
- Nenhum comando de teste foi executado. A presença de um teste e suas assertions no código não comprova que passou na release/CI, nem sua cobertura em runtime.
### 2. Matriz teste → requisito de segurança

### 3. Testes representativos inspecionados e linhas

As linhas abaixo são linhas da versão fixada e permitem abrir diretamente os cenários. São referências a código-fonte, não resultados de execução.

#### Autorização e multiempresa

- authorization-service.test.ts — linhas 570–616: decisões cross-company negadas e atribuição simples no mesmo tenant.
- authorization-service.test.ts — linhas 863–985: revalidação de membership, viewer deny, responsável indisponível e delegação protegida.
- authz-company-access.test.ts: viewer read-only, local trusted, membership ausente e autorização on-behalf-of.
- agent-auth-jwt.test.ts — linhas 111–160 e 194–316: expiração, issuer/audience, separação por empresa, instance id e fallback legacy.
#### Gateway e MCP

- tool-gateway.test.ts — linhas 904–1045: bearer token, ferramentas filtradas, default-deny, token limitado a tools/list e revogação.
- tool-gateway.test.ts — linhas 1594–1720: agente sem perfil não vê nem executa ferramentas; chamadas permitidas são atribuídas a company/agent/run/issue.
- tool-gateway.test.ts — linhas 3760–3835: policy, approvals, retries, rate limits e company boundaries.
- tool-gateway.test.ts — linhas 4941–5145: hash de sessão, token fora de query string, revogação e auditoria sem material secreto.
- public-mcp.test.ts — linhas 497–581: expiração/revogação/membership, cross-company, viewer role e não elevação de instance admin.
- public-mcp.test.ts — linhas 628–680: consentimento explícito, sem upscope de grants antigos, recibos e rejeição de argumentos cross-company.
#### Plugins e segredos

- plugin-tenant-isolation.test.ts: lookup, upsert e deduplicação por companyId.
- plugin-worker-manager.test.ts — linhas 572–813: host context obrigatório, negação cross-company e escopos proativos.
- plugin-routes-authz.test.ts — linhas 534–984: autorização de tool/bridge, coerência de agent/run/project e contexto de ator autenticado.
- agent-instance-secrets.test.ts: segredo isolado por agente, empresa e plugin.
- secrets-routes.test.ts: segredo cross-tenant retorna 404 sem revelar existência.
- secrets-service.test.ts: referências cross-company, low-trust allowlist e acesso auditado sem valor do segredo.
- network-policy.test.ts e scoped-network-egress.test.ts: testes de construção de políticas de rede no provider Kubernetes.
### 4. Lacunas, ressalvas e riscos que permanecem

1. **Resultado de CI não reconciliado:** esta etapa prova que os testes estão presentes na árvore da tag. Ainda não foi consultado um workflow run/status específico que comprove quais suites foram executadas e passaram para o commit fixado. Não inferir sucesso a partir de arquivos existentes.
1. **Cobertura integral de rotas não demonstrada:** testes de rotas cobrem casos representativos, mas ainda falta inventário de endpoints sensíveis e mapeamento exaustivo endpoint → middleware → teste.
1. **Local trusted continua uma exceção:** há teste explícito que permite acesso sem membership para `local_implicit`; isso é comportamento intencional no modelo atual, mas incompatível com a premissa de identidade individual e SoD forte sem uma fronteira operacional adicional.
1. **Defaults de permissão merecem revisão:** o teste de `agent-permissions-service` confirma `canCreateAgents=true` para novos agentes no contexto padrão de criação, salvo low-trust/override. Não equivale a provar que qualquer agente possa contratar sem outras gates, mas requer mapear a cadeia completa de contratação e grants antes de qualquer conclusão de governança.
1. **MCP direto versus gateway:** a suite do Tool Gateway cobre políticas e chamadas mediadas. Não prova que todo caminho MCP/runtime/adaptador esteja obrigado a passar pelo gateway.
1. **Sandbox:** os testes Kubernetes demonstram construção de políticas e regras de egress no provider correspondente; não provam que o provider esteja habilitado em toda instalação, que as políticas estejam aplicadas no cluster ou que o worker local genérico seja isolado por OS.
1. **Testes live/integração:** alguns arquivos têm sufixos `.integration.test.ts` ou `.live.test.ts`; sua presença não significa que credenciais, provedores externos ou ambientes reais tenham sido usados nesta auditoria.
### 5. Parecer desta etapa

A evidência de testes automatizados no código é mais forte do que o inventário parcial anterior indicava. Há cenários explícitos e relevantes para isolamento multiempresa, autorização, MCP, Tool Gateway, plugins, workers e segredos. Em particular, há diversos testes negativos que verificam não apenas a resposta de negação, mas também que o serviço/worker/provedor não foi chamado após a negação.

**Classificação atual:**

- Existência de testes específicos no commit: DOCUMENTADO.
- Relação teste → requisito: DOCUMENTADO para os cenários listados.
- Cobertura completa de segurança: NÃO DEMONSTRADA.
- Passagem dos testes no CI para o commit fixado: NÃO VERIFICADA.
- Execução nesta auditoria: NÃO REALIZADA.
- Segurança efetiva em produção/runtime: NÃO VERIFICADA.
### 6. Próxima ação imediata

Continuar a auditoria documental com reconciliação dos workflows/status de CI vinculados ao commit exato, sem disparar workflows. Em seguida, mapear a cadeia de contratação/permissões e todos os caminhos de execução MCP, incluindo caminhos que não passam pelo Tool Gateway.

**Critério de conclusão:** evidenciar o status de CI por workflow/suite e commit; relacionar endpoint e fluxo de execução a controles e testes; manter como NÃO VERIFICADO qualquer comportamento cuja prova dependa de execução real.

**Estados:** DOCUMENTADO — ADENDO 009; TESTADO — não executado nesta auditoria; IMPLEMENTADO — nenhuma alteração no Paperclip; VERIFIED — conteúdo do ADENDO 009 confirmado por readback em 2026-11-23; SYNCED — não realizado.

## ADENDO 010 — Reengenharia da arquitetura AIO Hub orientada ao reaproveitamento do Paperclip — 2026-11-23

### 1. Autoridade, escopo e objetivo

**Direção aprovada pelo CEO nesta conversa:** interromper a estratégia de reconstruir internamente capacidades operacionais que já estejam suficientemente atendidas por infraestrutura madura; preservar os requisitos, contratos, políticas, identidade e autoridade do AIO; reorientar o desenvolvimento próprio para as lacunas e diferenciais reais do AIO Digital Office.

**Escopo desta atividade:** reconciliação documental entre:

- AIO_HUB_MASTER_ARCHITECTURE_v3.0;
- AIO_HUB_SYSTEM_BLUEPRINT_v3.0;
- AIO_HUB_GOVERNANCE_SECURITY_v3.0;
- AIO_HUB_AGENT_ORGANIZATION_v3.0;
- matriz de 14 módulos AIO já registrada nos adendos anteriores desta auditoria;
- baseline Paperclip v2026.1117.0, commit c0f132898d2a2677312d8c72096187b27a3d9a38;
- documentação pública atual do Paperclip e do Orca onOrca.dev.
Esta atividade é documental. Não instala, configura, integra, executa agentes, concede credenciais, testa runtime, altera repositórios ou implanta sistemas.

**Distinções de estado:** a direção de reengenharia e o mapeamento documental estão APPROVED. Adoção operacional/integração do Paperclip NÃO está aprovada por este registro. Compatibilidade integral NÃO VERIFICADA. Nenhum teste técnico foi executado nesta atividade.

### 2. Conclusão executiva

A arquitetura deve ser reorientada para uma separação em dois planos complementares:

1. **AIO Hub — Institutional Command & Governance Plane:** mantém a autoridade institucional AIO, a direção executiva, os contratos, a política, a coordenação global entre módulos/projetos, o despacho de alto nível, a identidade/eligibilidade governada pelo NOA, as aprovações reservadas, a consolidação de evidências e a visão executiva.
1. **Paperclip — Operational Agent Work Management Plane (candidato preferencial):** assume, após os gates de compatibilidade e segurança, a gestão operacional da força de trabalho de agentes: organograma operacional, atribuição/delegação de tarefas, projetos/objetivos de execução, rotinas/heartbeats, acompanhamento de estados, revisões operacionais, adapters, conexões, MCP/plugins, budgets de agentes e activity log.
A relação não cria dois coordenadores globais concorrentes. O AIO Hub/Orquestrador Central conserva a autoridade de coordenação institucional e define o envelope da delegação. O Paperclip coordena a execução operacional dentro desse envelope: distribui tarefas, acompanha agentes e mantém o fluxo operacional delegado. Não decide estratégia AIO, não altera políticas institucionais, não concede autoridade acima do envelope recebido e não aprova matérias reservadas ao CEO.

**Parecer arquitetural recomendado:** selecionar Paperclip como plataforma operacional-alvo preferencial para evitar reconstruir funcionalidades genéricas de gestão de agentes. Suspender o desenvolvimento próprio de equivalentes dessas funcionalidades, mantendo apenas contratos, controles, integrações e diferenciais AIO. A seleção como alvo arquitetural não equivale a aprovação para instalar, integrar ou operar Paperclip.

### 3. Mapeamento dos componentes planejados do AIO Hub

### 4. Matriz de disposição por módulo AIO (14 módulos preservados)

### 5. Fronteiras transversais que não podem ser absorvidas pelo Paperclip

- **CEO:** autoridade humana final, sem delegação implícita.
- **NOA:** sistema de gestão e controle do ecossistema de agentes; mantém registry, capabilities, identidade/governança, lifecycle e elegibilidade. Paperclip não se torna SoR do NOA.
- **ANOA:** observabilidade, operações, avaliação, governança e assurance transversal. Activity log e tracing Paperclip são sinais complementares.
- **AIO Second Brain:** memória interna do AIO Hub; não é substituída por tasks, docs ou memória operacional de ferramenta externa.
- **ORB:** segundo cérebro global separado; não é substituído pelo Paperclip.
- **Jarvis:** assistência compartilhada e recuperação/encaminhamento contextual; chat operacional Paperclip não equivale ao mandato Jarvis.
- **SMA:** sistema transversal independente; nenhuma equivalência funcional suficiente foi demonstrada.
- **AIOX:** framework/método de engenharia selecionado estrategicamente como primeiro EEE; pode executar subworkflows de engenharia delegados, não ser coordenador global paralelo. AIOX não se torna fonte de verdade ou autoridade AIO.
- **Orca (****onOrca.dev****):** ambiente desktop de desenvolvimento multiagente, worktrees, terminais, browser, editor e revisão de diffs. Deve ser tratado como workbench de engenharia, não como sistema de gestão empresarial de agentes. Se utilizado futuramente, cada workspace/branch deve estar vinculado a uma tarefa Paperclip/AIO; Orca não cria uma segunda autoridade de prioridade/aceite. A compatibilidade e a segurança de plugins/Computer Use exigem avaliação própria.
### 6. Regras de não duplicação — decisão de arquitetura proposta

1. Não construir no AIO Hub um segundo quadro de tarefas, organograma operacional de agentes, scheduler/heartbeat engine, task dispatcher interno, dashboard de sessões, motor genérico de delegação, connection manager, plugin manager ou sistema paralelo de custos por agente quando Paperclip cobrir adequadamente o requisito.
1. Não remover do AIO Hub a autoridade de escopo, roteamento global, política, gates institucionais, contratos, integração entre módulos, consolidação executiva e decisões reservadas.
1. Não duplicar no Paperclip os SoRs, registros canônicos, políticas, memória, contratos de produto, portfólio ou governança transversal do AIO.
1. Cada capacidade reaproveitada deve ter um único owner funcional, uma fonte de verdade definida e um ponto de enforcement identificável.
1. Quando houver sobreposição, Paperclip executa e registra no domínio operacional; AIO governa, reconcilia e decide no domínio institucional.
1. Se a capacidade Paperclip não atender um requisito AIO, primeiro avaliar configuração/adaptação ou serviço de controle externo antes de decidir por desenvolvimento próprio.
1. Desenvolvimento próprio só é justificado quando houver requisito diferenciador, lacuna material, risco inaceitável, ausência de portabilidade ou incompatibilidade comprovada.
### 7. Riscos e gates que impedem declarar compatibilidade integral

A auditoria fixada em v2026.1117.0 encontrou evidência estática relevante de autorização, isolamento multiempresa, Tool Gateway, MCP, plugins, secrets e testes específicos existentes. Os testes não foram executados nesta auditoria; CI da tag, cobertura integral e segurança efetiva em runtime permanecem não verificadas.

Bloqueios materiais a resolver antes de qualquer adoção operacional:

- equivalência entre permissões/grants Paperclip e matriz AIO P0–P4/L0–L5, RBAC+ABAC, SoD, aprovação escopada e PDP/PEP independente;
- exceções de local_trusted/local_implicit e caminhos privilegiados de administração;
- defaults de criação/configuração de agentes e poderes do board operator;
- garantia de que todo MCP/tool path privilegiado passa por política e enforcement aprovados;
- sandbox real por adapter/worker, isolamento de host, filesystem, rede/egress e credenciais;
- conexões e ações destrutivas em Allowed versus Ask first/Off, com política por operação;
- correlação e reconciliação de logs/artefatos com o ledger AIO e ANOA;
- custos, limites, hard stops, custos compartilhados e ausência de surpresa de cobrança;
- backup/restore completo de banco, arquivos, workspaces e chave mestra;
- portabilidade/exportação, recuperação, upgrade e reversibilidade;
- licenças, dependências, custos indiretos e capacidade de operar sem serviços pagos;
- compatibilidade da versão exata selecionada com Orca/AIOX e com os contratos AIO.
Não se deve misturar documentação atual de main/master com evidência da release fixada v2026.1117.0. A versão de referência desta auditoria continua sendo a tag e commit acima; mudanças posteriores exigem reconciliação por versão.

### 8. Recomendação final para decisão do CEO

**Recomendação arquitetural:** SIM — estabelecer Paperclip como plataforma operacional preferencial/alvo para a gestão de trabalho de agentes do AIO, condicionada aos gates de segurança, compatibilidade, portabilidade e custo. Parar de planejar a construção interna de funcionalidades genéricas que Paperclip já entrega satisfatoriamente.

**Manter como desenvolvimento/autoridade própria AIO:** comando institucional do AIO Hub; contratos e governança global; NOA como SoR de agentes; PDP/PEP/Approval/Identity/Capability Broker e Kill Switch sob autoridade AIO; ANOA; AIO Second Brain/ORB; inteligência de decisão; portfólio empresarial; fábricas e lifecycles de produto; inteligência financeira global; experiência do cliente; growth e inovação.

**Condição de adoção:** não instalar, integrar, conceder credenciais, habilitar conectores, executar agentes ou usar em produção até que os gates da seção 7 sejam resolvidos e o CEO aprove expressamente a etapa técnica correspondente.

**Decisão solicitada ao CEO:** ratificar ou rejeitar a seleção do Paperclip como plataforma operacional-alvo preferencial e a nova fronteira AIO Hub institucional / Paperclip operacional. A direção de evitar reconstrução duplicada está aprovada; a adoção operacional permanece pendente.

### 9. Ação imediata, responsável e critério de conclusão

**AÇÃO IMEDIATA:** usar este mapeamento como nova baseline documental da reengenharia do AIO Hub; congelar a expansão de especificações de funcionalidades operacionais duplicadas; preparar a matriz de gates de compatibilidade e segurança por requisito, sem executar testes nem instalar ferramentas.

**RESPONSÁVEL:** agente documental — crosswalk, evidências e lacunas; CEO — decisão final de arquitetura e autorizações técnicas.

**CRITÉRIO DE CONCLUSÃO:** cada componente/capacidade do AIO Hub tem disposição explícita (Paperclip nativo, adaptação, integração, AIO proprietário ou não aplicável); cada fronteira AIO tem owner/SoR preservado; sobreposições e gates estão identificados; decisão do CEO está registrada sem inferir aprovação de adoção operacional.

### 10. Estados desta atividade

- **APPROVED:** direção de reengenharia orientada ao reaproveitamento de infraestrutura madura e execução do mapeamento documental.
- **DOCUMENTED:** este ADENDO 010 preparado para registro append-only no REL-001.
- **IMPLEMENTED:** nenhuma implementação, instalação, integração ou alteração de runtime.
- **TESTED:** nenhum teste técnico executado.
- **VERIFIED:** readback do adendo após gravação necessário.
- **SYNCED:** nenhuma sincronização externa realizada.
### 11. Fontes e proveniência

Fontes internas AIO:

- AIO_HUB_MASTER_ARCHITECTURE_v3.0.
- AIO_HUB_SYSTEM_BLUEPRINT_v3.0.
- AIO_HUB_GOVERNANCE_SECURITY_v3.0.
- AIO_HUB_AGENT_ORGANIZATION_v3.0.
- REL-001, baseline Paperclip v2026.1117.0 e adendos 001–009, em especial adendos 003–009.
- Matriz AIOX × AIO Hub e decisão estratégica de AIOX como primeiro framework EEE.
Fontes externas Paperclip:

- Paperclip — documentação oficial.
- Paperclip — conceitos e approvals.
- Paperclip — repositório e capacidades.
- Paperclip — permissões.
- Baseline de código fixada: v2026.1117.0.
Fontes externas Orca:

- Orca — onOrca.dev.
- Orca — worktrees.
- Orca — primeira sessão multiagente.
- Orca — modos de execução.
Este adendo atualiza a disposição estratégica preliminar do ADENDO 003 sem apagar o histórico: a conclusão anterior de uso apenas como componente auxiliar restrito é substituída, para fins de planejamento arquitetural, pela recomendação de Paperclip como plataforma operacional-alvo preferencial, mantendo a adoção operacional condicionada aos gates e à decisão expressa do CEO.

## ADENDO 011 — Execução integrada das fases de reengenharia, compatibilidade, segurança e decisão de adoção — 2026-11-23

### 1. Mandato, escopo e critério

**Solicitação do CEO:** executar novamente, como processo integrado, as três fases: (1) reengenharia da arquitetura AIO Hub orientada ao reaproveitamento de infraestrutura madura; (2) avaliação de compatibilidade e segurança; (3) decisão final recomendada sobre adoção do Paperclip.

**Referência de produto:** Paperclip v2026.1117.0, baseline fixada nesta auditoria em c0f132898d2a2677312d8c72096187b27a3d9a38. Fontes de código foram lidas pela referência/tag v2026.1117.0, não por main/master posterior.

**Fontes AIO reconciliadas:** AIO_HUB_MASTER_ARCHITECTURE_v3.0; AIO_HUB_SYSTEM_BLUEPRINT_v3.0; AIO_HUB_GOVERNANCE_SECURITY_v3.0; AIO_HUB_AGENT_ORGANIZATION_v3.0; AIO_HUB_DATA_ARCHITECTURE_v3.0; matriz dos 14 módulos e decisões NOA/ANOA; REL-001, adendos 001–010; matriz AIOX × AIO Hub.

**Limites:** auditoria documental e inspeção estática read-only. Não houve instalação, configuração, integração, criação de credenciais, execução de agentes, chamadas a conectores, testes técnicos, alteração de código, deploy, gasto ou ação externa.

**Regra de evidência:** separar (a) funcionalidade declarada/documentada; (b) código estático presente na versão; (c) teste existente no repositório; (d) CI comprovado; (e) comportamento de runtime/produção. Uma categoria não prova automaticamente a seguinte.

### 2. FASE 1 — Reengenharia da arquitetura AIO Hub

**Resultado: concluída documentalmente.**

A arquitetura AIO Hub deve ser reorganizada em dois planos complementares, sem criar coordenadores globais concorrentes:

**AIO Hub — Institutional Command & Governance Plane**

- autoridade institucional AIO e coordenação global entre módulos, projetos e negócios;
- interpretação de políticas e contratos AIO;
- intake, definição de objetivo, decomposição institucional e roteamento entre domínios;
- determinação do envelope permitido de delegação: agente, capacidade, escopo, recurso, destino, finalidade, risco, limites, validade e evidências esperadas;
- aprovação institucional, decisão reservada e escalonamento ao CEO;
- supervisão, reconciliação de resultados, aceite institucional e visão executiva;
- integração com NOA, ANOA, AIO Second Brain, SMA e fontes de verdade dos módulos.
**Paperclip — Operational Agent Work Management Plane (alvo arquitetural preferencial)**

- organograma e representação operacional de agentes;
- gestão de tarefas, issues, projetos e objetivos de execução;
- dependências, delegação, atribuição e acompanhamento;
- heartbeats, rotinas e agendamento;
- execução através de adapters/runtimes e workspaces;
- chat operacional, Coordinator workspace e acompanhamento de runs;
- revisões e approvals operacionais delegáveis;
- apps, connections, MCP Gateway, plugins e tool catalog;
- activity log e métricas de uso/custo/budget operacional por agente.
**Regra de autoridade:** AIO Hub decide se, por que, para quem e sob quais limites o trabalho pode ser delegado. Paperclip administra a execução operacional dentro desse envelope. Paperclip não recebe autoridade para mudar políticas AIO, emitir identidades AIO, conceder grants institucionais, decidir estratégia, aprovar atos reservados ou substituir o CEO.

#### 2.1 Matriz de disposição final dos componentes

#### 2.2 Disposição dos 14 módulos

**Regra de não duplicação aprovada como recomendação técnica:** suspender o desenvolvimento próprio de equivalentes genéricos das funções operacionais Paperclip quando a cobertura for suficiente. Construção própria permanece justificada para diferenciais AIO, lacunas materiais, requisitos de autoridade/segurança, portabilidade ou incompatibilidades comprovadas.

### 3. FASE 2 — Compatibilidade e segurança

**Resultado: avaliação documental concluída; compatibilidade integral NÃO demonstrada.**

#### 3.1 Identidade, autenticação e autoridade

**Gate:** somente modo authenticated para qualquer uso multiusuário/remoto. Para acesso privado, avaliar authenticated + private com identidade individual, rede privada e rate limiting habilitado explicitamente; para exposição pública, authenticated + public com controles de borda. Não utilizar local_trusted como identidade institucional AIO.

#### 3.2 Defaults de permissões de agentes

A documentação versionada da release declara que novos agentes standard podem receber, entre outros:

- agents:read, agents:configure e agents:suggest-changes;
- skills:create e skills:suggest-changes;
- tools:manage_connections, tools:manage_profiles, tools:view_audit, tools:use e tools:manage_runtime;
- tasks:assign, tasks:assign_scope e tasks:manage_active_checkouts;
- canCreateAgents: true como caminho legado de autorização, embora não exista grant agents:create blanket;
- capacidade de leitura e trabalho em objetos da mesma empresa, sujeita a verificações de rota, projeto, responsável e trust policy.
Não são concedidos blanket grants para tools:admin, users:invite, users:manage_permissions, joins:approve e environments:manage. Low-trust e políticas de execução podem restringir capacidades, e remoções explícitas de grants persistem.

**Resultado AIO:** incompatibilidade de configuração padrão com least privilege e com a necessidade de grants AIO por capability, projeto, ambiente, ação, recurso, finalidade, validade e limite. Não significa que qualquer agente tenha automaticamente todos os poderes; significa que o baseline exige redução explícita e teste negativo de cada privilégio.

**Gate:** definir perfil AIO mínimo; remover permissões não necessárias; desabilitar criação autônoma de agentes por padrão; restringir gerenciamento de conexões/perfis/runtime/skills; provar que agentes não elevam a própria autoridade e que o responsável humano não é contornado.

#### 3.3 Aprovações e autoridade exclusiva do CEO

Paperclip possui approvals, board/operator workflows, review gates e activity log. Contudo, a release documenta caminhos administrativos diretos do board operator, incluindo criação direta de agentes, ajuste de budgets, pausa/retomada/encerramento e reatribuição. O board operator pode decidir determinadas aprovações por UI/CLI. A aprovação de contratação não cobre todos os caminhos de administração.

**Resultado AIO:** compatibilidade PARCIAL. A equivalência entre board operator e CEO AIO não existe por pressuposto. O desenho não prova aprovação humana exclusiva do CEO, vinculada a ator, ação, objeto, finalidade, payload/version, limites, validade e evidência.

**Gate:** decisões reservadas e ações materiais devem ser protegidas por serviço/controle AIO independente. Nenhum papel Paperclip, agente CEO ou board operator pode substituir aprovação explícita do CEO AIO. Testar caminhos diretos e negativos antes de qualquer operação.

#### 3.4 Conexões, MCP, plugins e efeitos externos

O threat model versionado define controles positivos: credenciais referenciadas, mediação central, revalidação no momento da chamada, deny-by-default, filtros por recurso, quarentena de novas ações de escrita, revogação failure-closed, validação de tenant/ownership, assinatura/deduplicação de webhooks e conteúdo externo não confiável.

Entretanto:

- o setup de uma conexão ativa pode habilitar ações de catálogo como Allowed, inclusive escrita/destrutivas; Ask first/Off requer configuração deliberada;
- novos agentes podem administrar conexões dentro dos grants e da autoridade do responsável;
- não foi demonstrado que todo caminho MCP/runtime/adapters passe pelo mesmo enforcement;
- servidores MCP remotos são fronteiras de supply chain e prompt injection;
- plugin worker separado é processo filho com RPC e isolamento de falha, não sandbox rígido;
- a especificação do plugin runtime afirma que a UI roda como JavaScript same-origin confiável, pode chamar APIs HTTP comuns sem passar apenas pelo gate de capabilities do worker, e que empresas não são fronteira de confiança do plugin;
- a especificação descreve o modelo prático atual como self-hosted, single-node ou filesystem-persistent; a distribuição dinâmica de plugins não está pronta para deployments cloud/horizontais/efêmeros.
**Resultado AIO:** compatibilidade PARCIAL, com risco alto/crítico se conexões, plugins, MCP ou adapters forem ativados sem controle adicional.

**Gate:** todas as ações destrutivas começam Off/Ask first; aplicar resource filters; inventariar todos os caminhos de execução; proibir plugin não revisado; tratar plugin UI e worker como código confiável; exigir enforcement AIO no ponto de efeito e teste negativo de bypass.

#### 3.5 Execução, sandbox e segredos

Paperclip suporta execução local e remota, adapters, workspaces e sandboxes por provider. A release melhora persistência de Runner e recuperação após reinicializações; local Codex/OpenCode podem permanecer aquecidos por janela de inatividade. Cada subtask recebe workspace próprio por padrão na release; tarefas de agentes criadas em árvore são limitadas a parent → child.

A documentação de permissões restringe agentes de modificar configuração de process adapter/host command e filesystem sandbox, mas isso não comprova isolamento de todo runtime. O worker de plugin não é sandbox OS. Adapters locais podem executar com permissões do usuário/host. O modelo de segredos declara que, após injeção no processo consumidor/agente, não há garantia de impedir leitura/cópia/exfiltração pelo consumidor.

**Resultado AIO:** compatibilidade PARCIAL. Execução no host sem contenção comprovada é bloqueador para agentes autônomos e credenciais reais. Persistência de runners amplia a necessidade de revogação e interrupção efetiva de processos já ativos.

**Gate:** execução isolada por tarefa/agente; filesystem, rede/egress, processos e credenciais mínimos; nenhum segredo amplo no contexto do agente; revogação propagada a runs ativos, runners aquecidos, workers, MCP e conectores; Kill Switch independente do agente; provar contenção em teste autorizado.

#### 3.6 Activity log, auditoria, observabilidade e memória

Paperclip oferece activity log, registros de runs, tool calls, approvals, custos e tracing/telemetria opcional. Isso é útil como evidência operacional, mas não prova ledger imutável, hash chaining, assinatura, retenção AIO ou exportação íntegra. OpenTelemetry/Sentry são opt-in e não equivalem a ANOA. Memory/Knowledge aparece como roadmap, não como capacidade concluída.

**Resultado AIO:** compatibilidade PARCIAL para telemetria e trilha operacional; NÃO COMPATÍVEL como substituto integral do Audit & Evidence Ledger, ANOA, AIO Second Brain ou ORB.

**Gate:** correlação com IDs AIO; exportação e reconciliação; ledger institucional independente, append-only e com integridade verificável; ANOA consome eventos; memória continua no domínio AIO.

#### 3.7 Backup, recuperação, portabilidade e custo

- MIT License confirmada no arquivo LICENSE da tag v2026.1117.0.
- MIT elimina taxa de licença do software, não custos de infraestrutura, energia, armazenamento, backups, conectividade, manutenção, provedores, modelos e tokens.
- Backup lógico de banco não cobre automaticamente uploads locais, workspaces, arquivos externos ou master.key.
- Recuperação de segredos encrypted exige preservar banco e chave mestra; workspaces e objetos precisam de caminho de backup/restauração próprio.
- A release adiciona armazenamento de skills/logs/traces/workspaces fora do PostgreSQL em determinadas configurações, com requisitos de storage durável e chave estável; também altera o rollback floor após migrações de skill packages.
- A auditoria não realizou backup nem restore.
**Resultado AIO:** compatibilidade PARCIAL. Custo zero e recuperação integral NÃO VERIFICADOS.

**Gate:** inventário de todos os stores; backup consistente de DB, uploads, workspaces, logs, objetos e chave; restore test em ambiente descartável autorizado; política de retenção; custo total mensal estimado e limites/hard stops; export/import e plano de saída.

#### 3.8 Segurança publicada, testes e CI

A auditoria anterior registrou advisories relevantes:

- GHSA-68qg-g8mg-6pr7 / CVE-2026-41679: RCE remoto por bypass de autorização em importação de empresas/process adapter; advisory informa correção anterior à release de referência.
- GHSA-47wq-cj9q-wpmp: emissão de token de agente cross-company; correção publicada antes da release de referência.
- GHSA-3xx2-mqjm-hg9x: IDOR em rotas de chaves de agentes; correção publicada antes da release de referência.
- GHSA-x8hx-rhr2-9rf7: DNS rebinding/RCE contra local_trusted; a tag contém mitigação estática observada, mas o advisory ainda não apresenta patched version reconciliada. Eficácia e regressão permanecem não testadas.
Adendo 009 inventariou 15.932 entradas na árvore Git, 1.161 arquivos de teste em server/src/**tests** e 207 nomes candidatos à segurança por triagem regex ampla. Os 207 não são contagem de testes únicos nem cobertura. Foram identificados testes específicos para autorização, isolamento de empresas, JWT de agentes, Tool Gateway, MCP público, plugins, workers, secrets e egress Kubernetes.

**Estado da prova:** existência de testes é DOCUMENTADA; relação teste → requisito é DOCUMENTADA para os cenários listados; execução dos testes nesta auditoria NÃO REALIZADA; CI/check runs do commit fixado NÃO VERIFICADOS. O endpoint de combined status retornou lista vazia de statuses; a consulta de workflow runs disponível filtra execuções associadas a PRs e também retornou vazia. Isso não prova ausência de CI nem falha; apenas não permite atestar aprovação do pipeline do commit.

**Gate:** reconciliar advisories e correções com a tag exata; verificar CI/check runs por commit; obter resultado de suites de segurança relevantes; executar somente após autorização específica e em ambiente isolado, nunca por inferência desta auditoria.

#### 3.9 Compatibilidade com Orca e AIOX

Orca onOrca.dev é um ambiente desktop de desenvolvimento multiagente e worktrees. AIOX é framework especializado de engenharia. Não foi localizada evidência suficiente de integração nativa Paperclip ↔ Orca ou Paperclip ↔ AIOX na release fixada.

**Resultado:** complementaridade arquitetural plausível, integração NÃO VERIFICADA. Cada workspace/branch futuro deve estar vinculado a tarefa e aceite AIO/Paperclip; Orca não pode se tornar autoridade paralela de prioridade, aprovação ou aceite. AIOX executa subworkflows especializados, não coordena globalmente.

### 4. FASE 3 — Decisão de adoção

**Parecer técnico final: ADOTAR COMO PLATAFORMA OPERACIONAL-ALVO PREFERENCIAL, COM ADOÇÃO OPERACIONAL CONDICIONADA.**

A recomendação é favorável à seleção arquitetural do Paperclip porque:

- a cobertura funcional em gestão operacional de agentes é forte;
- a release tem maturidade funcional significativa e licença MIT;
- evita reconstruir tarefas, delegação, heartbeats, workspaces, adapters, conexões, chat operacional, activity e budgets por agente;
- permite concentrar capacidade de engenharia AIO em governança, inteligência, integração e diferenciais;
- mantém a possibilidade de substituição, desde que contratos, dados, identidades e evidências permaneçam portáveis.
**Mas não recomendo operação real agora.** Adoção operacional fica em HOLD até resolver os gates P0 abaixo. O risco dominante não é funcionalidade ausente: é autoridade, permissões padrão, contenção do runtime, conexões/ações externas, revogação e prova de CI/testes.

#### 4.1 Gates obrigatórios antes de ativação operacional

**Critério de decisão dos gates:** P0 não pode ser dispensado por conveniência ou maturidade do produto. P1 deve estar resolvido antes de uso operacional contínuo com dados relevantes. P2 pode ser tratado na sequência de integração de engenharia, sem bloquear a seleção arquitetural do Paperclip.

#### 4.2 O que fica congelado como desenvolvimento duplicado

Até nova evidência de lacuna, não desenvolver no AIO Hub:

- quadro/gerenciador genérico de tarefas;
- organograma operacional de agentes;
- scheduler/heartbeat engine;
- motor genérico de delegação e acompanhamento de sessões;
- chat operacional e painel de runs;
- gerenciador genérico de apps/conexões/plugins/MCP;
- medição genérica de custo por agente.
Isso não congela contratos AIO, requisitos de segurança, UI executiva, coordenação global, policy, approvals, SoR de módulos, ANOA, NOA, memória, finanças globais ou inteligência de portfólio.

#### 4.3 Condições que podem reverter a recomendação

A seleção arquitetural deve ser revista se:

- os P0 exigirem customização invasiva no Paperclip ou forem tecnicamente impossíveis de fechar;
- não houver como controlar os efeitos externos no ponto de execução;
- o modelo de plugin/runtime não puder ser isolado no nível exigido;
- a versão escolhida não permitir portabilidade ou recuperação confiável;
- o custo total contrariar a estratégia de ferramentas gratuitas;
- a integração obrigar Paperclip a se tornar autoridade global/SoR do AIO.
Se ocorrer qualquer condição, avaliar configuração, adaptador ou gateway AIO externo antes de decidir por desenvolvimento de substituto. Não iniciar automaticamente uma reconstrução própria.

### 5. Decisão solicitada ao CEO e distinção de autoridade

Este relatório conclui a avaliação e apresenta uma recomendação técnica. **Não registra aprovação implícita de adoção operacional.**

Decisão recomendada para ratificação:

1. **Aprovar arquiteturalmente** Paperclip como plataforma operacional-alvo preferencial do AIO Digital Office.
1. **Aprovar** a suspensão do desenvolvimento duplicado das capacidades operacionais listadas.
1. **Manter em HOLD** instalação, configuração, integração, credenciais, conectores, agentes reais e produção até fechamento dos P0 e aprovação expressa do CEO.
1. Preservar AIO Hub como autoridade institucional; NOA, ANOA, AIO Second Brain, ORB e os 14 módulos mantêm seus domínios.
### 6. Ação imediata, responsável e critério de conclusão

**AÇÃO IMEDIATA:** usar este parecer como baseline de decisão; transformar G01–G12 em matriz de evidências com responsável, fonte, critério verificável e status. Priorizar G01–G08. Não executar testes ou alterações sem autorização específica.

**RESPONSÁVEL:** agente documental/técnico — inventário, evidências e reconciliação; CEO — ratificação arquitetural e autorização separada para qualquer teste/implementação.

**CRITÉRIO DE CONCLUSÃO:** cada gate possui evidência rastreável; P0 fechado por teste/inspeção apropriados; custo e recuperação demonstrados; decisão de adoção operacional separada da seleção arquitetural.

### 7. Estados desta execução

- **APPROVED:** execução desta avaliação integrada, fases 1–3 documentais.
- **DOCUMENTED:** ADENDO 011.
- **RECOMMENDATION:** seleção arquitetural Paperclip como plataforma operacional-alvo preferencial; suspensão de desenvolvimento duplicado.
- **CEO RATIFICATION:** ainda necessária para converter recomendação em decisão formal de adoção arquitetural.
- **OPERATIONAL ADOPTION:** HOLD; não aprovada.
- **IMPLEMENTED:** nenhuma instalação, integração, configuração ou alteração de runtime.
- **TESTED:** nenhum teste técnico executado nesta atividade.
- **VERIFIED:** readback do ADENDO 011 após gravação.
- **SYNCED:** nenhuma sincronização externa realizada.
### 8. Fontes e proveniência

**Fontes AIO**

- AIO_HUB_MASTER_ARCHITECTURE_v3.0.
- AIO_HUB_SYSTEM_BLUEPRINT_v3.0.
- AIO_HUB_GOVERNANCE_SECURITY_v3.0.
- AIO_HUB_AGENT_ORGANIZATION_v3.0.
- AIO_HUB_DATA_ARCHITECTURE_v3.0.
- REL-001, adendos 001–010.
- Matriz AIOX × AIO Hub e documentos NOA/ANOA.
**Paperclip — release fixada**

- Repositório Paperclip
- Release v2026.1117.0
- Commit de referência
- LICENSE — MIT
- Deployment Modes
- Agent Permission Defaults
- Connections Security Threat Model
- Plugin System Specification
- Authorization service
- Tool Gateway routes
- Plugin worker manager
- Authentication
- GHSA-68qg-g8mg-6pr7
- GHSA-47wq-cj9q-wpmp
- GHSA-3xx2-mqjm-hg9x
- GHSA-x8hx-rhr2-9rf7
**Ferramentas de engenharia**

- Orca onOrca.dev
- AIOX / SynkraAI
Este adendo complementa o ADENDO 010 e os adendos técnicos anteriores, sem apagar ou reescrever o histórico.

## ADENDO 003 — Matriz de fechamento dos gates G01–G12 — 2026-11-23

**Finalidade:** contornar a falha de infraestrutura na recuperação integral da matriz em uma única operação, usando recuperação direta do registro canônico e consolidação documental em blocos. Esta matriz é uma estrutura operacional derivada das pendências e domínios já documentados em REL-001; os identificadores G01–G12 são normalizados para esta rodada e não devem ser interpretados como nomenclatura original do Paperclip.

**Limite de evidência:** auditoria documental/leitura estática. Nenhuma instalação, execução, análise dinâmica, varredura, teste, integração ou operação foi realizada. Portanto, “critério de aprovação” abaixo exige evidência documental rastreável e, quando indicado, validação técnica futura separada. A ausência de prova não é tratada como prova de falha.

### Regra de fechamento

1. **FECHADO DOCUMENTALMENTE:** fontes, versão, escopo, evidência e critério estão completos e foram lidos de volta; não implica teste técnico.
1. **FECHADO TECNICAMENTE:** exige execução autorizada, ambiente/commit identificados, resultado reproduzível e evidência preservada. Não está autorizado nesta rodada.
1. **BLOQUEADO:** falta evidência necessária ou depende de decisão/validação fora do escopo atual.
1. **NÃO AVALIADO:** domínio sem evidência suficiente; não converter ausência de informação em aprovação ou reprovação.
1. Nenhum gate será considerado aprovado apenas porque existe documentação de intenção, threat model, correção publicada ou teste não executado.
### Resultado consolidado desta rodada

- G01: PARCIAL — base arquitetural documental existente; crosswalk formal pendente.
- G02: ABERTO — modelos descritos; configuração e equivalência AIO pendentes.
- G03: BLOQUEADO — isolamento efetivo e regressões não comprovados.
- G04: ABERTO — modelo de grants descrito; enforcement e revogação não comprovados.
- G05: ABERTO — approvals descritos; SoD e autoridade CEO não equivalentes demonstrados.
- G06: ABERTO — desenho de segredos descrito; ciclo de vida/runtime pendentes.
- G07: ABERTO — adapters identificados; isolamento de execução pendente.
- G08: ABERTO — gateway/threat model descritos; enforcement de plugins pendente.
- G09: ABERTO — interfaces identificadas; inventário e controles por versão pendentes.
- G10: ABERTO — activity log e telemetria declarados; configuração/retensão/privacidade pendentes.
- G11: ABERTO — opções operacionais identificadas; restore e custo total pendentes.
- G12: BLOQUEADO — decisão de adoção depende das evidências anteriores e deliberação CEO.
**Conclusão:** matriz estruturada e registrada como baseline de fechamento documental. Nenhum dos 12 gates recebe aprovação técnica nesta rodada. A recomendação permanece **MANTER EM AVALIAÇÃO DOCUMENTAL; NÃO ADOTAR / NÃO INTEGRAR / NÃO EXECUTAR** até deliberação expressa do CEO e evidência suficiente.

**Estados:** APPROVED — continuidade documental e estruturação da matriz autorizadas pelo CEO nesta solicitação; IMPLEMENTED — adendo inserido no registro REL-001; TESTED — não executado; VERIFIED — depende de readback; SYNCED — não realizado.

## ADENDO 012 — Fechamento documental sequencial dos gates G01–G12 — início — 2026-11-23

**Escopo e regra de preservação**

Continuação autorizada pelo CEO para trabalhar sequencialmente G01–G12, registrando resultados no REL-001. Este adendo é append-only: não substitui, corrige ou apaga adendos, recomendações, decisões, matrizes ou conclusões anteriores. Permanecem preservados a recomendação arquitetural anterior de Paperclip como plataforma operacional-alvo preferencial, condicionada a gates; a condição de HOLD para adoção operacional; a matriz G01–G12 já registrada; e a distinção entre seleção arquitetural, adoção operacional e aprovação CEO.

“Fechamento documental” significa completar a análise das evidências disponíveis. Não significa aprovação técnica, teste, homologação, implementação ou autorização de adoção.

### G01 — Arquitetura e autoridade de controle

**Estado anterior:** PARCIAL — documental, com crosswalk formal pendente.

**Fontes AIO recuperadas**

1. AIO_HUB_MASTER_ARCHITECTURE_v3.0 — versão 3.0, consolidação documental; revisão técnica pendente. Define o CEO como autoridade humana final, o Orquestrador Central como autoridade única de coordenação, e o AIO Hub como experiência executiva central. Define dados e fontes oficiais federados, preservação de IDs/proveniência e fail-closed diante de contexto, identidade, permissão ou evidência insuficientes. Declara que a versão não é ADR ratificado, schema freeze, implementação ou homologação.
1. AIO_HUB_GOVERNANCE_SECURITY_v3.0 — política documental; enforcement em runtime não comprovado. Estabelece CEO como autoridade humana final, Orquestrador como coordenador, autoridade técnica delegada e agentes como executores. Separa aprovação humana, autorização técnica e execução.
1. AIO_HUB_SYSTEM_BLUEPRINT_v3.0 e AIO_HUB_AGENT_ORGANIZATION_v3.0 — fontes canônicas complementares recuperadas para arquitetura de sistema e organização de agentes.
1. AIO-AUTH-MATRIX-001 — Authority Decision Matrix v0.1 Draft — proposta documental explicitamente NÃO RATIFICADA. Distingue autoridade de negócio/CEO, coordenação institucional, Hub Platform Runtime como enforcement técnico, Portal como entrada/navegação e owners de domínio. Serve como proposta de reconciliação, não como decisão vigente.
**Fontes Paperclip recuperadas**

1. Paperclip — Architecture — documentação oficial consultada nesta rodada. Descreve UI React, API REST Express, PostgreSQL/PGlite e adapters; scheduler/manual/evento aciona heartbeat, servidor invoca adapter, runtime do agente executa externamente e reporta resultados pela API.
1. Paperclip — What is Paperclip? e GOAL.md — descrevem Paperclip como command/communication/control plane de uma companhia de agentes; mantém registro de agentes, estrutura organizacional, tarefas, budgets, objetivos e heartbeats; adapters conectam serviços externos de execução.
1. Paperclip — Approvals — documenta gates de contratação de agentes e aprovação da estratégia inicial do CEO agente, além de poderes do board operator. Esses fluxos não demonstram equivalência com as matérias reservadas ao CEO AIO nem cobrem, por si só, todos os Approval Gates AIO.
1. Paperclip — Runner ADR — descreve Runner como serviço separado de execução e declara que ele não deve tornar-se um segundo control plane. O documento é identificado como Proposed e não prova que Runner esteja implementado/ativo na versão auditada.
**Limite de versão das fontes externas:** REL-001 preserva como baseline anterior Paperclip v2026.1117.0 / commit c0f132898d2a2677312d8c72096187b27a3d9a38. Nesta rodada, páginas oficiais do GitHub foram recuperadas em URLs de documentação corrente (master); a tentativa de abrir diretamente as URLs fixadas na tag retornou cache miss. Portanto, as páginas correntes sustentam a leitura conceitual, mas não foram aceitas como prova de que cada detalhe corresponde exatamente à tag/commit fixados. A confirmação por fonte imutável da release permanece pendente.

**Crosswalk documental resultante**

**Conclusão analítica de G01**

A evidência documental sustenta que Paperclip é um control plane operacional de empresas/agentes, não apenas uma interface de tarefas, e que possui domínio próprio sobre agentes, tarefas, objetivos, budgets, aprovações e execução via adapters. O AIO também define um plano institucional de autoridade e coordenação, com CEO como autoridade final, Orquestrador Central como coordenador único e AIO Hub como experiência executiva central.

Não há incompatibilidade arquitetural inevitável se Paperclip for delimitado como plataforma operacional subordinada, com delegação explícita, contratos AIO e limites de autoridade. Há, porém, sobreposição material de coordenação, estado, aprovações e interface. A integração sem contrato formal criaria risco de autoridade duplicada e divergência de System of Record.

**Critério de conclusão documental de G01:** ainda NÃO ATENDIDO. Faltam, no mínimo: (1) crosswalk ratificável de autoridade CEO/Board Operator/Orquestrador/Hub/owners; (2) matriz de System of Record por entidade e campo, incluindo IDs, proveniência e reconciliação; (3) contrato de coordenação e dispatch, incluindo limites de escopo e proibição de autoridade global paralela; (4) contrato de approvals e segregação de funções, incluindo poderes diretos do board operator; (5) evidência imutável da release/commit exatos para as afirmações usadas como baseline.

**Resultado:** G01 = PARCIAL — análise documental ampliada e crosswalk preliminar produzido; fechamento documental não alcançado. Não aprovado, não testado e não homologado. A conclusão não altera a recomendação histórica de seleção arquitetural condicionada nem o HOLD de adoção operacional.

**Próxima sequência:** G02 — Identidade e autenticação. A análise seguirá com fontes/versão, evidência específica, comparação AIO, critério, lacunas e estado.

### Estados desta atualização

- APPROVED: continuidade documental sequencial G01–G12 autorizada pelo CEO.
- IMPLEMENTED: este adendo G01 acrescentado ao REL-001.
- TESTED: não executado; escopo documental.
- VERIFIED: pendente de readback deste adendo após gravação.
- SYNCED: não realizado.
- Decisão de adoção: nenhuma nova decisão solicitada ou presumida; HOLD operacional permanece conforme histórico.
### Registro de verificação — ADENDO 012 / G01 — 2026-11-23

- IMPLEMENTED: adendo G01 inserido no REL-001.
- VERIFIED: readback executado; o título ADENDO 012, fontes, crosswalk, conclusão, pendências e estados foram localizados no conteúdo recuperado da página.
- TESTED: não executado.
- SYNCED: não realizado.
- Limite: o readback confirma presença textual no Notion; não valida independentemente as fontes externas nem comprova implementação técnica.
### G02 — Identidade e autenticação

**Estado anterior:** ABERTO — modelos descritos; configuração efetiva e equivalência AIO pendentes.

**Fontes Paperclip recuperadas nesta rodada**

1. Deployment Overview e Deployment Modes: descrevem local_trusted sem login humano, destinado a operador único em loopback, e authenticated com exposição private ou public e login obrigatório.
1. Authentication: distingue identidade board/humana e identidade agent. Sessões Better Auth são usadas para board em modo authenticated; agentes usam JWT de curta duração por execução ou API keys persistentes. O JWT é descrito como vinculado a agent/run e escopo da empresa.
1. API Overview: descreve tokens de agente e cookies de sessão de board como formas distintas de autenticação.
1. Environment Variables: documenta variáveis relacionadas a deployment mode, secrets de autenticação/JWT, issuer, audience e TTL.
1. A documentação de referência recuperada também descreve que local_trusted cria identidade implícita de board operator e que essa identidade pode contornar a checagem normal de membership. Este detalhe exige validação na tag exata auditada antes de ser tratado como comportamento da baseline.
**Fontes AIO recuperadas**

1. AIO_HUB_GOVERNANCE_SECURITY_v3.0: estabelece Identity before authority; identidade individual e autenticada antes de qualquer permissão; RBAC + ABAC + capability grants; deny-by-default; least privilege; revogação propagada; nenhum agente pode criar ou elevar a própria identidade/permissão. Estado do documento: baseline documental, não implementado/testado/homologado.
1. AIO_HUB_MASTER_ARCHITECTURE_v3.0: define CEO como autoridade humana final e exige fail-closed quando identidade/contexto/permissão não são comprovados.
**Análise de compatibilidade**

- A separação Paperclip entre board identity e agent identity é conceitualmente compatível com a exigência AIO de identidades distintas para humanos e agentes.
- JWT de execução com escopo de agente/run é conceitualmente compatível com identidade efêmera de worker, desde que issuer, audience, validade, company, agent, run e revogação sejam efetivamente verificados no ponto de efeito.
- API keys persistentes de agente são uma credencial de maior duração que exige política AIO explícita de escopo, armazenamento, rotação, revogação, owner e monitoramento.
- local_trusted, por não exigir login humano e por atribuir confiança local ao operador, não satisfaz por si só a exigência AIO de identidade humana individualizada e auditável em ambiente compartilhado. A documentação limita seu uso a contexto local de operador único; a configuração efetiva do ambiente AIO não foi inspecionada.
- A distinção de autenticação não prova autorização correta. G02 não fecha G04 (permissões), G05 (aprovações) ou G06 (segredos).
- Não há evidência nesta rodada de configuração real, usuários/memberships, issuer/audience/TTL efetivos, gestão de sessões, MFA, rotação ou revogação no ambiente do usuário.
**Critério de conclusão documental de G02:** NÃO ATENDIDO. São necessários: (1) documentação imutável da versão exata sobre autenticação e resolução de ator; (2) matriz de tipos de identidade AIO ↔ Paperclip, incluindo CEO/board operator, agentes, serviços, workers e conectores; (3) confirmação documental dos modos de deployment permitidos e vedação explícita de local_trusted para uso compartilhado; (4) contrato de ciclo de vida de sessão, JWT e API key, incluindo issuer, audience, TTL, escopo, armazenamento, rotação e revogação; (5) vínculo auditável entre identidade humana autenticada, ação e empresa/tenant; (6) configuração real somente poderá ser confirmada por inspeção autorizada separada.

**Resultado:** G02 = ABERTO — modelo conceitual de identidade/autenticação recuperado e comparado com AIO; equivalência e configuração efetiva não demonstradas. Não aprovado, não testado e não homologado.

**Próxima sequência:** G03 — Isolamento entre empresas/tenants. O exame ficará limitado a documentação, contratos e evidências publicadas; nenhuma sondagem, exploração, teste ou acesso a ambiente será realizado nesta rodada.

### Estados de G02

- APPROVED: continuidade documental G01–G12 permanece autorizada.
- IMPLEMENTED: seção G02 acrescentada a este adendo.
- TESTED: não executado.
- VERIFIED: pendente de readback.
- SYNCED: não realizado.
### G03 — Isolamento entre empresas/tenants

**Estado anterior:** BLOQUEADO — isolamento efetivo e regressões não comprovados.

**Fontes Paperclip recuperadas nesta rodada**

1. Authentication — Company Scoping: a documentação declara que entidades pertencem a uma company; agentes ficam limitados à própria company; board users acessam companies das quais são membros; instance admins podem ter acesso mais amplo conforme a rota; local_implicit em local_trusted é uma exceção de membership.
1. API Authentication — referência complementar: descreve os mesmos limites de escopo e respostas de acesso negado. Fonte corrente de documentação, não prova da release fixada.
1. Agents routes e Access service: fontes de código recuperadas indicam verificações de company access e decisões de permissão em rotas/serviços. A recuperação foi parcial e não equivale a revisão completa de todos os endpoints, entidades ou caminhos de credenciais.
1. Security Advisories oficiais: a listagem pública inclui advisories históricos descritos como cross-tenant agent API token minting e cross-tenant agent API key IDOR. A existência desses registros é evidência de que houve classes de falha de isolamento/autorização reportadas; não demonstra, isoladamente, que a versão atualmente selecionada permaneça vulnerável nem que todas as correções estejam presentes e cobertas por regressões.
1. REL-001, ADENDO 001 e matriz G01–G12 já preservam os advisories históricos e a pendência de confirmação da inclusão das correções na tag/commit auditados. Este novo registro complementa, não substitui, aquela proveniência.
**Análise documental**

- Há um modelo explícito de escopo por company e mecanismos documentados de autorização nas rotas recuperadas. Isso sustenta a existência de controles arquiteturais pretendidos.
- O modelo contém classes de identidade com alcances diferentes: agente, board member e instance admin. O isolamento não pode ser avaliado somente pela regra de agentes; é necessário reconciliar todas as rotas e os privilégios administrativos.
- O modo local_trusted/local_implicit constitui exceção relevante ao controle de membership descrito na documentação; seu uso precisa permanecer limitado ao contexto local de operador único e não ser tratado como identidade multiusuário do AIO.
- A existência de advisories históricos relacionados a acesso cross-tenant impede concluir isolamento comprovado apenas com base na documentação conceitual ou na presença de guardas em algumas rotas.
- Não foi recuperada nesta rodada uma matriz completa de entidades/rotas/ações, uma lista verificável de versões corrigidas ligada ao commit fixado, nem evidência de regressões executadas na versão exata.
- Nenhum acesso a ambiente, tentativa de acesso cruzado, exploração, teste ou sondagem foi realizado. O resultado é documental.
**Critério de conclusão documental de G03:** NÃO ATENDIDO. Faltam: (1) matriz completa de entidades e operações com company/tenant ownership; (2) reconciliação de todas as classes de ator, memberships e exceções administrativas; (3) identificação imutável das versões afetadas e corrigidas dos advisories e prova de que a tag/commit de referência contém as correções; (4) inventário dos testes de regressão publicados/automatizados com resultados ligados ao commit; (5) contrato AIO de isolamento para dados, agentes, tokens, chaves, tarefas, conexões, workspaces, logs e export/import; (6) qualquer validação dinâmica futura exige autorização específica separada.

**Resultado:** G03 = BLOQUEADO — documentação descreve company scoping e há controles de autorização em código recuperado parcialmente, mas o histórico de advisories cross-tenant e a ausência de evidência imutável de correção/regressão impedem fechamento documental. Não é uma afirmação de vulnerabilidade presente na versão fixada; é ausência de prova suficiente de isolamento efetivo e de correção aplicável. Não aprovado, não testado e não homologado.

**Próxima sequência:** G04 — Permissões, papéis e enforcement.

### Estados de G03

- APPROVED: continuidade documental G01–G12 permanece autorizada.
- IMPLEMENTED: seção G03 acrescentada a este adendo.
- TESTED: não executado.
- VERIFIED: pendente de readback.
- SYNCED: não realizado.
### G04 — Permissões, papéis e enforcement

**Estado anterior:** ABERTO — modelo de grants descrito; enforcement e revogação por versão não comprovados.

**Fontes Paperclip recuperadas nesta rodada**

1. Agent permission defaults: documenta permissões padrão de agentes standard, permissões não concedidas por padrão, exceções para low-trust/managed agents, escopos e regras específicas de conexão, runtime, tarefas e configuração.
1. Authorization service: fonte de código corrente recuperada. Define atores board/agent/none, recursos company/agent/project/issue, decisões allow/deny e razões explícitas de negação, incluindo limites de company, membership, grant, escopo e policy.
1. Roles and permissions: documenta papéis humanos e permission keys; algumas permissões são concedidas por padrão em papéis e outras exigem grants explícitos.
1. Agent API reference: documenta grants atribuídos a novos agentes standard e grants humanos por papel.
1. [REL-001, ADENDO 002 e matriz G01–G12]: preservam a análise anterior sobre grants aditivos, permissões implícitas/legadas e ausência de comprovação de enforcement na release fixada.
**Evidência documental relevante**

- O modelo atual documentado não é simplesmente “deny by default” para todo agente standard: novos agentes standard recebem diversos grants diretos, inclusive configuração de agentes, gestão de conexões/perfis, uso e gestão de runtime, visualização de auditoria e atribuição/gestão de tarefas; há também um caminho legado de criação de agentes baseado em flag.
- A documentação ressalva que as permissões continuam sujeitas a responsável humano, escopo, trust policy, approval gates e verificações de rota. Isso é evidência de controles em camadas, mas não demonstra que todos os caminhos estejam cobertos ou que o comportamento corresponda à release fixada.
- A autorização central modela explicitamente ator, ação, recurso e escopo, com decisões ALLOW/DENY e motivos de negação. A recuperação da fonte de código é parcial; não constitui inspeção integral de todos os pontos de efeito.
- A documentação de papéis humanos mostra permissões herdadas por role. É necessário reconciliar a autoridade desses papéis com o modelo AIO, que exige grants específicos, separação entre autoridade humana e técnica e aprovação explícita para ações reservadas.
- A política de permissões AIO exige P0–P4, RBAC + ABAC + capability grants, least privilege, enforcement independente do agente e revalidação no ponto de efeito. O documento AIO está aprovado como direção/baseline documental, mas não implementado, testado ou homologado.
**Análise de compatibilidade**
Há correspondência conceitual entre permission keys/grants/scopes do Paperclip e RBAC/ABAC/capability grants do AIO. Contudo, a amplitude dos defaults de agentes standard e a existência de caminhos legados exigem uma tabela de tradução e uma política de redução/limitação antes de qualquer uso AIO. Não é possível presumir que “standard agent” corresponda a um perfil AIO específico, nem que grants Paperclip correspondam diretamente a P0–P4 ou L0–L5.

**Critério de conclusão documental de G04:** NÃO ATENDIDO. Faltam: (1) inventário completo de permission keys, papéis, defaults, grants legados e exceções na tag/commit fixados; (2) crosswalk Paperclip permissions ↔ AIO P0–P4, L0–L5, RBAC/ABAC e capability grants; (3) matriz de enforcement por rota/ação/recurso e ponto de efeito; (4) regra documentada para revogação, propagação e invalidação de grants/sessões/tokens; (5) reconciliação dos defaults standard com least privilege AIO e identificação de grants que precisam ficar desligados por padrão; (6) inventário de testes automatizados existentes e resultados associados ao commit. A execução de testes permanece fora desta autorização documental.

**Resultado:** G04 = ABERTO — modelo de autorização rico e extensivo documentado; equivalência com AIO, cobertura integral de enforcement, defaults aprováveis e revogação efetiva não demonstrados. Não aprovado, não testado e não homologado.

**Próxima sequência:** G05 — Aprovações e segregação de funções.

### Estados de G04

- APPROVED: continuidade documental G01–G12 permanece autorizada.
- IMPLEMENTED: seção G04 acrescentada a este adendo.
- TESTED: não executado.
- VERIFIED: pendente de readback.
- SYNCED: não realizado.
### Registro de verificação — ADENDO 012 / G02–G04 — 2026-11-23

- IMPLEMENTED: seções G02, G03 e G04 inseridas no REL-001.
- VERIFIED: readback executado; o ADENDO 012 e os resultados G02 = ABERTO, G03 = BLOQUEADO e G04 = ABERTO foram localizados no conteúdo recuperado.
- G01: readback anterior confirmado; G01 = PARCIAL permanece registrado.
- TESTED: nenhum teste técnico executado.
- SYNCED: nenhuma sincronização externa realizada.
- Limite: verificação confirma presença textual no Notion, não certifica a integridade independente das fontes nem prova comportamento técnico.
## ADENDO 013 — Fechamento documental sequencial dos gates G05–G12 — 2026-11-23

**Continuidade e preservação**

Este adendo dá continuidade ao ADENDO 012 e à matriz G01–G12. É append-only e não substitui os registros anteriores, inclusive a recomendação histórica de seleção arquitetural condicionada, a conclusão preliminar de compatibilidade e o HOLD de adoção operacional. A avaliação abaixo utiliza documentação pública corrente do projeto e registros AIO recuperados no REL-001. Quando a documentação corrente não está fixada à tag/commit v2026.1117.0, ela é evidência conceitual, não prova da versão auditada.

Nenhum teste, instalação, scan, exploração, acesso a ambiente, integração, alteração de configuração ou operação foi executado.

### G05 — Aprovações e segregação de funções

**Estado anterior:** ABERTO.

**Fontes Paperclip**

1. Board approvals e CLI approval commands: documentam pedidos e decisões de aprovação para contratação de agentes e estratégia do CEO agente, com ações approve, reject, request-revision e comentário. A decisão pode ser atribuída a um user ID.
1. Execution Policy: prevê etapas opcionais de review e approval por tarefa. A etapa seleciona participante ativo e exclui o executor original, impedindo self-review naquele fluxo. A decisão exige comentário e transição válida no mesmo pedido.
1. MCP Access Governance: descreve aprovação humana opcional para chamadas MCP mediadas pelo gateway, com registro do aprovador e resolução no audit log. A política/auditoria só se aplica a chamadas que passam pelo gateway.
1. Secret proposals: agentes podem propor criação/vinculação de segredos; somente board member autorizado decide e a proposta só produz efeito na aprovação.
**Fontes AIO**

- AIO_HUB_GOVERNANCE_SECURITY_v3.0: approval_id/request_id, ator, owner, ação/objeto, finalidade, impacto, risco, reversibilidade, permissões, limites, validade, evidência, aprovador, decisão e timestamp; segregação entre solicitante, aprovador, executor e auditor; Orquestrador coordena e não decide matérias reservadas.
- A mesma política estabelece que aprovação documental não autoriza ação operacional e que cada aprovação é específica ao objeto, ação, limites e validade.
**Análise e limite**
Paperclip possui mais de um mecanismo de aprovação, mas eles têm domínios distintos: contratação/estratégia de agente, etapa de tarefa, chamada MCP e proposta de segredo. Não foi demonstrado um único Approval Service universal que cubra todos os efeitos e destinos. O mecanismo de execução por tarefa oferece prevenção de self-review no estágio descrito, mas isso não demonstra segregação universal para board approvals, ferramentas, plugins, API, conexões e ações administrativas. Os poderes de board/instance admin e a possibilidade de automação autorizada também exigem mapeamento para o papel exclusivo do CEO AIO.

**Critério de conclusão documental:** NÃO ATENDIDO. Faltam catálogo completo de approval types e efeitos cobertos; matriz de papéis e participantes por tipo; prova documental da identidade autenticada do aprovador e da imutabilidade do payload aprovado; crosswalk com CEO/SoD AIO; inventário de caminhos que podem executar sem approval; confirmação na release fixada.

**Resultado:** G05 = ABERTO — mecanismos de aprovação e uma regra de não auto-revisão foram documentados, mas cobertura integral e segregação compatível com AIO não demonstradas. Não aprovado, não testado, não homologado.

### G06 — Segredos e credenciais

**Estado anterior:** ABERTO.

**Fontes Paperclip**

1. Secrets Management: descreve criptografia em repouso por master key local/provider; referências de segredo; resolução e injeção no processo, SSH, sandbox ou request HTTP imediatamente antes do uso; eventos de resolução sem valor secreto.
1. A documentação declara expressamente que, depois que o segredo chega ao processo consumidor, agente, sandbox ou host remoto, Paperclip não consegue garantir que ele não seja lido, registrado ou encaminhado.
1. A documentação de backup exige preservar master key e banco juntos para provider local_encrypted; backups apenas do banco não restauram os valores cifrados.
1. Secret proposals API: agente pode propor segredo ou binding; board autorizado aprova/rejeita; aprovação aplica a alteração, registra resolvedByUserId/resolvedAt e remove o ciphertext da proposta.
**Fontes AIO**

- AIO Governance & Security v3.0: segredo nunca em prompt/log, credential reference em vez de valor, identidade individual, least privilege, rotação/revogação, grants curtos e auditáveis, revalidação no ponto de efeito e fail-closed.
- REL-001, seção de segurança: a documentação anterior já observava criptografia em repouso e limite de custódia após entrega ao consumidor.
**Análise e limite**
A separação entre proposta por agente e aprovação por board é alinhada ao princípio AIO de não autoautorização. A criptografia em repouso e o evento de resolução fornecem controles documentados de custódia. Entretanto, o próprio fornecedor limita a garantia no momento da entrega ao workload. Isso significa que o agente e as ferramentas disponíveis ao processo devem ser tratados como capazes de acessar o segredo. A recuperação também depende da preservação conjunta de banco, master key e, conforme provider, referências/credenciais externas. A política de rotação, revogação e propagação não foi reconciliada para cada tipo de segredo e consumidor na versão fixada.

**Critério de conclusão documental:** NÃO ATENDIDO. Faltam matriz de providers e ciclo de vida por segredo; inventário de quem pode criar, ler, propor, vincular, rotacionar e revogar; política de TTL/escopo/uso único; mapeamento dos destinos de injeção e limites por adapter; contrato de rotação/revogação e invalidação; procedimento de backup/restore de todos os materiais criptográficos; confirmação imutável na release auditada.

**Resultado:** G06 = ABERTO — custódia e aprovação de propostas documentadas, com limitação explícita após entrega ao consumidor; ciclo de vida integral e equivalência AIO não comprovados. Não aprovado, não testado, não homologado.

### G07 — Runtimes, adapters e isolamento de execução

**Estado anterior:** ABERTO.

**Fontes Paperclip**

1. Architecture: o control plane invoca adapters; execução do agente ocorre fora do servidor central e retorna resultados pela API.
1. Execution Workspaces: descreve workspaces de execução isolados por tarefa/branch, configuração herdada, serviços e logs de operações. A documentação distingue isolamento de workspace de isolamento de sistema operacional.
1. MCP Runtime Operations: distingue remote_http e local_stdio; execução local_stdio depende de templates aprovados e runtime supervisionado; host confiável não deve aceitar comandos arbitrários fornecidos por agente.
1. Runner API tools: descreve validação do run ativo, tarefa atribuída, ator e JWT vinculado a company/run; chamadas passam pelas rotas HTTP existentes e suas verificações de autorização.
1. REL-001 baseline v0.1: adapters documentados incluem Claude Code CLI, Codex CLI, process e HTTP/webhook; process adapter pode executar comandos no host. O threat model e os limites de sandbox permanecem pendentes.
**Análise e limite**
A separação control plane/runtime e os workspaces isolados por tarefa são compatíveis conceitualmente com a arquitetura AIO em planos separados. Contudo, workspace isolado não prova isolamento de processo, filesystem, rede, credenciais, kernel, host ou egress. O adapter process e os runtimes locais ampliam a dependência de controles do host/OS; plugin workers são código confiável fora de sandbox rígido, conforme o threat model já registrado no REL-001. O modelo Runner documenta controles de atribuição e revalidação, mas não comprova que o Runner esteja ativo na versão selecionada.

**Critério de conclusão documental:** NÃO ATENDIDO. Faltam matriz completa adapter × host/runtime × privilégios × filesystem × rede/egress × segredo; limites de sandbox por modalidade; controle de comandos e templates; ownership e lifecycle de workers; isolamento multiempresa no ponto de execução; versão imutável e inventário de testes automatizados existentes. Nenhum teste dinâmico foi executado.

**Resultado:** G07 = ABERTO — arquitetura de execução e workspaces descrita, mas isolamento efetivo e limites dos adapters não comprovados. Não aprovado, não testado, não homologado.

### G08 — MCP Gateway, plugins e ferramentas

**Estado anterior:** ABERTO.

**Fontes Paperclip**

1. MCP Access Governance: diferencia endpoint mode (cliente externo chama API/MCP Paperclip usando autenticação padrão) de gateway mode (Paperclip intermedeia chamadas de agente a MCP upstream). No gateway, cada chamada passa por seleção de perfil, avaliação de política, aprovação opcional, rate limit, redação e auditoria.
1. A mesma fonte explicita que políticas, approvals e audit log do gateway só cobrem chamadas que entram no gateway. Ferramentas chamadas por caminho fora do gateway não recebem automaticamente essa mediação.
1. MCP Runtime Operations: descreve templates stdio aprovados, slots supervisionados e bearer tokens curtos e escopados para endpoints gateway em runs gerenciados.
1. Plugins SDK: documenta capacidades específicas para leitura/decisão de approvals e operações de plugin. O REL-001 registra que plugin workers são código runtime confiável, não sandbox rígido.
1. Repository README: descreve sistema de plugins out-of-process, capability-gated host services, jobs e exposição de ferramentas; telemetria anônima habilitada por padrão.
**Análise e limite**
O gateway oferece controles úteis quando é o caminho efetivo de todas as chamadas. A própria documentação delimita sua cobertura: políticas e auditoria não se aplicam a chamadas fora do gateway. A compatibilidade AIO depende, portanto, de inventário completo e mediação obrigatória, não apenas da existência do gateway. Plugin workers e MCP upstream introduzem dependências de supply chain e confiança no código/host. Não foi demonstrado um inventário fechado de todas as ferramentas, rotas diretas, plugins, adapters e exceções na versão fixada.

**Critério de conclusão documental:** NÃO ATENDIDO. Faltam inventário de ferramentas e caminhos de chamada; prova documental de mediação completa/sem bypass; matriz de policy (Allowed/Ask first/Off) por ferramenta, empresa e identidade; vínculo de aprovação com payload e versão; lifecycle de tokens e revogação; limites de plugin workers; crosswalk com M08 e política AIO; confirmação na release exata.

**Resultado:** G08 = ABERTO — controles de gateway documentados, mas cobertura total de chamadas, plugins e ferramentas não comprovada. Não aprovado, não testado, não homologado.

### G09 — APIs, webhooks, conexões e egress

**Estado anterior:** ABERTO.

**Fontes Paperclip**

1. API Overview: API REST JSON, bearer token/session, endpoints com escopo por company, cabeçalho X-Paperclip-Run-Id para atribuição de mutações e códigos 401/403/404/409/422/500. A documentação afirma que deployments locais não impõem rate limit por padrão; deployments de produção podem adicioná-lo na infraestrutura.
1. API reference: lista endpoints para rotinas, gatilhos webhook públicos, histórico de runs, approvals, custos e activity log.
1. Connections threat model, registrado como fonte na REL-001: exige mediação, deny-by-default, revogação failure-closed, ownership/tenant, limites por recurso e validação de webhooks. O documento descreve assinatura/deduplicação como requisito; isso não comprova cobertura de cada webhook e integração.
1. MCP Access Governance: registra política e auditoria para chamadas que passam pelo gateway.
**Análise e limite**
A API fornece autenticação e atribuição de runs documentadas, mas a ausência de rate limiting local por padrão é uma lacuna de baseline operacional que precisa ser endereçada pela infraestrutura AIO caso a caso. Rotinas podem ser disparadas por webhook/API; a existência de endpoint público de trigger não prova, por si só, assinatura, replay protection, deduplicação e ownership em todas as rotas. O egress de adapters, plugins e conexões depende também de host, rede e provedores externos. Não foi recuperado inventário completo de endpoints/eventos nem prova de configuração real.

**Critério de conclusão documental:** NÃO ATENDIDO. Faltam inventário de APIs, webhooks, conexões e destinos egress; contrato de autenticação/autorização por rota; assinatura, timestamp, nonce/deduplicação e replay protection por webhook; política de rate limits e quotas; classificação de dados/destinos e allowlist egress; ownership/tenant; trilha de correlação request/run/event; confirmação de versão imutável.

**Resultado:** G09 = ABERTO — superfície e convenções de API documentadas; controles ponta a ponta de webhooks, egress e conexões não comprovados. Não aprovado, não testado, não homologado.

### G10 — Auditoria, observabilidade, telemetria e privacidade

**Estado anterior:** ABERTO.

**Fontes Paperclip**

1. MCP Access Governance: gateway audit append-only, com decisão, policy IDs, reason code, plano de redação, latência, resultado e identidade/resolução de aprovação. O registro cobre chamadas gateway.
1. API Overview e SPEC implementation: mutações geram activity log; logs estruturados e request IDs são descritos como requisitos/implementação do projeto.
1. README / Observability: OpenTelemetry para traces e Sentry são opcionais e ativados por configuração; não se deve inferir que estão habilitados em uma instância específica.
1. Telemetry disclosure: telemetria anônima de uso é habilitada por padrão e pode ser desabilitada por configuração/variável. O projeto declara que não coleta prompts, conteúdo de issues, caminhos de arquivos ou segredos.
1. REL-001 baseline: destino, retenção, eventos efetivamente emitidos e tráfego de telemetria não foram inspecionados.
**Análise e limite**
Existem registros de atividade e trilhas de auditoria especializadas, inclusive append-only para o gateway. Isso não prova que todo efeito externo, caminho direto, execução de adapter, plugin, webhook ou ação administrativa seja correlacionado e preservado no mesmo nível. OpenTelemetry/Sentry são opt-in, enquanto telemetria anônima do produto é documentada como default-on. Não há evidência da configuração real, destinos, retenção, controle de acesso, exportação, imutabilidade do banco ou política de privacidade aprovada para dados AIO.

**Critério de conclusão documental:** NÃO ATENDIDO. Faltam catálogo de eventos e cobertura por ação/caminho; política de retenção e acesso; integridade, exportabilidade e proteção contra adulteração; correlação entre request, actor, run, approval, tool call e efeito; inventário de telemetria/destinos e política de opt-out; contratos de privacidade e classificação de dados; confirmação de configuração e versão.

**Resultado:** G10 = ABERTO — activity log, gateway audit e observabilidade opcional documentados; cobertura integral, retenção, integridade e privacidade operacional não comprovadas. Não aprovado, não testado, não homologado.

### G11 — Operação, recuperação e custo total

**Estado anterior:** ABERTO.

**Fontes Paperclip**

1. Database: suporta backups lógicos automáticos/manuais. Backups do banco não incluem uploads em disco local, workspaces ou arquivo local da master key.
1. Secrets Management — Backup and Restore: para local_encrypted, banco e master key devem ser preservados juntos; outros providers exigem restaurar metadados e acesso ao vault externo.
1. Export/Import Company: pacote exporta agentes, projetos, skills, rotinas, tarefas e anexos selecionados, mas deixa fora approvals, cost history e activity log; import apresenta preview e tratamento de colisões.
1. Update Paperclip: documenta backup pré-upgrade, parada/drain de processos e rollback para payload anterior em falha de health check.
1. README / Costs: rastreia custos por company, agent, project, goal, issue, provider e model; budgets podem gerar alertas e hard stops, pausando agentes/trabalhos quando limites são atingidos. REL-001 registra que custo total inclui compute, energia, armazenamento, backup, manutenção, conectividade, modelos, APIs, sandboxes e serviços; custo zero permanece não verificado.
**Análise e limite**
Há capacidades de backup, export/import, recuperação de workspaces e rollback. Entretanto, backup do banco não é backup completo da instância; export/import de empresa não preserva approvals, histórico de custos e activity log. O plano de recuperação AIO precisa de retenção, RPO/RTO, cópias da master key, uploads, workspaces, providers externos e evidência de restore. Nenhum restore foi executado. Hard stops de orçamento são controles de software e não demonstram custo zero nem cobertura de todas as despesas externas.

**Critério de conclusão documental:** NÃO ATENDIDO. Faltam inventário completo de dados/artefatos e seus mecanismos de backup; matriz de inclusões/exclusões; política de retenção e recuperação; RPO/RTO e procedimentos por provider; evidência de restore testado (fora do escopo atual); custo total de propriedade por cenário e dependências gratuitas/pagas; política AIO de orçamento, limites e reconciliação; confirmação na versão fixada.

**Resultado:** G11 = ABERTO — recursos de backup, exportação, upgrade/rollback e budget documentados, mas recuperação integral, histórico preservado, restore validado e custo total não comprovados. Não aprovado, não testado, não homologado.

### G12 — Compatibilidade AIO e decisão de adoção

**Estado anterior:** BLOQUEADO — crosswalk por módulo/contrato e decisão formal CEO pendentes.

**Fontes AIO e Paperclip**

- REL-001 v0.1, matriz de compatibilidade preliminar e adendos 001/002/012/013.
- AIO_HUB_MASTER_ARCHITECTURE_v3.0 e AIO_HUB_GOVERNANCE_SECURITY_v3.0.
- Documentação oficial Paperclip referenciada nos gates G01–G11 e limitações de versão explicitadas nos respectivos registros.
**Crosswalk consolidado dos 14 módulos AIO**

**Estruturas transversais fora da contagem dos 14 módulos:** Paperclip não substitui ANOA, SMA, ATLAS, AIO Hub como plataforma técnica de comando/orquestração nem ORB como Second Brain global. Essas fronteiras precisam ser respeitadas nos contratos e no desenho de integração.

**Síntese de decisão**

- Há aderência funcional relevante em gestão de agentes, tarefas, dispatch, aprovações, custos, conectores e auditoria operacional.
- Há sobreposição material com M01, M03, M06, M08, M09, M10 e M11, criando risco de autoridade, estado, permissão e auditoria duplicados.
- Os gates G01–G11 não estão todos fechados documentalmente; G01 está PARCIAL, G02/G04–G11 permanecem ABERTOS, G03 e G12 permanecem BLOQUEADOS.
- As fontes externas atuais consultadas são majoritariamente documentação corrente em master/main. A reconciliação imutável de cada achado com v2026.1117.0 e commit c0f132898d2a2677312d8c72096187b27a3d9a38 ainda não foi concluída.
- Não há evidência de configuração real, testes, homologação, custo zero, restore ou integração AIO.
- A recomendação histórica de Paperclip como candidato operacional preferencial, condicionada a gates, permanece preservada. Esta auditoria não a converte em aprovação de implantação ou adoção.
**Critério de conclusão documental de G12:** NÃO ATENDIDO. Exige G01–G11 concluídos ou exceções formalmente aceitas; crosswalk por módulo e por contrato (autoridade, SoR, identidade, permissão, execução, approval, dados, auditoria, custo e recuperação); baseline imutável da release; classificação de capacidades como nativas, integradas, externas ou ausentes; avaliação residual; e decisão explícita do CEO sobre adoção/escopo. Não se presume aceitação de risco nem aprovação por continuidade da auditoria.

**Resultado:** G12 = BLOQUEADO — compatibilidade preliminar documentada, decisão final de adoção não elegível enquanto persistirem gates pendentes. Recomendação: manter em avaliação documental e HOLD operacional; não instalar, integrar, conceder credenciais, ativar conectores, executar agentes ou utilizar em produção sob esta autorização.

### Fechamento sequencial desta rodada — G05 a G12

**Conclusão global da rodada:** todos os gates G05, G06, G07, G08, G09, G10, G11 e G12 foram examinados sequencialmente e registrados. Nenhum foi fechado artificialmente. A matriz global permanece: G01 PARCIAL; G02 ABERTO; G03 BLOQUEADO; G04 ABERTO; G05 ABERTO; G06 ABERTO; G07 ABERTO; G08 ABERTO; G09 ABERTO; G10 ABERTO; G11 ABERTO; G12 BLOQUEADO.

### Estados e autoridade

- APPROVED: CEO autorizou continuidade documental sequencial G05–G12.
- IMPLEMENTED: este adendo acrescentado ao REL-001.
- TESTED: não executado; nenhum teste técnico foi autorizado/realizado.
- VERIFIED: pendente de readback do adendo 013.
- SYNCED: não realizado.
- Adoção operacional: continua em HOLD; não há nova aprovação ou aceitação de risco.
- Próxima ação autorizável: aprofundar e fechar pendências documentais por evidência, começando pelos bloqueios G03 e G12 e pelas dependências transversais G01/G02/G04, sem alterar decisões anteriores.
### Registro de verificação — ADENDO 013 / G05–G12 — 2026-11-23

- IMPLEMENTED: ADENDO 013 inserido no REL-001.
- VERIFIED: readback executado; foram localizados o título ADENDO 013, as oito seções G05–G12, seus oito resultados e a matriz global consolidada.
- TESTED: não executado.
- SYNCED: não realizado.
- Limite: o readback confirma a presença do texto no Notion. Não certifica independentemente a documentação externa, a correspondência com a tag/commit fixados nem o comportamento em runtime.
## ADENDO 014 — Reavaliação de G03 com baseline imutável e histórico de correções — 2026-11-23

**Objetivo:** reconciliar os avisos públicos de isolamento entre empresas citados no G03 com a baseline Paperclip v2026.1117.0, corrigindo o estado do gate sem presumir segurança integral.

### 1. Baseline e método documental

- Baseline mantida: tag `v2026.1117.0`, publicada em 2026-11-17.
- O commit `c0f132898d2a2677312d8c72096187b27a3d9a38` foi recuperado no GitHub como commit de notas da release v2026.1117.0; o histórico da release identifica a tag estável e a origem das notas.
- A comparação oficial entre `v2026.416.0` e `v2026.1117.0` retornou `ahead`, com 4.866 commits e zero commits atrás. Portanto, a baseline estável sucede a versão indicada como correção dos dois advisories abaixo.
- A comparação entre o commit de hardening `7f2ed0ad90d7186d108f65400e322bda08dcbfe2` e a tag `v2026.1117.0` retornou `ahead`, com 4.034 commits e zero commits atrás. O hardening está no histórico ancestral da baseline.
### 2. Advisories históricos e correção de versão

**Conclusão sobre esses dois advisories:** são achados históricos com versão corrigida anterior à baseline v2026.1117.0. Não há base para continuar descrevendo essas duas falhas específicas como vulnerabilidades abertas na baseline auditada. A evidência de release/ancestralidade corrige a justificativa anterior do bloqueio, mas não substitui verificação técnica independente da versão.

Fontes:

- GHSA-47wq-cj9q-wpmp — Cross-tenant agent API token minting
- GHSA-3xx2-mqjm-hg9x — Cross-tenant agent API key IDOR
- Paperclip v2026.1117.0 release
- Comparação v2026.416.0...v2026.1117.0
### 3. Evidência adicional de hardening multiempresa

O commit 7f2ed0a — security(server): close cross-tenant existence oracle (#3967), de 2026-07-14, documenta:

- helper `hasCompanyAccess` e wrapper `getAccessibleResource`;
- aplicação do padrão em aproximadamente 130 handlers distribuídos por 14 arquivos de rotas;
- fechamento uniforme de respostas 404 para recurso inexistente ou pertencente a outra empresa, preservando verificações de escrita para usuários autorizados;
- testes unitários e de regressão descritos pelo próprio commit;
- reconhecimento explícito de que o commit **não** entrega a matriz completa de cobertura solicitada na issue #709.
A descrição do commit é evidência documental do hardening e dos testes relatados pelo mantenedor. Não foi reexecutada nesta auditoria e não equivale a prova independente de cobertura total na instância ou de comportamento em runtime.

### 4. Reavaliação do critério G03

### 5. Resultado revisado

**G03: BLOQUEADO → PARCIAL.**

Justificativa: a evidência versionada remove o bloqueio sustentado especificamente pelos dois advisories de agent API key, e confirma hardening multiempresa anterior à baseline. Entretanto, a cobertura completa de todas as entidades/rotas/atores e a prova de não regressão para a release exata continuam ausentes. G03 não está fechado nem aprovado.

**Correção histórica:** o estado BLOQUEADO do ADENDO 012/013 permanece preservado como conclusão válida à luz da evidência então disponível. Este ADENDO 014 acrescenta evidência posterior e atualiza o estado corrente para PARCIAL, sem apagar a cronologia.

### 6. Próxima ação documental incorporada

Prosseguir com reconciliação da matriz de autorização por famílias de recursos/rotas e atores, usando fontes versionadas da baseline e os testes existentes publicados pelo projeto. Registrar cada área como CONFIRMADA DOCUMENTALMENTE, PARCIAL ou NÃO VERIFICADA. Não executar probes, scans, testes dinâmicos, instalação ou configuração.

### 7. Estados e verificação

- APPROVED: continuidade documental G01–G12 permanece autorizada pela decisão anterior do CEO; este adendo não aprova adoção.
- IMPLEMENTED: adendo a inserir nesta atualização append-only.
- TESTED: não executado nesta auditoria. Testes upstream são apenas relatados nas fontes do projeto.
- VERIFIED: pendente de readback após a gravação.
- SYNCED: não realizado.
- Adoção operacional: HOLD; nenhuma instalação, integração, credencial, grant ou execução autorizada.
**Responsável:** agente de apoio documental.
**Critério de conclusão deste adendo:** texto presente no REL-001 por readback; fontes, versão, escopo, estado e limitações preservados.

## ADENDO 014 — Reconciliação final da baseline v2026.1117.0, reavaliação G01–G12 e recomendação — 2026-11-23

**Objetivo e preservação**

Este adendo consolida a revisão documental dos doze gates usando a baseline exata identificada no repositório, corrige leituras anteriores que dependiam de documentação corrente de master e conclui a entrega da auditoria documental. É append-only: não apaga nem substitui a matriz inicial, os ADENDOS 001–013, a recomendação preliminar, o HOLD operacional ou qualquer decisão anterior.

A conclusão abaixo é uma decisão técnica-documental recomendada pelo agente, não uma decisão de adoção do CEO. Não foram executados testes, scans, PoCs, instalação, configuração, integração, concessão de credenciais ou deployment.

### 1. Baseline Paperclip fixada

- Release: v2026.1117.0, publicada em 2026-11-17.
- Tag Git: refs/tags/v2026.1117.0.
- SHA resolvido pela referência consultada: c0f132898d2a2677312d8c72096187b27a3d9a38.
- Commit: 2026-11-18T19:19:03Z, mensagem docs(release): carry the v2026.1117.0 notes in the source tree.
- Verificação criptográfica do commit: verified=false, razão unsigned. Portanto, SHA/tag e conteúdo foram identificados no GitHub, mas a assinatura do commit não foi verificada.
- Release notes: https://github.com/paperclipai/paperclip/blob/c0f132898d2a2677312d8c72096187b27a3d9a38/releases/v2026.1117.0.md
- Referência de tag: https://github.com/paperclipai/paperclip/tree/v2026.1117.0
- Referência do commit: https://github.com/paperclipai/paperclip/commit/c0f132898d2a2677312d8c72096187b27a3d9a38
**Método corrigido:** as fontes principais foram recuperadas diretamente sob a tag v2026.1117.0, incluindo arquitetura, autenticação, deployment, permissões padrão, approvals, execution policy, secrets, MCP governance/runtime, threat model de conexões, workspaces, export/import, custos, banco de dados, telemetria e código/testes selecionados. Páginas master/main permanecem como contexto histórico, não como prova da baseline.

### 2. Achados consolidados por gate

#### G01 — Arquitetura e autoridade de controle

**Estado: PARCIAL.**

A arquitetura Paperclip da tag define React UI, Express REST API, PostgreSQL/PGlite e adapters; o control plane coordena agentes, tarefas, budgets e estado, enquanto adapters invocam runtimes. O Runner é descrito em ADR com estado Proposed e rollout experimental/default-off. AIO_HUB_MASTER_ARCHITECTURE v3.0 define CEO como autoridade humana final, Orquestrador Central como autoridade única de coordenação e AIO Hub como experiência executiva central. AIO-AUTH-MATRIX-001 permanece Draft/Não Ratificada.

**Conclusão:** Paperclip não deve ser adotado como control plane institucional do AIO nem como segundo orquestrador global. Pode ser considerado apenas como plano operacional subordinado, se contratos formais definirem autoridade, dispatch, SoR, IDs/proveniência, aprovações e reconciliação. Crosswalk preliminar existe; contratos ratificados não.

**Pendência:** ratificação da matriz de autoridade e contrato de System of Record/dispatch pelo AIO, decisão reservada ao CEO.

#### G02 — Identidade e autenticação

**Estado: ABERTO.**

A tag confirma:

- local_trusted: sem login; middleware cria ator local-board, isInstanceAdmin=true, origem local_implicit.
- authenticated: board usa sessão Better Auth.
- Agentes usam JWT curto por run ou API keys persistentes.
- O teste de JWT documenta claims de agente, company, adapter, run, responsável, issuer paperclip e audience paperclip-api.
**Conclusão:** há separação de identidades de board e agente, mas local_trusted não satisfaz a exigência AIO de identidade humana individualizada e segregação de funções em ambiente compartilhado. O modelo documental é conhecido; a configuração real da instância AIO não foi inspecionada.

**Pendência:** crosswalk de identidades AIO, política de modo autenticado obrigatório para uso compartilhado, lifecycle/revogação e confirmação de configuração efetiva.

#### G03 — Isolamento entre empresas/tenants

**Estado atualizado: PARCIAL — não mais BLOQUEADO apenas por ausência de evidência estática.**

A tag contém:

- regras de company scoping na documentação de autenticação;
- testes agent-cross-tenant-authz-routes.test.ts e authz-company-access.test.ts;
- private-hostname-guard.ts, que valida host e contexto de socket;
- app.ts habilita privateHostnameGuard quando a exposição é private e o modo é local_trusted ou authenticated;
- app-private-hostname-gate.test.ts cobre explicitamente local_trusted + private habilitado e local_trusted + public desabilitado;
- private-hostname-guard.test.ts cobre hosts estrangeiros, hosts encaminhados e chamadas fora das condições locais.
A revisão de advisories encontrou correções publicadas em v2026.416.0 para os advisories cross-tenant e import/auth associados, anteriores à baseline v2026.1117.0: GHSA-47wq-cj9q-wpmp, GHSA-3xx2-mqjm-hg9x, GHSA-68qg-g8mg-6pr7 e GHSA-xfqj-r5qw-8g4j. O repositório da baseline contém testes de autorização relacionados. Isso comprova presença documental/estática de correções e testes de regressão associados, mas não execução nem aprovação dos testes.

**Correção importante ao ADENDO 001:** o advisory GHSA-x8hx-rhr2-9rf7 permanece publicado sem versão corrigida declarada (Patched versions: None). Entretanto, ao contrário da leitura anterior baseada em master, a baseline exata já contém o guard de hostname ativado também para local_trusted + private, com teste de seleção do gate e testes do middleware. A evidência indica mitigação incorporada ao código da baseline; não autoriza declarar o advisory oficialmente encerrado nem comprova eficácia dinâmica.

**Pendência:** execução autorizada dos testes de regressão relevantes e revisão de configuração real. local_trusted continua conferindo identidade implícita de instance admin; isso permanece incompatível com identidade humana individualizada AIO para uso compartilhado.

#### G04 — Permissões, papéis e enforcement

**Estado: ABERTO.**

A tag contém serviço central de autorização e testes de autorização, mas agent-permission-defaults.md documenta grants relevantes por padrão para novos agentes standard: configuração/sugestões de agentes, skills, conexões, perfis, auditoria, uso/runtime de ferramentas, inbox e atribuição de tarefas. Não concede em bloco tools:admin, users:invite, users:manage_permissions, joins:approve ou environments:manage; a criação de agentes também possui caminho legado via flag canCreateAgents.

**Conclusão:** o modelo é mais granular que uma simples role, mas seus defaults não equivalem automaticamente a P0–P4, L0–L5, RBAC+ABAC e capability grants AIO. É necessária redução e mapeamento explícito de grants para cada identidade e ação.

**Pendência:** matriz de tradução AIO, enforcement por rota/ponto de efeito e política de revogação/propagação comprovada.

#### G05 — Aprovações e segregação de funções

**Estado: ABERTO.**

A tag documenta approvals para contratação de agentes e estratégia inicial do CEO agente. Board operator pode criar agentes diretamente, contornando o fluxo de contratação, pausar/retomar/terminar agentes, reatribuir tarefas e sobrescrever budgets. Execution Policy oferece review/approval por issue, é opcional, aceita participantes humanos ou agentes e declara approvalsNeeded: 1; o executor original é excluído da seleção do revisor naquele fluxo.

**Conclusão:** há controles úteis, mas não existe equivalência demonstrada com o Approval Service AIO universal e com matérias reservadas ao CEO. Os poderes de override do board operator precisam ser limitados por contrato AIO e segregação de funções.

**Pendência:** catálogo de ações cobertas, matriz de aprovadores, prova de identidade do decisor e mapeamento de bypasses/ações diretas.

#### G06 — Segredos e credenciais

**Estado: ABERTO.**

A tag documenta criptografia em repouso, master key, secret references, resolução/injeção imediatamente antes da execução e eventos de auditoria sem valor secreto. Há também user-specific secrets vinculados ao usuário responsável e referências obrigatórias que falham fechadas quando não há valor ativo. A documentação afirma expressamente que, após o segredo chegar ao agente/processo/sandbox/host remoto, Paperclip não garante sigilo. A master key precisa ser preservada com o banco para recuperação do provider local.

**Conclusão:** custódia antes da entrega e separação de valores por usuário são controles relevantes; o consumidor continua tendo acesso ao segredo recebido. Não equivale a segredo invisível ao agente nem a revogação global comprovada.

**Pendência:** política AIO de binding mínimo, rotação/revogação, TTL, destinos, recuperação e owner; configuração efetiva não inspecionada.

#### G07 — Runtimes, adapters e isolamento de execução

**Estado: ABERTO.**

A arquitetura da tag separa control plane e execução por adapters. process, HTTP e adapters locais executam fora da lógica de coordenação; o process adapter continua uma dependência de confiança do host. Execution workspaces isolam checkout/código e estado de runtime em determinados modos, mas a própria documentação permite reutilização e compartilhamento intencional de um workspace por múltiplas issues. Isso não é prova de sandbox de sistema operacional, isolamento de filesystem, rede, credenciais ou kernel. Paperclip Runner tem ADR Proposed, adapter explícito e flag default-off; não substitui os adapters existentes.

**Correção de precisão:** não afirmar que cada tarefa sempre recebe isolamento total. O isolamento é configurável e pode haver compartilhamento/reuso.

**Pendência:** matriz adapter/runtime/host/filesystem/rede/segredos, isolamento por modalidade e evidência de configuração; nenhum teste foi executado.

#### G08 — MCP Gateway, plugins e ferramentas

**Estado: ABERTO.**

A documentação da tag distingue Paperclip como endpoint MCP de Paperclip como gateway para MCP upstream. No gateway, perfis, bindings, policies, approval opcional, rate limits, redação e audit são aplicados por chamada. A própria documentação limita essa cobertura às chamadas que entram no gateway. local_stdio depende de templates aprovados e runtime supervisionado; plugin workers são código confiável, não sandbox rígido.

**Conclusão:** gateway é uma opção de mediação útil, mas não comprova mediação obrigatória de todas as ferramentas e caminhos. Não se pode assumir que qualquer plugin/adaptador esteja coberto pelo gateway.

**Pendência:** inventário de todos os caminhos de chamada, ausência de bypass, policy por tool/tenant e limites de workers/plugins.

#### G09 — APIs, webhooks, conexões e egress

**Estado: ABERTO.**

A API da tag documenta autenticação por bearer/session, escopo de company, códigos de erro e X-Paperclip-Run-Id para atribuição de mutações. A documentação de API afirma que deployments locais não impõem rate limiting por padrão; produção pode adicioná-lo na infraestrutura. O threat model de conexões define deny-by-default, complete mediation, revogação failure-closed, assinatura/deduplicação de webhooks e ownership server-side como requisitos.

**Conclusão:** requisitos e convenções estão documentados, mas não foi comprovado inventário completo de endpoints, callbacks, egress, assinaturas, quotas ou configuração real.

**Pendência:** matriz de API/webhook/egress por rota, identidade, tenant, destino, autenticação, replay/deduplicação e rate limits.

#### G10 — Auditoria, observabilidade, telemetria e privacidade

**Estado: ABERTO.**

A tag mantém activity log e trilha específica do MCP gateway. Telemetria de produto é habilitada por padrão, salvo PAPERCLIP_TELEMETRY_DISABLED=1, DO_NOT_TRACK=1, CI ou configuração explícita enabled=false; startup registra evento com a família do sistema operacional. O README da telemetria proíbe PII, segredos, prompts, outputs e paths privados nas dimensões. OpenTelemetry/observabilidade adicional não foi presumida como habilitada na instância.

**Conclusão:** há contratos de privacidade e registros, mas não foi confirmada a configuração efetiva, destinos, retenção, acesso, exportabilidade, integridade e correlação de todos os caminhos de efeito.

**Pendência:** inventário de eventos/destinos, retenção e controles, telemetria habilitada/desabilitada na instância e ledger AIO correlacionável.

#### G11 — Operação, recuperação e custo total

**Estado: ABERTO.**

A tag documenta backups de banco e de artefatos de execução, mas banco, uploads, workspaces, master key e armazenamento externo não são uma única unidade de backup. O guia de import/export apresenta relatório de fidelidade e declara exclusões como anexos, approvals, histórico de custos e activity log; valores de segredos, caminhos locais e IDs de banco não são exportados. O sistema registra custo e oferece alerta em 80% e pausa em 100%, mas custo sem preço confiável não deve ser tratado como zero.

**Conclusão:** há capacidades de backup, recuperação, export/import e orçamento, porém não há prova de restore integral, RPO/RTO, preservação de todos os históricos nem custo total zero.

**Pendência:** plano completo de recuperação e retenção por artefato/provider, restore testado (fora do escopo atual), e TCO por cenário.

#### G12 — Compatibilidade AIO e decisão de adoção

**Estado: BLOQUEADO para decisão de adoção.**

O crosswalk dos 14 módulos permanece válido como avaliação preliminar: maior sobreposição em M01 AIO Hub/Orchestration, M03 Agent Ecosystem, M06 Security & Risk, M08 Integration & Tool Center, M09 Business & Portfolio, M10 Financial & Resource e M11 Product Lifecycle & Quality. Correspondência parcial ou não demonstrada nos demais módulos. Paperclip não substitui AIO Second Brain, ORB, ANOA, SMA, ATLAS ou o Orquestrador Central.

**Conclusão recomendada:** Paperclip não deve ser escolhido como núcleo de comando, fonte institucional de verdade ou orquestrador global do AIO. A melhor alternativa arquitetural é preservar o AIO Hub/Orquestrador como autoridade e considerar Paperclip, somente se os gates futuros forem aceitos, como componente auxiliar restrito de gestão operacional de agentes, subordinado a contratos AIO. A hipótese de uso auxiliar não é autorização de integração ou implantação.

### 3. Matriz consolidada revisada

### 4. Recomendação aplicada ao resultado da auditoria

**Alternativa escolhida:** AIO-first, Paperclip como candidato auxiliar e subordinado — não como plataforma central.

1. Preservar o Orquestrador Central como autoridade única de coordenação do AIO.
1. Preservar AIO Hub como experiência executiva central e fontes de verdade dos módulos como SoR.
1. Não transferir para Paperclip autoridade global, permissões AIO, aprovação CEO, auditoria institucional, finanças globais ou memória.
1. Se futuramente houver piloto autorizado, limitar a um ambiente isolado, autenticado, sem credenciais reais, sem integrações externas e sem produção; o piloto dependerá de aprovação e plano de testes próprios.
1. Até lá, manter Paperclip somente como objeto de pesquisa/documentação, sem instalação ou uso operacional.
Esta é a recomendação técnica final desta auditoria documental; não é aprovação de piloto, integração, instalação ou adoção pelo CEO.

### 5. Critério de conclusão e estado da auditoria

- Cobertura documental: 12/12 gates examinados e reconciliados contra a baseline fixada e os documentos AIO consultados.
- Entrega documental: CONCLUÍDA nesta rodada — relatório consolidado, correções históricas, crosswalk, matriz revisada e recomendação registrados.
- Gates aprovados tecnicamente: 0/12.
- Testes executados nesta auditoria: nenhum.
- Configuração real da instância AIO: não inspecionada.
- Adoção operacional: HOLD; não aprovada.
- Decisão final de adoção: reservada ao CEO; não presumida.
### 6. Estados

- APPROVED: CEO autorizou auditoria documental sequencial e autonomia para conduzi-la até o limite do escopo.
- IMPLEMENTED: ADENDO 014 acrescentado ao REL-001.
- TESTED: não executado.
- VERIFIED: pendente de readback deste adendo.
- SYNCED: não realizado.
### Registro de verificação — ADENDO 014 — 2026-11-23

- IMPLEMENTED: ADENDO 014 inserido no REL-001.
- VERIFIED: readback executado; título, SHA da baseline, reavaliação G03, matriz G01–G12, recomendação AIO-first e estado de conclusão documental foram localizados.
- TESTED: nenhum teste técnico executado.
- SYNCED: nenhuma sincronização externa realizada.
- Limite: readback confirma a presença do conteúdo no Notion; não certifica assinatura do commit, execução dos testes, configuração de instância ou comportamento de runtime.
## ADENDO 015 — Reconciliação aprofundada de G01, G02 e G04 e proposta de arquitetura subordinada — 2026-11-23

**Escopo:** avançar nas dependências arquiteturais e de identidade/permissão após a reavaliação de G03. A análise usa a baseline Paperclip v2026.1117.0 e as fontes AIO canônicas recuperadas. Nenhuma arquitetura foi ratificada, integração executada ou adoção aprovada por este adendo.

### 1. Registro de verificação do ADENDO 014

- IMPLEMENTED: ADENDO 014 inserido no REL-001.
- VERIFIED: readback recuperou o título, baseline v2026.1117.0, os dois advisories, a comparação de tags, o commit #3967, as tabelas de critérios, o resultado G03 PARCIAL e os limites de execução.
- TESTED: nenhum teste técnico executado nesta auditoria.
- SYNCED: não realizado.
### 2. Fontes versionadas e canônicas

**Paperclip v2026.1117.0:**

1. Architecture — docs/start/architecture.md — blob SHA `66df63ef3377bff08c84710d16714035e865709e`.
1. Deployment Modes — blob SHA `d0660cbd5d72d1ef0202cb68a5092708d500e1ad`.
1. Agent permission defaults — blob SHA `edf9fa18f4ed6b4112e6360d42003d2e31961e4d`.
1. MCP Access Governance — blob SHA `c29afa22094fa15c4cc2cbf0e01319984f3e181e`.
**AIO — fontes canônicas recuperadas:**

- AIO_HUB_MASTER_ARCHITECTURE_v3.0 — experiência executiva central; CEO como autoridade final; Orquestrador Central como coordenador único; arquitetura documental, revisão técnica pendente.
- AIO_HUB_SYSTEM_BLUEPRINT_v3.0 — AIO Hub como camada de experiência/comando; nenhum dispatch sem permissão, aprovação e evidência; estado incerto não retorna automaticamente a READY.
- AIO_HUB_GOVERNANCE_SECURITY_v3.0 — direção arquitetural aprovada de enforcement independente do agente, identidade antes de autoridade, deny-by-default, least privilege, PDP/PEP, grants limitados, segregação, revogação e Kill Switch; estado técnico documentado, não implementado/testado/homologado.
- AIO_HUB_AGENT_ORGANIZATION_v3.0 — CEO, Orquestrador Central e NOA com mandatos distintos; identidade, grants, runtime e enforcement não verificados.
- AIO-AUTH-MATRIX-001 — Authority Decision Matrix v0.1 Draft — proposta não ratificada; usada somente como material candidato, não como autoridade aprovada.
### 3. G01 — Arquitetura e autoridade de controle

**Evidência Paperclip na tag v2026.1117.0:**

- A arquitetura publicada separa React UI, Express REST API, PostgreSQL/PGlite e adapters.
- Paperclip declara ser um control plane, não execution plane: coordena agentes e invoca adapters; o runtime do agente executa o trabalho e chama a REST API.
- O heartbeat pode ser acionado por scheduler, invocação manual ou evento; o servidor chama o adapter, captura resultado/custo/sessão e registra a execução.
- Paperclip mantém dashboard, gestão organizacional, tarefas e interface própria.
- Os adapters nativos incluem Claude Code, Codex, process e HTTP; a plataforma admite adapters customizados.
**Reconciliação com AIO:**

- AIO Hub já é a experiência executiva central e camada de comando; o Orquestrador Central é a autoridade única de coordenação.
- AIO mantém autoridade de negócio no CEO/Office e exige enforcement técnico independente do modelo, com PDP/PEP, Approval Service, Capability Broker, Execution Gateway e Audit Ledger como controles distintos.
- Paperclip oferece funções de control plane operacional que se sobrepõem a M01/M03/M04/M08. A sobreposição é material, mas não torna a tecnologia inutilizável: torna inadequado promovê-la, sem delimitação, a autoridade global paralela.
- O AIO-AUTH-MATRIX-001 é DRAFT/não ratificado e não pode ser usado para transferir autoridade.
**Proposta aplicada à reengenharia (CANDIDATA, NÃO RATIFICADA):**

Adotar Paperclip somente como **motor operacional subordinado de agentes/tarefas e adaptador de execução**, nunca como autoridade global do AIO Digital Office. O desenho candidato fica assim:

1. **CEO / AIO Digital Office:** mantém autoridade humana final, decisões reservadas, política global e registro das decisões.
1. **AIO Hub / Orquestrador Central:** mantém intake, decomposição, coordenação global, prioridade, dispatch institucional e consolidação.
1. **AIO Policy & Approval Boundary:** antes de qualquer chamada mutável ao Paperclip, valida identidade, tenant, recurso, capability, finalidade, risco, aprovação, limites e validade; bloqueia por padrão quando faltar evidência.
1. **Paperclip:** recebe somente tarefas delimitadas e capacidades delegadas; mantém estado operacional local de tarefa/run/agente no escopo atribuído; não define autoridade global, SoR de domínio ou aprovação CEO.
1. **Runtime/adapters:** executam apenas a operação permitida; não recebem grants globais nem acesso direto fora dos caminhos aprovados.
1. **AIO Evidence / ANOA:** consome eventos e resultados com IDs correlacionados; a evidência do Paperclip não substitui o ledger AIO nem a revisão independente.
**Regras de fronteira propostas:**

- AIO Hub é a interface executiva principal; a UI Paperclip, se futuramente habilitada, fica restrita a operação técnica/administração subordinada, sem se tornar portal executivo concorrente.
- O CEO e o Orquestrador não delegam ao Paperclip a autoridade de aceitar risco, mudar política global, alterar SoR ou autorizar despesas/ações externas.
- Dados de domínio permanecem nos SoRs AIO/projetos; Paperclip guarda apenas o estado operacional mínimo necessário, com mapeamento explícito de IDs/proveniência.
- Toda mutação Paperclip deve atravessar o limite AIO de identidade/policy/approval. Chamadas diretas não mediadas não podem ser tratadas como governadas pelo AIO.
- Paperclip permanece substituível; contratos/adapters devem permitir trocar o motor sem reescrever a autoridade institucional.
**Limite:** a documentação Paperclip confirma arquitetura e pontos de extensão, mas não prova que o produto possa operar integralmente sem seu próprio scheduler, políticas ou superfícies de administração. A arquitetura subordinada é proposta de integração futura, não capacidade já demonstrada.

**Resultado G01: PARCIAL (mantido).** A fronteira de autoridade AIO está documentada e a sobreposição Paperclip está identificada. Falta contrato de integração/dispatch, mapeamento completo de SoR/IDs, prova de mediação sem bypass, e decisão/ratificação arquitetural específica do CEO.

### 4. G02 — Identidade e autenticação

**Evidência Paperclip na tag v2026.1117.0:**

- `local_trusted`: acesso local de operador único, sem fluxo de login humano.
- `authenticated + private`: login obrigatório; rate limiting de requisições de autenticação Better Auth fica desligado por padrão, com opção explícita de habilitar.
- `authenticated + public`: login obrigatório; rate limiting fica ligado por padrão; exige URL pública explícita e verificações de deployment mais rígidas.
- A documentação exige identidade humana como usuário real no banco e membership para caminhos de atribuição/acesso por usuário.
- O modo de deployment e a exposição de rede são dimensões separadas.
**Reconciliação AIO:**

- AIO exige identidade individual verificável para pessoas, agentes, serviços, workers e conectores; workload identity; owner; escopo; estado; revogação; grants curtos e auditáveis.
- AIO declara que não existe permissão sem identidade autenticada e individualizável; identidade declarada em payload não é prova suficiente.
- `local_trusted` não atende ao requisito AIO de identidade humana individualizada para uso multiusuário/empresarial.
- `authenticated` é o único modo candidato para uma avaliação futura, mas login obrigatório não prova MFA, assurance level, TTL de sessão/token, revogação propagada, issuer/audience, identidade de workload nem vinculação de tenant em todos os caminhos.
**Resultado G02: ABERTO → PARCIAL.** A modalidade de autenticação está documentada e o modo incompatível `local_trusted` foi identificado. O contrato completo de identidade humana/técnica, MFA, ciclo de vida, revogação, issuer/audience/TTL e evidência por rota permanece insuficiente.

### 5. G04 — Permissões, papéis e enforcement

**Evidência Paperclip na tag v2026.1117.0:**

- Agentes standard recém-criados/ativados recebem, por padrão, grants para leitura/configuração de agentes, sugestões de mudanças, criação/alteração de skills, gestão de conexões/perfis/runtime, uso de ferramentas, auditoria, inbox, atribuição de tarefas e controle de checkouts.
- `canCreateAgents: true` é um caminho legado separado de uma grant `agents:create`.
- Não há grant blanket por padrão para `tools:admin`, `users:manage_permissions`, `users:invite`, `environments:manage` e `joins:approve`.
- Os grants são limitados por empresa/rotas e pela autoridade atual do usuário responsável; políticas de baixo trust podem negar ações.
- Low-trust e managed built-in agents não recebem o conjunto completo; grants removidos pelo operador permanecem removidos.
- Agentes não podem aprovar suas próprias solicitações governadas nem editar suas próprias grants principais.
- A migração `0423_agent_config_read_defaults` adiciona `agents:read` a agentes standard existentes elegíveis, com evento de auditoria; a leitura pode existir independentemente de grants antigos de escrita.
**Reconciliação com AIO:**

- AIO define P0 consulta, P1 preparação, P2 alteração interna controlada, P3 ação externa/compromisso e P4 segurança/autoridade.
- AIO também exige RBAC + ABAC, least privilege, deny-by-default, capabilities temporárias e limitadas, separação entre aprovação humana e autorização técnica e PEP no ponto de efeito.
- Não existe correspondência automática 1:1 entre grants Paperclip e P0–P4/L0–L5. Por exemplo, gestão de conexões, perfis, runtime, configuração de agentes e criação de skills podem ter efeitos diferentes conforme recurso, destino, escopo e ambiente.
- O conjunto default de agentes standard é mais amplo que o princípio AIO de concessão mínima por instância/capacidade. As restrições e exceções Paperclip reduzem o alcance, mas não substituem um crosswalk por operação nem provam enforcement externo ao agente em todos os caminhos.
**Crosswalk documental preliminar:**

**Resultado G04: ABERTO → PARCIAL.** A baseline de grants e suas exceções foi recuperada e reconciliada com a governança AIO. Faltam crosswalk completo por capability/rota/efeito, política de defaults por tipo de agente, evidência de enforcement no ponto de efeito, ciclo de vida/revogação e matriz de testes existente por versão.

### 6. Matriz corrente após esta rodada

### 7. Recomendação consolidada de arquitetura e adoção

**Recomendação documental:** não adotar Paperclip como AIO Hub, Orquestrador Central, NOA, autoridade global de identidade/permissão ou fonte oficial de dados do ecossistema. Manter como candidato a motor operacional subordinado, sujeito a contrato AIO de execução, mediação de policy, isolamento, auditoria e portabilidade.

**Decisão de adoção:** NÃO TOMADA. A recomendação não constitui aprovação do CEO, aceitação de risco, homologação, integração ou autorização operacional.

**Condição mínima para uma futura decisão de adoção:** concluir G01–G11 documentalmente; resolver os bloqueios técnicos que dependam de teste por autorização específica; apresentar matriz de capacidades nativas/integradas/externas/ausentes; demonstrar a fronteira de autoridade e SoR; fechar o pacote de custos/recuperação; e submeter uma única recomendação consolidada ao CEO.

### 8. Estados e limites

- APPROVED: continuidade documental sequencial G01–G12 já autorizada pelo CEO; nenhuma adoção foi aprovada.
- IMPLEMENTED: ADENDO 015 inserido append-only no REL-001.
- TESTED: nenhum teste técnico executado nesta auditoria. Testes upstream permanecem evidência declarada pela fonte, não reexecutada.
- VERIFIED: pendente de readback deste adendo.
- SYNCED: não realizado.
- Instalação, configuração, grants, credenciais, integrações, testes dinâmicos, deploy, produção e execução de agentes: NÃO REALIZADOS / NÃO AUTORIZADOS.
**Responsável:** agente de apoio documental.
**Critério de conclusão deste adendo:** readback confirma as seções G01/G02/G04, proposta arquitetural, matriz corrente, decisão não tomada e limites de autoridade.

## ADENDO 016 — Evidência versionada para G05 e G06 — 2026-11-23

### 1. Registro de verificação do ADENDO 015

- IMPLEMENTED: ADENDO 015 inserido no REL-001.
- VERIFIED: readback confirmou a proposta de arquitetura subordinada, as análises G01/G02/G04, o crosswalk preliminar, a matriz corrente e a ressalva de que a decisão de adoção não foi tomada.
- TESTED: nenhum teste técnico executado nesta auditoria.
- SYNCED: não realizado.
### 2. Fontes Paperclip fixadas na tag v2026.1117.0

- Execution Policy: Review & Approval Workflows — blob SHA `030798b7118911f44e1e7928f5c8432ba23d6bfa`.
- Secrets Management — blob SHA `38230795789fb3c968e403fe23886904a7310bf8`.
- Database — blob SHA `fb0c57a6e788bc270904b16bc09239f9ff04f41e`.
- MCP Access Governance — blob SHA `c29afa22094fa15c4cc2cbf0e01319984f3e181e`.
### 3. G05 — Aprovações e segregação de funções

**Evidência recuperada:**

- A Execution Policy é configurável por issue e tem três camadas: comentário obrigatório (invariante de runtime), revisão opcional e aprovação opcional.
- Cada etapa aceita participantes humanos ou agentes. O runtime escolhe um participante elegível e exclui o executor original, evitando autorrevisão na etapa.
- O modelo declara `approvalsNeeded: 1`; múltiplas aprovações na mesma etapa não são suportadas na baseline.
- Apenas o participante ativo pode avançar/rejeitar a etapa; não participantes recebem erro 422.
- Cada decisão registra empresa, issue, etapa, tipo, ator agente/usuário, resultado, comentário obrigatório, run e timestamp.
- O MCP Gateway possui fluxo separado de Action Request, aprovação humana, confiança derivada de aprovação e trust rules vinculadas a hash de argumentos e schema. A expiração do Action Request é definida pela policy; o aprovador não pode estendê-la pela UI.
- Os mecanismos de aprovação não formam, por si só, uma política universal para todas as ações, APIs, adapters, conexões e caminhos externos.
**Reconciliação AIO:**

AIO exige aprovação humana escopada para ações reservadas, segregação entre solicitante/executor/aprovador/revisor, CEO para matérias reservadas e enforcement independente do agente. A Execution Policy do Paperclip é uma capacidade real de governança de tarefas, mas é opcional por issue, suporta um único aprovador por etapa e não comprova cobertura de toda a superfície de efeitos.

**Resultado G05: ABERTO → PARCIAL.**

Atendido documentalmente: existência de revisão/aprovação runtime-enforced por issue, exclusão do executor original, participante ativo e trilha de decisão.

Pendente: catálogo universal de ações que exigem aprovação; SoD por domínio e por efeito; identidade/autoridade do aprovador alinhada ao CEO AIO; multiaprovação quando exigida; cobertura de APIs/adapters/segredos/integrações; prova de que nenhum caminho mutável contorna os gates.

### 4. G06 — Segredos e credenciais

**Evidência recuperada:**

- Segredos são armazenados como referências; o provider local `local_encrypted` cifra em repouso com master key local.
- A key file tem permissões `0600` aplicadas em best effort; doctor/health alertam quando outros usuários podem lê-la.
- A documentação exige backup conjunto de banco e master key; um sem o outro não restaura segredos locais nomeados.
- Strict mode exige referências de segredo para chaves sensíveis; deployments autenticados ativam strict mode por padrão, salvo override explícito.
- Providers externos guardam valores no vault externo; Paperclip retém metadados e referências. Credenciais de provider devem vir de workload/infrastructure identity, não de secrets da empresa.
- O provider AWS depende de IAM/KMS/identidade de infraestrutura; o bootstrap não pode depender de um segredo armazenado no próprio Paperclip.
- Backup/restore: `local_encrypted` exige banco + master key; AWS exige banco de metadados e continuidade do namespace/role/KMS; GCP Secret Manager e Vault aparecem como configuração draft sem runtime provider disponível na baseline.
- A resolução registra eventos não sensíveis (id, versão, provider, consumidor e resultado), sem valor secreto.
- O limite de custódia é explícito: após injeção no processo, sandbox ou host remoto, Paperclip não garante que o consumidor não leia, registre ou encaminhe o segredo. O segredo deve ser tratado como exposto ao agente consumidor.
- O banco preserva metadados, versões, bindings e eventos; a rotação é recomendada quando transcript ou downstream puder ter capturado o valor, mas não foi recuperada uma política universal de TTL/rotação automática para todos os providers e consumidores.
**Reconciliação AIO:**

AIO exige credenciais de curta duração, escopo mínimo por identidade/capability, revogação propagada, não exposição a agentes além do necessário, evidência de consumo e fail-closed. O modelo Paperclip fornece cifragem, referências, providers e trilha de resolução, mas admite que a fronteira de confiança termina no processo consumidor. Isso impede tratar o secret manager como garantia de não exposição após dispatch.

**Resultado G06: ABERTO → PARCIAL.**

Atendido documentalmente: cifragem local, referências, strict mode, providers externos, separação de credenciais de infraestrutura, eventos de acesso e dependências de backup/restore.

Pendente: política de TTL/rotação/revogação por provider e destino; evidência de propagação de revogação em todos os runtimes/filas; inventário de bindings reais; garantia de que nenhum log/transcript/downstream captura valores; prova de backup/restore; configuração real e testes de recuperação.

### 5. Matriz corrente atualizada

### 6. Encaminhamento sequencial

Próxima etapa documental: aprofundar G07 (adapters, execução local/remota, workspace e limites de isolamento) e G08 (gateway, plugins, mediação e bypass), preservando a distinção entre documentação upstream, evidência de testes do projeto e testes efetivamente realizados nesta auditoria.

### 7. Estados

- APPROVED: continuidade documental G01–G12 previamente autorizada; nenhuma adoção aprovada.
- IMPLEMENTED: ADENDO 016 inserido append-only no REL-001.
- TESTED: não executado nesta auditoria.
- VERIFIED: pendente de readback deste adendo.
- SYNCED: não realizado.
- Nenhuma instalação, configuração, concessão de grant, credencial, integração, teste dinâmico ou execução de agente realizada.
**Responsável:** agente de apoio documental.
**Critério de conclusão:** readback confirma G05/G06, evidências, limites e matriz corrente.

## ADENDO 017 — Evidência versionada para G07 e G08 — 2026-11-23

### 1. Registro de verificação do ADENDO 016

- IMPLEMENTED: ADENDO 016 inserido no REL-001.
- VERIFIED: readback confirmou G05/G06, fontes versionadas, evidências de approvals/secrets, resultados PARCIAL, matriz corrente e limites.
- TESTED: nenhum teste técnico executado nesta auditoria.
- SYNCED: não realizado.
### 2. Fontes Paperclip fixadas na tag v2026.1117.0

- Execution Workspaces and Runtime Services — blob SHA `16eeefe881e2d1d9cf1766abbf354a53f698cce1`.
- Paperclip Runner architecture — blob SHA `49bf3ceac31988b63156ff1fce9615296d2a8b67`.
- Paperclip Runner compatibility and rollout — blob SHA `d148a7dc754817a630f4a90f5ecf429884b53940`.
- MCP Access Governance — blob SHA `c29afa22094fa15c4cc2cbf0e01319984f3e181e`.
- MCP Runtime Operations — blob SHA `3ba7b88e0401e8f995f19c943204dce60cf52ffd`.
### 3. G07 — Runtimes, adapters e isolamento de execução

**Evidência recuperada:**

- A arquitetura principal descreve adapters que invocam runtimes/provedores; o processo do agente executa fora do control plane lógico e retorna resultados pela API.
- Execution workspaces são duráveis até fechamento humano; podem usar worktrees e serviços de runtime; heartbeat pode iniciar serviços configurados como `running` e executar provisionamento lazy.
- A documentação de workspace descreve ciclo de vida, caminhos, refs, serviços e artefatos, mas não estabelece por si só isolamento de processo/OS, filesystem, rede, egress ou credenciais entre empresas.
- O Runner é um processo separado, introduzido por adapter experimental `paperclip_runner` e flag de rollout default-off.
- No modelo Runner, o servidor mantém autoridade sobre empresa, agente, issue, run, identidade, seleção de runtime, autorização, approval, budget, secrets, workspace policy, registros e finalização. Runnerd fica limitado a supervisão do processo/provedor e transporte de eventos.
- Runnerd recebe bootstrap ticket curto, de uso único e vinculado a company, agent, issue, run, runner, session, turn e artifact; o servidor rejeita tickets expirados, replay, revogados, cross-company ou incompatíveis.
- A compatibilidade exige que adapters diretos continuem em seus caminhos próprios; o rollout Runner não os converte automaticamente nem prova isolamento de todos eles.
- Para MCP local stdio, o Paperclip cria um child process sob as credenciais do host; apenas templates aprovados podem executar, e deployments públicos falham fechados sem worker confiável separado.
**Reconciliação AIO:**

AIO exige isolamento e PEP no ponto de efeito, identidade de worker efêmera, grants curtos, revogação/fencing e negação de comandos/egress fora do escopo. A arquitetura Runner é compatível em princípio com parte dessas exigências, mas é experimental e não representa todos os adapters. Workspace/worktree não é sinônimo de sandbox de segurança.

**Resultado G07: ABERTO → PARCIAL.**

Atendido documentalmente: modelo de adapters, workspaces, runtime services, Runner como processo separado e controles de bootstrap/atribuição para o caminho experimental.

Pendente: matriz adapter × host × usuário/processo × filesystem × rede × egress × segredo; prova de isolamento efetivo para Claude/Codex/process/HTTP/plugins e execução local/remota; evidência de configuração da instância; testes negativos e de revogação/fencing por versão. Nenhum desses testes foi executado nesta auditoria.

### 4. G08 — MCP Gateway, plugins e ferramentas

**Evidência recuperada:**

- O gateway separa Application, Connection, Catalog, Profile/Binding e Policy. Profiles definem ferramentas visíveis; policies decidem a chamada exata. Deny prevalece sobre allow.
- Policies incluem allow, block, require_approval, rate_limit e trust_rule; chamadas mediadas passam por seleção de profile, avaliação de policy, aprovação opcional, rate limit, redaction e audit.
- Conexões suportam remote_http e local_stdio. Para stdio, comandos/args arbitrários não são fornecidos por agentes; apenas templates aprovados podem executar.
- Tokens do gateway para adapters gerenciados são curtos e escopados ao contexto de execução.
- O próprio documento declara que não existe enforcement MCP em todo o host: cliente externo não gerenciado, adapter config editada manualmente ou processo fora do workspace Paperclip pode chamar upstream diretamente, e Paperclip não consegue impedir nem auditar esse bypass.
- O endpoint MCP do próprio Paperclip (`/mcp`) não é governado pela stack de profiles/policies do gateway; utiliza o modelo normal de autenticação Paperclip.
- Plugins/providers são código confiável do host, não uma sandbox rígida. O gateway não transforma um plugin em código não confiável.
- Há limitações documentadas: rate limits são por policy sem agregação global; trust rules exigem hash exato de argumentos e schema; approvals expiram conforme policy; slots stdio não migram entre regiões/workers.
**Reconciliação AIO:**

AIO requer complete mediation: todas as chamadas e efeitos relevantes devem passar por identidade, PDP/PEP, aprovação, grant e auditoria. O gateway Paperclip oferece uma camada forte para chamadas que efetivamente o atravessam, mas o próprio projeto declara caminhos de bypass e endpoint mode fora dessa governança. Portanto, ele não pode ser tratado como PEP global AIO nem como firewall de todo o host.

**Resultado G08: ABERTO → PARCIAL.**

Atendido documentalmente: arquitetura de gateway, profiles, bindings, policies, deny-overrides-allow, aprovação, rate limit, redaction, audit e templates stdio aprovados.

Pendente: prova de mediação obrigatória em todos os caminhos; inventário de clientes/adapters/plugins/endpoint mode; prevenção de chamadas diretas fora do gateway; política AIO externa e enforcement no destino; sandbox/isolamento de plugins; cobertura de revogação e rate limiting global. O bypass documentado é limitação material, não risco hipotético.

### 5. Matriz corrente atualizada

### 6. Encaminhamento sequencial

Próxima etapa documental: aprofundar G09 (API, webhooks, egress, rate limiting, idempotência e assinatura) e G10 (audit trail, observabilidade, telemetria, retenção e privacidade), com fontes da mesma tag.

### 7. Estados

- APPROVED: continuidade documental G01–G12 previamente autorizada; nenhuma adoção aprovada.
- IMPLEMENTED: ADENDO 017 inserido append-only no REL-001.
- TESTED: nenhum teste técnico executado nesta auditoria.
- VERIFIED: pendente de readback deste adendo.
- SYNCED: não realizado.
- Nenhuma instalação, configuração, grant, credencial, integração, teste dinâmico ou execução de agente realizada.
**Responsável:** agente de apoio documental.
**Critério de conclusão:** readback confirma G07/G08, fontes, limites e matriz corrente.

## ADENDO 018 — Evidência versionada para G09, G10 e G11 — 2026-11-23

### 1. Registro de verificação do ADENDO 017

- IMPLEMENTED: ADENDO 017 inserido no REL-001.
- VERIFIED: readback confirmou G07/G08, fontes versionadas, distinção entre workspace e isolamento, experimental Runner, bypass MCP documentado, matriz corrente e limites.
- TESTED: nenhum teste técnico executado nesta auditoria.
- SYNCED: não realizado.
### 2. Fontes Paperclip fixadas na tag v2026.1117.0

- API Overview — blob SHA `ea66c67395402c3c402d8d2846260216b28cd522`.
- Connections Security Threat Model — blob SHA `5b1a062e3473480cdf5115d0315511c860b505d3`.
- Observability — blob SHA `c68ca2820e36985c73d2fa2575a346af595b7447`.
- Telemetry Data Contract — blob SHA `e792827b9f1e629ccdb66eecaad014cd02e532e8`.
- Telemetry retention classes — blob SHA `023004d4e49f52cfb6fa8c7d32e674640704ebb4`.
- README / Cost Control / Telemetry — blob SHA `55bd531668fec3334762d9983a0da1b255d42698`.
- Database — blob SHA `fb0c57a6e788bc270904b16bc09239f9ff04f41e`.
- MCP Access Governance — blob SHA `c29afa22094fa15c4cc2cbf0e01319984f3e181e`.
### 3. G09 — APIs, webhooks, conexões e egress

**Evidência recuperada:**

- API REST JSON usa bearer tokens: agent API keys long-lived, agent run JWTs short-lived e user session cookies para operadores do board.
- Endpoints company-scoped incluem `:companyId`; mutações durante heartbeat podem levar `X-Paperclip-Run-Id` para atribuição de execução.
- A documentação da API declara que deployments locais não impõem rate limiting por padrão; deployments de produção podem acrescentá-lo na infraestrutura.
- O threat model de conexões exige OAuth state curto, vinculado a empresa/ator/sessão/redirect, rejeição de replay/expiração/mismatch e PKCE quando suportado.
- O threat model exige assinatura/autenticidade e deduplicação por delivery ID antes de mutação de webhook, além de resolução server-side de empresa/conexão e filtros de recursos.
- O mesmo documento identifica provider triggers e managed connector-service callback/webhook relay como superfícies de fases posteriores; até essas fases serem concluídas, os limites devem ser tratados como não confiáveis. Portanto, os requisitos escritos não provam que todos os caminhos de webhook/relay estejam implementados na baseline.
- O threat model define controles de egress: resolução DNS única e pinning, verificação do peer conectado e redirects antes do envio; link-local sempre negado; deployments públicos negam também conjuntos privados/reservados mais amplos.
- Não foi recuperada matriz completa de cada endpoint, webhook, método, identidade, tenant, rate limit, assinatura, replay, dedupe, egress e efeito para a baseline.
**Resultado G09: ABERTO → PARCIAL.**

Atendido documentalmente: contratos gerais de autenticação/API, atribuição de run, company scoping, requisitos de OAuth state, webhook signature/dedupe e política de egress.

Pendente: inventário completo e prova por rota; implementação efetiva de assinatura/replay/dedupe em cada webhook; confirmação do relay/trigger na baseline; rate limiting efetivo de API; egress allowlist aplicada por destino/adapter; testes negativos e configuração real.

### 4. G10 — Auditoria, observabilidade, telemetria e privacidade

**Evidência recuperada:**

- O MCP Gateway registra cada chamada em `tool_call_events`, com decisão, policy IDs, reason code, plano de redaction, latência e outcome.
- O audit do gateway é declarado append-only, sem rota de edição/exclusão; há consulta por run e correlação com Action Request/aprovador.
- Falha de persistência do audit MCP é classificada como incidente do control plane; a documentação orienta congelar tool calls até restaurar durabilidade.
- OpenTelemetry é opt-in e, quando ativado, exporta traces (não métricas/logs por essa integração).
- Sentry server/browser é opt-in. A documentação de privacidade descreve `sendDefaultPii=false`, sem traces/profiles e teste upstream com o SDK real que não encontrou URL, método, headers, cookies, query ou body em eventos de servidor. O evento mantém exceção/stack e metadados de host/runtime/dependências; falhas de run só são reportadas se a opção correspondente for habilitada, desligada por padrão.
- A telemetria first-party é distinta de OpenTelemetry/Sentry: o README declara coleta anônima de uso, sem dados pessoais, conteúdo de issues, prompts, caminhos de arquivo ou segredos; referências de repositórios privados são hash com salt por instalação.
- A telemetria first-party vem **habilitada por padrão**, com opt-out por variável, convenção DO_NOT_TRACK, CI ou configuração.
- A classe `operational_enum_count` tem retenção de 90 dias e cobre os eventos mapeados no arquivo de retenção (por exemplo server.started e interaction.created/resolved). Isso não estabelece uma política global de retenção para activity logs, tool_call_events, run logs, backups e demais registros.
- O contrato first-party proíbe PII, segredos, credenciais, caminhos privados, prompts, output de modelo e outros dados sensíveis nas dimensões.
**Reconciliação AIO:**

AIO exige ledger de evidência com correlação ator/request/run/approval/tool/effect, retenção governada, integridade, exportabilidade, privacidade e observabilidade suficiente para revisão independente. Paperclip tem trilha append-only para MCP e contratos de telemetria/observabilidade, mas não foi comprovada cobertura uniforme de todos os efeitos, nem retenção/acesso/exportabilidade de todos os registros. A telemetria default-on precisa ser explicitamente considerada em uma futura decisão de privacidade/implantação AIO.

**Resultado G10: ABERTO → PARCIAL.**

Atendido documentalmente: trilha append-only do gateway, eventos de decisão, redaction, controles de falha de audit, opções de OTel/Sentry, descrição de privacidade e retenção limitada para classe específica de telemetria.

Pendente: catálogo global de eventos e cobertura de todos os caminhos; retenção por tipo de registro; controle de acesso e exportação; destino/configuração real; verificação independente de integridade; correlação de todos os efeitos; decisão AIO sobre telemetria default-on e privacidade. O conteúdo de telemetria não foi observado em runtime nesta auditoria.

### 5. G11 — Operação, recuperação e custo total

**Evidência recuperada:**

- Paperclip suporta backups lógicos automáticos e manuais do banco, incluindo schemas não sistêmicos, journal de migrations e schemas de plugins.
- Backups do banco não incluem uploads em disco local, arquivos de workspace ou master key local; recuperação integral exige tratar esses artefatos separadamente.
- Para `local_encrypted`, database metadata + master key original são ambos necessários. Para objetos de sessão em object storage, o banco guarda receipts/metadata e os bytes ficam no object store; recuperação exige banco, object store e master key original.
- Segredos AWS dependem da continuidade de namespace/prefix, IAM/workload identity e KMS; GCP/Vault ainda são descritos como configurações draft sem runtime provider na baseline.
- O histórico da auditoria já registrou que export/import de empresa não é backup integral e exclui approvals, cost history e activity log; esse limite permanece relevante e não deve ser confundido com recuperação da instância inteira.
- README descreve tracking de custos por company, agent, project, goal, issue, provider e model; budget policies com alertas e hard stops.
- O mesmo material declara que enforcement usa spend registrado; relatórios de uso e trabalho em andamento podem atrasar o hard stop.
- A documentação não comprova custo zero, custo total de infraestrutura, provedores, armazenamento, rede, observabilidade e suporte; também não foi recuperada evidência de RPO/RTO aprovado, restore completo executado ou tempo de recuperação medido.
**Resultado G11: ABERTO → PARCIAL.**

Atendido documentalmente: backups lógicos, limites de escopo, dependência de master key/object store, recuperação de secrets por provider e cost/budget tracking com hard stops.

Pendente: inventário de dados e artefatos; política de retenção; RPO/RTO; procedimento único de backup/restore por deployment/provider; restore testado e evidenciado; export/import reconciliado com dados omitidos; TCO completo e fontes de custo externo; tratamento de custo não precificado e atraso de contabilização. Nenhum backup, restore ou cálculo de custo real foi executado nesta auditoria.

### 6. Matriz corrente atualizada

### 7. Resultado documental dos 12 gates

Os 12 gates foram examinados e possuem evidência, estado, limites e pendências registrados. Isso representa cobertura documental do checklist, **não** significa 12 gates aprovados ou fechados.

- G01–G11: PARCIAL — evidência documental existe, mas critérios de fechamento ainda não estão completos.
- G12: BLOQUEADO — adoção operacional não elegível na situação atual.
### 8. Estados

- APPROVED: continuidade documental G01–G12 previamente autorizada; nenhuma adoção aprovada.
- IMPLEMENTED: ADENDO 018 inserido append-only no REL-001.
- TESTED: nenhum teste técnico executado nesta auditoria. Testes descritos pelo projeto são evidência upstream, não reexecutada.
- VERIFIED: pendente de readback deste adendo.
- SYNCED: não realizado.
- Nenhuma instalação, configuração, grant, credencial, integração, teste dinâmico, backup/restore ou execução de agente realizada.
**Responsável:** agente de apoio documental.
**Critério de conclusão:** readback confirma G09/G10/G11, a matriz 12/12 e a distinção entre cobertura documental e fechamento dos gates.

## ADENDO 019 — Consolidação final da auditoria Paperclip e recomendação de adoção — 2026-11-23

### 1. Registro de verificação do ADENDO 018

- IMPLEMENTED: ADENDO 018 inserido append-only no REL-001.
- VERIFIED: readback recuperou G09, G10, G11, fontes versionadas, resultados PARCIAL, matriz 12/12 e a distinção entre cobertura documental e fechamento dos gates.
- TESTED: nenhum teste técnico executado nesta auditoria.
- SYNCED: não realizado.
### 2. Escopo e baseline final da auditoria documental

- Projeto avaliado: Paperclip para possível uso no AIO Digital Office.
- Baseline de código/documentação: Paperclip `v2026.1117.0`.
- Método: reconciliação de documentação AIO canônica com documentação e fontes versionadas do Paperclip; histórico de advisories/releases; comparação de commits/tags; análise de compatibilidade arquitetural, identidade, autorização, runtime, integrações, observabilidade, recuperação e custo.
- A tag v2026.1117.0 foi preservada como baseline imutável da rodada. Uma referência a release futura v2026.1123.0 não pôde ser resolvida como tag em comparação GitHub durante esta rodada; não foi promovida a baseline sem confirmação.
- Não foram realizadas instalação, configuração, integração, concessão de credenciais/grants, testes dinâmicos, scans, execução de agentes, backup/restore ou deployment.
### 3. Resultado consolidado dos 12 gates

**Interpretação correta:** 12/12 gates examinados; 0/12 gates tecnicamente fechados ou homologados; 11/12 parciais; 1/12 bloqueado. O resultado é cobertura documental completa da matriz, não aprovação de segurança nem autorização de uso.

### 4. Recomendação final

<badge color="warning">RECOMENDAÇÃO: HOLD OPERACIONAL</badge>

**Não adotar Paperclip agora como plataforma central do AIO Digital Office.** Não substituir AIO Hub, Orquestrador Central, NOA, identidade global, política de autorização, approval service, ledger de evidência ou fontes oficiais de dados por Paperclip.

**Preservar Paperclip como candidato preferencial a motor operacional subordinado**, condicionado à conclusão dos gates. O valor potencial está em tarefas, lifecycle operacional de agentes, heartbeats, adapters, registro de runs e cost tracking. A adoção só faz sentido se o AIO mantiver a autoridade e a mediação de segurança fora do Paperclip.

### 5. Arquitetura recomendada para uma eventual adoção subordinada

**Regras não negociáveis para o desenho candidato:**

1. AIO Hub continua sendo a interface executiva principal; a UI Paperclip não se torna um portal de comando concorrente.
1. Orquestrador Central continua sendo o coordenador único; Paperclip não cria autoridade de coordenação global paralela.
1. NOA/AIO mantém o domínio de gestão e controle do ecossistema de agentes; Paperclip não emite identidade AIO nem concede grants globais.
1. O AIO Policy & Approval Boundary valida identidade, tenant, recurso, capability, finalidade, risco, approval, validade e limites antes de qualquer efeito.
1. Chamadas diretas a ferramentas, APIs, MCPs ou providers fora dos caminhos mediados não são consideradas governadas pelo AIO.
1. Paperclip mantém apenas estado operacional necessário; dados de domínio e decisões oficiais permanecem nos SoRs definidos pelo AIO/projeto.
1. Toda integração deve ser reversível e substituível por contrato/adapters; não criar dependência estrutural que transfira autoridade ao fornecedor.
1. Telemetria first-party default-on precisa de decisão explícita de privacidade/configuração antes de qualquer implantação.
1. `local_trusted` não é modalidade elegível para o uso multiusuário/empresarial AIO sem uma justificativa e uma fronteira de acesso separada.
1. Nenhuma adoção operacional antes de evidência de isolamento, complete mediation, restore e custo total.
### 6. Condições objetivas para reconsiderar G12

- G01: contrato AIO↔Paperclip de autoridade, dispatch, IDs, proveniência e SoR; prova de que Paperclip não assume autoridade paralela.
- G02: identidade humana individual, workload identity, MFA/assurance, sessões/tokens, TTL, issuer/audience, revogação e tenant binding.
- G03: matriz completa de entidades/rotas/atores/operações e evidência versionada de testes negativos/regressões.
- G04: crosswalk por capability/rota/efeito, defaults least-privilege e enforcement no ponto de efeito.
- G05: catálogo universal de aprovações, SoD, participantes elegíveis, autoridade do CEO e trilha imutável por efeito.
- G06: inventário de secrets/bindings, TTL/rotação/revogação, custódia por runtime e recuperação comprovada.
- G07: matriz de isolamento por adapter/host/processo/filesystem/rede/egress e evidência de contenção/revogação.
- G08: inventário de caminhos MCP/plugins, mediação obrigatória, eliminação ou bloqueio dos bypasses e assurance de plugins.
- G09: inventário de APIs/webhooks/egress, assinatura/replay/dedupe, rate limiting e testes negativos por rota.
- G10: catálogo de eventos, retenção, acesso, exportabilidade, integridade, correlação e decisão formal sobre telemetry default-on.
- G11: RPO/RTO, procedimento completo de backup/restore por artefato/provider, restore comprovado e TCO por cenário.
- G12: pacote final de evidências, riscos residuais, alternativas, custo e recomendação submetido ao CEO para decisão expressa.
### 7. Decisão e autoridade

- **Recomendação técnica/documental:** HOLD operacional; manter Paperclip como candidato subordinado, não como núcleo do AIO.
- **Adoção pelo AIO:** NÃO APROVADA / NÃO IMPLEMENTADA / NÃO TESTADA / NÃO HOMOLOGADA.
- **Decisão formal do CEO:** PENDENTE. Este relatório não assume nem substitui a decisão do CEO.
- **Aceitação de risco:** nenhuma concedida.
- **Instalação, integração, credenciais, grants, ativação, gastos ou deployment:** não autorizados por este relatório.
### 8. Encerramento da fase documental

A auditoria documental G01–G12 está **CONCLUÍDA em cobertura e registro**, com evidência versionada, histórico preservado, estados corrigidos, proposta arquitetural aplicada à análise e condições de reconsideração consolidadas.

A fase documental não pode converter pendências técnicas em aprovação. O trabalho restante está classificado em dois grupos:

- **Trabalho documental ainda possível:** aprofundamento adicional de inventários/crosswalks se novas fontes versionadas forem recuperadas.
- **Trabalho fora da autorização atual:** instalação, configuração real, integração, testes dinâmicos, testes de isolamento, restore, deployment ou ativação. Esses itens permanecem não realizados e dependem de autorização específica do CEO antes de sua execução.
### 9. Estados finais do relatório

- APPROVED: continuidade da auditoria documental G01–G12 autorizada anteriormente.
- IMPLEMENTED: ADENDOS 014–019 inseridos append-only no REL-001.
- TESTED: não executado nesta auditoria.
- VERIFIED: readback do ADENDO 019 pendente; os ADENDOS 014–018 foram confirmados por readback e suas verificações foram registradas sequencialmente.
- SYNCED: não realizado.
- Adoção operacional: HOLD.
- Próxima ação: nenhuma nova aprovação intermediária é necessária para continuar trabalho documental dentro deste escopo. A decisão reservada de adoção permanece do CEO.
**Responsável:** agente de apoio documental.
**Critério de conclusão deste adendo:** readback confirma recomendação, arquitetura subordinada, matriz final, limites e estado da decisão do CEO.

## ADENDO 020 — Registro final de verificação e errata de formatação — 2026-11-23

### 1. Verificação do ADENDO 019

- IMPLEMENTED: ADENDO 019 inserido append-only no REL-001.
- VERIFIED: readback confirmou título, baseline v2026.1117.0, tabela G01–G12, contagem 12/12, recomendação HOLD, arquitetura subordinada, condições para reconsideração, autoridade CEO, limites e encerramento documental.
- TESTED: não executado.
- SYNCED: não realizado.
### 2. Errata de formatação

O marcador visual usado na linha de recomendação foi escapado pelo parser do Notion e aparece como texto literal. Ele não representa uma tag de status nem altera o conteúdo. A forma textual autoritativa é:

**RECOMENDAÇÃO FINAL: HOLD OPERACIONAL.**

### 3. Estado consolidado verificado

- Cobertura documental: 12/12 gates examinados e registrados.
- Estados: G01–G11 PARCIAL; G12 BLOQUEADO.
- Gates tecnicamente fechados/homologados: 0/12.
- Adoção operacional: NÃO APROVADA; HOLD.
- Decisão formal do CEO: PENDENTE.
- Implementação, testes dinâmicos, integração, restore e deployment: não realizados.
- ADENDOS 014–019: inseridos append-only e confirmados por readback.
- ADENDO 020: registro de verificação final.
**Responsável:** agente de apoio documental.
**Critério de conclusão:** readback deste adendo confirma a verificação final e a errata.

## ADENDO 021 — Princípio aprovado: Orchestration Engine Independence

**Data da decisão:** 2026-11-23
**Autoridade:** CEO — aprovação explícita nesta conversa.
**Estado:** APPROVED — princípio arquitetural e ação documental.
**IMPLEMENTED:** somente registro documental após gravação confirmada.
**TESTED:** não executado.
**VERIFIED:** depende de readback do registro; não representa validação técnica.
**SYNCED:** não realizado.

### 1. Decisão do CEO

Fica aprovado o princípio **Orchestration Engine Independence (OEI) — Independência do Motor de Orquestração** para orientar a arquitetura do AIO Digital Office.

O AIO poderá utilizar o Paperclip como candidato atual a motor operacional de orquestração, sem torná-lo componente estrutural insubstituível. Caso o Paperclip deixe de atender aos requisitos, outra plataforma poderá ser avaliada e adotada mediante os gates e aprovações aplicáveis, sem exigir reconstrução da arquitetura central do AIO ou dos seus 14 módulos.

Esta decisão aprova o princípio de independência e a documentação dos requisitos. **Não aprova a adoção operacional do Paperclip, sua instalação, integração, configuração, concessão de credenciais ou execução.**

### 2. Diretriz arquitetural

A autoridade organizacional permanece no AIO. O AIO define regras, responsabilidades, políticas, contratos, critérios de funcionamento e limites de autorização.

Uma camada de integração e compatibilidade deve permitir conectar diferentes motores de orquestração por contratos definidos pelo AIO. Os motores operacionais são componentes substituíveis, não autoridades organizacionais nem fontes de verdade globais.

- **AIO:** autoridade, inteligência organizacional, políticas, responsabilidades, contratos e fontes oficiais.
- **Camada de integração e compatibilidade:** traduz contratos do AIO para as capacidades de cada motor e normaliza respostas, eventos e estados.
- **Motor operacional:** executa as funções de orquestração delegadas dentro dos limites autorizados.
- **Agentes e ferramentas:** realizam as atividades delegadas, sujeitos aos controles aplicáveis.
### 3. Cinco proteções obrigatórias

1. **Independência arquitetural:** módulos, processos e registros centrais do AIO não podem depender de estruturas internas, identificadores proprietários ou modelos de dados exclusivos de um motor específico.
1. **Interfaces e contratos padronizados:** definir contratos sob autoridade do AIO para tarefas, agentes, atribuições, estados, dependências, eventos, aprovações, erros, evidências e encerramento. Adaptadores específicos convertem esses contratos para cada motor.
1. **Portabilidade e migração:** manter estratégia documentada para exportar, importar, mapear e reconciliar tarefas, registros, configurações, metadados, históricos e evidências relevantes. Identificar dados que não sejam portáveis e definir tratamento explícito.
1. **Segurança preservada:** a substituição não pode enfraquecer identidade, permissões, segregação de funções, aprovações, políticas, auditoria, revogação ou controles de execução do AIO. Nenhum motor pode ampliar sua própria autoridade.
1. **Continuidade operacional:** a troca de motor deve ser planejável, reversível e executável sem reconstruir os 14 módulos. Definir estratégia de coexistência temporária quando necessária, corte, reconciliação, rollback, tratamento de tarefas em andamento e recuperação de falhas.
### 4. Critérios de elegibilidade para qualquer motor

Uma plataforma só poderá ser considerada elegível após avaliação documentada de:

- Cobertura funcional frente aos contratos do AIO.
- Compatibilidade com identidade, permissões, aprovações e segregação de funções.
- Isolamento de agentes, runtimes, ferramentas, conectores e dados.
- Auditoria, rastreabilidade, exportação e recuperação.
- Portabilidade de dados e configurações.
- Operação, manutenção, custos totais e dependências.
- Continuidade, substituição e rollback.
- Limitações, riscos residuais e evidências de teste.
A elegibilidade documental não equivale a homologação técnica. Testes, integração, instalação e operação exigem autorização específica.

### 5. Aplicação ao Paperclip

O Paperclip permanece **CANDIDATO ATUAL**, não adotado. A auditoria REL-001 já identificou sobreposição funcional com o AIO Hub e outros domínios, além de pendências de segurança, isolamento, portabilidade, custos, telemetria, recuperação e compatibilidade.

O princípio OEI altera o critério de desenho: não se deve adaptar a arquitetura central do AIO à estrutura interna do Paperclip. Deve-se avaliar se o Paperclip consegue atender aos contratos e controles definidos pelo AIO por meio de uma fronteira de integração substituível.

A recomendação de HOLD operacional da auditoria permanece em vigor até fechamento dos gates e decisão específica do CEO.

### 6. Limites e decisões não abrangidas

- Este adendo não reclassifica M01 nem altera a composição dos 14 módulos.
- Não ratifica a proposta de transformar o AIO Hub em capacidade transversal; essa discussão permanece separada e em investigação.
- Não escolhe ou aprova outro motor.
- Não autoriza instalação, integração, credenciais, grants, testes dinâmicos, migração, deployment, gastos ou operação.
- Não declara que os cinco controles já estejam implementados.
### 7. Ação imediata, responsável e critério de conclusão

**AÇÃO IMEDIATA:** desenvolver a especificação documental de independência do motor de orquestração, incluindo contratos canônicos, fronteira do adaptador, matriz de capacidades, mapeamento de dados, requisitos de segurança e plano de continuidade/substituição.

**RESPONSÁVEL:** agente documental/arquitetural do AIO — elaboração e rastreabilidade; CEO — decisões reservadas e ratificação; responsáveis técnicos ainda não designados — avaliação futura, sem atribuição presumida.

**CRITÉRIO DE CONCLUSÃO:** entregar uma especificação versionada que:

1. Defina contratos neutros em relação ao fornecedor;
1. Identifique dados e estados sob autoridade do AIO e do motor;
1. Demonstre, por matriz, como um segundo motor poderia implementar os mesmos contratos;
1. Defina portabilidade, reconciliação, segurança, continuidade e rollback;
1. Registre lacunas, riscos e evidências exigidas;
1. Preserve os 14 módulos e permita avaliar motores sem alterar a arquitetura central;
1. Separe claramente DOCUMENTADO, IMPLEMENTADO, TESTADO e VERIFICADO.
**Próxima etapa documental:** produzir a especificação OEI v0.1 e sua matriz de aceitação, usando os registros existentes de arquitetura AIO, contratos de interface, autoridade e auditoria Paperclip. Não criar integração ou executar testes nesta etapa.

## ADENDO 022 — OEI v0.1: Especificação documental e matriz de aceitação

**Data:** 2026-11-23
**Estado:** DOCUMENTED — CANDIDATE v0.1; não ratificado como baseline técnico.
**Base de autorização:** princípio OEI aprovado pelo CEO no ADENDO 021.
**Escopo:** especificação documental da independência do motor de orquestração. Sem implementação, integração ou testes.

### 1. Objetivo e regra central

Definir como o AIO pode contratar capacidade de orquestração de uma ou mais plataformas operacionais substituíveis sem transferir a elas a autoridade organizacional, a propriedade dos dados oficiais ou o controle das políticas do AIO.

**Regra:** o AIO define contratos e limites; cada motor implementa esses contratos por meio de um adaptador. Nenhum módulo central deve depender diretamente de APIs, IDs, schemas, eventos ou estados proprietários de um fornecedor.

A especificação se aplica ao motor operacional e à sua fronteira de integração. Não decide, por si só, se o AIO Hub será módulo ou capacidade transversal. Também não altera o registro oficial M01, cuja classificação e estado existentes permanecem preservados até decisão própria do CEO.

### 2. Separação de domínios

A especificação adota, como referência documental, a distinção já registrada em AIO-IF-RECON-001:

- **AIO Digital Office:** autoridade organizacional e de negócio, prioridades, decisões, registros de negócio e aprovações humanas.
- **AIO Hub / capacidade institucional em investigação:** inteligência organizacional, comando, controle e coordenação institucional, dentro de autoridade delegada e políticas aprovadas.
- **Hub Platform Runtime / camada técnica:** domínio de policy técnica, identidade técnica, capabilities, dispatch, execução, traces e enforcement, conforme contratos que ainda exigem ratificação.
- **Integration & Compatibility Layer:** fronteira neutra que traduz contratos AIO para cada motor e normaliza os resultados.
- **Orchestration Engine:** plataforma operacional selecionada para executar capacidades delegadas.
- **Módulos AIO M01–M14:** preservam suas responsabilidades e fontes oficiais; não devem depender de detalhes internos do motor.
Essa separação é conceitual/documental. Ownership, SoR, interfaces técnicas e enforcement efetivo ainda dependem de ratificação e evidência próprias.

### 3. Contratos canônicos neutros — proposta v0.1

Os contratos abaixo são envelopes lógicos mínimos. Não são schemas JSON finais nem APIs aprovadas.

**Identificadores:** contratos devem usar IDs lógicos gerados/geridos pelo AIO sempre que necessário para continuidade. IDs proprietários podem ser guardados como referências externas mapeadas, nunca como identidade canônica única do AIO.

**Estados:** manter um vocabulário normalizado AIO para solicitado, autorizado, pronto, em execução, bloqueado, aguardando aprovação, concluído, falhou, cancelado e resultado desconhecido. O mapeamento de estados proprietários deve ser explícito, versionado e testável.

**Idempotência:** pedidos que possam produzir efeitos precisam de chave de idempotência/correlação e política de repetição. Duplicidade ou resultado desconhecido não pode provocar execução repetida automaticamente.

### 4. Fronteira do adaptador

Cada motor deverá conectar-se por um adaptador específico, separado dos módulos e contratos centrais.

Responsabilidades do adaptador:

- Converter pedidos AIO para o formato suportado pelo motor.
- Mapear IDs, estados, eventos, erros e resultados para o vocabulário AIO.
- Validar versão e compatibilidade do contrato.
- Preservar correlation IDs e referências de evidência.
- Aplicar limites técnicos e encaminhar decisões de policy ao mecanismo autoritativo aprovado.
- Reportar capacidades não suportadas, perdas de informação e diferenças semânticas.
- Permitir desativação, substituição e reconciliação do motor sem alterar consumidores AIO.
Proibições:

- Não duplicar a autoridade de aprovação do CEO.
- Não criar permissões AIO por inferência a partir de papéis/grants do motor.
- Não tornar o banco interno do motor a fonte oficial de dados de negócio do AIO.
- Não expor APIs proprietárias diretamente aos 14 módulos como dependência obrigatória.
- Não ocultar campos, eventos, logs ou estados que não possam ser migrados.
- Não permitir fallback para outro motor sem autorização, contrato compatível e controle de duplicidade.
### 5. Matriz de aceitação OEI

Nenhum gate é considerado aprovado apenas porque o fornecedor declara possuir uma funcionalidade. Requer evidência correspondente ao ambiente, versão, configuração e escopo avaliados.

### 6. Matriz de capacidades do motor — modelo para preenchimento

Para Paperclip e qualquer alternativa futura, avaliar individualmente:

- Gestão de agentes e identidade técnica.
- Gestão de tarefas, dependências, atribuição e estados.
- Aprovações e segregação de funções.
- APIs, webhooks, MCP, conectores e egress.
- Runtimes, adapters, isolamento e execução remota/local.
- Segredos, credenciais e revogação.
- Multiempresa/tenant isolation.
- Auditoria, traces, telemetria e exportação.
- Custos, budgets, rate limits e hard stops.
- Backup, restore, export/import e continuidade.
- Versionamento, compatibilidade e upgrade/rollback.
- Licença, hospedagem, manutenção, dependências e custo total.
Cada item recebe um dos estados: **CONFIRMADO POR EVIDÊNCIA**, **PARCIAL**, **NÃO DEMONSTRADO**, **NÃO SUPORTADO** ou **NÃO APLICÁVEL**. A avaliação deve registrar fonte, versão, configuração, limitações e necessidade de teste. Não atribuir pontuação de maturidade sem evidência suficiente.

### 7. Plano de substituição de motor

O procedimento futuro deve conter, no mínimo:

1. Seleção e homologação documental/técnica do motor substituto.
1. Congelamento e versionamento dos contratos AIO relevantes.
1. Inventário de tarefas ativas, estados, dependências, agentes, credenciais, artefatos e evidências.
1. Exportação e validação de pacote de migração.
1. Mapeamento de identidades, IDs externos, estados, permissões e recursos.
1. Importação em ambiente controlado e reconciliação de contagens, relações e evidências.
1. Testes de segurança, contratos, idempotência, continuidade e rollback.
1. Decisão formal do CEO sobre corte e adoção.
1. Corte controlado, observação e reconciliação pós-corte.
1. Retirada do motor anterior somente após autorização específica e comprovação de continuidade; preservar dados e histórico conforme política de retenção.
Não se presume operação paralela nem fallback automático. Ambos exigem desenho, testes e autorização próprios.

### 8. Aplicação inicial ao Paperclip

Paperclip é o candidato atual a ser avaliado contra OEI-01–OEI-12. A auditoria REL-001 registra capacidades relevantes, mas também lacunas e riscos sobre identidade, grants, isolamento, MCP/conectores, telemetria, custos, backup/restore e export/import.

Consequentemente:

- Estado de candidatura: CANDIDATO ATUAL.
- Estado de adoção: NÃO APROVADA.
- Recomendação de operação: HOLD permanece.
- Adequação aos contratos OEI: NÃO AVALIADA nesta especificação.
- Evidência de substituição real: NÃO TESTADA.
- Próximo trabalho: preencher a matriz de capacidades com evidência documental e identificar gaps específicos para cada gate.
### 9. Dependências documentais e ressalvas

Esta especificação deve ser reconciliada com:

- AIO-IF-RECON-001 — Global Interface Contract Reconciliation — v0.1 Draft;
- AIO-AUTH-MATRIX-001 — Authority Decision Matrix — v0.1 Draft;
- AIO-TOOL-AUDIT-001 — Auditoria Inicial de Dependências Tecnológicas e Liberdade de Ferramentas v1.0;
- M01 — Hub — Command & Orchestration;
- Untitled;
- REL-001 — Auditoria documental e técnica do Paperclip para o AIO Digital Office — v0.1.
Os documentos de interface e autoridade citados permanecem drafts/candidates quando assim identificados. Esta especificação não ratifica contratos AIO-IF nem altera ownership/SoR pendentes.

### 10. Responsável e critério de conclusão

**AÇÃO IMEDIATA:** usar OEI v0.1 como baseline documental candidata para preencher a matriz de capacidades do Paperclip e preparar um modelo comparável para futuros motores.

**RESPONSÁVEL:** agente documental/arquitetural do AIO — análise e registro; CEO — decisão de elegibilidade, aceitação de risco e adoção; responsáveis técnicos — não designados.

**CRITÉRIO DE CONCLUSÃO DESTA ETAPA:** especificação OEI v0.1 registrada; doze gates definidos; fronteira AIO/adaptador/motor descrita; critérios de evidência e limites de autorização explícitos.

**ESTADO DESTA ENTREGA:** DOCUMENTED — conteúdo preparado e registrado; readback necessário para confirmação. Não IMPLEMENTED tecnicamente, não TESTED, não homologado e não SYNCED.

## ADENDO 023 — Matriz preliminar Paperclip × OEI-01–OEI-12

**Data:** 2026-11-23
**Estado:** DOCUMENTED — avaliação estática preliminar baseada na auditoria REL-001; não é homologação.
**Base:** Paperclip baseline documental v2026.1117.0 conforme REL-001.
**Método:** cruzamento dos achados já registrados em G01–G12 com os gates OEI. Nenhum teste novo foi executado.

### 1. Resultado executivo

**Nenhum dos doze gates OEI pode ser declarado FECHADO ou APROVADO nesta etapa.** A auditoria fornece evidência parcial de capacidades do Paperclip, mas não demonstra que o AIO já possua contratos neutros, adaptador validado, portabilidade integral ou substituição testada.

### 2. Leitura correta dos estados

- **PARCIAL:** existe evidência documental de alguma capacidade, mas os critérios OEI não estão integralmente satisfeitos.
- **NÃO DEMONSTRADO:** a auditoria não encontrou evidência suficiente para afirmar que o requisito esteja atendido. Não significa prova de inexistência.
- **FECHADO/APROVADO:** não atribuído a nenhum gate nesta matriz.
- **TESTADO:** nenhum teste foi executado nesta etapa.
- **VERIFICADO:** readback do registro documental não constitui verificação técnica do Paperclip.
### 3. Gaps prioritários para a próxima análise documental

1. Definir a matriz de dados/SoR e separar registros AIO de projeções e estados operacionais do motor.
1. Especificar contratos AIO neutros e mapeamento de capacidades/estados do Paperclip.
1. Identificar a fronteira de adapter necessária e o que deve permanecer fora dos módulos.
1. Detalhar export/import, dados omitidos, preservação de IDs, histórico, aprovações, custos, evidências e workspaces.
1. Reconciliar permissões, approvals, secrets, isolamento, revogação e enforcement com os requisitos AIO.
1. Descrever continuidade, tarefas em andamento, resultado desconhecido, corte e rollback.
1. Definir observabilidade, retenção, exportação e custo operacional comparável.
### 4. Conclusão provisória

O Paperclip continua sendo um candidato relevante para orquestração operacional, mas a evidência disponível não demonstra conformidade com a independência OEI. A recomendação HOLD operacional de REL-001 permanece inalterada.

A decisão OEI permite continuar avaliando o Paperclip sem fazer dele uma dependência arquitetural. A próxima comparação com outro motor só deve ocorrer quando houver uma especificação AIO estável o suficiente para comparar capacidades equivalentes, custos, segurança e portabilidade.

**Responsável:** agente documental/arquitetural do AIO — atualização da matriz com evidência rastreável; CEO — decisões reservadas; responsáveis técnicos — não designados.

**Critério de conclusão desta etapa:** os doze gates OEI foram cruzados com a evidência já disponível em REL-001; lacunas e estados foram explicitados sem promover evidência documental a teste ou homologação.

**Próxima ação autorizada:** aprofundar documentalmente os gaps OEI-01 a OEI-06, começando por contratos, fronteira de adaptador, SoR e segurança; sem instalação, integração ou testes dinâmicos.

## ADENDO 024 — Reenquadramento arquitetural aprovado pelo CEO — 2026-11-23

O CEO aprovou a direção arquitetural que define o AIO Hub como capacidade transversal de inteligência organizacional, comando, controle e coordenação institucional, separando essa função da orquestração operacional especializada.

A orquestração operacional deve ser provida por motor conectável e substituível, sob contratos e limites definidos pelo AIO. Paperclip permanece candidato operacional atual. O princípio OEI e a especificação candidata OEI v0.1 (ADENDOS 021–023) continuam aplicáveis.

Esta decisão **não revoga a recomendação HOLD operacional** registrada nesta auditoria. A aprovação da posição de Paperclip como candidato não é aprovação de adoção operacional. Não houve instalação, integração, configuração, grants, credenciais, testes dinâmicos ou execução.

A arquitetura-alvo aprovada não torna Paperclip autoridade institucional, fonte global de verdade ou dependência estrutural. A compatibilidade com os contratos AIO e os gates OEI continua não demonstrada até que evidências suficientes sejam apresentadas.

**Pendência relacionada:** reconciliar a classificação histórica M01 “AIO Hub — Command & Orchestration” com a nova posição transversal, preservando o conjunto de 14 responsabilidades sem redução automática nem criação inferida de módulo substituto.

**Estados:** direção arquitetural APPROVED; candidato Paperclip DOCUMENTED; adoção operacional NÃO APROVADA / HOLD; TESTED não executado; VERIFIED técnico não alcançado; SYNCED não realizado.

## ADENDO 025 — OEI obrigatório na investigação do AIO Hub — 2026-11-23

O CEO aprovou que **Orchestration Engine Independence (OEI) — Independência do Motor de Orquestração** seja requisito obrigatório da investigação e da arquitetura do AIO Hub.

O critério não é apenas avaliar Paperclip. É assegurar que o AIO possa escolher Paperclip hoje e, se uma alternativa futura atender melhor aos requisitos, substituir o motor sem reconstruir o AIO, alterar os 14 módulos ou transferir a autoridade institucional para a plataforma operacional.

A avaliação de qualquer motor deve usar contratos neutros AIO, adaptador substituível, portabilidade, segurança preservada, continuidade e plano de saída. Os doze gates OEI definidos nos ADENDOS 021–023 passam a ser critérios obrigatórios de avaliação, não evidência de aprovação automática.

**Paperclip:** candidato operacional atual; adoção continua NÃO APROVADA / HOLD até decisão específica e evidência suficiente. A presente aprovação não autoriza instalação, integração, credenciais, grants, testes dinâmicos, migração ou operação.

**AÇÃO IMEDIATA:** incorporar OEI ao plano de investigação do AIO Hub e aplicar a matriz OEI-01–OEI-12 a Paperclip e, futuramente, a qualquer candidato alternativo, usando critérios equivalentes.

**RESPONSÁVEL:** agente documental/arquitetural do AIO; CEO para elegibilidade final, aceitação de risco e decisão de adoção.

**CRITÉRIO DE CONCLUSÃO:** nenhuma dependência proprietária estrutural; contratos e adaptador documentados; portabilidade, segurança e continuidade cobertas; comparabilidade objetiva entre motores; preservação da arquitetura e dos 14 módulos demonstrada por evidência.

**Estados:** APPROVED — requisito obrigatório; DOCUMENTED — adendo após readback; IMPLEMENTED — não tecnicamente; TESTED — não executado; VERIFIED — readback documental, não homologação; SYNCED — não realizado.

## ADENDO 026 — Decisão do CEO sobre seleção do motor e aprofundamento OEI-01/OEI-06

**Data da decisão:** 2026-11-23
**Autoridade:** CEO — esclarecimento explícito nesta conversa.
**Estado:** APPROVED — seleção do Paperclip como motor operacional atual; OEI permanece requisito obrigatório.
**Escopo deste adendo:** atualização documental da decisão e dos critérios de elegibilidade; sem instalação, integração ou execução.

### 1. Decisão executiva — Paperclip

O CEO esclareceu que a aprovação se refere ao Paperclip como motor operacional atual escolhido, e não apenas como candidato preferencial. Esta decisão supersede os registros anteriores que o classificavam exclusivamente como candidato.

A escolha está condicionada à arquitetura OEI: a tecnologia operacional poderá ser substituída no futuro sem transferir ao Paperclip a autoridade institucional, a propriedade dos dados AIO ou o controle dos 14 módulos.

**Distinção obrigatória de estado:**

- APPROVED: seleção do Paperclip como motor operacional atual.
- DOCUMENTED: decisão e critérios OEI registrados.
- IMPLEMENTED: instalação/configuração/integração não realizadas nesta execução.
- TESTED: nenhum teste dinâmico ou de conformidade executado.
- VERIFIED: readback documental apenas; nenhuma homologação técnica.
- SYNCED: nenhuma sincronização externa realizada.
O HOLD anterior é atualizado: não há mais HOLD sobre a escolha estratégica do Paperclip. Permanece HOLD de ativação/homologação técnica enquanto os gates de segurança, compatibilidade, portabilidade e continuidade não tiverem evidência suficiente. Esta decisão não autoriza por si só credenciais, grants, integração, testes dinâmicos, execução de agentes, migração, deployment ou produção.

### 2. OEI-01 — independência arquitetural e dependências proprietárias

**Critério normativo:** nenhum módulo AIO nem contrato institucional pode depender diretamente de API, SDK, schema, ID, evento, estado, workflow ou configuração proprietária do Paperclip ou de qualquer outro motor.

**Fronteira obrigatória:**

- AIO Hub transversal: autoridade organizacional, comando, controle e coordenação institucional.
- AIO Compatibility & Adapter Layer: fronteira técnica neutra, governada pelo AIO e relacionada ao catálogo técnico do M08; traduz contratos AIO para o motor e normaliza resultados.
- Paperclip: motor operacional selecionado para executar capacidades delegadas.
- M02–M14: preservam seus contratos, responsabilidades e fontes oficiais; não conhecem estruturas internas do motor.
- M01: conflito nominal/funcional permanece registrado separadamente no Registro Mestre dos 14 Módulos; este adendo não renomeia nem substitui M01.
**Evidência exigida para fechar OEI-01:**

1. Inventário estático de todos os consumidores, repositórios, pacotes, configurações e workflows AIO que referenciam Paperclip.
1. Demonstração de que referências proprietárias aparecem somente no adaptador específico ou em documentação de mapeamento.
1. Mapeamento de cada contrato AIO para o adaptador, sem dependência direta dos módulos.
1. Inventário de IDs externos com correspondência para IDs lógicos AIO e prova de que nenhum ID externo é chave canônica única.
1. Relatório por módulo, com versão/commit, resultado, exceções e lacunas.
**Estado:** NÃO DEMONSTRADO até que o inventário estático e a evidência por módulo sejam produzidos. O desenho documental não prova ausência de dependência no código/configuração.

### 3. OEI-06 — segurança preservada na troca do motor

A troca de motor não pode enfraquecer os controles AIO. A conformidade exige, no mínimo:

**Estado OEI-06:** PARCIAL. REL-001 documenta capacidades e limitações do Paperclip, mas não comprova equivalência com os controles AIO nem testes de enforcement.

### 4. Cinco proteções OEI — regra de elegibilidade

Os cinco princípios aprovados no ADENDO 021 passam a ser avaliados pelos critérios objetivos registrados no ADENDO “OEI Contract Pack v0.2” da página AIO_HUB_INTEGRATION_CONTRACTS_v3.0:

1. Independência arquitetural — OEI-01.
1. Interfaces e contratos padronizados — OEI-02/03.
1. Portabilidade e migração — OEI-04/05/12.
1. Segurança preservada — OEI-06.
1. Continuidade operacional — OEI-07/08.
A proteção não é considerada atendida por documentação do fornecedor isoladamente. Requer evidência correspondente à versão, configuração, ambiente e escopo avaliados.

### 5. Referência documental e lacunas

- Contratos, adaptador, propriedade lógica/SoR e critérios das cinco proteções: AIO_HUB_INTEGRATION_CONTRACTS_v3.0.
- Arquitetura transversal do Hub: AIO_HUB_MASTER_ARCHITECTURE_v3.0.
- Reconciliação M01–M14: AIO-14M-DOCUMENTARY-AND-DEVELOPMENT-REGISTER-001.
Lacunas abertas: dependências AIO em código/configuração; adaptador AIO real; SoR físico de aprovações, identidade, grants, policy, tarefas e evidências; isolamento por superfície; revogação ponta a ponta; segredos após injeção; export/import integral; cutover, fencing e rollback. Nenhuma dessas lacunas é considerada fechada por este registro.

### 6. Ação imediata, responsável e critério de conclusão

**Ação imediata:** usar o Contract Pack v0.2 como baseline de trabalho para mapear as capacidades e limitações do Paperclip por contrato, fechar a matriz de SoR por entidade e produzir a matriz OEI-06 de evidência exigida.

**Responsável:** agente documental/arquitetural do AIO; CEO para decisões reservadas; owners técnicos/Security/QA ainda não designados.

**Critério de conclusão:** OEI-01 com inventário de dependências por módulo; OEI-06 com todos os domínios de controle e evidências mapeados; SoR físico identificado ou explicitamente UNKNOWN; cinco proteções rastreáveis; nenhuma dependência proprietária nos módulos; gates não promovidos sem prova.

**Limites:** sem instalação, integração, credenciais, grants, testes dinâmicos, migração, deployment, execução de agentes ou produção nesta etapa.

## ADENDO 027 — Read-only static evidence: repositório AIO e OEI-06 × Paperclip — 2026-11-23

**Método:** leitura somente; sem alteração de arquivos, branches, PRs, configurações, secrets ou workflows.
**Escopo:** evidência disponível para OEI-01 e aprofundamento documental de OEI-06.
**Estado:** DOCUMENTADO; não é teste dinâmico, auditoria independente nem homologação.

### 1. OEI-01 — inspeção estática do repositório institucional AIO

Foi localizado no GitHub o repositório privado **wfjajara/aio-digital-office**:

- Repository ID: 1445146693.
- Branch padrão consultada: main.
- Árvore recursiva da branch: somente README.md; resposta indicou truncated=false.
- README blob SHA observado: 81ea5b1ec2f90c9c82c733b9b4ca466058cb2434.
- Tree SHA observado: 1225e31be494a9fb71e1387cbecf8c08c41c299f.
- Conteúdo consultado: https://github.com/wfjajara/aio-digital-office/blob/main/README.md
O README descreve o repositório como fonte global de arquitetura e governança, mas ainda declara literalmente “AIO Hub is Module 01, not the entire ecosystem” e que o Office possui 14 módulos especializados. Essa declaração está em conflito com a decisão posterior do CEO de que AIO Hub é capacidade transversal e não deve ser contado como um dos 14 módulos.

**Resultado técnico limitado:** a árvore consultada não contém código-fonte, schemas ou adaptadores; portanto, não há base para verificar imports, chamadas, dependências de SDK/API, IDs ou estados proprietários do Paperclip nos módulos. A inspeção confirma somente a existência de um README inicial e uma declaração arquitetural histórica. OEI-01 continua NÃO DEMONSTRADO.

**Preservação:** o README não foi editado. A divergência deve ser reconciliada documentalmente e, quando houver autorização específica, refletida no repositório por fluxo revisável. Nenhum arquivo ou branch foi criado/alterado.

### 2. OEI-06 — matriz documental de controles Paperclip × AIO

Baseline Paperclip examinada em REL-001: tag v2026.1117.0. Os estados abaixo refletem documentação da versão e lacunas registradas; não afirmam a configuração real de uma instância.

### 3. Interpretação para decisão

- Paperclip oferece capacidades operacionais úteis, mas elas não substituem a arquitetura de autoridade e segurança AIO.
- A existência de grants, approvals ou MCP Gateway não prova que todas as ações passem por enforcement uniforme.
- O limite de segredo após injeção no processo é uma limitação estrutural importante para OEI-06 e exige decisão de arquitetura sobre quais segredos podem ser entregues a quais runtimes.
- A ausência de evidência de um Kill Switch independente e de revogação propagada impede declarar OEI-06 fechado.
- O repositório AIO atual ainda não contém artefatos de implementação que permitam verificar OEI-01; o README deve ser tratado como declaração documental histórica em conflito, não como prova de arquitetura implementada.
### 4. Critérios para avançar sem executar testes agora

1. Obter inventário de repositórios e fontes canônicas dos módulos M02–M14; identificar se há repositórios de implementação além do repositório institucional.
1. Recuperar os commits/branches exatos associados às evidências técnicas históricas do AIO Hub; não inferir que o README representa todo o código do AIO.
1. Preparar mapa de dependências de cada módulo e identificar imports/SDKs/APIs/IDs do motor; nenhum resultado pode ser presumido antes da leitura.
1. Produzir matriz de identidades, grants, PEPs e pontos de efeito do Paperclip por adapter, runtime, MCP, API, webhook e destino.
1. Identificar SoR real e owner para identity, tenant, grants, approvals, policy, tasks, execution events, logs, secrets e costs.
1. Preparar casos de teste positivos/negativos e critérios de bloqueio para futura execução autorizada; nesta etapa, apenas especificação.
**Responsável:** agente documental/arquitetural do AIO; CEO para decisões reservadas; owners técnicos/Security/QA ainda não designados.

**Estados:** APPROVED — seleção do Paperclip como motor atual e requisito OEI; DOCUMENTED — leitura estática e matriz acima; IMPLEMENTED — nenhuma alteração de repositório ou runtime; TESTED — não executado; VERIFIED — readback documental das fontes consultadas, não certificação técnica; SYNCED — não realizado.

## ADENDO 028 — Auditoria read-only do repositório AIO Hub e reenquadramento OEI — 2026-11-23

**Fonte:** GitHub conectado, leitura somente da branch main do repositório privado wfjajara/aio-hub.
**Repository ID:** 1440114668.
**Tree SHA:** 2b4da4e656ca255868069ac3168126dade493fbf.
**Método:** leitura de árvore e arquivos; nenhuma alteração, execução de workflow, teste, build ou deploy.

### 1. Evidência recuperada

O repositório contém documentação organizada em architecture, audit, decisions, governance, inventory, operations e schemas, além de um único arquivo de teste. Não há diretório src, backend, serviço de autenticação, banco, fila, worker, dispatcher ou runtime executável na árvore consultada. O diretório schemas contém apenas README.md, sem schema canônico ratificado.

Arquivos relevantes lidos:

- README.md — declara o AIO Hub como command center e o Central Orchestrator como autoridade única de orquestração.
- docs/architecture/coordination-and-dispatch.md — arquitetura lógica PRELIMINARY / DRAFT / NOT RATIFIED; descreve Coordination Authority, reservation/fencing, outbox, dispatcher e destination adapter.
- docs/decisions/ADR-001-coordination-reservation-fencing.md — DRAFT, CTO review required, não ratificado; propõe autoridade transacional durável, outbox e fencing monotônico.
- docs/architecture/DIGITAL-ENGINEERING-01-transaction-and-test-design.md — desenho documental de transações e oráculos de teste, não implementado.
- docs/audit/AUD9-01-completion-evidence-matrix.md — AUD9-01 OPEN/BLOCKER; sem engine concreto, mecanismo implementado ou testes reproduzíveis.
- docs/inventory/technical-inventory-001.md — classifica o repositório como GREENFIELD DOCUMENTARY BASELINE e declara não verificados backend, auth, persistence, queue, worker, dispatcher, reservation authority, fencing e runtime.
- docs/audit/DIGITAL-CTO-01-acceptance-criteria.md — critérios de aceite aprovados pelo CEO, mas gates técnicos abertos.
- schemas/README.md — declara que schemas só podem ser normativos após governança explícita; não há schema ratificado na pasta.
Links de leitura:

- https://github.com/wfjajara/aio-hub
- https://github.com/wfjajara/aio-hub/blob/main/docs/inventory/technical-inventory-001.md
- https://github.com/wfjajara/aio-hub/blob/main/docs/architecture/coordination-and-dispatch.md
- https://github.com/wfjajara/aio-hub/blob/main/docs/decisions/ADR-001-coordination-reservation-fencing.md
- https://github.com/wfjajara/aio-hub/blob/main/docs/audit/AUD9-01-completion-evidence-matrix.md
- https://github.com/wfjajara/aio-hub/blob/main/schemas/README.md
### 2. Conflitos com a direção atual

1. O README ainda declara o Central Orchestrator como autoridade única de orquestração. A decisão mais recente separa coordenação institucional do AIO Hub e orquestração operacional delegada ao Paperclip.
1. A arquitetura de coordenação/dispatch descreve componentes próprios de workflow e execução que poderiam duplicar scheduling, queue, worker lifecycle e dispatch do Paperclip.
1. O ADR-001 propõe uma autoridade transacional própria para reservas/fencing, mas não foi ratificado e não há implementação. Não deve ser tratado como obrigação de construir um segundo motor completo.
1. O inventário do repositório confirma ausência de runtime e testes técnicos; os documentos não são prova de que os mecanismos estejam implementados.
1. O repositório institucional wfjajara/aio-digital-office, separado deste repositório, mantém README inicial que ainda classifica AIO Hub como M01. Ambos os READMEs são declarações históricas em conflito com a direção transversal aprovada.
### 3. Reenquadramento recomendado

- **Paperclip:** motor operacional atual selecionado para scheduling, filas, atribuição, dependências, handoffs, workflows e runs delegados.
- **AIO Hub:** autoridade institucional transversal para inteligência organizacional, comando, controle e coordenação; não é um segundo workflow engine.
- **Compatibility & Adapter Layer:** fronteira neutra AIO para contratos, identidade/contexto, tradução, normalização, correlação e evidência.
- **AIO Security/Effect Boundary:** PDP/PEP, aprovação, revogação, idempotência, fencing e readback devem ser garantidos no ponto de efeito por mecanismos independentes do agente e do motor.
- **AUD9-01:** reavaliar a necessidade e o escopo dos drafts de reservation/fencing frente às capacidades reais do Paperclip e aos destinos. Preservar somente controles mínimos necessários; não construir novamente scheduler, queue ou dispatcher se forem responsabilidades já delegadas.
- **AUD9-02:** continua independente; cada destino/operação precisa de contrato concreto de idempotência, efeito, visibilidade e readback. Sem isso, operação externa fica manual ou bloqueada.
### 4. Repositórios encontrados — limite da inspeção

A busca read-only de repositórios instalados encontrou:

- wfjajara/aio-hub — documentação de arquitetura e auditoria; greenfield conforme inventário.
- wfjajara/aio-digital-office — README inicial, sem código na árvore consultada.
- wfjajara/aiomoney — README de 10 bytes, sem implementação na árvore consultada.
- wfjajara/aio-prop-control-plane-dev — repositório distinto do Prop Control Plane; não é evidência de implementação do AIO Hub.
Não foram localizados repositórios individuais para M02–M14 nesta busca. Isso significa apenas que não apareceram na lista consultada; não prova inexistência de outros repositórios ou fontes fora da instalação GitHub conectada. O índice de code search não estava habilitado nos repositórios consultados.

### 5. Resultado e lacunas

- AIO Hub tem uma base documental significativa e uma arquitetura técnica proposta, mas permanece sem runtime comprovado no repositório.
- Não existe prova de que o Paperclip já esteja integrado ao AIO.
- Não existe prova de que o Paperclip satisfaça monotonic fencing, no-token-resurrection, dispatch-boundary enforcement e destination-side guarantees de AUD9-01/02.
- A seleção do Paperclip permanece APPROVED; a arquitetura de compatibilidade e os gates de segurança continuam DOCUMENTED / OPEN.
- Nenhum arquivo GitHub foi modificado. Não foram executados testes, workflows ou chamadas a serviços externos.
**Próxima ação:** produzir o crosswalk final entre as responsabilidades dos drafts AIO Hub (AUD9-01), capacidades do Paperclip e controles que precisam permanecer na fronteira AIO; classificar cada componente como KEEP-AIO, DELEGATE-PAPERCLIP, ADAPTER-BOUNDARY, DESTINATION-REQUIRED ou RETIRE-FROM-TARGET-DESIGN (sem apagar arquivos históricos).

**Critério de conclusão:** nenhum workflow engine paralelo; responsabilidades institucionais AIO preservadas; controles de efeito com autoridade/SoR claros; Paperclip comparado por evidência; AUD9-01/02 permanecem abertos até suas provas próprias.

**Estados:** APPROVED — seleção do Paperclip e direção transversal; DOCUMENTED — leitura read-only e reenquadramento; IMPLEMENTED — nenhuma alteração; TESTED — não executado; VERIFIED — readback das fontes e adendo, não verificação técnica; SYNCED — não realizado.

## ADENDO 029 — Confirmação da independência estrutural dos módulos AIO — 2026-11-23

Por decisão do CEO, nenhum dos 14 módulos AIO deve ser convertido em estrutura proprietária do Paperclip. AIO-M01–M14 permanecem domínios institucionais AIO; empresas, agentes, projetos, issues, tarefas, goals, workflows, approvals e IDs internos do Paperclip são objetos operacionais/projeções, não identidade canônica AIO.

O mapeamento Paperclip↔AIO será feito somente por contratos neutros e pelo adaptador. Agentes Paperclip não substituem M03; tarefas/issues não substituem SoRs dos módulos; hierarquia organizacional Paperclip não redefine departamentos, módulos ou autoridade AIO.

**Critério OEI-01:** demonstrar por inventário estático e crosswalk por módulo que nenhum M01–M14 depende diretamente da hierarquia, schema, API, ID ou estado proprietário do Paperclip. Ausência de código no repositório institucional não é prova de conformidade de módulos que possam existir em outros repositórios.

**Estado:** regra DOCUMENTED; dependências por módulo NÃO VERIFICADAS; nenhum módulo foi convertido ou integrado; TESTED não executado.

## ADENDO 030 — Crosswalk do legado AIO Hub × Paperclip concluído documentalmente — 2026-11-23

O crosswalk dos componentes históricos do AIO Hub foi documentado em AIO_HUB_INTEGRATION_CONTRACTS_v3.0, distinguindo KEEP-AIO, DELEGATE-PAPERCLIP, ADAPTER-BOUNDARY, DESTINATION-REQUIRED e RETIRE-FROM-TARGET-DESIGN.

**Resultado arquitetural:**

- AIO Hub conserva autoridade institucional, políticas, contratos, IDs lógicos, aprovação, ownership dos dados e evidência.
- Paperclip recebe a orquestração operacional delegada: scheduling, queue, task assignment, dependências, handoffs e lifecycle de execução.
- O adaptador AIO é a única fronteira que conhece interfaces proprietárias do motor.
- PDP/PEP, aprovação e revogação permanecem sob autoridade AIO e precisam ser aplicados no ponto de efeito.
- Fencing, idempotência e readback devem ser garantidos pelo motor/destino ou por mecanismo mínimo na fronteira; não se presume equivalência.
- Não reconstruir um scheduler, queue, worker manager ou dispatcher universal em paralelo ao Paperclip.
- Nenhum dos 14 módulos pode ser convertido em estrutura proprietária Paperclip.
**Atualização de etapa:** o crosswalk documental foi produzido. A avaliação técnica de OEI-01 permanece NÃO DEMONSTRADA, pois a inspeção da instalação GitHub conectada não encontrou repositórios de implementação para os módulos nem código nos repositórios institucionais/AIO Hub consultados. OEI-06 permanece PARCIAL pelas lacunas de identidade, grants, isolamento, SoD, secrets, revogação, enforcement e audit. AUD9-01/02 permanecem OPEN.

**Próxima ação:** consolidar a matriz entidade×owner×SoR físico e a matriz de permissões/efeitos por adapter e runtime, identificando quais controles são fornecidos pelo Paperclip, quais são do AIO e quais dependem do destino.

**Estados:** APPROVED — seleção Paperclip e arquitetura transversal; DOCUMENTED — crosswalk e critérios; IMPLEMENTED — não; TESTED — não; VERIFIED — readback documental; SYNCED — não.

## ADENDO 031 — OEI-01 / OEI-06 — Matrizes complementares consolidadas — 2026-11-23

**Referência canônica:** AIO_HUB_INTEGRATION_CONTRACTS_v3.0.

Foram consolidadas duas matrizes complementares:

1. **Propriedade e responsabilidade dos dados:** entidade/classe, owner institucional, custodiante/operador lógico, SoR físico atual, papel permitido ao Paperclip e evidência/lacuna.
1. **Permissões, autoridade e efeitos:** ação, autoridade decisória, enforcement no ponto de efeito, papel permitido ao Paperclip e critério/evidência de aceite.
Também foram convertidas cinco proteções em critérios verificáveis: identidade/isolamento; menor privilégio/SoD; aprovação vinculada ao efeito; segredos/revogação; enforcement/auditoria/readback.

**Conclusões:**

- Ownership lógico proposto não equivale a SoR físico comprovado. IdP, Tenant/Membership, Grant/Entitlement, Approval Registry, Audit Store, Secrets Manager, Billing/Accounting e vários destinos permanecem UNKNOWN quando a instância real não foi demonstrada.
- Paperclip é SoR apenas dos próprios objetos e estados operacionais internos; não é SoR global AIO nem owner dos dados de negócio dos módulos.
- Adaptador AIO valida e traduz contratos, mas não substitui o PEP do destino. APIs diretas, adapters alternativos, MCP externo, credenciais locais e configurações manuais precisam ser cobertos.
- OEI-01 permanece NOT DEMONSTRATED até inventário estático dos repositórios/código dos módulos e prova de ausência de dependência proprietária.
- OEI-06 permanece PARTIAL / NOT VERIFIED; critérios estão definidos, mas configuração real e testes negativos não foram comprovados.
- Nenhum dos 14 módulos pode ser convertido em estrutura proprietária Paperclip. A reconciliação M01 permanece separada e não foi resolvida por este adendo.
- Paperclip permanece APROVADO como motor operacional atual por decisão do CEO; isso não equivale a homologação técnica nem autoriza instalação, integração, grants, testes dinâmicos ou ativação.
**Estados:** APPROVED — escopo documental autorizado; DOCUMENTED — matrizes registradas; IMPLEMENTED — apenas atualização documental; TESTED — não; VERIFIED — readback textual a confirmar; SYNCED — não. Nenhum gate técnico foi fechado.

## ADENDO 032 — Matriz aprofundada de evidências por operação e destino — 2026-11-24

**Escopo:** aprofundamento documental aprovado pelo CEO; 18 operações críticas mapeadas contra os 14 módulos preservados, Paperclip, adaptador AIO e sistema de destino.

**Registro detalhado:** AIO_HUB_INTEGRATION_CONTRACTS_v3.0 — adendo “Matriz aprofundada de evidências por operação, motor, adaptador e destino — 2026-11-24”.

### Resultado consolidado

- 18 operações cobertas: leitura; escrita/alteração; tarefas; atribuição de agentes; API/ferramentas; MCP; segredos; aprovação; grants/revogação; efeitos financeiros; publicação/comunicação; deploy/configuração; exportação/migração; retry/cancelamento/retomada; administração; break-glass; gestão de agentes/runtimes/conexões; fechamento e aceite de resultados.
- Todos os 14 módulos foram relacionados às operações sem alterar seus nomes, IDs ou quantidade. M01 permanece em reconciliação específica; não houve renomeação, remoção, substituição ou absorção por inferência.
- Para cada operação foram separados: autoridade AIO, componente Paperclip documentado, responsabilidade proposta do adaptador, destino/PEP, autoridade de readback, evidência de feedback e critério de fechamento.
- Componentes Paperclip descritos na documentação v2026.1117.0 foram tratados como capacidades documentadas, não como configuração efetiva ou prova de enforcement.
- Adaptador AIO permanece contrato/desenho candidato; não foi declarada implementação.
- Destinos externos, SoRs físicos, owners/custodians e PEPs não identificados foram marcados UNKNOWN. Não foram inventados endpoints ou sistemas.
- Foram definidos níveis D0/D1/S1/T1/V1 para separar requisito documental, documentação versionada, inspeção estática, teste autorizado e verificação independente.
- OEI-01/02/03/04/05/06/07 avançam documentalmente; nenhum gate foi declarado tecnicamente fechado. OEI-01 e OEI-06 continuam NOT DEMONSTRATED/PARTIAL; AUD9-01 e AUD9-02 continuam P0 OPEN.
### Limites e estado

Nenhuma instalação, integração, credencial, grant, configuração, execução de agente, teste dinâmico, efeito externo, migração ou deployment foi realizado.

**APPROVED:** escopo documental da matriz.
**DOCUMENTED:** adendo 032 e matriz detalhada na página de contratos.
**IMPLEMENTED:** somente atualização documental.
**TESTED:** não executado.
**VERIFIED:** readback pendente nesta etapa.
**SYNCED:** não realizado.

**Próxima ação:** inventariar destinos concretos e vincular cada operação a componente/rota/arquivo/versão, owner, SoR, PEP e readback autoritativo; manter UNKNOWN onde a evidência não existir.

## ADENDO 033 — Descoberta documental de destinos e componentes citados — 2026-11-24

**Escopo:** descoberta read-only em documentos AIO existentes e fontes oficiais Paperclip, executada após aprovação explícita do CEO. Esta etapa não altera a decisão anterior de escopo zero: nenhum destination_id + operation_type foi selecionado.

### Resultado

- Destination Registry permanece com 0 destinos selecionados/confirmados e 0 DestinationContracts concretos.
- Foram catalogadas referências documentais: Paperclip (motor interno escolhido), GitHub (source/version control), Base44 (protótipo), Vercel (hosting/deployment control plane), Notion (repositório documental), Box/Dropbox (arquivo de documentos) e exemplos MCP genéricos Postgres/vector index/GitHub issues. Nenhuma referência foi promovida a destino AIO Hub.
- O código oficial Paperclip em tag v2026.1117.0, server/src/app.ts, foi usado para identificar route families sob /api: companies, agents, issues, approvals, secrets, routines, costs, activity, environments, execution workspaces, email/chat channels, tool access e MCP gateway.
- O inventário OP-01..OP-18 foi relacionado a componentes Paperclip, destinos conhecidos/UNKNOWN, owner, SoR, PEP e feedback/readback. Componentes internos não foram confundidos com enforcement do destino externo.
- Base44 permanece protótipo com public_without_login, 13 rotas requires_auth=false, MFA off e 91 conectores catalogados/0 conectados no checkpoint. Vercel aio-hub permanece live=false e deployment READY com target null no checkpoint. GitHub mantém papel de source/version control e PR/CI histórico; PR #7 não comprova Dropbox live. Notion é SoR documental somente para páginas nele registradas. Box/Dropbox são referências de arquivo, não destinos AIO Hub automaticamente.
- Owner técnico, owner de negócio, SoR físico, PEP downstream, identidade de serviço e readback autoritativo continuam UNKNOWN ou NOT APPOINTED quando não comprovados.
- API docs de Agents/Issues consultadas indicam v2026.1106.0, anterior à baseline de código v2026.1117.0; a discrepância foi preservada, sem atribuir falsamente essas páginas à release mais recente.
- AIO adapter permanece documental/não implementado. Paperclip continua motor escolhido, mas não autoridade institucional nem SoR global de negócio.
### Disposição

Nenhuma instalação, integração, credencial, grant, configuração, execução de agente, teste dinâmico, efeito externo, migração ou deployment foi realizado. Nenhum gate técnico foi fechado nesta etapa. A descoberta documental está registrada no Destination Registry ADENDO 13 e resumida em AIO Hub Integration Contracts v3.0.

**Estados:** APPROVED — escopo de descoberta documental; DOCUMENTED — adendo 033; IMPLEMENTED — somente atualização documental; TESTED — não executado; VERIFIED — readback pendente; SYNCED — não realizado.

**Próxima ação documental:** reconciliar owners e SoRs por domínio com os registros canônicos já existentes, sem selecionar destinos ou abrir integrações.

## Readback — ADENDO 033 — 2026-11-24

Fetch pós-gravação confirmou o ADENDO 033, a contagem de zero destinos selecionados, o catálogo de referências, o mapeamento OP-01..OP-18 e os limites de não execução. **VERIFIED:** readback textual confirmado. Não certifica comportamento em runtime nem integridade nativa/criptográfica do Notion. **TESTED:** não executado. **SYNCED:** não realizado.

## ADENDO 034 — Reconciliação de autoridade, ownership e SoR por operação — 2026-11-24

O ADENDO 15 do Destination Contract Registry v0.1 vincula as 18 operações aos registros de autoridade, papéis funcionais de domínio, SoR lógico, estado da instância, PEP e readback.

- 18/18 operações reconciliadas no plano documental.
- ERDP-CD-02 Alternativa A e as decisões CEO SOR-01..17 foram respeitadas em seus escopos exatos.
- CEO-01 e BOC-01/02 não foram ampliados; CEO-02 permanece RETURN_FOR_REVISION.
- Nenhum Domain Owner, System Owner, Records Custodian, Technical Operator, Independent Security Reviewer, QA Reviewer ou Integrity Verifier foi nomeado/aceitou mandato nesta etapa.
- Nenhum SoR externo, provider, tenant/instância, PEP ou readback remoto foi confirmado por inferência.
- Destinos selecionados e DestinationContracts concretos permanecem 0; AUD9-02 OPEN/P0; AUD9-01 não fechado.
- Nenhuma integração, grant, acesso live, teste, execução, migração ou efeito externo foi realizado.
**Estados:** APPROVED — escopo documental; DOCUMENTED — adendo 034; IMPLEMENTED — somente atualização documental; TESTED — não executado; VERIFIED — readback pendente; SYNCED — não realizado.

## Readback — ADENDO 034 — 2026-11-24

Fetch confirmou o ADENDO 034, 18/18 operações reconciliadas, ausência de nomeações e SoRs externos confirmados e preservação dos gates AUD9-01/02. **VERIFIED:** readback textual confirmado; não representa validação independente ou técnica.

## ADENDO 035 — Matriz aprofundada de fechamento dos gates G01 e G12 — 2026-11-24

**Origem:** continuidade da solicitação do CEO para aprofundar os gates G01 e G12, sem reconstruir a matriz G01–G12 e sem iniciar criação ou configuração de agentes.

**Base canônica:** ADENDOS 003, 019–034 deste REL-001; AIO_HUB_INTEGRATION_CONTRACTS_v3.0; AIO_HUB_MASTER_ARCHITECTURE_v3.0; AIO_HUB_GOVERNANCE_SECURITY_v3.0; decisões e avaliação AIOX de 2026-11-08.

**Modo:** documental, read-only quanto a sistemas e repositórios; atualização append-only deste registro. Nenhuma instalação, configuração, integração, credencial, grant, criação de agente, execução de agente, teste dinâmico, scan, migração, deployment ou ativação foi realizada.

### 1. Correção de nomenclatura e precedência dos gates

As fontes históricas contêm mais de uma numeração para os gates. Uma tabela anterior ao ADENDO 003 usou G01 para identidade/deployment e G12 para Orca/AIOX. O ADENDO 003 declarou expressamente que os identificadores G01–G12 foram normalizados para a rodada de fechamento; nessa matriz, G01 passou a significar **Arquitetura e autoridade de controle** e G12 passou a significar **Compatibilidade AIO e decisão de adoção**. O ADENDO 019 preservou G12 como Compatibilidade e adoção.

Para esta matriz de fechamento, prevalece a numeração normalizada dos ADENDOS 003 e 019. As designações históricas anteriores permanecem preservadas como histórico, mas não serão misturadas com a definição atual. A referência antiga “G12 — Orca/AIOX” não constitui um gate atual independente nem prova de integração. AIOX é tratado abaixo como framework de engenharia separado do motor operacional Paperclip; Orca permanece referência histórica sem evidência autônoma suficiente recuperada nesta rodada.

### 2. G01 — Arquitetura e autoridade de controle

**Objetivo:** provar que a autoridade institucional, a coordenação global, os contratos, a propriedade dos dados e a evidência AIO permanecem no AIO, enquanto Paperclip executa somente orquestração operacional delegada, por uma fronteira de compatibilidade substituível, sem criar um segundo plano institucional de comando.

**Conclusão G01:** a definição arquitetural e o crosswalk documental foram substancialmente avançados e os limites institucionais estão claros. Contudo, G01 **não pode ser declarado fechado**: OEI-01 permanece NÃO DEMONSTRADO; contratos neutros ainda são candidatos; adaptador e conformidade por módulo não estão implementados/verificados; SoRs físicos/owners permanecem parcialmente UNKNOWN; mediação no ponto de efeito não foi testada.

**Estado de fechamento:** PARCIAL — DOCUMENTALMENTE AVANÇADO; NÃO FECHADO TECNICAMENTE.

**Critério objetivo para fechar a parte documental remanescente:** inventário estático completo por repositório/módulo e commit; contrato AIO neutro com estado de ratificação explícito; mapa entidade/operação → owner/SoR → adaptador → motor → destino/PEP/readback, marcando UNKNOWN sem inferência. A homologação técnica continua gate separado e requer autorização específica.

### 3. G12 — Compatibilidade AIO e decisão de adoção

**Objetivo:** consolidar a compatibilidade do Paperclip com a arquitetura AIO e entregar uma decisão de adoção corretamente delimitada, separando seleção estratégica, elegibilidade técnica, homologação e ativação.

**Conclusão G12:** o crosswalk documental de compatibilidade foi ampliado, a direção OEI foi aprovada e a seleção estratégica do Paperclip como motor operacional atual já foi aprovada pelo CEO. AIOX possui decisão própria aprovada como framework de engenharia e não deve ser confundido com Paperclip. A antiga menção Orca/AIOX não tem evidência autônoma suficiente e fica preservada apenas como histórico.

G12, porém, **não está fechado para elegibilidade técnica nem adoção operacional**: G01–G11 não possuem fechamento técnico; OEI-01 continua não demonstrado; OEI-06 permanece parcial/não verificado; há 0 destinos selecionados e 0 DestinationContracts concretos; não há evidência de integração, isolamento, enforcement, restore ou testes dinâmicos.

**Estado de fechamento:** SELEÇÃO ESTRATÉGICA APPROVED; COMPATIBILIDADE DOCUMENTAL PARCIAL/AVANÇADA; ELEGIBILIDADE TÉCNICA BLOQUEADA; ATIVAÇÃO NÃO APROVADA / HOLD.

### 4. Dependências e sequência de fechamento

1. **G01 — completar evidência documental:** inventário estático dos repositórios e módulos acessíveis; confirmar dependências proprietárias; manter contrato neutro e fronteira do adaptador com status de ratificação explícito; preservar UNKNOWN para SoRs/owners não comprovados.
1. **G01 — eventual homologação técnica:** somente em fase separada, mediante autorização específica, com versão/commit, ambiente, critérios, testes negativos e evidências reproduzíveis.
1. **G12 — consolidar compatibilidade:** manter o crosswalk de 14 módulos e 18 operações como baseline documental; não converter cobertura documental em integração.
1. **G12 — decisão de adoção:** seleção Paperclip já APPROVED; eventual ativação depende de evidência suficiente nos gates e nova autorização expressa do CEO para a fase técnica/operacional.
1. **AIOX:** manter como framework de engenharia aprovado estrategicamente, com avaliação técnica/versão e adoção concreta em trilha própria; não misturar seu gate com o motor operacional.
1. **Orca:** manter fora da decisão atual até recuperação de fonte primária e escopo inequívoco.
### 5. Estados executivos desta atualização

- **APPROVED:** continuidade e aprofundamento documental de G01/G12 dentro da auditoria REL-001; direção arquitetural transversal/OEI e seleção estratégica Paperclip já aprovadas em decisões anteriores.
- **DOCUMENTED:** esta matriz aprofundada G01/G12 foi acrescentada append-only ao REL-001.
- **IMPLEMENTED:** somente atualização documental. Nenhum agente foi criado, nomeado ou configurado; nenhum runtime ou sistema foi alterado.
- **TESTED:** nenhum teste técnico/dinâmico foi executado.
- **VERIFIED:** depende de readback deste ADENDO 035; não representa homologação técnica.
- **SYNCED:** nenhuma sincronização externa realizada.
- **G01:** PARCIAL — documentalmente avançado; não fechado tecnicamente.
- **G12:** seleção estratégica Paperclip APPROVED; compatibilidade documental parcial/avançada; elegibilidade técnica bloqueada; ativação em HOLD.
- **AUD9-01 / AUD9-02:** permanecem OPEN; não foram fechados por esta matriz.
**Responsável:** agente documental/arquitetural para reconciliação e registro; CEO para decisões reservadas; owners técnicos/Security/QA não designados.

**Critério de conclusão desta etapa:** matriz G01/G12 com critérios individualizados, evidência específica, resultado, lacunas, precedência de nomenclatura e próximos requisitos de fechamento, preservando os limites documentais e as decisões já aprovadas.

## ADENDO 036 — Errata de data do ADENDO 035 — 2026-11-23

A data de referência do ADENDO 035 deve ser lida como **2026-11-23, horário local de referência da sessão (UTC−04:00)**. O cabeçalho “2026-11-24” decorreu da leitura do timestamp UTC do Notion após a meia-noite, não da data local da sessão. Esta errata corrige somente a data de referência; não altera o conteúdo, as evidências, os resultados ou os estados do ADENDO 035.

**Estados:** DOCUMENTED — errata append-only; VERIFIED — readback pendente; nenhum teste técnico ou alteração operacional.

**Readback da errata ADENDO 036 — 2026-11-23:** fetch pós-gravação confirmou a seção, a data local corrigida e a limitação de escopo. **VERIFIED:** readback textual confirmado. **TESTED:** não executado. **SYNCED:** não realizado.

## ADENDO 037 — Inclusão do Orca ADE no universo de candidatos OEI — 2026-11-23

**Origem:** declaração expressa do CEO de que o AIO Digital Office deve poder utilizar Paperclip ou Orca Dev (identificado documentalmente como Orca Agent Development Environment, orca.dev), preservando liberdade de escolha e substituição.

### 1. Identidade e desambiguação

O candidato avaliado é **Orca — Agent Development Environment, produto documentado em ****orca.dev**. Não confundir com outros projetos/repositórios que também usam o nome Orca, inclusive orca-cli/orca, um projeto Go distinto encontrado na pesquisa pública.

### 2. Evidência documental inicial

- Orca ADE: IDE/ADE para executar múltiplos agentes de programação em worktrees Git separados, terminais, browser, diff review, hosts locais/SSH/remotos e CLI.
- Orca Orchestration: Runs, Tasks, Dispatches, workers supervisionados, mensagens e decision gates; a documentação atual marca a camada como Experimental e informa limitações temporárias do painel/switch, exigindo runtime ativo para a CLI.
- Segurança: a documentação de agentes descreve flags de bypass de permissões/aprovações em lançamentos padrão para diversos CLIs, com opção de modo Manual; este comportamento é um risco P0 para qualquer perfil AIO e requer validação por versão.
- Remote Orca Servers: Beta, com tokens revogáveis por cliente e recomendação de rede privada; não expor diretamente a porta à internet.
- Privacidade: telemetria opcional pode ser desativada, mas contas, recursos remotos, integrações e provedores de IA têm fluxos separados.
- Licença/custo: o produto é anunciado como open source MIT e gratuito; isso não torna gratuitos os modelos/provedores, assinaturas, VMs, hosts, redes ou serviços externos utilizados.
### 3. Comparação funcional preliminar

### 4. Disposição arquitetural

O requisito multi-engine é coerente com Universal Tool Freedom e OEI já aprovados. Paperclip permanece a seleção estratégica atual; Orca passa a ser candidato formal, sem substituí-lo. O AIO deve suportar seleção por workflow/Run e combinação subordinada quando demonstrada, mas com uma única autoridade de scheduling/dispatch por Run. AIOX permanece framework de engenharia separado.

### 5. Findings e bloqueios iniciais

- ORC-01 — Experimental orchestration: impede assumir Orca como substituto homologado do Paperclip.
- ORC-02 — Permission-bypass defaults: risco P0 documental; modo Manual e ausência de flags de bypass devem ser condição de elegibilidade.
- ORC-03 — Remote Server Beta: não elegível para dependência operacional sem revisão e teste de segurança/continuidade.
- ORC-04 — Worktree ≠ sandbox: isolamento Git não prova isolamento de host, filesystem, processos, rede ou credenciais.
- ORC-05 — Adapter/API/state contract: interface estável, API programática, export/import, readback, IDs e ownership de estados precisam de inspeção documental específica.
- ORC-06 — Data flows: separar telemetria de produto, contas, relay, connectors, plugins, cloud VMs e provedores de IA.
- ORC-07 — TCO: licença do app não equivale a custo operacional zero; contabilizar provider/model, host, VM, storage, network e manutenção.
### 6. Próxima etapa

A auditoria documental de Orca deve produzir um pacote de evidências comparável à REL-001: versão/release, repositório e licença, arquitetura, interfaces/CLI/API/MCP, estado e persistência, permissões e segurança, isolamento, dados/segredos/telemetria, local/remote, backup/restore, portabilidade, custos e compatibilidade com OEI. Em seguida, atualizar G01/G12 e OEI-01..12 sem promover documentação a teste técnico.

**Limites:** nenhuma instalação, conta, pairing, integração, credencial, grant, execução, teste dinâmico, deploy, produção ou gasto. Nenhum agente criado, nomeado ou configurado.

**Estados:** APPROVED — inclusão de Orca como candidato e requisito de arquitetura multi-engine para avaliação; DOCUMENTED — este adendo; IMPLEMENTED — somente registro documental; TESTED — não executado; VERIFIED — readback após gravação; SYNCED — não realizado.

### 7. Fontes primárias consultadas

- Orca — What is Orca?: https://orca.dev/docs
- Orca — Orchestration (Experimental): https://orca.dev/docs/cli/orchestration
- Orca — Supported agents / permission defaults: https://orca.dev/docs/agents/supported
- Orca — Privacy & Telemetry: https://orca.dev/docs/telemetry
- Orca — Bot security: https://orca.dev/docs/bots/security
- Orca — Remote Orca Servers (Beta): https://orca.dev/docs/remote-servers
- Orca — Ways to run: https://orca.dev/docs/ways-to-run
- Paperclip — Architecture: https://github.com/paperclipai/paperclip/blob/master/docs/start/architecture.md
- Paperclip — What is Paperclip?: https://github.com/paperclipai/paperclip/blob/master/docs/start/what-is-paperclip.md
**Readback — ADENDO 037:** fetch pós-gravação confirmou identidade Orca ADE, distinção do projeto homônimo orca-cli/orca, comparação preliminar, findings ORC-01..07, limites e fontes primárias. **VERIFIED:** presença e conteúdo textual confirmados; sem auditoria técnica ou teste dinâmico.

### 8. Complemento de evidência — repositório oficial e licença

A pesquisa complementar identificou o repositório oficial do produto em https://github.com/stablyai/orca, vinculado a orca.dev. O README declara licença MIT e distribuição gratuita/open source. Isso confirma a identidade do projeto e a declaração pública de licença, mas a adoção comercial concreta ainda exige fixar release/commit e verificar o texto LICENSE, dependências e componentes auxiliares da versão escolhida.

A documentação oficial descreve worktrees Git separados por tarefa e agentes iniciados em terminais/CLIs. **Interpretação de risco:** worktree isola checkout/branch, mas não é evidência suficiente de sandbox de sistema operacional; não comprova isolamento de processos, host, filesystem fora do checkout, rede, credenciais ou ferramentas.

Fontes:

- Repositório oficial e licença: https://github.com/stablyai/orca
- README oficial: https://github.com/stablyai/orca/blob/main/README.md
- Worktrees e primeiro fluxo: https://orca.dev/docs/first-session
- Permissões dos agentes: https://orca.dev/docs/agents/supported
**Readback do complemento:** a gravação deve ser confirmada por fetch posterior; não altera o estado de seleção/homologação.

**Readback pós-gravação do complemento de evidência:** fetch confirmou a identificação do repositório stablyai/orca, a declaração pública de licença MIT, a distinção entre worktree e sandbox de host e as quatro fontes oficiais. **VERIFIED:** readback textual confirmado; release/commit e dependências ainda não auditados.

## ADENDO 038 — Impacto do princípio UTI sobre G01, G12 e OEI — 2026-11-23

**Decisão de origem:** CEO aprovou Universal Technology Independence (UTI) como princípio arquitetural transversal. UTI amplia Universal Tool Freedom; OEI permanece sua especialização para motores de orquestração. A decisão foi registrada também na Master Architecture v3.0 (ADENDO 009) e no OEI Contract Pack (adendo UTI).

### Impacto em G01 — Arquitetura e autoridade de controle

UTI reforça os critérios arquiteturais de G01:

- AIO Digital Office/AIO Hub preservam identidade, autoridade institucional, contratos canônicos e políticas.
- AIOX, Paperclip, Orca e demais tecnologias são componentes substituíveis, não autoridades institucionais.
- Contratos, IDs lógicos, ownership e SoRs não podem depender exclusivamente de schemas/SDKs/IDs proprietários.
- M08 mantém catálogo, perfis, compatibilidade e adaptadores; owners de domínio mantêm SoRs e critérios de aceite.
- A arquitetura deve identificar dependências, portabilidade, ExitPlan e custos de saída.
**Estado G01:** o princípio está aprovado e documentado; não demonstra que a implementação atual esteja desacoplada, nem fecha G01. Evidência de código, adaptadores, contratos ratificados e enforcement permanece necessária.

### Impacto em G12 — Compatibilidade AIO e decisão de adoção

UTI torna obrigatória a avaliação de substituibilidade antes de homologar qualquer tecnologia relevante:

- Compatibilidade com contratos AIO e módulos afetados.
- Exportação de dados, configurações, históricos e relações.
- Mapeamento de IDs externos para identidades lógicas AIO.
- Segurança, isolamento, permissões, revogação e auditoria preservados.
- Custos, quotas, dependências pagas e custo/complexidade de saída.
- Plano de migração, reconciliação, rollback e critérios de desativação.
- Evidência de conformidade e testes autorizados para fluxos críticos.
**Estado G12:** UTI fornece requisito de aceite, não aprovação de fornecedor nem homologação. Paperclip, Orca e AIOX permanecem sujeitos às avaliações específicas; nenhuma compatibilidade ou migração é declarada comprovada por este adendo.

### Relação com OEI-01 a OEI-12

UTI é o princípio superior. OEI-01..12 permanecem o conjunto de gates especializados para independência dos motores de orquestração. Os gates OEI não são fechados automaticamente pela aprovação do UTI. Devem refletir os requisitos universais quando aplicáveis, sem perder seus critérios engine-specific.

- OEI-01 — neutralidade arquitetural e ausência de dependência proprietária nos módulos.
- OEI-02 — contratos canônicos/versionados e envelopes independentes.
- OEI-03 — adaptadores substituíveis e separação de SDK/API.
- OEI-04 — portabilidade, exportação, integridade, IDs e relações.
- OEI-05 — continuidade, cutover, rollback e recuperação.
- OEI-06 — segurança preservada na troca: identidade, isolamento, privilégio, SoD, aprovação, segredos e revogação.
- OEI-07 — comparação neutra de capacidades e perfis de provedores.
- OEI-08..12 — permanecem OPEN conforme matriz vigente; cobrem as demais condições de operação, evidência, confiabilidade, custo/observabilidade e saída/compatibilidade conforme seus critérios canônicos. Não reclassificar ou fechar sem evidência específica.
### Limites e estado

- UTI: APPROVED.
- Este impacto em G01/G12/OEI: DOCUMENTED.
- IMPLEMENTED: somente registro documental.
- TESTED: não executado.
- VERIFIED: readback pendente.
- SYNCED: não realizado.
- Nenhum gate é fechado; nenhum fornecedor é homologado; nenhuma ferramenta é instalada/configurada/integrada; nenhum agente é criado; nenhum grant, gasto, migração ou deploy é autorizado por este adendo.
## ADENDO — Atualização de status após escolha oficial do Paperclip — 2026-11-24

**Origem:** declaração expressa do CEO nesta conversa confirmando Paperclip como plataforma oficialmente escolhida. Este adendo atualiza a interpretação executiva da auditoria REL-001 sem apagar suas conclusões, riscos ou evidências históricas.

### Decisão de seleção

Paperclip deixa de ser candidato: está **OFICIALMENTE ESCOLHIDO / SELEÇÃO APROVADA** como plataforma de control plane operacional de equipes de agentes do AIO Digital Office.

### Disposição arquitetural

- Posição: L3 — Componentes estratégicos, com catálogo e governança tecnológica pelo M08.
- Uso principal: M03 — Agent Ecosystem e M04 — Digital Ops; apoio a M09/M10 sem substituir seus SoRs.
- Papel: materializar a função lógica Orquestrador Central para scheduling, dispatch, tarefas, atribuições, dependências e acompanhamento operacional das Runs sob sua autoridade.
- AIO Hub continua institucional e fora da execução operacional.
- Paperclip substitui a antiga plataforma/função de controle operacional atribuída ao legado IoHub, não a capacidade institucional do AIO Hub.
- AIOX e Orca Dev mantêm seus papéis especializados e não disputam a autoridade de scheduling/dispatch da mesma Run.
### O que a decisão não fecha

A seleção oficial não encerra a auditoria REL-001 nem comprova:

- versão/tag/commit final homologado;
- revisão de advisories e postura de patch;
- segurança, permissões, isolamento, segredos ou enforcement;
- compatibilidade com contratos AIO e OEI/UTI;
- exportação, portabilidade, reconciliação, rollback ou plano de saída testados;
- custos totais, quotas e dependências externas;
- instalação, configuração, grants, integração, execução de agentes ou operação em produção.
Esses itens permanecem OPEN/NOT VERIFIED até evidência específica e autorização aplicável. A recomendação histórica de “manter em avaliação” é superada somente quanto à decisão de seleção; os achados técnicos e riscos permanecem válidos para a homologação.

### Estados

- **APPROVED:** seleção oficial e posição funcional do Paperclip.
- **DOCUMENTED:** atualização da interpretação executiva desta auditoria.
- **IMPLEMENTED:** somente documentação.
- **TESTED:** não executado.
- **VERIFIED:** readback textual após gravação.
- **SYNCED:** não realizado.
**Próxima ação:** continuar auditoria documental/técnica estática e mapear contratos, interfaces, requisitos OEI/UTI, evidências e gates de homologação, sem instalar, integrar, configurar ou ativar.

## ADENDO — Critério de reavaliação da composição tecnológica após início do uso real — 2026-11-24

**Contexto:** o CEO esclareceu que ainda não utilizou Paperclip, AIOX e Orca Dev na rotina operacional. A seleção oficial dessas ferramentas foi motivada por aproveitar capacidades já existentes e evitar desenvolvimento do zero, mas a adequação, sobreposição e necessidade de manter todas ainda não foram comprovadas por experiência direta.

**Interpretação para REL-001:** a escolha oficial do Paperclip permanece válida. Entretanto, a auditoria e a arquitetura não devem transformar a seleção atual em dependência permanente ou pressupor que Paperclip, AIOX e Orca Dev serão todos necessários no modelo final.

**Hipóteses a validar após início do uso:**

1. As três ferramentas são complementares e necessárias.
1. Duas ferramentas cobrem o conjunto de capacidades.
1. Uma ferramenta cobre as capacidades inicialmente distribuídas entre as três.
1. É necessária substituição ou ampliação do conjunto.
Essas hipóteses são cenários de avaliação, não decisões nem resultados.

**Critérios de evidência:** cenários operacionais reais; cobertura funcional; qualidade e confiabilidade; gestão de agentes/tarefas/dependências/Runs; interoperabilidade; sobreposição e lacunas; usabilidade; segurança e auditabilidade; portabilidade; custos e limites; manutenção; impacto no fluxo de trabalho.

**Regra:** manter arquitetura centrada em capacidades e contratos, não em dependência rígida de fornecedores. Qualquer consolidação ou substituição que altere arquitetura, autoridade ou contratos requer decisão explícita do CEO e plano de transição aprovado. Nenhuma migração, desativação, integração ou implantação está autorizada por este adendo.

**Estados:** APPROVED — princípio de reavaliação progressiva; DOCUMENTED — adendo; IMPLEMENTED — somente documentação; TESTED — ainda não realizado; VERIFIED — readback textual; SYNCED — não realizado.

## O1-D — Atualização documental de evidências — 2026-11-24

O perfil aprofundado Paperclip foi acrescentado ao AIO-TOOL-CATALOG-001. Fontes oficiais consultadas: repositório paperclipai/paperclip e LICENSE (MIT), documentação docs.paperclip.ing, PRODUCT.md e CLI Overview.

Confirmações documentais: servidor Node.js + UI React; control plane para organizações/equipes de agentes; objetivos, agentes, tarefas hierárquicas, atribuições, blockers, approvals, budgets/costs, Runs, activity, API, CLI e adapters; deployment declarado em local, Docker e servidor. CLI diferencia setup local e operações control-plane autenticadas; execução do agente ocorre no runtime/adapters do servidor. Não foi fixada release/tag/commit nesta consulta.

A evidência reforça aderência funcional ao papel aprovado de control plane operacional, mas não comprova implantação, segurança efetiva, isolamento AIO, integração, SoR, DestinationContracts, policy enforcement AIO, idempotência/readback ponta a ponta, portabilidade testada ou custo total. Seleção oficial permanece inalterada; homologação e uso operacional não foram declarados.

**Estados:** DOCUMENTED; TESTED — não; VERIFIED — readback deste adendo; SYNCED — não.


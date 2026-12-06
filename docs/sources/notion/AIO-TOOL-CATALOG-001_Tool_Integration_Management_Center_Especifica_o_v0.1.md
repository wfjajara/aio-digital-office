# AIO-TOOL-CATALOG-001 — Tool & Integration Management Center — Especificação v0.1

**Identificador:** AIO-TOOL-CATALOG-001
**Versão:** 0.1
**Data:** 2026-10-30
**Projeto:** AIO Digital Office / AIO Hub
**Autoridade:** CEO
**Responsável arquitetural:** CTO
**Coordenação:** Orquestrador Central
**Estado:** ESPECIFICAÇÃO CONCEITUAL INICIAL — NÃO IMPLEMENTADA
**Princípio normativo:** AIO-ARCH-DEC-TOOL-FREEDOM-001 — Universal Tool Freedom

## 1. Objetivo

Definir o contrato lógico para um catálogo universal e neutro de ferramentas e integrações. O catálogo deve permitir ao CEO escolher qualquer ferramenta ou tecnologia, sem lista fechada, sem fornecedor obrigatório e sem transformar os exemplos atuais em limites arquiteturais.

O catálogo não é uma allowlist global. Registrar uma ferramenta não concede acesso, permissão, credencial, orçamento ou autorização para executá-la.

## 2. Princípios de projeto

1. Provider-neutral: capacidades são descritas sem depender do nome de um fornecedor.
1. Tool-agnostic: ferramentas existentes e futuras podem ser cadastradas.
1. Capability-first: agentes solicitam capacidades; o mecanismo de seleção resolve qual ferramenta pode atendê-las.
1. Adapter-based: detalhes específicos de cada fornecedor ficam isolados em adaptadores.
1. Least privilege: autorização por agente, projeto, dado, ação e destino.
1. Human/CEO control: decisões reservadas permanecem sob autoridade do CEO.
1. Portable by design: dados e configurações devem ser exportáveis sempre que possível.
1. Evidence-driven: nenhum status de conexão, teste ou execução sem evidência.
1. Fail-closed: falha de permissão, identidade, contrato ou evidência bloqueia a ação.
1. No silent fallback: trocar automaticamente de fornecedor só é permitido quando política e escopo autorizarem explicitamente e a troca não alterar materialmente risco, dados, custo ou resultado.
## 3. Entidades lógicas do catálogo

### 3.1 ToolRecord

Campos mínimos:

- tool_id: identificador interno estável.
- display_name: nome de apresentação.
- category: IA/modelo, desenvolvimento, repositório, documentação, automação, banco, infraestrutura, comunicação, analytics, teste ou outra categoria extensível.
- provider_name: fornecedor/autor, quando aplicável.
- product_name: produto/serviço.
- tool_type: SaaS, local, self-hosted, open source, comercial, próprio, offline ou híbrido.
- version: versão observada, se disponível.
- lifecycle_state: DISCOVERED, EVALUATING, APPROVED_FOR_TEST, TESTED, AVAILABLE, SUSPENDED, RETIRED.
- capabilities: referências a CapabilityContract.
- interfaces: API, CLI, MCP, SDK, UI, file import/export, protocol, local process ou interface customizada.
- deployment_scope: local, sandbox, development, staging, production, ou combinação.
- data_regions: regiões/localização dos dados quando conhecida.
- data_sensitivity_allowed: classes de dados explicitamente avaliadas.
- auth_methods: métodos de autenticação suportados, sem armazenar segredos.
- pricing_model: free, subscription, usage-based, license, self-hosted cost, unknown.
- cost_estimate / cost_observed: separados, com moeda, período e fonte.
- limits: rate limits, quotas, file sizes, context limits, concurrency e restrições conhecidas.
- owner_id: responsável interno.
- source_refs: documentação oficial e evidências.
- portability_notes: formatos e meios de exportação.
- exit_plan_ref: plano de saída/substituição quando crítico.
- risk_rating: avaliação com justificativa e data.
- last_tested_at / last_verified_at: timestamps independentes.
- evidence_refs: evidências vinculadas.
### 3.2 CapabilityContract

Descreve o que o agente precisa realizar, sem prescrever fornecedor.

- capability_id e nome.
- finalidade e descrição.
- inputs, outputs e schemas.
- classes de dados permitidas/proibidas.
- operações permitidas e efeitos possíveis.
- requisitos de confiabilidade, latência, disponibilidade e precisão.
- requisitos de auditoria, logging e readback.
- risco, criticidade e aprovações necessárias.
- critérios de aceite e testes positivos/negativos.
- compatibilidade e limitações conhecidas.
Exemplos abstratos: text_generation, document_search, file_conversion, code_repository_read, code_repository_write, browser_automation, database_read, database_write, workflow_trigger, image_generation, test_execution. Os exemplos não constituem lista fechada.

### 3.3 ToolAdapter

Isola implementação específica do fornecedor.

- adapter_id, tool_id, adapter_version.
- capability_ids implementadas.
- interface/contract version.
- authentication reference (referência segura, nunca o segredo).
- request/response mapping.
- timeout, retry policy e idempotency support.
- error mapping e outcome classification.
- rate-limit handling.
- telemetry/evidence hooks.
- health checks permitidos.
- test suite e compatibilidade.
- rollback/deactivation method.
- status e owner.
### 3.4 ToolAccessGrant

Registra permissão específica e limitada.

- grant_id.
- agent_id / human_actor_id.
- project_id.
- tool_id / adapter_id.
- capability_id.
- allowed_actions e denied_actions.
- data_scope e sensitivity.
- environment.
- validity window.
- approval_ref.
- credential_reference.
- limits (quota, spend ceiling, volume, frequency).
- revocation state e audit events.
Nenhum registro no catálogo concede grant implicitamente.

### 3.5 ToolExecutionEvidence

- execution_id, request_id, task_id.
- agente/ator e projeto.
- tool_id, adapter_id, versão.
- capability e operação.
- ambiente e horário.
- referência de permissão utilizada.
- resumo de entrada/saída sem expor segredos ou dados desnecessários.
- custo observado/estimado e fonte.
- status: SUCCEEDED, PARTIAL, BLOCKED, FAILED, OUTCOME_UNKNOWN, CONFLICTING_EVIDENCE.
- evidências, readback e limitações.
## 4. Arquitetura lógica

Fluxo proposto:

1. Agente solicita uma Capability, não uma ferramenta específica.
1. Policy & Permission Gate verifica ator, projeto, dados, operação, ambiente, risco e aprovação.
1. Tool Selector consulta Tool Catalog e compatibilidade.
1. CEO/CTO ou owner seleciona ferramenta quando a decisão exigir julgamento, risco ou custo reservado.
1. Adapter executa apenas a operação autorizada.
1. Execution Trace registra pedido, decisão, ferramenta, resultado e evidência.
1. Readback confirma o efeito no destino quando aplicável.
1. IO Coach Intelligent recebe métricas de custo, consumo, manutenção, qualidade e valor, sem assumir autoridade de execução.
1. Se houver falha ou resultado desconhecido, aplicar política de segurança e não repetir operação não idempotente automaticamente.
## 5. Seleção e substituição de ferramentas

Critérios de comparação:

- adequação à capacidade solicitada;
- qualidade e precisão;
- segurança, privacidade e residência dos dados;
- compatibilidade e interoperabilidade;
- custo total de propriedade;
- limites, disponibilidade e desempenho;
- portabilidade e exportação;
- lock-in e esforço de saída;
- manutenção e maturidade;
- evidências e histórico de falhas.
Uma ferramenta pode ser substituída quando:

- a capacidade contratada continuar atendida;
- os dados puderem ser exportados/migrados com integridade;
- permissões e credenciais forem revalidadas;
- os testes de contrato e regressão passarem;
- os custos e riscos forem reavaliados;
- o rollback estiver definido;
- as aprovações exigidas forem registradas.
Não realizar failover silencioso entre ferramentas se houver diferença de tratamento de dados, risco, custo, jurisdição, qualidade, retenção ou efeito externo.

## 6. Segurança e governança

- Segredos ficam em cofre/secret manager autorizado; o catálogo guarda apenas referências.
- Nunca expor credenciais no frontend, prompts públicos, logs ou documentos de evidência.
- Separar credenciais por ambiente, agente, projeto e finalidade.
- Exigir menor privilégio e expiração/revogação.
- Ferramentas externas não recebem dados sensíveis por padrão.
- Dados pessoais, estratégicos ou confidenciais exigem análise de destino, finalidade, retenção e base legal aplicável.
- Despesas, compras, upgrades, contratação e excedentes de orçamento exigem aprovação específica.
- Ações externas, mensagens em massa, movimentação financeira, deploy, migração e alterações críticas exigem gates próprios.
- Testes devem usar dados sintéticos e ambientes isolados quando possível.
- Auditoria de segurança e revisão independente precedem promoção de integrações críticas.
## 7. Estados e maturidade

Distinguir estado do registro e estado da conexão:

**Registro:** DISCOVERED → EVALUATING → APPROVED_FOR_TEST → TESTED → AVAILABLE → SUSPENDED / RETIRED.

**Conexão:** NOT_CONFIGURED → CONFIGURED → CONNECTED_UNVERIFIED → VERIFIED → DEGRADED → DISCONNECTED.

**Execução:** NOT_RUN → PASS / PARTIAL / FAIL / BLOCKED / OUTCOME_UNKNOWN.

Nenhuma transição pode ser inferida da mera criação do registro. AVAILABLE não significa grant concedido; CONNECTED_UNVERIFIED não significa conexão operacional; VERIFIED exige teste e readback adequados.

## 8. Módulos do Tool & Integration Management Center

- Tool Catalog: busca e inventário.
- Capability Registry: catálogo de capacidades neutras.
- Adapter Registry: implementações por fornecedor.
- Access & Permission Center: grants e revogações.
- Credential Reference Manager: referências seguras a segredos.
- Integration Health: estado e última verificação.
- Cost & Value: consumo, custo, manutenção e benefício.
- Compatibility Matrix: agentes × capacidades × ferramentas × projetos.
- Portability & Exit: exportação, substituição e plano de saída.
- Execution Evidence: rastreabilidade e readback.
- Risk & Compliance: dados, jurisdição, riscos e controles.
## 9. Critérios de aceite para futura implementação

- O catálogo aceita ferramentas novas sem alteração estrutural do núcleo.
- Nenhum fornecedor é obrigatório ou hardcoded como única opção para uma capacidade genérica.
- Um contrato de capacidade pode ter dois ou mais adaptadores compatíveis.
- Ferramenta sem grant não pode ser executada por agente.
- Grant não pode exceder escopo, dados, ambiente, orçamento ou validade.
- Revogação impede novas execuções.
- Segredos não aparecem no frontend nem nos logs.
- Resultado desconhecido não dispara retry inseguro.
- Evidências identificam ferramenta, versão, agente, tarefa, permissão e destino.
- Exportação e plano de substituição são testados para conectores críticos.
- Falhas de adaptador não quebram o núcleo do Orquestrador.
- Nenhuma integração é marcada VERIFIED sem teste real e readback.
## 10. Limites desta especificação

Esta página é uma especificação conceitual inicial. Não cria código, banco, API, credenciais, conectores, integrações, contratos de produção ou permissões. Não seleciona fornecedor, engine, cloud, região, banco, orçamento ou ferramenta padrão. Não altera AUD9-01/AUD9-02, nem os gates de Fase 2.2/Fase 3.

## 11. Próximas atividades

1. CTO revisar o contrato lógico e propor refinamentos sem selecionar fornecedor por preferência.
1. Segurança & Risco revisar grants, segredos, dados e isolamento.
1. Orquestrador reconciliar com DestinationContract, Execution Trace e registry de agentes.
1. IO Coach Intelligent definir métricas de custo, manutenção, qualidade e valor.
1. QA derivar testes de contrato, permissão, substituição, falha e readback.
1. CEO aprovar qualquer escolha de stack, orçamento, integração, credencial ou promoção operacional.
**Estado final:** ESPECIFICAÇÃO DOCUMENTAL CRIADA; NÃO IMPLEMENTADA; NÃO TESTADA EM RUNTIME; NÃO HOMOLOGADA.

## 12. Aditivo de reconciliação com AIO Hub nativo e duas experiências — 2026-11-17

O Tool & Integration Management Center é a capacidade funcional/técnica associada ao M08 dentro do AIO Digital Office; não é um portal ou aplicação independente. O AIO Solution Launcher é navegação nativa no AIO Hub. A arquitetura aprovada mantém duas experiências segregadas: Administração AIO e Operação do Cliente.

### 12.1 Regras de exposição por audiência

- Administração AIO: catálogo e registros internos de ferramentas, adaptadores, contratos, auditorias, custos, riscos, dependências e evidências somente para atores internos autorizados.
- Operação do Cliente: somente capacidades/ferramentas efetivamente incluídas no produto/serviço contratado ou autorizadas para o tenant. Não expor ferramentas de construção, Skills administrativas, credenciais, auditorias reservadas ou dados de outros clientes.
- Launcher não concede grants, não autentica, não executa e não substitui os registros canônicos. Um item visível não significa disponível para execução.
### 12.2 Relação com M03

O solicitante/ator deve ser identificado por M03 (instância, identidade, owner, capability, escopo e estado). M08 avalia a capability de ferramenta e o adaptador compatível. O Policy & Permission Gate permanece independente, com decisão por ator, projeto/tenant, dados, operação, ambiente, finalidade, risco, validade e aprovação. ToolAccessGrant e AgentCapabilityGrant são distintos. Sem evidência de grant efetivo, execução permanece bloqueada.

### 12.3 Baseline de evidências atual

- AIO-TOOL-CATALOG-001 e AIO-TOOL-ARCH-002 permanecem especificações documentais; não há prova de catálogo/adapter runtime implementado.
- AIO-M08-SPEC-001 v0.1.1 está APROVADA DOCUMENTALMENTE.
- M08-SK-01 e M08-SK-02 apoiam avaliações documentais; testes sintéticos documentados não certificam integração ou segurança técnica.
- Base44, consulta de 2026-11-17: 89 tipos de conectores, 0 conectados; 0 workflows; 0 backend functions; agents:{} no app consultado. Namespace MCP disponível fora do app não equivale a conector do AIO Hub.
- Destination Registry: 0 destinos/operações confirmados e 0 DestinationContracts concretos; escopo vazio por decisão CEO. AUD9-01 e AUD9-02 permanecem OPEN/P0. Parecer CTO REQUIRES REVISION; G2 independente PENDENTE; G3 NOT RUN.
### 12.4 Requisitos reforçados

Capability-first; provider-neutral; Free-first com entitlement real confirmado; contratos e schemas versionados; adaptadores substituíveis; separação entre lógica de negócio e fornecedor; portabilidade/exportação; custo de saída; menor privilégio; deny-by-default; segregação por tenant; evidência e readback por operação; nenhuma conexão ou execução inferida do catálogo.

**Estado:** aditivo documental IMPLEMENTED após gravação; APPROVED como continuidade documental pelo CEO em 2026-11-17; TESTED — sem teste runtime; VERIFIED — readback pendente; SYNCED — não realizado. Não altera os gates técnicos nem autoriza grants, credenciais, integrações, gastos ou produção.

## 19. ADENDO — Mapeamento Global de Capacidades e Garimpo Tecnológico do Ecossistema AIO — v0.1 — 2026-11-23

**Estado:** APPROVED — escopo do mapeamento aprovado pelo CEO nesta conversa; DOCUMENTED — este adendo; IMPLEMENTED — somente registro documental; TESTED — não executado; VERIFIED — readback após gravação; SYNCED — não realizado.

**Objetivo:** mapear as capacidades necessárias para que o AIO Digital Office conceba, desenvolva, lance, opere, evolua e comercialize negócios, produtos, soluções e sistemas próprios e de clientes. O levantamento identifica ferramentas existentes antes de propor desenvolvimento interno.

**Princípio aprovado pelo CEO:** não construir do zero aquilo que já existe bem resolvido; não adotar ferramenta sem compreender capacidades, limitações, custos, segurança e dependências; não permitir que fornecedor ou produto externo se torne autoridade ou dependência estrutural insubstituível do ecossistema. Desenvolver internamente somente o que for estratégico, inexistente em solução adequada ou necessário para conectar, governar e completar capacidades existentes.

### 19.1 Escopo: dimensões globais de capacidade

O mapa é capability-first: descreve resultados e responsabilidades necessários, sem prescrever fornecedor. As dimensões são transversais e podem atender vários dos 14 módulos AIO, projetos do portfólio e entregas para clientes.

**Regra de cobertura:** as dimensões não são doze módulos novos. São um mapa transversal de capacidades que se relaciona aos 14 módulos já aprovados, sem alterar sua quantidade ou identidade.

### 19.2 Inventário inicial de ferramentas candidatas — não exaustivo

Os nomes abaixo são pontos de partida para investigação, não uma lista fechada, allowlist, decisão de adoção ou homologação. Uma ferramenta pode cobrir mais de uma dimensão. A classificação deve ser feita por capacidade e caso de uso, não pelo nome do produto.

### 19.3 Primeiros achados documentais e classificação de custo/licença

1. **AIOX:** o README atual do repositório identifica Core Framework v4.0, agentes, tasks, workflows, squads e documentação ADE. O repositório também distingue recursos AIOX Pro e squads avançados. Existe discrepância entre o README atual e guias antigos que ainda descrevem versões anteriores; antes de uma decisão técnica, fixar tag/commit e reconciliar documentação, pacote e código. Fonte: repositório oficial AIOX.
1. **Paperclip:** auditoria REL-001 já registrada descreve plataforma self-hosted MIT, control plane de agentes, adaptadores e recursos de tarefas, objetivos, budgets, approvals e audit trail. A auditoria permanece em andamento e não equivale a homologação técnica. Fonte: repositório oficial Paperclip.
1. **Orca Dev:** o site oficial descreve execução paralela de coding agents em worktrees, IDE/ADE, Bots e integrações. Recursos de orquestração estruturada foram documentados como experimentais na pesquisa anterior. Worktrees Git não comprovam sandbox de sistema operacional, isolamento de rede, credenciais ou processos. Fonte: Orca Dev e repositório oficial.
1. **Automação:** a documentação de preços/licenças do n8n diferencia Community Edition self-hosted, planos Cloud e recursos pagos; sua licença Sustainable Use é source-available, não deve ser rotulada automaticamente como open source. A comparação publicada pelo próprio n8n identifica Activepieces (MIT), Temporal (MIT), Airflow (Apache 2.0), Kestra (Apache 2.0) e Windmill (AGPLv3), devendo cada licença ser confirmada no repositório oficial antes de uso. Fontes: n8n pricing e comparação de licenças.
1. **IA e RAG:** Dify e Flowise documentam construtores visuais para aplicações LLM, RAG e agentes; LangGraph documenta runtime de orquestração de agentes stateful com execução durável e human-in-the-loop. A comparação deve separar plataforma pronta, construtor visual e framework programável. Fontes: Dify, Flowise e LangGraph.
1. **Backend:** Appwrite documenta Auth, databases, functions, sites, messaging, storage e realtime, com opções Cloud e self-hosted. Supabase documenta Postgres, Auth, Storage, Realtime, Edge Functions, APIs e vetores. Directus expõe REST/GraphQL e Studio sobre banco SQL, mas sua política de licença/grant precisa ser lida antes de classificá-lo como open source irrestrito. Fontes: Appwrite, Supabase e Directus.
1. **Segurança:** Keycloak documenta IAM e SSO; authentik oferece documentação de instalação, providers, policies e monitoramento; OpenBao documenta gestão de segredos e criptografia com autorização baseada em identidade. São capacidades complementares, não uma camada de governança AIO pronta. Fontes: Keycloak, authentik e OpenBao.
1. **Observabilidade:** OpenTelemetry fornece instrumentação vendor-neutral para métricas, logs e traces; Grafana Tempo é backend open source para tracing distribuído; Langfuse documenta tracing e avaliação de IA, com core MIT e módulos Enterprise separados. Fontes: OpenTelemetry, Tempo e Langfuse.
1. **Produto e analytics:** PostHog oferece free tier com limites mensais e cobrança por uso acima das franquias; a versão self-hosted open source hobby tem limitações e não inclui todos os recursos Cloud/Enterprise. Fontes: pricing e self-hosting disclaimer.
1. **ERP/CRM:** ERPNext reúne contabilidade, RH, CRM, manufatura, pedidos e ativos; ERPNext é GPLv3, Frappe Framework é MIT e Frappe CRM é AGPLv3. Odoo Community é open source e Enterprise é licenciada, com diferenças de funcionalidades. Twenty é candidato a CRM open source self-hosted, com Cloud pago. Fontes: ERPNext, política de licenças Frappe, edições Odoo e Twenty.
1. **Atendimento e marketing:** Chatwoot oferece Community Edition self-hosted sem custo por agente, mas SSO, permissões avançadas, SLA e outros recursos estão em níveis pagos. Listmonk é software livre AGPLv3 para mailing/newsletters; Mautic declara-se plataforma de automação de marketing open source. Fontes: Chatwoot self-hosted pricing, Listmonk e Mautic.
1. **Comércio e pagamentos:** Saleor documenta commerce APIs para catálogo, checkout, promoções e marketplace. Asaas e Mercado Pago documentam APIs para cobrança, pagamentos e assinaturas; a utilização depende de conta, credenciais, regras comerciais e tarifas transacionais. Fontes: Saleor, Asaas e Mercado Pago Developers.
### 19.4 Matriz de relacionamento entre ferramentas

A classificação deve ser aplicada por **capacidade + caso de uso + workflow + tenant/projeto**, nunca globalmente por marca:

- **Principal:** opção mais adequada para executar aquela responsabilidade no cenário avaliado.
- **Complementar:** adiciona uma capacidade distinta que a principal não cobre bem.
- **Alternativa:** pode substituir a principal, desde que passe nos mesmos contratos, critérios de aceite e controles.
- **Sobreposição não necessária:** duas ferramentas oferecem a mesma responsabilidade no mesmo nível; não devem controlar simultaneamente a mesma execução sem encapsulamento e ownership explícitos.
Regras de composição:

- Por Run, uma única autoridade operacional de scheduling/dispatch.
- Um framework pode orquestrar subworkflows internos se a fronteira for explícita e o coordenador superior tratar o conjunto como uma unidade de trabalho.
- Uma IDE/ADE pode hospedar agentes sem se tornar autoridade institucional nem SoR de negócio.
- AIO Hub mantém autoridade institucional, identidade lógica, políticas, contratos e decisões reservadas.
- M08 mantém catálogo de ferramentas, capacidades, adaptadores, compatibilidade, custos, limites e evidências.
- Owners de domínio preservam suas fontes oficiais (SoRs), dados e critérios de aceite.
- Não manter duas ferramentas ativas para a mesma função apenas para “ter redundância”; redundância só quando houver requisito de continuidade, benefício demonstrável e custo/risco justificados.
- Nenhuma integração AIOX–Paperclip–Orca é presumida como pronta ou comprovada.
### 19.5 Ficha obrigatória de avaliação por ferramenta

Cada ferramenta avaliada deve ter registro próprio no Tool Catalog, ligado às capacidades que atende. A ficha deverá conter:

1. Identidade: nome, organização mantenedora, site, repositório, documentação oficial, versão/tag/commit, data de corte e licença.
1. Propósito real: problema que resolve, público, arquitetura e papel funcional.
1. Capacidades: funções nativas comprovadas; recursos beta/experimentais; extensões oficiais; plugins comunitários; código customizado; itens de roadmap; capacidades não demonstradas.
1. Interfaces: UI, CLI, API, SDK, MCP, webhooks, eventos, protocolos, import/export e formatos.
1. Dependências: banco, runtime, modelos, provedores, serviços externos, infraestrutura, extensões e outros fornecedores.
1. Integração: entradas/saídas, autenticação, identidade, contratos, multi-tenancy, limites, erros, idempotência, eventos, readback e adaptadores possíveis.
1. Segurança: dados coletados/enviados, retenção, telemetria, isolamento, permissões, segredos, auditoria, vulnerabilidades e supply chain.
1. Portabilidade: exportação de dados/configuração/histórico, formatos abertos, APIs de saída, migração, reversibilidade e plano de encerramento.
1. Economia: open source, source-available, free tier, Community, trial, freemium, licença comercial, limites gratuitos, custos de infraestrutura, modelos/tokens, suporte, manutenção e custo de saída.
1. Aprendizado: documentação oficial, quickstarts, guias, cursos gratuitos, vídeos oficiais, exemplos, repositórios de demonstração, comunidade, certificações e recursos pagos.
1. Evidência: link e trecho/fato sustentado; versão consultada; tipo de evidência (documentação, código, release, demonstração, teste autorizado); confiança e lacunas.
1. Comparação: Principal / Complementar / Alternativa / Sobreposição não necessária por capacidade; substitutos e integrações relevantes.
1. Recomendação: manter em observação, investigar, candidata a teste, candidata a adoção ou descartar com justificativa — sem promover automaticamente status.
1. Saída: esforço de exportação, dados a preservar, dependências a remover, revogação de credenciais, fallback, rollback e validação de integridade.
### 19.6 Taxonomia obrigatória de custo e licença

Não usar “gratuito” e “open source” como sinônimos. Cada item deve receber classificações separadas:

- **Open source:** licença identificada, texto da licença conferido no repositório e direitos/obrigações avaliados.
- **Source-available:** código visível, mas licença pode limitar uso, redistribuição ou exploração comercial.
- **Community/self-hosted:** edição comunitária executável por conta própria; verificar quais recursos foram excluídos.
- **Free tier:** serviço hospedado com quotas, limites e condições; registrar o que ocorre ao atingir o limite.
- **Freemium:** núcleo gratuito com recursos, usuários, integrações ou capacidade pagos.
- **Trial:** acesso temporário; não tratar como alternativa gratuita sustentável.
- **Paid/commercial:** licença, assinatura, consumo, suporte ou módulo comercial.
- **Self-hosted cost:** infraestrutura, domínio, tráfego, backup, observabilidade, energia, atualização, suporte e trabalho operacional.
- **AI/provider cost:** tokens, inferência, embeddings, reranking, ferramentas externas e dados transmitidos.
- **Unknown/not verified:** qualquer item cujo preço, licença, limite ou entitlement não tenha sido conferido.
A política Free-first exige verificar o entitlement real e o custo total. Self-hosted, open source ou licença MIT não significam custo total zero. Nenhum trial, cartão, upgrade, plano pago, serviço, contrato ou gasto será iniciado sem aprovação específica.

### 19.7 Recursos gratuitos de aprendizagem

Para cada candidata, pesquisar e registrar primeiro:

- documentação oficial e guias de início rápido;
- README, exemplos e repositórios oficiais;
- cursos, tutoriais, vídeos e webinars oficiais gratuitos;
- changelog, roadmap, issues e discussões públicas;
- comunidades oficiais e fóruns;
- exemplos de integração, templates e demonstrações públicas.
Cursos pagos devem ser avaliados separadamente: conteúdo exclusivo, profundidade, estrutura pedagógica, atualização, mentoria, suporte, certificação e casos reais. A existência de curso pago não significa que a ferramenta exija curso para ser aprendida; não comprar nem assinar cursos nesta fase.

### 19.8 Método de execução do garimpo

**Fase A — mapa de necessidades:** detalhar cada dimensão em capacidades atômicas, resultados esperados, criticidade, volume, dados, riscos, interfaces e critérios de aceite.

**Fase B — descoberta:** localizar soluções existentes, priorizando fontes oficiais, repositórios, documentação, releases e licenças; ampliar a busca além das ferramentas já conhecidas.

**Fase C — avaliação individual:** preencher a ficha obrigatória e separar capacidade nativa, extensão, integração customizada, beta e roadmap.

**Fase D — comparação por capacidade:** comparar candidatas na mesma responsabilidade e aplicar Principal, Complementar, Alternativa ou Sobreposição não necessária. Não pontuar sem evidência; usar N/D quando desconhecido.

**Fase E — composição do ecossistema:** desenhar combinações possíveis, ownership por estado/dado/Run, interfaces e fronteiras. Identificar o que uma ferramenta resolve, o que outra complementa e o que continua faltando.

**Fase F — lacunas e desenvolvimento interno:** classificar cada lacuna como (a) já resolvida por produto existente, (b) resolvida por composição/configuração, (c) exige adaptador/conector, (d) exige camada de governança/contrato AIO, ou (e) exige desenvolvimento proprietário estratégico. Só a última categoria justifica construir capacidade de domínio do zero.

**Fase G — decisão executiva:** apresentar opções, custos totais, riscos, dependências, alternativas, plano de saída e evidências para decisão do CEO. Aprovação documental não autoriza instalação, configuração, grants, credenciais, integração, testes dinâmicos, migração, deploy ou produção.

### 19.9 Critério de desenvolvimento interno

Construir internamente somente quando pelo menos uma condição for demonstrada:

- não existe solução adequada para requisito estratégico ou diferencial do AIO;
- as opções existentes falham em requisito obrigatório de segurança, privacidade, portabilidade, governança ou experiência;
- a integração entre soluções existentes exige uma camada própria de contratos, identidade, autorização, ownership, reconciliação ou experiência;
- a capacidade constitui propriedade intelectual ou vantagem competitiva que o CEO decidiu manter sob controle direto.
Mesmo nesses casos, preferir construir a menor camada necessária: contrato, adaptador, política, integração, interface ou componente específico — e não replicar um produto inteiro sem justificativa.

### 19.10 Lacunas de evidência e decisões em aberto

- O inventário de ferramentas deste adendo é inicial e não exaustivo; não constitui cobertura completa do mercado.
- As candidatas ainda não foram comparadas em testes equivalentes nem submetidas a benchmark comum.
- Licenças, planos, limites e preços mudam; precisam ser reconferidos na versão e data de cada avaliação.
- Recursos documentados não provam qualidade, segurança, disponibilidade ou comportamento em runtime.
- AIOX, Paperclip e Orca continuam com os estados específicos registrados em suas fontes; este mapa não os altera nem fecha gates OEI.
- A escolha de ferramentas principais por capacidade, a composição final do stack, os contratos técnicos finais e qualquer implementação permanecem decisões separadas.
### 19.11 Fontes e documentos canônicos relacionados

- Universal Tool Freedom: AIO-ARCH-DEC-TOOL-FREEDOM-001 — Universal Tool Freedom v1.0.
- UTI e especialização OEI: AIO_HUB_MASTER_ARCHITECTURE_v3.0 e AIO_HUB_INTEGRATION_CONTRACTS_v3.0.
- Auditoria inicial de dependências: AIO-TOOL-AUDIT-001 — Auditoria Inicial de Dependências Tecnológicas e Liberdade de Ferramentas v1.0.
- Seleção estratégica AIOX: AIO Digital Office — Decisão de Framework de Engenharia: AIOX — 2026-11-08.
- Avaliação documental AIOX: Untitled.
- Auditoria Paperclip: REL-001 — Auditoria documental e técnica do Paperclip para o AIO Digital Office — v0.1.
- Especificação do Tool & Integration Management Center: esta página, seções 1–18.
**Conclusão documental:** o CEO aprovou o método e o escopo do garimpo tecnológico. Este adendo estabelece o mapa de dimensões, as primeiras candidatas, o método de avaliação e as fronteiras de governança. Não declara inventário de mercado completo, ferramenta homologada, integração implementada, testes realizados ou stack final selecionado.

# 20. Inventário detalhado — rodada 01: desenvolvimento, agentes e orquestração — 2026-11-23

**Estado:** DOCUMENTAÇÃO DE PESQUISA INICIAL · NÃO É HOMOLOGAÇÃO · NÃO ALTERA SELEÇÕES OU GATES EXISTENTES.

**Objetivo:** decompor desenvolvimento/agentes/orquestração em capacidades verificáveis e iniciar avaliação comparável de AIOX, Paperclip e Orca Dev. A lista de candidatas permanece aberta.

## 20.1 Capacidades atômicas

1. Planejamento de produto/requisitos e decomposição de trabalho.
1. Arquitetura e planejamento técnico.
1. Agentes especializados, papéis e equipes/squads.
1. Tasks, workflows, dependências, paralelismo e handoffs.
1. Scheduling, dispatch, checkout e exclusão de concorrência.
1. Execução de agentes e gestão de runtimes.
1. Isolamento de workspace, branches e worktrees.
1. Revisão de alterações, QA, testes e recuperação.
1. Memória e persistência de contexto.
1. Aprovações, permissões, budgets e auditoria.
1. Observabilidade de execução, estado, custos e resultados.
1. Integrações, APIs, CLI, adapters e extensibilidade.
1. Execução local/remota e ambientes de desenvolvimento.
## 20.2 AIOX — perfil documental inicial

**Fontes oficiais:**

- https://github.com/SynkraAI/aiox-core
- https://github.com/SynkraAI/aiox-core/blob/main/docs/pt/guides/squads-guide.md
- https://github.com/SynkraAI/aiox-core/blob/main/docs/guides/squads-guide.md
- https://github.com/SynkraAI/aiox-core/blob/main/docs/guides/user-guide.md
**Capacidades declaradas:** framework CLI-first com agentes especializados, tasks, workflows e squads; agentes de análise de negócios/PRD, produto, arquitetura, UX, desenvolvimento, QA, Product Owner, dados e DevOps; agentes meta de orquestração; squads compostos por agentes, tasks, workflows, configuração, templates e ferramentas customizadas. README descreve fluxo ADE de requisitos, análise, pesquisa, especificação, crítica QA, planejamento, execução e revisão, além de Epics para Worktree Manager, Spec Pipeline, Execution Engine, Recovery, QA e Memory Layer.

**Leitura preliminar:**

- Nativo/documentado: framework de agentes, tasks, workflows, squads, CLI e processos de desenvolvimento.
- A documentação declara extensão para diferentes domínios; isso não prova cobertura completa de operações empresariais.
- Não presumir substituição de CRM, ERP, finanças, atendimento, comercialização, segurança institucional ou control plane organizacional.
- Não presumir que a orquestração interna substitua um control plane externo.
**Economia/licença:** núcleo apresentado como open source; README descreve AIOX Pro com recursos premium, incluindo squads avançados, Memory Layer, analytics e integrações enterprise. Confirmar arquivo LICENSE, release e limites de edição. Modelos, infraestrutura e operação podem gerar custos.

**Lacuna crítica:** README identifica Core Framework v4.0, enquanto documentação indexada contém guias de versões 2.1.0 e referências a v4.2. Fixar release/tag/commit e reconciliar README, docs, pacote e código antes de declarar capacidades vigentes.

## 20.3 Paperclip — perfil documental inicial

**Fontes oficiais:**

- https://github.com/paperclipai/paperclip
- https://github.com/paperclipai/paperclip/blob/master/docs/start/architecture.md
- https://github.com/paperclipai/paperclip/blob/master/docs/start/core-concepts.md
- https://github.com/paperclipai/paperclip/blob/master/docs/adapters/overview.md
- https://github.com/paperclipai/paperclip/blob/master/docs/start/what-is-paperclip.md
**Capacidades declaradas:** control plane para organizações de agentes, objetivos, organograma, agentes, tarefas, delegação, heartbeats, budgets, aprovações e trilha de atividade. Adapters conectam o control plane a runtimes externos; fontes descrevem Claude Code, Codex, processos, HTTP e adapters customizados. Heartbeats podem ser acionados por agenda, atribuição, comentário, aprovação ou invocação manual. A documentação atual também declara rotinas, plugins, segredos, workspaces e exportação/importação, a confirmar por versão.

**Leitura preliminar:**

- Candidata forte para control plane operacional, organização, atribuição/checkout, budgets, aprovações e auditoria.
- Complementar potencial a frameworks de execução/workflows se fronteira da Run e interface forem explícitas.
- Não é, por definição arquitetural, o IDE ou runtime de execução propriamente dito.
- Não presumir que approvals, isolamento, budgets, auditoria ou exportação atendam aos requisitos AIO sem análise de implementação e versão.
**Economia/licença:** projeto apresentado como open source; conferir licença e dependências na release fixada. Self-hosting envolve infraestrutura, manutenção, banco/armazenamento, backup e operação; não equivale a custo total zero.

**Questões abertas:** alcance das políticas e permissões; comportamento dos adapters; exportação completa de histórico, aprovações, custos e anexos; isolamento; controle de efeitos externos; compatibilidade UTI/OEI.

## 20.4 Orca Dev — perfil documental inicial

**Fontes oficiais:**

- https://orca.dev/
- https://orca.dev/docs
- https://orca.dev/docs/cli/orchestration
- https://orca.dev/docs/bots
- https://orca.dev/docs/bots/security
- https://github.com/stablyai/orca
**Capacidades declaradas:** IDE/ADE desktop para múltiplos agentes em paralelo; Git worktrees, terminais e navegador por tarefa; integração com agentes CLI; revisão de diffs; execução local/remota; Bots com nome, propósito, memória e automações, acionáveis por chat, Slack, GitHub, Linear ou agenda conforme conectores; camada de orquestração com Runs, Tasks, Dispatches, workers supervisionados, mensagens e decision gates.

**Leitura preliminar:**

- Forte candidata para ambiente de desenvolvimento e execução paralela.
- Complementar potencial a um control plane externo, se ownership e integração forem demonstrados.
- Orquestração estruturada é explicitamente marcada como experimental; a documentação informa indisponibilidade temporária do painel/switch e dependência de runtime Orca ativo.
- Bots ampliam o alcance além de coding IDE, mas executam no computador/ambiente configurado e podem usar os acessos desse ambiente.
- Worktrees isolam checkouts Git; não provam sandbox de sistema operacional, isolamento de rede, credenciais ou processos.
**Segurança e dados:** a documentação informa retenção temporária de mensagens/contexto e payloads de webhook no Orca Cloud; conectores podem permitir ações externas; permissões variam por agente e modo. O padrão de permissão pode ser amplo em determinados cenários. Exige análise de retenção, fluxo de dados, identidade, aprovação e menor privilégio.

**Economia/licença:** repositório apresentado como MIT/open source; confirmar arquivo LICENSE e termos vigentes. Modelos/provedores, assinaturas de agentes, máquinas remotas, cloud VMs, conectores e manutenção podem gerar custos.

## 20.5 Matriz comparativa preliminar — sem pontuação

**Legenda:** “documentado” significa declarado nas fontes consultadas; não significa TESTADO ou tecnicamente VERIFIED.

## 20.6 Hipóteses de composição — não aprovadas

1. Paperclip como control plane operacional de uma Run e AIOX como workflow/squad interno delegado, controlando somente suas subtarefas.
1. AIOX como coordenador da Run em workflows onde sua orquestração seja suficiente, sem Paperclip despachar as mesmas tarefas.
1. Orca Dev como ambiente ADE subordinado a AIOX ou Paperclip, recebendo unidades de execução sem assumir autoridade concorrente.
1. Orca como coordenador de uma Run específica somente se a camada experimental amadurecer e for homologada, sem Paperclip/AIOX controlar a mesma Run.
1. Composição variável por projeto/workflow, com owner explícito de cada estado e exatamente uma autoridade de scheduling/dispatch por Run.
Nenhuma hipótese é integração pronta ou arquitetura final aprovada. Não há evidência de integração AIOX–Paperclip–Orca pronta e validada.

## 20.7 Lacunas e sequência de pesquisa

- Fixar releases/commits e licenças exatas das três ferramentas.
- Reconciliar documentação e código do AIOX.
- Investigar APIs, eventos, webhooks, MCP, CLI, adapters, autenticação, schemas, idempotência e exportação.
- Mapear capacidades empresariais além do desenvolvimento: produto, vendas, CRM, ERP, finanças, atendimento, marketing, suporte e comercialização.
- Avaliar segurança, isolamento, segredos, permissões e dados com requisitos M06.
- Avaliar custo total e alternativas Free-first com M10.
- Identificar documentação, cursos, tutoriais e vídeos oficiais gratuitos, separando conteúdo aberto de recursos pagos.
- Ampliar candidatas; não limitar inventário às três ferramentas conhecidas.
**Conclusão:** AIOX apresenta capacidades amplas de agentes, squads e workflows; Paperclip apresenta modelo explícito de control plane organizacional; Orca Dev apresenta ADE desktop e Bots, com orquestração estruturada ainda experimental. Há sobreposição real em níveis diferentes. Não existe evidência suficiente para declarar substituição integral entre eles ou fechar a composição final.

**Estados:** APPROVED — método/escopo global aprovados pelo CEO; DOCUMENTED — rodada registrada; IMPLEMENTED — somente documentação; TESTED — não executado; VERIFIED — readback pendente; SYNCED — não realizado.

## 20.8 Readback e estado pós-gravação — 2026-11-23

- A seção 20 e seus perfis AIOX, Paperclip e Orca Dev foram recuperados na leitura posterior da página; presença dos títulos, matriz comparativa, hipóteses e lacunas confirmada.
- DOCUMENTED: confirmado.
- VERIFIED: readback do conteúdo registrado confirmado; isso verifica presença documental, não a verdade independente das declarações dos fornecedores nem a execução técnica das ferramentas.
- IMPLEMENTED: somente atualização documental.
- TESTED: não executado.
- SYNCED: não realizado.
# 21. Fase 2 — aprofundamento e ampliação do inventário tecnológico — 2026-11-23

**Autoridade:** CEO — Fase 2 APPROVED nesta conversa. **Responsável:** agente documental de pesquisa e arquitetura tecnológica. **Modo:** manual/documental, evidence-first. **Escopo:** auditoria de versões/licenças, investigação de integração e expansão do universo de candidatas. **Limites:** sem instalação, contas, credenciais, grants, integrações, testes dinâmicos, deploy, gastos ou contratação.

## 21.1 Data de corte e auditoria de versão — trio inicial

**AIOX — SynkraAI/aiox-core**

- Releases GitHub consultadas: última release listada é v5.4.1, publicada em 2026-08-15, commit 70456b3. Fonte: https://github.com/SynkraAI/aiox-core/releases
- README atual ainda se identifica como Core Framework v4.0 e informa transição do pacote sem scope para o namespace npm @aiox-squads/core; comandos CLI antigos são preservados durante a transição. Fonte: https://github.com/SynkraAI/aiox-core
- Termos oficiais declaram MIT para o software open source. Fonte: https://github.com/SynkraAI/aiox-core/blob/main/docs/legal/terms.md
- Arquitetura Open Core: repositório público aiox-core e repositório privado aiox-pro; o pacote público não inclui o conteúdo Pro. Recursos Pro incluem squads avançados, Memory Layer, analytics e integrações enterprise, sujeitos a entitlement/licença. Fontes: https://github.com/SynkraAI/aiox-core/blob/main/docs/guides/pro-developer-workflow.md e https://github.com/SynkraAI/aiox-core/blob/main/docs/guides/aiox-pro-access.md
- **Resultado:** versão de referência documental para a rodada = tag v5.4.1 / commit 70456b3; namespace e distribuição devem ser tratados como transição em curso. Não instalar nem fixar dependência antes de reconciliar release, pacote npm, manifest de instalação, documentação e commit.
- **Risco/pendência:** há issue pública reportando divergência entre artefato publicado, manifest e arquivos efetivamente instalados na v5.4.1. É relato público de issue, não conclusão independente desta auditoria; manter como alerta a reproduzir apenas em etapa de testes autorizada. Fonte: https://github.com/SynkraAI/aiox-core/issues/820
**Paperclip — paperclipai/paperclip**

- REL-001 já fixa a versão de referência documental como v2026.1117.0, publicada em 2026-11-17, e a licença como MIT; registro canônico: REL-001 — Auditoria documental e técnica do Paperclip para o AIO Digital Office — v0.1
- Documentação oficial atual é marcada paperclip_version v2026.1117.0. Fontes: https://github.com/paperclipai/paperclip e https://github.com/paperclipai/paperclip/blob/master/docs/start/architecture.md
- Arquitetura documenta React 19/Vite, Node.js 24.11+, Express 5/TypeScript, PostgreSQL 17 ou PGlite, Drizzle ORM, Better Auth e adapters Claude Code, Codex, process e HTTP/webhook; adapters customizados são possíveis.
- **Atualização arquitetural importante:** a documentação descreve Paperclip como control plane, mas releases recentes introduzem Paperclip Runner nativo, tornando possível executar determinados agentes dentro do ambiente Runner em hosts qualificados. A documentação de adaptadores informa que novos agentes Codex podem usar Runner por padrão em macOS/Linux qualificados e classifica Runner como experimental. Portanto, a caracterização anterior “não é execution plane” precisa ser refinada: control plane continua central, mas há capacidade de execução nativa limitada/experimental em evolução. Fontes: https://github.com/paperclipai/paperclip/releases e https://github.com/paperclipai/paperclip-docs/blob/main/docs/reference/adapters/codex.md
- **Resultado:** v2026.1117.0 é baseline documental da auditoria REL-001; validar a tag/commit exatos antes de qualquer decisão técnica. Licença MIT declarada; custos de modelos, hospedagem, armazenamento, operação e conectores permanecem separados.
**Orca Dev — stablyai/orca**

- Última release estável encontrada no repositório: v1.4.272, publicada em 2026-11-23, commit 6272306. Fontes: https://github.com/stablyai/orca/releases e https://github.com/stablyai/orca
- Repositório declara licença MIT e software livre/open source. Fonte: https://github.com/stablyai/orca
- Release v1.4.272 melhora recuperação de Bots após interrupções, limites de uso e reinicializações; amplia uso de ferramentas de navegador em hosts SSH e servidores pareados.
- Orca Bots permanecem identificados como Beta nas notas de release recentes. A camada de orquestração estruturada permanece Experimental e depende de runtime ativo; documentação explica que Run é namespace/inbox e não agenda/dispatch por si só. Fonte: https://orca.dev/docs/cli/orchestration
- **Resultado:** baseline documental = v1.4.272 / commit 6272306. Não confundir estabilidade do desktop/ADE com maturidade de Bots Beta ou orquestração Experimental.
## 21.2 Auditoria de integração e fronteiras

**Paperclip ↔ runtimes e ferramentas**

- Arquitetura/adapters permitem invocar runtimes externos; API REST, adapters e execução por agente são caminhos documentados. Fonte: https://github.com/paperclipai/paperclip/blob/master/docs/adapters/overview.md
- Paperclip oferece interface MCP para assistentes externos como “pessoas” com autenticação e escopos; essa conexão é experimental e desabilitada por padrão. A autorização segue empresa, papel, escopo, grant, auditoria e revogação. Fonte: https://github.com/paperclipai/paperclip/blob/master/doc/public-mcp.md
- MCP para dar ferramentas a agentes é configurado no runtime/adaptador; caminhos documentados explicitamente para Claude Code e Hermes; outros CLIs dependem do suporte próprio e não têm procedimento documentado nessa página. Fonte: https://github.com/paperclipai/paperclip-docs/blob/main/docs/how-to/add-mcp-server-to-agent.md
- Gateway MCP de Paperclip pode aplicar perfis, allow/ask-first/block, aprovação, rate limiting, redação e auditoria quando a chamada passa pelo gateway. Não presumir que qualquer conexão MCP externa receba automaticamente esses controles. Fonte: https://github.com/paperclipai/paperclip/blob/master/doc/MCP-ACCESS-GOVERNANCE.md
- **Implicação:** MCP não é prova de integração segura ou pronta; confirmar modo, identidade, origem da credencial, grants, escopo, mediação, revogação e trilha de auditoria.
**AIOX ↔ runtimes/IDE**

- README e guias declaram CLI-first, agentes, squads e compatibilidade com diferentes IDEs/CLIs, incluindo Claude Code, Codex CLI, Gemini CLI e Cursor, com suporte variável por IDE. Fonte: https://github.com/SynkraAI/aiox-core
- AIOX Pro tem integrações premium; não misturar conectividade do core público com recursos privados Pro.
- Não foi encontrada evidência oficial suficiente nesta rodada de adapter nativo Paperclip↔AIOX ou Orca↔AIOX. CLI, shell, arquivos e MCP podem oferecer caminhos técnicos possíveis, mas a compatibilidade concreta, callbacks, estado e governança ainda não estão demonstrados.
**Orca ↔ runtimes/serviços**

- Orca integra múltiplos agentes CLI e Bots; releases recentes acrescentam conectores/integrações por agente, Slack, GitHub, Linear, Google e outros, conforme versão e configuração. Fontes: https://github.com/stablyai/orca/releases e https://orca.dev/docs
- A camada Run/Task/Dispatch do Orca é Experimental. Run não agenda nem posiciona workers sozinha; o fluxo usa comandos explícitos de criação de task e worker-start. Fonte: https://orca.dev/docs/cli/orchestration
- Não foi encontrada prova oficial de adapter pronto Paperclip↔Orca. A integração deve ser tratada como NÃO COMPROVADA até existir contrato, owner de estado, mapeamento de IDs, callbacks, autenticação, idempotência, readback, tratamento de falhas e evidência técnica autorizada.
**Regra de arquitetura a preservar:** cada Run tem exatamente uma autoridade de scheduling/dispatch. Um sistema pode coordenar subworkflows internamente se a fronteira estiver encapsulada e o sistema superior tratar a unidade delegada como uma tarefa única. Não permitir dispatch concorrente da mesma Run por Paperclip, AIOX e Orca.

## 21.3 Matriz de prontidão de integração — estado documental

## 21.4 Expansão do garimpo — universo inicial de candidatas

Esta lista é um radar de pesquisa, não uma seleção, homologação ou declaração de que todos os recursos são gratuitos. Para cada item, a próxima etapa deve confirmar repositório oficial, licença, edição comunitária/enterprise, hospedagem, limites, dependências, documentação, integração e custo total.

**A. Engenharia, IDE/ADE e agentes:** AIOX, Orca Dev, OpenHands, SWE-agent, OpenCode, Cline, Roo Code, Continue, Aider. Investigar IDEs e agentes CLI como capacidade individual e também como runtimes plugáveis.

**B. Orquestração, workflows e automação:** Paperclip, LangGraph, CrewAI, AutoGen, Dify, Flowise, n8n, Activepieces, Temporal, Kestra. Separar control plane de equipe, framework de agentes, workflow engine e automação de processos; não presumir equivalência.

**C. Inteligência, modelos e memória:** Ollama, vLLM, LiteLLM, Langfuse, LangGraph, Haystack, LlamaIndex, Mem0, Zep, Qdrant, Weaviate. Avaliar inferência local/remota, roteamento, observabilidade de LLM, RAG, memória e dependência de provedores.

**D. Produto, design e ciclo de vida:** Penpot, Figma, Plane, OpenProject, AppFlowy, Productboard (comercial), Linear (comercial), PostHog. Investigar descoberta, roadmap, prototipação, documentação, gestão de ciclo de vida, feedback e analytics de produto.

**E. Dados, backend e aplicações:** PostgreSQL, Supabase, Appwrite, Directus, NocoDB, Baserow, Hasura, Qdrant, MinIO. Investigar banco transacional, API, auth, storage, vector search, low-code e portabilidade de dados. Neon permanece excluído.

**F. Infraestrutura, execução e entrega:** Docker, Podman, Coolify, Dokku, Kubernetes, K3s, Caddy, Traefik, GitHub Actions, Forgejo. Separar containerização, PaaS/self-hosting, proxy, CI/CD e infraestrutura; identificar custos de compute, domínio, backup e tráfego.

**G. Segurança, identidade e segredos:** Keycloak, authentik, OpenBao, Infisical, Open Policy Agent, Cedar, Trivy, Semgrep, SOPS. Investigar SSO/OIDC, RBAC/ABAC, policy enforcement, gestão de segredos, análise de dependências e segurança de supply chain.

**H. Observabilidade, qualidade e avaliação:** OpenTelemetry, Prometheus, Grafana, Loki, Jaeger, Langfuse, Arize Phoenix, PostHog, Sentry, Metabase, Apache Superset. Separar métricas/logs/traces, avaliação de agentes/LLMs, erros de aplicação, analytics de produto e BI.

**I. Operações, ERP e gestão empresarial:** ERPNext, Odoo, Frappe Framework, Dolibarr, Twenty, SuiteCRM, EspoCRM. Avaliar processos, módulos nativos, extensões, localização Brasil, fiscalidade, APIs, edição comunitária e serviços pagos.

**J. Atendimento, marketing e relacionamento:** Chatwoot, Mautic, Listmonk, Papercups, Zammad, Twenty CRM. Avaliar omnichannel, CRM, campanhas, automação, suporte, consentimento e custo por canal.

**K. Comércio, pagamentos e monetização:** Saleor, Medusa, Vendure, ERPNext e integrações com Asaas, Mercado Pago, Stripe. Separar plataforma open source de comércio, gateway/adquirente, tarifas transacionais, requisitos regulatórios e serviços comerciais.

**L. Pesquisa, inteligência de mercado e decisão:** OpenAlex, Semantic Scholar, GDELT, Metabase, Apache Superset, OpenBB, n8n/Activepieces para ingestão. Validar cobertura, licenças de dados, limites de API, atualização, proveniência e custo.

## 21.5 Prioridade de investigação da expansão

1. Primeira prioridade: engenharia/agentes/orquestração e integração entre AIOX, Paperclip e Orca.
1. Segunda prioridade: inteligência/memória, dados/backend, identidade/segurança e observabilidade — capacidades estruturais para a plataforma.
1. Terceira prioridade: produto, infraestrutura/entrega, operações empresariais e comercialização — para assegurar que o ecossistema consiga entregar soluções completas.
1. Em todas as dimensões, pesquisar alternativas Free-first e identificar explicitamente quando uma opção open source exige serviços pagos, infraestrutura ou edição enterprise.
## 21.6 Lacunas que permanecem abertas

- Confirmar tags/commits e arquivos LICENSE diretamente nas releases fixadas; não usar apenas branch main/master.
- Para AIOX, reconciliar v5.4.1, namespace @aiox-squads/core, pacote publicado, documentação v4 e separação Core/Pro.
- Para Paperclip, reconciliar v2026.1117.0, Runner experimental, adapters, MCP público experimental e matriz de permissões/segredos; manter REL-001 como auditoria detalhada.
- Para Orca, fixar v1.4.272, separar desktop estável, Bots Beta e Orchestration Experimental; verificar conectores e fluxo de dados.
- Não há integração AIOX–Paperclip–Orca pronta e verificada.
- O radar de candidatas ainda não é pesquisa individual completa; cada dimensão precisa de evidências e análise de adequação.
- Não foi feita execução de software, instalação, teste, pentest, benchmarking, integração ou validação de custo real.
## 21.7 Conclusão da Fase 2 — rodada documental inicial

A auditoria encontrou evolução rápida e diferenças importantes entre as três ferramentas. AIOX tem núcleo MIT e camada Pro privada; Paperclip é MIT e seu Runner adiciona execução nativa experimental a uma arquitetura centrada em control plane; Orca é MIT, com desktop/ADE em releases frequentes, Bots Beta e orquestração Experimental. Integrações existem em níveis diferentes, mas não há prova de conectores AIOX↔Paperclip↔Orca prontos. O mapa global foi ampliado para 12 famílias de candidatas, que ainda precisam de validação individual.

**Estados:** APPROVED — Fase 2 aprovada pelo CEO; DOCUMENTED — rodada 01 da Fase 2 registrada; IMPLEMENTED — somente documentação; TESTED — não executado; VERIFIED — readback pendente; SYNCED — não realizado.

## 22. Fase 2 — investigação individual das capacidades estruturais: inteligência, modelos e memória — 2026-11-23

**Escopo:** primeira investigação individual da família C do radar tecnológico. Foram consultadas documentações oficiais, repositórios, licenças e releases. O resultado é um perfil documental inicial, não homologação, seleção definitiva ou autorização de integração.

### 22.1 Decomposição funcional

A família foi dividida em seis capacidades distintas:

1. Inferência e serving de modelos.
1. Gateway, roteamento e governança de provedores.
1. Orquestração de aplicações e agentes.
1. RAG, ingestão e engenharia de contexto.
1. Memória persistente, temporal e relacional.
1. Observabilidade e avaliação de aplicações de IA.
Uma ferramenta pode cobrir mais de uma capacidade, mas isso não a torna automaticamente a melhor autoridade para todas.

### 22.2 Perfis individuais

#### A. Ollama — runtime de modelos locais

- **Função:** executar modelos localmente e disponibilizar API de chat; a API documenta streaming, tool calling quando suportado pelo modelo e saídas estruturadas JSON/JSON Schema.
- **Licença:** repositório MIT. A licença do software não concede automaticamente direitos sobre pesos/modelos baixados; cada modelo exige verificação de seus próprios termos.
- **Versão:** release/tag estável exata não fixada nesta rodada.
- **Nativo/externo:** runtime e API fazem parte do projeto; qualidade, contexto, multimodalidade e tool calling dependem do modelo, quantização e hardware.
- **Custos/limites:** sem tarifa obrigatória de API para execução local, mas há custo de hardware, energia, armazenamento e manutenção. Não é gateway multi-provedor, memória ou workflow engine.
- **Enquadramento:** candidato Principal/Complementar para inferência local e desenvolvimento Free-first; não substitui vLLM em todos os cenários de serving concorrente nem LiteLLM no controle multi-provedor.
- **Fontes:** repositório, licença, API.
#### B. vLLM — serving de inferência de alto desempenho

- **Função:** engine de serving com foco em throughput e eficiência de memória; servidor compatível com APIs OpenAI, além de suporte documentado a Anthropic Messages e gRPC; paralelismo distribuído, streaming, structured outputs e tool calling.
- **Licença:** Apache-2.0.
- **Versão:** release/tag exata não fixada nesta rodada; baseline deverá incluir commit, dependências e matriz de hardware.
- **Nativo/externo:** engine, APIs e paralelismo são do projeto; modelos, pesos, aceleradores e infraestrutura são dependências externas.
- **Custos/limites:** licença OSS sem tarifa, mas operação pode exigir GPUs, memória, armazenamento e manutenção relevantes. Não é memória, RAG, agente ou gateway de políticas organizacionais.
- **Enquadramento:** candidato Principal para serving próprio de alto desempenho quando houver necessidade e infraestrutura; alternativa/complemento ao Ollama conforme carga.
- **Fontes:** repositório, servidor compatível com OpenAI.
#### C. LiteLLM — SDK e gateway multi-provedor

- **Função:** interface comum para mais de 100 provedores; SDK, gateway, roteamento, retries, fallbacks, virtual keys, budgets, rate limits e custo por requisição. A documentação também apresenta gateway para ferramentas MCP e agentes A2A.
- **Licença/edições:** núcleo open source MIT; SSO, SCIM, logs de auditoria administrativa e administração empresarial dependem de licença Enterprise.
- **Versão:** release v1.109.0 visível em 11/11/2026; linha LTS v1.108.5 também identificada. Fixar versão/commit e verificar advisories antes de qualquer adoção.
- **Nativo/externo:** SDK e gateway são do projeto; provedores, modelos, chaves e infraestrutura são externos. PostgreSQL é necessário para virtual keys, UI administrativa e acompanhamento de gastos.
- **Custos/limites:** software MIT não elimina tarifas de modelos/APIs, banco, hospedagem e operação; recursos Enterprise são pagos. Centralizar credenciais cria componente sensível que exige proteção de chaves, backup, controle de acesso e contingência.
- **Enquadramento:** candidato Principal para abstração de provedores, portabilidade e controle de custos; não é motor de inferência nem autoridade institucional de Run.
- **Fontes:** documentação, guia de agentes, releases.
#### D. LangGraph — runtime/orquestração de aplicações de agentes

- **Função:** framework de baixo nível para agentes e workflows stateful de longa duração; grafos de estado compartilhado, etapas determinísticas e dirigidas por LLM, checkpoints, retomada após falhas, streaming e human-in-the-loop.
- **Licença:** repositório público MIT.
- **Versão:** langgraph 1.2.20 visível em 05/11/2026; SDK e CLI têm versionamento próprio.
- **Nativo/externo:** primitivas de grafo, estado e checkpoint são do framework; modelos, ferramentas, armazenamento, deploy e observabilidade podem exigir componentes adicionais. A documentação afirma que LangGraph não exige LangChain.
- **Custos/limites:** framework MIT; custos de modelos, armazenamento, infraestrutura e eventuais serviços LangSmith/hosting são separados. É orquestração no nível da aplicação/agente, não autoridade institucional de prioridades, orçamento ou dispatch global.
- **Enquadramento:** candidato Principal/Complementar para workflows stateful complexos; não deve disputar scheduling institucional da mesma Run com Paperclip ou outra autoridade designada.
- **Fontes:** overview, repositório, releases.
#### E. Haystack — pipelines, RAG e agentes

- **Função:** framework open source modular para pipelines de recuperação, RAG, busca multimodal e agentes; componentes reutilizáveis, document stores, roteamento e pipelines explícitos. A documentação diferencia pipeline determinístico de agente que delega decisões ao LLM.
- **Licença:** Apache-2.0.
- **Versão:** release v3.4.1 visível em 21/10/2026; a release alerta para elevar certifi a pelo menos 2026.10.19 devido a comprometimento de autoridades certificadoras.
- **Nativo/externo:** componentes, pipelines e conectores são do projeto; modelos e stores são integrados. A plataforma Enterprise separa deploy, tracing, testes e analytics gerenciados.
- **Custos/limites:** núcleo OSS; infraestrutura e Enterprise são separados. Há sobreposição com LangGraph e LlamaIndex em RAG, agentes e workflows.
- **Enquadramento:** candidato Principal/Alternativa para RAG e pipelines modulares; complementar quando pipeline explícito for requisito.
- **Fontes:** introdução, repositório, releases.
#### F. LlamaIndex — contexto, dados, RAG, agentes e workflows

- **Função:** framework Python/TypeScript para aplicações sobre dados; conectores, readers, índices, engines de consulta, retrieval, agentes e workflows orientados a eventos. A documentação atual separa o framework open source dos serviços hospedados LlamaParse e apresenta LiteParse como parser local open source.
- **Licença:** framework apresentado como open source; licença deve ser conferida por pacote/repositório e por integração, sem generalizar para todo o ecossistema.
- **Versão:** release v0.14.25 visível em 21/09/2026; ecossistema modular com pacotes versionados separadamente.
- **Nativo/externo:** framework e conectores são abertos; LlamaParse é plataforma/API hospedada; LiteParse é opção local. LlamaHub agrega integrações.
- **Custos/limites:** parser hospedado, modelos, infraestrutura e serviços gerenciados podem ter custos. Variedade de integrações exige validar manutenção e licença de cada conector. Sobreposição com Haystack em RAG e LangGraph em workflows.
- **Enquadramento:** candidato Principal/Complementar para ingestão, contexto e RAG, sobretudo quando variedade de fontes for requisito.
- **Fontes:** documentação, framework, releases.
#### G. Mem0 — camada de memória para agentes

- **Função:** memória persistente como biblioteca ou servidor self-hosted; SDK Python/TypeScript, dashboard, API keys por usuário, request audit log, filtros, reranking e configuração de LLM, embedder e vector store.
- **Licença:** repositório público Apache-2.0.
- **Versão:** release/commit de baseline não fixado nesta rodada; necessário pin de pacote, tag e imagem do servidor.
- **Nativo/externo:** engine/SDK e stack self-hosted são documentados como open source; LLM, embedder, vector store e reranker são selecionáveis. A plataforma gerenciada possui otimizações proprietárias.
- **Evidência/limite:** o próprio repositório distingue benchmarks da plataforma gerenciada e informa que otimizações proprietárias não estão no SDK open source; os resultados publicados não podem ser atribuídos automaticamente à versão self-hosted.
- **Custos/risco:** self-hosting evita tarifa obrigatória da plataforma, mas requer infraestrutura, modelos e stores. É memória de agente, não Second Brain global nem registro institucional canônico. Avaliar proveniência, conflitos temporais, retenção, exportação, exclusão autorizada e isolamento por tenant.
- **Enquadramento:** candidato Principal/Complementar para memória operacional de agentes; não deve substituir ORB ou AIO Second Brain.
- **Fontes:** repositório, visão open source.
#### H. Graphiti — grafo temporal de contexto (ecossistema Zep)

- **Função:** framework open source para construir e consultar grafos temporais; fatos e relações possuem janelas de validade, episódios de origem/proveniência, atualizações incrementais e consultas históricas.
- **Licença:** repositório Graphiti declara Apache-2.0; confirmar arquivo de licença na tag escolhida.
- **Versão:** release v0.31.2 visível em 20/10/2026, commit d72407d, assinatura verificada.
- **Nativo/externo:** Graphiti fornece framework e lógica de grafo; exige banco de grafo (documentação cita Neo4j, FalkorDB ou Amazon Neptune), LLM, embedder e serviço ao redor. Ingestão, tenancy, controle de acesso e operação ficam com quem o incorpora.
- **Separação comercial:** Zep é camada comercial de contexto governado e serviço gerenciado; Graphiti é framework que pode ser operado localmente. Não confundir Graphiti OSS com plataforma Zep.
- **Custos/limites:** banco de grafo, modelos, embeddings, hospedagem e operação geram custos potenciais. Complexidade de modelagem e operação maior que memória vetorial simples.
- **Enquadramento:** candidato Complementar/Especializado para memória relacional e temporal; não substitui sozinho armazenamento transacional ou memória global.
- **Fontes:** repositório e comparação Graphiti/Zep, releases, visão do produto.
#### I. Qdrant — banco vetorial e mecanismo de busca

- **Função:** banco vetorial para armazenar e consultar vetores e payloads; filtros estruturados, busca semântica, híbrida e full-text, execução local e serviço cloud.
- **Licença:** Apache-2.0.
- **Versão:** release v1.20.1 visível em 13/11/2026, commit 95d89e5, assinatura verificada.
- **Nativo/externo:** engine, API e clientes são do projeto; embeddings e reranking podem ser externos. Qdrant Cloud é serviço gerenciado separado.
- **Alerta de segurança:** o quick start oficial informa que o container local sem configuração de segurança fica sem autenticação e escuta em todas as interfaces de rede. Isso é inadequado para exposição não protegida; autenticação, rede e TLS precisam ser definidos antes de implantação.
- **Custos/limites:** self-hosting sem tarifa de licença; custos de armazenamento, RAM/CPU, backup e operação; cloud tem preços próprios. Banco vetorial não é memória completa nem banco transacional.
- **Enquadramento:** candidato Principal para busca vetorial/híbrida especializada; alternativa a Weaviate conforme filtros, operação, multi-tenancy, licença e integração.
- **Fontes:** repositório, releases.
#### J. Weaviate — banco vetorial com objetos e busca híbrida

- **Função:** banco cloud-native que combina objetos, vetores, busca vetorial e keyword/híbrida; filtros, multi-tenancy, replicação e RBAC, com implantação local ou cloud.
- **Licença/fronteira de edição:** repositório combina código Community sob BSD-3-Clause e diretório wl/ sob licença Enterprise comercial; binários podem conter ambos e recursos Enterprise exigem licença. Não classificar o produto/binário inteiro como BSD sem mapear os módulos usados.
- **Versão:** tag/release exata não fixada nesta rodada.
- **Nativo/externo:** banco e funcionalidades Community; vectorizers e integrações podem envolver provedores externos; recursos Enterprise e Weaviate Cloud têm condições próprias.
- **Custos/limites:** Community self-hosted pode evitar licença comercial para o escopo BSD; operação, armazenamento, compute e recursos Enterprise/cloud podem gerar custos. Atenção ao lock-in funcional em recursos enterprise.
- **Enquadramento:** candidato Alternativa a Qdrant; pode ser Principal se objetos, multi-tenancy e operação forem decisivos e a fronteira de licença for aceitável.
- **Fontes:** repositório, licença e separação Community/Enterprise.
#### K. Langfuse — observabilidade, avaliação e engenharia de aplicações LLM

- **Função:** plataforma open source de engenharia de IA para tracing de chamadas, prompts, respostas, ferramentas, tokens, latência e custos; avaliação, datasets, experimentos, prompt management e dashboards. A documentação descreve traces assíncronos.
- **Licença:** organização declara plataforma open source; licença MIT deve ser confirmada na tag/commit escolhido. Cloud e Enterprise precisam ser avaliados separadamente.
- **Versão:** release v4.83.0 visível em 19/11/2026, commit fe82bdc.
- **Nativo/externo:** tracing/evaluation e ferramentas de engenharia fazem parte da plataforma; eventos vêm de SDKs, integrações e aplicações observadas. Self-host é documentado; Cloud é modalidade comercial.
- **Custos/limites:** OSS self-hosted evita tarifa SaaS, mas exige infraestrutura e armazenamento. Traces podem conter prompts, respostas, dados pessoais e segredos; políticas de redação, retenção, acesso e segregação devem anteceder a coleta de dados reais.
- **Enquadramento:** candidato Principal para observabilidade e avaliação de aplicações LLM/agentes, complementar à observabilidade geral de infraestrutura.
- **Fontes:** organização e repositório, documentação, releases.
### 22.3 Matriz preliminar de capacidade

### 22.4 Complementaridade e sobreposição

- **Ollama + vLLM:** alternativas/complementos por perfil de execução; não há razão para manter ambos como padrão sem necessidades distintas demonstradas.
- **LiteLLM + runtimes de inferência:** composição potencialmente complementar; LiteLLM abstrai provedores e políticas, enquanto Ollama/vLLM servem modelos.
- **LangGraph + Haystack/LlamaIndex:** pode haver composição, mas também sobreposição. Evitar empilhar frameworks sem requisito funcional e fronteira de responsabilidade claros.
- **Mem0 + Graphiti:** abordagens distintas de memória. Mem0 oferece camada de memória de agentes; Graphiti modela relações e fatos temporais com proveniência. Não presumir substituição integral.
- **Qdrant + Weaviate:** concorrentes diretos em parte da camada vetorial. Comparar licença por recurso, filtros, busca híbrida, tenancy, backup, escalabilidade, operação e portabilidade.
- **Langfuse:** observabilidade/avaliação transversal; pode acompanhar diferentes runtimes e frameworks sem ser autoridade de execução.
### 22.5 Lacunas e evidências necessárias

1. Fixar tags, commits, checksums/imagens e arquivos LICENSE para Ollama, vLLM, LangGraph, LlamaIndex, Mem0, Weaviate e demais candidatos sem baseline fechado.
1. Ler dependências, hardware, implantação, APIs, autenticação, RBAC, tenancy, backup, exportação e recuperação.
1. Verificar custo de operação e serviços Cloud/Enterprise sem contratar, iniciar trial ou provisionar infraestrutura.
1. Comparar portabilidade de prompts, traces, embeddings, documentos, metadados, memória, relações temporais e IDs.
1. Definir critérios AIO para memória: proveniência, temporalidade, conflito, correção, retenção, exportação e exclusão autorizada.
1. Examinar segredos, exposição de APIs, isolamento de tenants, logs sensíveis, dependências, imagens e resposta a vulnerabilidades.
1. Fazer matriz de integração documental com AIOX, Paperclip, Orca, AIO Hub e AIO Second Brain. Nenhuma integração está aprovada ou comprovada nesta etapa.
### 22.6 Conclusão da rodada

A investigação individual inicial confirma capacidades potencialmente combináveis, mas não uma stack escolhida. LiteLLM é candidato relevante para liberdade multi-provedor e governança de custos; Ollama e vLLM cobrem perfis distintos de inferência; LangGraph, Haystack e LlamaIndex oferecem abordagens diferentes para aplicações e contexto; Mem0 e Graphiti representam modelos distintos de memória; Qdrant e Weaviate disputam parte da camada vetorial; Langfuse cobre observabilidade específica de aplicações LLM.

**Estados:** APPROVED — execução documental da Fase 2; DOCUMENTED — perfis individuais e matriz preliminar registrados; IMPLEMENTED — somente documentação; TESTED — não executado; VERIFIED — depende de readback desta atualização; SYNCED — não realizado.

**Próxima ação:** investigar a família de dados/backend, começando por PostgreSQL, Supabase, Appwrite, Directus, NocoDB, Baserow, Hasura e MinIO, sem implantação. Manter abertas as lacunas de versões/licenças e integração documental desta família.

### 22.7 Verificação documental da gravação

- **Readback:** concluído em 2026-11-23; a página canônica foi relida após a inserção.
- **Conferência:** confirmadas a seção 22, a decomposição funcional, os perfis individuais de Ollama, LiteLLM, Graphiti, Qdrant e Langfuse, a matriz preliminar, a conclusão e a próxima ação.
- **Estado atualizado:** DOCUMENTED — concluído; VERIFIED — readback do conteúdo inserido confirmado; IMPLEMENTED — somente documentação; TESTED — não executado; SYNCED — não realizado.
- **Limite da verificação:** o readback confirma presença e persistência textual no Notion; não certifica a precisão independente de cada versão/licença nem comprova funcionamento técnico, integração ou segurança das ferramentas.
## 23. Fase 2 — investigação individual da família de dados e backend — 2026-11-23

**Escopo:** investigação documental das oito candidatas priorizadas: PostgreSQL, Supabase, Appwrite, Directus, NocoDB, Baserow, Hasura e MinIO. A análise separa banco de dados, plataforma backend, camada de dados/API, ferramenta low-code e armazenamento de objetos. Não representa homologação, seleção definitiva, teste ou autorização de implantação.

### 23.1 Decomposição funcional da família

1. **Banco relacional e fonte de registro (SoR):** persistência transacional, integridade, consultas, transações, índices, backup e recuperação.
1. **Plataforma backend/BaaS:** autenticação, APIs, funções, eventos/realtime, armazenamento, SDKs e gestão de aplicações.
1. **Data API / camada GraphQL:** exposição governada de fontes de dados, autorização, metadata e composição de APIs.
1. **Data Studio / low-code:** interface visual para modelar, administrar e operar dados e fluxos.
1. **Object storage:** arquivos, documentos, mídia, backups e artefatos binários, com API compatível com S3 quando aplicável.
A distinção é essencial: uma ferramenta de interface não deve virar fonte canônica de dados por acidente; uma plataforma BaaS não deve ocultar a propriedade e a portabilidade do banco subjacente; e armazenamento de objetos não substitui o banco transacional.

### 23.2 Perfis individuais

#### A. PostgreSQL — banco relacional e candidato a SoR

- **Função demonstrada:** sistema objeto-relacional com SQL, transações, constraints, índices, extensões, replicação, políticas de segurança por linha (RLS), backup e recuperação point-in-time por arquivamento contínuo.
- **Licença:** PostgreSQL License, permissiva e semelhante a BSD/MIT; o projeto declara compromisso contínuo com software livre e aberto.
- **Versão:** PostgreSQL 18 é a major release atual identificada nesta pesquisa; a versão patch exata deve ser fixada no baseline técnico.
- **Nativo/externo:** engine, SQL, roles, privilégios, RLS, WAL, backup/restore e mecanismos de extensão são parte do ecossistema PostgreSQL. Alta disponibilidade, monitoramento, pooling, gestão de segredos e operação gerenciada podem exigir componentes adicionais.
- **Custos/limites:** software sem tarifa de licença; infraestrutura, armazenamento, backup, replicação, monitoramento e administração têm custo operacional. A liberdade de extensão exige governança de compatibilidade e atualização.
- **Segurança:** RLS é recurso nativo, mas tabelas não ficam protegidas por policies automaticamente: quando RLS é habilitada sem policy aplicável, o comportamento padrão é negar acesso; superusers, roles BYPASSRLS e normalmente proprietários de tabelas podem contornar RLS. Policies e privilégios precisam ser projetados e revisados corretamente.
- **Portabilidade:** forte base para UTI: SQL, dumps, ferramentas padrão, drivers e ecossistema amplo reduzem dependência de fornecedor; extensões específicas e serviços gerenciados podem introduzir acoplamento.
- **Enquadramento preliminar:** candidato **Principal** para SoR relacional e base de dados do AIO, sem escolher provedor ou topologia nesta etapa.
- **Fontes oficiais:** licença, PostgreSQL 18, RLS, backup e recuperação.
#### B. Supabase — plataforma de desenvolvimento baseada em PostgreSQL

- **Função demonstrada:** plataforma que reúne PostgreSQL, Auth, Storage, Realtime, Edge Functions, APIs e dashboard. A documentação afirma que cada projeto recebe um PostgreSQL completo, não uma abstração proprietária do banco.
- **Licença:** arquitetura composta por vários projetos e serviços open source; a licença deve ser verificada por componente/repositório. Não presumir uma única licença uniforme para toda a plataforma ou para recursos hospedados.
- **Versão:** release v1.26.08 do repositório principal foi localizada em 07/08/2026; esse identificador não substitui a fixação de versões de cada serviço/contêiner da stack.
- **Nativo/externo:** APIs e serviços da plataforma incluem Auth, PostgREST, Realtime, Storage, Edge Runtime, Studio e Supavisor; extensões PostgreSQL como pgvector, PostGIS e pg_cron são disponibilizadas conforme suporte. Provedores de e-mail, infraestrutura e outros serviços podem ser externos.
- **Self-host versus Cloud:** self-hosting oficial existe via Docker Compose. A documentação alerta que self-hosted opera como um único projeto e não reproduz todos os recursos do Cloud: branching, métricas avançadas, backups/PITR gerenciados, analytics/vector buckets, ETL e Management API são exemplos de diferenças. A operação própria assume hardening, upgrades, backups, alta disponibilidade, escala e monitoramento.
- **Custos/limites:** self-hosting não elimina custo de infraestrutura e operação; Cloud tem planos e limites próprios. Recursos gerenciados não devem ser presumidos gratuitos nem equivalentes no modo self-hosted.
- **Segurança:** RLS é central para exposição segura do banco a clientes; a documentação recomenda configurar RLS antes de expor tabelas diretamente. Segredos de serviço e chaves privilegiadas não podem ser colocados em clientes.
- **Portabilidade:** PostgreSQL completo, SQL e ferramentas padrão favorecem saída do fornecedor. Auth, Storage, Functions, Realtime e políticas específicas exigem plano separado de exportação e substituição.
- **Enquadramento preliminar:** candidato **Principal/Complementar** para acelerar desenvolvimento de aplicações e backend sobre PostgreSQL; não é substituto do próprio PostgreSQL nem autoridade institucional AIO.
- **Fontes oficiais:** arquitetura, database overview, self-hosting, Docker architecture, releases.
#### C. Appwrite — plataforma backend/BaaS modular

- **Função demonstrada:** backend integrado com Auth, Databases, Storage, Functions, Messaging, Sites/Hosting e Realtime; APIs REST, WebSocket, GraphQL e S3, SDKs, CLI, Console e Terraform.
- **Licença:** repositório principal sob BSD 3-Clause. A licença de SDKs, componentes adicionais, extensões e serviços associados deve ser verificada individualmente.
- **Versão:** tag/release exata não fixada nesta rodada; necessário capturar release, commit e versões dos serviços antes de qualquer baseline.
- **Nativo/externo:** oferece TablesDB para dados relacionais estruturados, DocumentsDB para documentos JSON, VectorsDB para embeddings, Storage para arquivos e também PostgreSQL/MySQL nativos gerenciados com conexão SQL direta em infraestrutura dedicada.
- **Arquitetura:** plataforma híbrida monolítica/microserviços, com camada de API, segurança, filas, workers, cache e runtimes. Há duas formas conceitualmente distintas de usar dados: abstração via APIs Appwrite ou banco nativo acessado diretamente por SQL.
- **Custos/limites:** self-hosting do software OSS transfere provisionamento, atualização, hardening, escalabilidade, backup e monitoramento ao operador. Appwrite Cloud e bancos dedicados gerenciados são serviços cobrados; a documentação do PostgreSQL gerenciado lista planos pagos e requisitos de billing.
- **Segurança/portabilidade:** permissões e APIs da plataforma são convenientes, mas o uso de TablesDB/DocumentsDB/VectorsDB pode acoplar aplicações aos modelos e APIs Appwrite. PostgreSQL nativo com drivers e SQL oferece saída mais direta, porém é recurso de infraestrutura dedicada e pago no Cloud.
- **Enquadramento preliminar:** candidato **Principal/Alternativa** para backend integrado de aplicações; comparar com Supabase conforme necessidade de API/SDK, abstração, banco nativo, custo e portabilidade.
- **Fontes oficiais:** repositório e arquitetura, databases, PostgreSQL gerenciado, licença.
#### D. Directus — Data Studio, APIs e camada de gestão sobre banco existente

- **Função demonstrada:** conecta-se a banco de dados, armazenamento de assets e serviços externos; fornece REST, GraphQL, SDK, realtime, autenticação, gestão de arquivos, Flows e aplicação web/Data Studio para equipes.
- **Licença:** Monospace Sustainable Core License (MSCL). O core gratuito não exige licença dentro dos limites aplicáveis; limites maiores e recursos adicionais exigem licença paga ou elegibilidade ao Open Innovation Grant. Não classificar Directus integralmente como MIT/Apache.
- **Versão:** changelog oficial identifica Directus 12.4.1 como patch atual no recorte consultado; 12.3.0 e 12.2.0 trouxeram mudanças que merecem atenção na revisão de upgrades.
- **Nativo/externo:** APIs, Data Studio, controle granular de acesso, Flows e conectores de dados são funções do produto; banco, storage e serviços de infraestrutura são dependências configuradas.
- **Custos/limites:** self-hosting exige capacidade de administrar containers, banco, Redis/cache quando aplicável, backup, CDN, balanceamento e monitoramento. Cloud é serviço gerenciado. Licença pode ser necessária conforme escala/recursos e enquadramento.
- **Portabilidade:** por atuar sobre banco existente, pode preservar o banco como SoR e permitir que Directus seja substituído sem substituir automaticamente o armazenamento. É necessário exportar/reconstruir configurações, roles, policies, flows e extensões.
- **Enquadramento preliminar:** candidato **Principal/Complementar** como camada de gestão e API sobre dados existentes; não deve ser confundido com o SoR.
- **Fontes oficiais:** overview, self-hosting, changelog, integração com Supabase/PostgreSQL.
#### E. NocoDB — interface relacional low-code e no-code

- **Função demonstrada:** interface tipo planilha sobre bancos relacionais, com tabelas, views, relacionamentos e APIs; pode ser self-hosted e conectado a infraestrutura própria.
- **Licença:** mudança efetiva em 09/01/2026 de AGPL-3.0 para Sustainable Use License (SUL), uma licença Fair Code/source-available, não aprovada pela OSI. Uso interno, self-hosting e modificação interna são permitidos; oferecer NocoDB como serviço hospedado/gerenciado a terceiros, redistribuir ou incorporar a plataforma para acesso de clientes pode exigir licença comercial.
- **Versão:** release/tag exata não fixada nesta rodada.
- **Nativo/externo:** interface e API low-code são do NocoDB; bancos externos e infraestrutura permanecem separados. Licenças Business/Scale/Enterprise habilitam recursos como SSO, audit logs, row-level security, suporte e air-gapped deployment.
- **Custos/limites:** self-hosting interno pode ser gratuito sob SUL; recursos pagos e cenários de revenda/serviço a terceiros exigem análise comercial. Documentação recomenda 2 vCPU/2 GB RAM como mínimo e 4 vCPU/8 GB RAM/50 GB+ para produção.
- **Portabilidade:** dados podem permanecer no banco subjacente, mas views, permissões, automações, metadados e estrutura visual do NocoDB podem precisar de exportação/reconstrução. A licença SUL é restrição estratégica relevante para produto AIO que venha a oferecer acesso direto ao NocoDB a clientes.
- **Enquadramento preliminar:** candidato **Complementar** para gestão visual interna e prototipagem de dados; não assumir como camada embutida em produto comercial AIO sem análise de licença.
- **Fontes oficiais:** licença SUL, self-hosting, licenças comerciais.
#### F. Baserow — plataforma visual de dados e aplicações low-code

- **Função demonstrada:** plataforma para construir bases, tabelas, views e aplicações low-code; backend Python/Django com REST API e estado persistido em PostgreSQL; frontend Nuxt/Vue.
- **Licença:** o core principal é MIT; recursos Premium/Advanced/Enterprise são fornecidos por plugin/add-on de licença proprietária. Não presumir que todos os recursos, plugins e módulos compartilhem a licença MIT.
- **Versão:** release/tag exata não fixada nesta rodada.
- **Nativo/externo:** backend REST, UI, workspaces e modelo de dados são do Baserow; PostgreSQL é persistência. Self-hosting via Docker/Kubernetes é documentado. Recursos avançados podem depender de licença.
- **Custos/limites:** core self-hosted pode ser usado gratuitamente; recursos avançados e suporte Enterprise são pagos. A documentação lista recursos e licenças Premium, Advanced e Enterprise; a elegibilidade de RBAC e integrações deve ser verificada por feature e edição.
- **Segurança/portabilidade:** sistema de permissões é modular e baseado em atores, operações e objetos; isso não substitui a política de acesso do banco ou da aplicação. Dados residem em PostgreSQL, mas views, permissões, workspaces e lógica low-code exigem plano de exportação.
- **Enquadramento preliminar:** candidato **Complementar/Alternativa** para interface de dados, operação interna e prototipagem; não é substituto de PostgreSQL nem deve ser fonte canônica sem decisão explícita.
- **Fontes oficiais:** introdução técnica, configuração/self-hosting, permissões, licenças self-hosted.
#### G. Hasura — camada GraphQL/API sobre fontes de dados

- **Função demonstrada:** GraphQL Engine expõe APIs sobre fontes de dados; metadata, permissões por operação/modelo, Actions para integrar REST, Remote Schemas para compor APIs GraphQL e Event Triggers para enviar eventos a webhooks.
- **Licença:** GraphQL Engine Community Edition sob Apache License 2.0; Hasura Cloud e Enterprise são serviços/edições separados, com recursos e termos próprios.
- **Versão:** release v2.51.3 identificada como latest no repositório, publicada em 27/10/2026; o projeto também mantém linhas v2.50.x e v2.45.x, portanto versão, CLI, metadata e conectores devem ser fixados em conjunto.
- **Nativo/externo:** engine, metadata, GraphQL, Actions, Remote Schemas e Event Triggers compõem o núcleo. O engine precisa de PostgreSQL para armazenar metadata mesmo quando as fontes de dados incluem outros bancos. A edição Community pode ser implantada manualmente com Docker.
- **Custos/limites:** CE self-hosted é OSS; Cloud/Enterprise oferece recursos adicionais de confiabilidade, monitoramento, cache, tracing, segurança e deployment. Não assumir paridade entre CE e Cloud.
- **Segurança:** regras de autorização usam variáveis de sessão e políticas por modelo/operação; admin secret e configuração JWT/webhook são sensíveis. Event Triggers documentam entrega pelo menos uma vez, portanto consumidores precisam ser idempotentes e tolerar repetição.
- **Portabilidade:** metadata em YAML e CLI favorecem versionamento e revisão em Git; schema GraphQL, Actions, Remote Schemas, permissions e eventos precisam ser inventariados para migração. Hasura não é o banco nem a autoridade de identidade.
- **Enquadramento preliminar:** candidato **Principal/Complementar** para camada GraphQL e composição de APIs quando esse contrato for necessário; não adicionar automaticamente se REST/SDK do backend existente resolverem o requisito.
- **Fontes oficiais:** como funciona, releases, licença, requisitos e metadata PostgreSQL.
#### H. MinIO — armazenamento de objetos compatível com S3

- **Função demonstrada:** object storage de alto desempenho com API compatível com S3, destinado a arquivos, artefatos e workloads de dados/IA; não é banco relacional nem camada de API de aplicações.
- **Licença:** código comunitário sob GNU AGPLv3; AIStor é oferta comercial com licenciamento e suporte enterprise.
- **Estado do projeto:** repositório minio/minio foi arquivado pelo proprietário em 25/04/2026 e está somente leitura. O README informa distribuição Community somente como código-fonte, sem releases binários pré-compilados, e orienta uso de imagens/containers e caminhos comunitários de instalação.
- **Nativo/externo:** API S3 e servidor de objetos são do projeto; operadores, charts comunitários, infraestrutura, backup e integração com aplicações exigem componentes e operação adicionais.
- **Custos/limites:** AGPLv3 exige análise jurídica de obrigações, especialmente em uso de rede, modificações, redistribuição e oferta de serviços. AIStor requer contratação; nenhuma contratação está autorizada. O estado de arquivamento e ausência de binários comunitários tornam manutenção e segurança riscos prioritários.
- **Portabilidade:** compatibilidade S3 é vantagem de interface, mas não elimina diferenças de lifecycle, versioning, replicação, políticas, metadados, consistência e ferramentas administrativas entre implementações.
- **Enquadramento preliminar:** candidato **HOLD / risco elevado**, não recomendado como escolha padrão nesta rodada até existir evidência de manutenção, política de segurança, suporte e alternativa de saída. Manter S3 como contrato lógico independente do fornecedor.
- **Fontes oficiais:** repositório arquivado e aviso de distribuição, licença AGPLv3.
### 23.3 Matriz preliminar de capacidade

### 23.4 Complementaridade e sobreposição

- **PostgreSQL + Supabase:** composição natural quando Auth, Storage, Realtime e Functions agregarem valor. Supabase não substitui o banco; amplia o conjunto de serviços.
- **PostgreSQL + Appwrite:** pode combinar banco nativo SQL com backend Appwrite, mas é preciso escolher entre acesso direto ao banco e APIs abstratas TablesDB/DocumentsDB/VectorsDB para cada domínio.
- **PostgreSQL + Directus:** combinação potencialmente complementar; Directus atua como Data Studio/API e PostgreSQL permanece SoR.
- **PostgreSQL + NocoDB/Baserow:** interfaces low-code podem apoiar operações internas sem assumir propriedade dos dados. Evitar dois Data Studios concorrentes para o mesmo domínio sem necessidade.
- **Hasura + Supabase/Appwrite/Directus:** possível sobreposição de APIs, autenticação, permissões e realtime. Não empilhar gateways automaticamente; cada API adicional aumenta superfície de ataque, manutenção e duplicação de políticas.
- **MinIO + contratos S3:** manter abstração S3 desacoplada; avaliar implementações mantidas e condições de licença antes de qualquer escolha. MinIO Community permanece em HOLD nesta avaliação.
### 23.5 Riscos estruturais e lacunas

1. **SoR e ownership:** identificar por domínio quem é dono dos dados, qual banco é canônico e quais serviços apenas projetam ou expõem os dados.
1. **Identidade e autorização:** separar autenticação, autorização da aplicação, permissões do banco, RLS, roles e credenciais administrativas. Uma camada não substitui a outra.
1. **Portabilidade:** especificar exportação e restauração de dados, schema, índices, policies, usuários, arquivos, metadados, funções, eventos e histórico.
1. **Dependência de plataforma:** medir acoplamento a SDKs, APIs proprietárias, funções serverless, auth, realtime, storage e formatos de metadata.
1. **Licenciamento para negócios AIO:** validar uso interno versus produto/serviço para clientes; SUL (NocoDB), MSCL (Directus), add-ons proprietários (Baserow) e AGPLv3 (MinIO) exigem análise específica.
1. **Segurança e operação:** backup testável, recuperação, criptografia, gestão de segredos, atualização, isolamento de tenants, logs, rede, monitoramento e resposta a incidentes.
1. **Versões:** capturar tag, commit, imagem, dependências e política de suporte para Appwrite, Directus, NocoDB, Baserow e MinIO; separar versões de engine, CLI, SDK e serviços nas plataformas compostas.
1. **Integração AIO:** mapear contratos e caminhos documentados com AIOX, Paperclip, Orca, AIO Hub, AIO Second Brain e ANOA. Não há integração aprovada ou comprovada nesta rodada.
1. **Armazenamento de objetos:** comparar implementações S3 mantidas, licenças, versioning, lifecycle, replicação, consistência, backup, criptografia e ferramentas de migração; não adotar MinIO por familiaridade histórica.
### 23.6 Conclusão da rodada

A evidência aponta PostgreSQL como a base relacional mais neutra e portável do grupo. Supabase e Appwrite são plataformas backend mais amplas; Directus, NocoDB e Baserow são camadas visuais/low-code com diferentes licenças e fronteiras comerciais; Hasura é uma camada especializada de GraphQL; MinIO deve permanecer em HOLD pela combinação de repositório arquivado, distribuição comunitária source-only e AGPLv3.

Nenhuma stack foi selecionada. A recomendação documental é preservar PostgreSQL como candidato de SoR, avaliar Supabase/Appwrite como plataformas de aceleração, considerar Directus como camada separada de gestão de dados e só adicionar NocoDB/Baserow/Hasura quando requisitos claros justificarem. Para object storage, pesquisar alternativas S3 mantidas antes de propor adoção.

**Estados:** APPROVED — investigação documental da família; DOCUMENTED — perfis e matriz preliminar preparados; IMPLEMENTED — somente documentação; TESTED — não executado; VERIFIED — pendente de readback desta atualização; SYNCED — não realizado.

**Próxima ação:** investigar individualmente a família de identidade e segurança (Keycloak, authentik, OpenBao, Infisical, OPA, Cedar, Trivy, Semgrep e SOPS), mantendo a investigação de alternativas S3 como lacuna transversal. Sem instalação, integração, provisionamento ou despesas.

### 23.7 Verificação documental da gravação

- **Readback:** concluído em 2026-11-23; a página canônica foi relida após a inserção.
- **Conferência:** confirmadas a seção 23 e os oito perfis individuais (PostgreSQL, Supabase, Appwrite, Directus, NocoDB, Baserow, Hasura e MinIO), a matriz preliminar, a análise de complementaridade, as lacunas e a conclusão.
- **Estado atualizado:** DOCUMENTED — concluído; VERIFIED — readback do conteúdo inserido confirmado; IMPLEMENTED — somente documentação; TESTED — não executado; SYNCED — não realizado.
- **Limite da verificação:** readback confirma presença e persistência textual no Notion; não constitui auditoria jurídica de licenças, validação independente de cada versão, teste técnico, homologação de segurança ou prova de integração.
## 24. Fase 2 — investigação individual da família de identidade e segurança — 2026-11-23

**Escopo:** investigação documental individual de Keycloak, authentik, OpenBao, Infisical, OPA, Cedar, Trivy, Semgrep e SOPS. Os candidatos pertencem a camadas diferentes: identidade, gestão de segredos, autorização, scanning de segurança e criptografia de configuração. Esta avaliação não constitui homologação, parecer jurídico, auditoria técnica ou autorização de implantação.

### 24.1 Decomposição funcional

1. **Identidade e autenticação:** diretório, SSO, MFA, federação, login, protocolos e emissão de tokens.
1. **Segredos, chaves e certificados:** armazenamento protegido, autenticação de workloads, políticas, rotação, credenciais dinâmicas e auditoria.
1. **Autorização e policy-as-code:** decisão de acesso separada da lógica de negócio, com políticas versionáveis e verificáveis.
1. **Segurança de código, artefatos e infraestrutura:** vulnerabilidades, misconfigurations, segredos expostos, dependências, licenças e SBOM.
1. **Criptografia de configuração versionada:** cifrar arquivos em repositórios usando recipients/KMS e manter fluxo Git-friendly.
### 24.2 Perfis individuais

#### A. Keycloak — Identity and Access Management

- **Função:** servidor IdP para aplicações e serviços, com OpenID Connect, OAuth 2.0 e SAML 2.0; federação com IdPs externos e LDAP; usuários, grupos, clients, tokens, fluxos configuráveis e eventos/auditoria.
- **Capacidades:** passkeys/WebAuthn, MFA, brokering, service accounts, SCIM em evolução, fine-grained admin permissions e token exchange/delegação. A documentação atual apresenta token exchange delegation com consentimento e trilha de auditoria como preview; distinguir suportado de preview/experimental.
- **Licença:** Apache License 2.0 no repositório principal.
- **Versão de referência:** documentação de release consultada identifica 26.8.2; fixar artefato, tag/commit e compatibilidade antes de baseline.
- **Nativo/externo:** IdP, protocolos, brokering, tokens, realms, políticas e fluxos são nativos. Banco, proxy, SMTP, diretórios externos, armazenamento de chaves e infraestrutura HA são dependências.
- **Custos/limites:** software principal OSS; infraestrutura, operação, backup, monitoramento, atualização, hardening e suporte especializado continuam sendo custos. Administração de realms, clients e flows exige conhecimento.
- **Portabilidade/risco:** padrões abertos reduzem lock-in de protocolo, mas exports, themes, custom providers, mappers, scripts e extensões podem gerar acoplamento. Segredos de clients e chaves de assinatura exigem custódia e rotação.
- **Enquadramento:** candidato **Principal** para IdP institucional quando federação, padrões abertos, governança de clients e delegação controlada forem requisitos centrais.
- **Fontes oficiais:** Server Administration Guide, release notes, repositório/licença.
#### B. authentik — Identity Provider e SSO flexível

- **Função:** IdP com SSO e flows configuráveis; OAuth2/OIDC, SAML, LDAP, SCIM, RADIUS, Kerberos e proxy provider; diretório, grupos, credenciais, integrações, eventos e dashboards.
- **Capacidades:** flows/stages customizáveis e integração com ambientes existentes. Service accounts estão na edição open source; agent accounts e Privileged Access Management (PAM) constam da oferta Enterprise.
- **Licença:** core OSS sob MIT, com exceções explícitas: conteúdo de website sob CC BY-SA; diretório authentik/enterprise usa licença Enterprise própria; componentes de terceiros mantêm suas licenças. Uso em produção de funcionalidades EE exige subscrição válida.
- **Versão de referência:** release 2026.8.5, publicada em 21/10/2026, identificada como latest na página de releases consultada.
- **Nativo/externo:** IdP, flows, providers, diretório e integrações protocol-based são nativos. Enterprise acrescenta provisioning, segurança, compliance, acesso a dispositivos, PAM e agent accounts. A página de pricing consultada informa self-hosting e não apresenta hosted service próprio.
- **Custos/limites:** Open Source gratuito, sem suporte comercial incluído; Enterprise tem assinatura anual e limites de contas/licença.
- **Portabilidade/risco:** protocolos abertos e self-hosting favorecem controle; flows, policies, blueprints, providers e extensões exigem exportação e documentação. A divisão OSS/EE deve ser avaliada antes de incorporar em produtos AIO.
- **Enquadramento:** candidato **Principal/Alternativa** ao Keycloak, especialmente se flows flexíveis e operação visual forem prioritários; comparar escala, protocolos, maturidade, recursos Enterprise e operação.
- **Fontes oficiais:** documentação, pricing, Enterprise, releases, licença core.
#### C. OpenBao — secrets, keys, certificates e encryption management

- **Função:** sistema de gestão de segredos e criptografia baseado em identidade; guarda e distribui tokens, credenciais, certificados e chaves; UI, CLI, HTTP API, auth methods, secrets engines, policies, namespaces, plugins e audit devices.
- **Capacidades:** autenticação de usuários e workloads (incluindo LDAP, AppRole e Kubernetes, conforme método habilitado), políticas ACL, credenciais dinâmicas, PKI, Transit encryption, rotação e auditoria. Com auth externo, o sistema consulta o provedor na autenticação e renovações; tokens já emitidos podem continuar válidos até o fim do TTL se não forem revogados. TTL e revogação são controles importantes.
- **Licença:** Mozilla Public License 2.0 (MPL-2.0); projeto sob governança aberta OpenSSF/Linux Foundation, em estágio Sandbox.
- **Versão de referência:** v2.7.3, release de 19/11/2026, latest no repositório consultado. A linha 2.7.x inclui correções de segurança recentes.
- **Nativo/externo:** vault, auth methods, secrets engines, policies, audit devices, API e CLI são nativos. KMS/HSM externos, storage backend, unseal/key recovery, HA, observabilidade e automação operacional são dependências adicionais.
- **Custos/limites:** software OSS; infraestrutura redundante, storage, backup, recuperação de chaves, operação e auditoria têm custo. Componente sensível e operacionalmente exigente.
- **Portabilidade/risco:** API e modelo de políticas consistentes são vantagens. Unseal, root token, audit devices, TTL, revogação, namespaces e recovery precisam de desenho. Compatibilidade com APIs Vault não implica compatibilidade integral de plugins, engines ou comportamentos.
- **Enquadramento:** candidato **Principal** para cofre central, credenciais dinâmicas, PKI e criptografia, condicionado a desenho de operação e continuidade.
- **Fontes oficiais:** What is OpenBao, auth methods, policies, release notes, repositório/licença.
#### D. Infisical — developer-first secrets e security platform

- **Função:** plataforma para secrets, certificados, privileged access, identidades e acesso de agentes; dashboard por projeto/ambiente, CLI, SDKs, API, secret sync, versioning, point-in-time recovery, rotação, dynamic secrets, Kubernetes Operator, Agent, scanning de segredos e honeytokens.
- **Capacidades:** integrações com GitHub, Vercel, AWS, Terraform, Ansible e outros. O repositório também lista Agent Vault, proxy HTTP de credenciais para agentes e ferramentas como Claude Code, OpenClaw e Hermes.
- **Licença:** repositório principal MIT Expat, exceto diretórios ee com funcionalidades Enterprise licenciadas. Cloud gerenciado e self-hosted Enterprise são ofertas comerciais.
- **Versão de referência:** v0.167.10, release de 13/11/2026, latest na página de releases consultada.
- **Nativo/externo:** gestão e entrega de segredos, CLI, agentes e syncs fazem parte do produto. Integrações dependem de provedores externos e permissões concedidas. Recursos Enterprise não devem ser confundidos com core MIT.
- **Custos/limites:** core self-hosted pode ser executado sem licença de software, mas infraestrutura e operação permanecem. Cloud, Enterprise e recursos premium podem exigir pagamento.
- **Portabilidade/risco:** boa ergonomia para desenvolvedores e automações; sincronizar segredos para muitos destinos amplia superfície de exposição e exige least privilege, rotação, logs e revogação. Projetos, integrações e secret syncs exigem plano de saída.
- **Enquadramento:** candidato **Principal/Complementar** para gestão de segredos com experiência de desenvolvimento e distribuição a workloads/agentes; comparar com OpenBao em profundidade de vault, autonomia, dynamic secrets, governança, custo e lock-in.
- **Fontes oficiais:** repositório/licença, releases, documentação.
#### E. Open Policy Agent (OPA) — policy engine geral

- **Função:** motor de políticas de propósito geral que separa decisão de política da aplicação que a executa; recebe dados estruturados (ex.: JSON), avalia políticas em Rego e retorna decisões via API/CLI/SDK.
- **Capacidades:** microservices, Kubernetes, CI/CD, API gateways, infraestrutura e regras organizacionais. Projeto graduado da CNCF. OPA não é IdP, não autentica usuários e não armazena segredos.
- **Licença:** Apache License 2.0.
- **Versão de referência:** v1.22.4, release de 12/11/2026, latest na página de releases consultada.
- **Nativo/externo:** Rego, engine, API, CLI e bundles são nativos. Distribuição de políticas, dados de contexto, integração com pontos de enforcement, assinatura de bundles e gestão de versões são responsabilidades adicionais.
- **Custos/limites:** OSS; custo de operação, distribuição, avaliação, observabilidade e governança. Flexibilidade geral exige padrões, revisão e testes para evitar políticas ambíguas.
- **Segurança:** documentação recomenda não expor interfaces OPA diretamente a atores adversariais, como internet pública. Bundles e dados precisam de origem autenticada, integridade e atualização controlada.
- **Portabilidade:** Rego e JSON são versionáveis, mas políticas e integrações exigem adaptação se o motor mudar. O contrato lógico deve ser independente do motor.
- **Enquadramento:** candidato **Principal** para policy-as-code transversal em ferramentas, capacidades, ambientes e pipelines; não substitui autenticação.
- **Fontes oficiais:** OPA docs, releases, repositório/licença.
#### F. Cedar — linguagem e engine especializado em autorização

- **Função:** linguagem e engine para decisões de autorização; políticas expressam se um principal pode executar uma ação sobre um recurso em determinado contexto. Separa autorização da lógica de negócio.
- **Capacidades:** modelos RBAC e ABAC, schema validation, análise e auditoria de políticas. Implementação principal em Rust; a organização mantém projetos e bindings para Go e Java. Cedar não é IdP, diretório ou serviço completo de governança por si só.
- **Licença:** Apache License 2.0.
- **Versão de referência:** documentação identifica Cedar Policy Language 4.6; versões de crates/SDKs e bindings devem ser fixadas separadamente.
- **Nativo/externo:** parser, validator, formatter, authorizer e SDK fazem parte do ecossistema. Persistência/distribuição de políticas, entidades, cache, UI administrativa e enforcement no serviço chamador exigem componentes adicionais.
- **Custos/limites:** núcleo OSS; custo de engenharia para modelar entidades, schema, políticas, distribuição e observabilidade. Cada aplicação precisa integrar a chamada ao authorizer.
- **Segurança/portabilidade:** políticas independentes, schema validation e testes formais/diferenciais são vantagens. Consistência de entidades/contexto, versionamento e fallback seguro precisam ser definidos.
- **Enquadramento:** candidato **Principal/Complementar** para autorização fina de produto, tenants, recursos e ações; comparar com OPA para evitar dois motores concorrentes sem fronteiras.
- **Fontes oficiais:** Cedar docs, repositório/licença, organização e SDKs.
#### G. Trivy — scanner de vulnerabilidades, configuração, segredos, licenças e SBOM

- **Função:** scanner de segurança para repositórios, filesystem, imagens de containers, binários, Kubernetes e SBOM; detecta vulnerabilidades, misconfigurations, segredos, licenças e gera/consome SBOM.
- **Capacidades:** relatórios Table, JSON, SARIF e SBOM; análise de dependências, imagens e configurações IaC. Scanners e opções variam conforme alvo/configuração; misconfiguration e licença possuem opções específicas e nem sempre estão habilitados por padrão.
- **Licença:** Apache License 2.0 no projeto.
- **Versão de referência:** v0.76.2, release de 05/11/2026, latest na página de releases consultada.
- **Nativo/externo:** scanners, CLI, formatos e integração CI são parte do Trivy. Feeds de vulnerabilidades, atualização de banco de dados, cache e integração com pipeline são dependências operacionais.
- **Custos/limites:** scanner OSS; infraestrutura de CI, cache, atualização de feeds, execução e triagem têm custo. Resultados dependem da cobertura das fontes, versões, configuração e metadados.
- **Segurança/portabilidade:** formatos abertos facilitam integração e substituição. Scanner não garante ausência de vulnerabilidade; findings precisam de triagem, contexto e evidência de correção.
- **Enquadramento:** candidato **Principal** para scanning amplo de artefatos, imagens, IaC, dependências, segredos e SBOM no pipeline de qualidade/segurança.
- **Fontes oficiais:** site/licença, documentação, releases, SBOM.
#### H. Semgrep — análise estática de código e AppSec

- **Função:** análise estática baseada em padrões e regras para código, com busca, análise de fluxo/taint e integração em CI. A plataforma comercial amplia o escopo para supply chain, secret detection, gestão de findings, dashboards, execução gerenciada e recursos de IA.
- **Capacidades:** Semgrep Community Edition (CE) não equivale à plataforma Semgrep AppSec. A página oficial da CE informa licença LGPL 2.1; recursos de Supply Chain, Secrets, managed scanning e dashboards aparecem como diferenciais da plataforma comercial.
- **Licença:** LGPL 2.1 para Semgrep CE conforme página oficial; verificar licença de cada pacote, engine, regra e componente antes de redistribuir ou incorporar. Recursos Pro/Platform são sujeitos a termos comerciais.
- **Versão de referência:** v1.186.0, publicada em 17/11/2026, release mais recente consultada.
- **Nativo/externo:** CLI/engine e regras comunitárias podem ser usados localmente; configuração gerenciada, regras adicionais, supply chain, secrets e dashboard dependem de oferta/plano conforme documentação.
- **Custos/limites:** CE é open source, mas cobertura e recursos não equivalem à oferta comercial. Curadoria de regras, tuning, triagem e integração CI têm custo operacional; recursos avançados podem exigir assinatura.
- **Segurança/portabilidade:** regras versionadas favorecem auditabilidade. Resultados dependem de linguagem, regras, configuração e modo de análise; não são prova isolada de segurança.
- **Enquadramento:** candidato **Principal/Complementar** para SAST e análise semântica de código; complementar ao Trivy, não substituto direto. Não contabilizar recursos Pro como capacidades gratuitas da CE.
- **Fontes oficiais:** Semgrep CE/licença, releases, plataforma.
#### I. SOPS — criptografia de arquivos de configuração e segredos versionados

- **Função:** ferramenta CLI/editor para cifrar YAML, JSON, ENV, INI e BINARY; suporta AWS KMS, GCP KMS, Azure Key Vault, HuaweiCloud KMS, age e PGP.
- **Capacidades:** fluxo Git-friendly para versionar configurações cifradas sem guardar plaintext no repositório. É criptografia de arquivos, não vault de segredos dinâmicos, broker de credenciais, IdP ou serviço de rotação.
- **Licença:** Mozilla Public License 2.0 (MPL-2.0); projeto CNCF Sandbox.
- **Versão de referência:** v3.13.3, latest na página de releases consultada; release publicada em 23/07/2026.
- **Nativo/externo:** CLI, formatos e cifragem/decriptação são nativos; proteção depende de recipients, KMS/age/PGP, IAM, gestão de chaves e pipeline de entrega.
- **Custos/limites:** software OSS; KMS gerenciado pode gerar custos e dependência externa. age/PGP podem evitar serviço pago, mas transferem custódia, backup, rotação e recuperação de chaves para o operador.
- **Segurança/portabilidade:** arquivos cifrados e recipients desacoplam conteúdo do plaintext; metadados, recipients e integração KMS podem criar dependências. Perder todas as chaves autorizadas pode tornar arquivos irrecuperáveis; recovery deve ser planejado.
- **Enquadramento:** candidato **Complementar** para configuração cifrada em repositórios e distribuição controlada; não substitui OpenBao/Infisical para segredos dinâmicos e credenciais de runtime.
- **Fontes oficiais:** SOPS docs, releases, repositório/licença.
### 24.3 Matriz preliminar de capacidade

### 24.4 Complementaridade, sobreposição e fronteiras

- **Keycloak × authentik:** ambos são IdPs; selecionar no máximo um como autoridade de identidade por domínio/ambiente, salvo federação explícita. Evitar diretórios concorrentes ou MFA duplicado sem motivo.
- **OpenBao × Infisical:** ambos cobrem gestão de segredos. OpenBao apresenta modelo vault/engines/policies e criptografia; Infisical enfatiza experiência dev, secret syncs, integrações e recursos de acesso para agentes. Alternativas ou camadas complementares somente com fronteira explícita de custódia e distribuição.
- **SOPS + OpenBao/Infisical:** SOPS pode cifrar arquivos versionados; vault/secret manager pode fornecer segredos dinâmicos em runtime. Não manter cópias plaintext paralelas.
- **OPA × Cedar:** OPA é geral e baseado em Rego; Cedar é especializado em autorização de aplicações. Evitar dois motores decidindo o mesmo pedido. Uma composição exige fronteiras documentadas e um único ponto decisório por operação.
- **Trivy × Semgrep:** complementares; Trivy cobre vulnerabilidades, imagens, IaC, secrets, licenças e SBOM; Semgrep agrega análise estática e fluxo de código. CE não deve ser confundida com a plataforma comercial.
- **IdP × Policy Engine:** autenticação responde quem é o ator e emite identidade/claims; autorização decide o que o ator pode fazer no contexto. Token/claim não substitui policy evaluation nem enforcement no destino.
- **Secret Manager × IdP:** cofre autentica workloads e distribui segredos; não deve se tornar diretório humano principal por conveniência.
- **Security scanners × governança:** ferramentas geram evidências/findings; classificação, risco aceito, exceções, bloqueios e aprovação continuam sob governança AIO/CEO.
### 24.5 Implicações para arquitetura AIO e UTI

1. **Identidade canônica:** definir IDs lógicos de usuário, agente, serviço, workload, tenant, projeto e ambiente independentes de Keycloak/authentik.
1. **Token contract:** definir claims mínimos, issuer, audience, scopes, actor/delegation, validade, revogação, rotação e auditoria; evitar acoplamento a schema proprietário de IdP.
1. **Secret contract:** interface lógica independente do fornecedor para obter segredo por identidade, recurso, escopo, TTL, versão e propósito; nenhum segredo em prompt, frontend, logs, Notion ou repositório.
1. **PolicyDecision contract:** padronizar request/response de decisão com principal, action, resource, context, decision, reason, policy version, obligations e correlation ID; motor substituível.
1. **PEP/PDP:** distinguir Policy Enforcement Point (onde a operação é bloqueada/permitida) de Policy Decision Point (OPA/Cedar). Se motor estiver indisponível, definir fail-closed para ações sensíveis.
1. **Supply chain:** incorporar SBOM, scanning de imagem/dependências/código/IaC, licença, assinatura/proveniência e triagem; Trivy e Semgrep geram evidência, não certificação.
1. **Gestão de chaves:** definir backup/recovery, custódia, rotação, separação de funções e recuperação de desastre antes de qualquer vault de produção.
1. **Agentes IA:** identidade não humana separada de usuário; tokens curtos, escopos mínimos, delegação explícita, revogação, isolamento por projeto e trilha. Agent account Enterprise ou Agent Vault não são arquitetura aprovada por si só.
1. **Licenciamento:** confirmar licença por diretório, módulo, pacote, plugin, regra e serviço; MIT/Apache/MPL/LGPL não são equivalentes. Recursos Enterprise e SaaS devem ser segregados do core OSS.
1. **Saída e recuperação:** exportar realms/flows/clients, policies, secrets sem expor plaintext indevido, recipients, metadados KMS, regras, SBOMs e logs; documentar substituição de issuer, vault, policy engine e scanners.
1. **Segurança de administração:** contas break-glass, MFA forte, menor privilégio, rotação de admin secrets, logs append-only, alertas e recuperação precisam de desenho independente.
1. **Privacidade e jurisdição:** avaliar residência, telemetria, retenção, provedores KMS, SaaS e transferência internacional antes de uso real.
### 24.6 Lacunas e evidências necessárias

- Fixar tags, commits, imagens e versões de componentes/SDKs para cada candidato; versões acima são retrato das páginas oficiais consultadas, não baseline homologado.
- Confirmar matriz de suporte, políticas de atualização, advisories, CVEs, hardening guides e SBOM de cada release candidata.
- Comparar recursos gratuitos versus Enterprise/Cloud, limites de usuários, projetos, agentes, workloads, integrações, logs e retenção.
- Analisar HA, backups, restore, key recovery, disaster recovery, performance e isolamento multi-tenant.
- Definir identidade não humana e delegação para agentes AIO sem reutilizar credenciais humanas.
- Mapear integração documental com AIOX, Paperclip, Orca, PostgreSQL/Supabase, ANOA e pipelines; nenhum adapter, conector ou fluxo integrado foi comprovado nesta rodada.
- Elaborar matriz de ameaças e testes negativos futuros: token expirado/revogado, tenant cruzado, grant excessivo, secret leakage, policy engine indisponível, assinatura inválida, feed desatualizado, bypass de enforcement e perda de chaves.
- Revisar licenças para uso interno versus oferta de produto/serviço AIO a clientes, com parecer especializado antes de incorporação comercial.
### 24.7 Conclusão da rodada

A família não é uma única camada. Leitura inicial:

- **Keycloak e authentik:** alternativas de IdP; Keycloak é candidato forte para identidade institucional baseada em padrões; authentik merece comparação funcional e operacional considerando OSS/Enterprise.
- **OpenBao e Infisical:** alternativas com sobreposição parcial na gestão de segredos; OpenBao como vault/engine de secrets e criptografia; Infisical como plataforma dev-first com integrações e recursos orientados a agentes.
- **OPA e Cedar:** motores de políticas com escopos diferentes; OPA para policy-as-code geral e Cedar para autorização fina de aplicações. Contratos canônicos devem permitir substituição.
- **Trivy e Semgrep:** ferramentas complementares; Trivy com cobertura ampla de artefatos/IaC/SBOM; Semgrep para análise estática de código, separando CE da plataforma paga.
- **SOPS:** complemento para arquivos cifrados e versionados, sem substituir gestão dinâmica de segredos.
**Nenhuma ferramenta foi selecionada, instalada, configurada ou homologada.** Recomendação documental: manter a arquitetura AIO independente de fornecedor e avançar para cenários de composição somente depois de definir contratos canônicos de identidade, segredo, autorização e evidência de segurança.

**Estados:** APPROVED — investigação documental desta família; DOCUMENTED — perfis e matriz preparados; IMPLEMENTED — somente documentação; TESTED — não executado; VERIFIED — pendente de readback desta atualização; SYNCED — não realizado.

**Próxima ação:** investigar a família de observabilidade, avaliação e qualidade (OpenTelemetry, Prometheus, Grafana, Loki, Jaeger, Langfuse, Arize Phoenix, PostHog e Sentry), separando telemetria técnica, observabilidade de agentes/LLMs, analytics de produto e auditoria institucional.

Sem instalação, configuração, credenciais, integrações, testes dinâmicos, provisionamento ou despesas.

### 24.8 Verificação documental da gravação

- **Readback:** concluído em 2026-11-23; a página canônica foi relida após a inserção.
- **Conferência:** confirmadas a seção 24, os nove perfis individuais (Keycloak, authentik, OpenBao, Infisical, OPA, Cedar, Trivy, Semgrep e SOPS), a matriz preliminar, a análise de complementaridade, as implicações UTI, as lacunas e a conclusão.
- **Estado atualizado:** DOCUMENTED — concluído; VERIFIED — readback do conteúdo inserido confirmado; IMPLEMENTED — somente documentação; TESTED — não executado; SYNCED — não realizado.
- **Limite da verificação:** readback confirma presença e persistência textual no Notion; não constitui auditoria jurídica de licenças, validação independente de cada versão, teste técnico, homologação de segurança ou prova de integração.
## 25. Fase 2 — investigação individual da família D: observabilidade, avaliação e qualidade — 2026-11-23

**Escopo:** investigação documental individual de OpenTelemetry, Prometheus, Grafana, Loki, Jaeger, Langfuse, Arize Phoenix, PostHog e Sentry. A família foi separada em telemetria/observabilidade técnica, observabilidade e avaliação de IA, analytics de produto e monitoramento de erros/aplicações. Os candidatos não são substitutos universais entre si. Esta seção não representa homologação, auditoria independente, teste técnico ou autorização de implantação.

### 25.1 Decomposição funcional

1. Instrumentação e transporte de telemetria: geração, padronização, coleta, processamento e exportação de traces, metrics e logs.
1. Métricas e alertas: séries temporais, consultas, regras de alerta, exporters e monitoramento de infraestrutura/aplicações.
1. Visualização e exploração: dashboards, correlação de sinais, exploração e gestão de fontes de dados.
1. Logs e tracing distribuído: agregação, consulta, armazenamento e reconstrução de caminhos entre serviços.
1. Observabilidade e avaliação de IA/LLMs: traces de prompts, modelos, agentes, tokens, custos, datasets, experimentos, avaliações automáticas e humanas.
1. Analytics de produto: eventos, funis, retenção, session replay, feature flags, experimentos e feedback.
1. Erros e performance de aplicações: exceptions, stack traces, releases, regressões, performance e alertas.
### 25.2 Perfis individuais

#### A. OpenTelemetry — padrão e framework neutro de instrumentação

- **Função:** projeto/framework open source e vendor-neutral para gerar, coletar e exportar traces, metrics e logs. Não é backend de armazenamento nem ferramenta de visualização.
- **Capacidades:** APIs/SDKs, auto-instrumentação, semantic conventions, OTLP e OpenTelemetry Collector. O Collector recebe, processa e exporta telemetria para múltiplos destinos; pipelines usam receivers, processors e exporters, com suporte a filtros, batching, retries, criptografia e remoção de dados sensíveis conforme componentes/configuração.
- **Licença:** Apache License 2.0 para os principais projetos; verificar licença individual de contribuições, componentes e distribuições específicas.
- **Versão de referência:** OpenTelemetry Collector v0.165.0 (release de 06/11/2026, conforme release oficial consultada). Semantic Conventions 1.45.0 identificadas na documentação. Não há uma única versão universal para todos os SDKs, APIs, contribuições e Collector distributions.
- **Nativo/externo:** instrumentação, protocolos, SDKs e Collector são componentes OpenTelemetry. Persistência, consultas, dashboards, alertas e avaliação de qualidade são fornecidos por backends especializados.
- **Custos/limites:** software OSS; instrumentar aplicações, operar collectors, processar volume, armazenar telemetria e controlar cardinalidade/retention geram custo. Auto-instrumentação não garante cobertura semântica completa nem contexto de negócio correto.
- **Portabilidade/risco:** principal vantagem é desacoplar a aplicação de um fornecedor/backend. Semantic conventions, OTLP e pipelines padronizados reduzem lock-in; extensões proprietárias, atributos customizados e agentes específicos podem reintroduzi-lo.
- **Enquadramento:** candidato **Principal e transversal** como contrato de instrumentação/telemetria AIO, não como backend único.
- **Fontes oficiais:** What is OpenTelemetry, Collector, Collector architecture, Semantic Conventions, Collector releases.
#### B. Prometheus — métricas, consultas e alertas

- **Função:** sistema de monitoramento e time-series database (TSDB), orientado a métricas numéricas multidimensionais.
- **Capacidades:** coleta baseada em scraping, modelo de séries temporais com labels, PromQL, regras de recording/alerting, service discovery, exporters e integração com Alertmanager para agrupamento, deduplicação e roteamento de alertas.
- **Licença:** Apache License 2.0 no projeto principal.
- **Versão de referência:** Prometheus 3.16.0, release de 04/11/2026; Alertmanager 0.35.0, release de 09/11/2026, segundo a página oficial de downloads.
- **Nativo/externo:** TSDB, scrape, PromQL, regras, API e integração com Alertmanager são funções do ecossistema. Exporters e integrações variam em manutenção e autoria; storage remoto e retenção de longo prazo podem depender de soluções adicionais.
- **Custos/limites:** software OSS; custos de CPU, RAM, disco, retenção, alta disponibilidade, remote write, cardinalidade e operação. Labels com alta cardinalidade podem elevar consumo e degradar desempenho.
- **Portabilidade/risco:** PromQL e ecossistema amplamente adotados favorecem portabilidade. Regras, exporters e labels proprietários exigem inventário e migração.
- **Enquadramento:** candidato **Principal** para métricas técnicas e alertas de infraestrutura/aplicações.
- **Fontes oficiais:** Download/releases, documentação, Alertmanager, repositório/licença.
#### C. Grafana — visualização, exploração e alerting

- **Função:** plataforma de dashboards e exploração de dados de observabilidade, com múltiplas fontes de dados.
- **Capacidades:** painéis, consultas, alerting, Explore, plugins, permissões, data sources e correlação visual de métricas, logs e traces. Grafana OSS inclui funções centrais de visualização, alerting e data sources.
- **Licença:** Grafana OSS sob AGPLv3. A edição Enterprise e plugins Enterprise acrescentam funcionalidades e suporte comerciais; não presumir que todos os plugins ou recursos de gestão estejam sob licença OSS.
- **Versão de referência:** Grafana OSS 13.3.1, release de 10/11/2026, indicada na página oficial de downloads.
- **Nativo/externo:** dashboards, UI, alerting e data-source framework fazem parte do Grafana. Dados e mecanismos de consulta residem em backends como Prometheus, Loki, Tempo, Jaeger ou serviços externos. Plugins podem ser comunitários, oficiais ou comerciais.
- **Custos/limites:** OSS self-hosted não cobra licença, mas infraestrutura, armazenamento dos backends, manutenção, plugins e suporte podem gerar custos. Grafana Cloud possui tiers e cobrança conforme uso.
- **Portabilidade/risco:** dashboards JSON e múltiplos data sources ajudam a trocar backends; plugins, alert rules, transformations, alert contact points e recursos Enterprise podem criar acoplamento.
- **Enquadramento:** candidato **Principal** como camada de visualização/consulta de observabilidade técnica; não substitui TSDB, log store ou trace backend.
- **Fontes oficiais:** Grafana OSS, download/licença/versão, licensing, documentação.
#### D. Loki — agregação e consulta de logs

- **Função:** sistema de agregação de logs escalável, com modelo de indexação centrado em labels e armazenamento de chunks comprimidos.
- **Capacidades:** LogQL, ingestão distribuída, single-binary e modos escaláveis, object storage e integração com Grafana. Loki indexa metadados/labels dos streams, não o conteúdo completo de cada linha; structured metadata pode carregar atributos de alta cardinalidade sem criar streams adicionais.
- **Licença:** AGPLv3 no projeto OSS.
- **Versão de referência:** não fixada nesta rodada; documentação oficial é rolling/latest e a pesquisa não confirmou tag/release inequívoco para o snapshot. Registrar versão exata por tag/commit/imagem na etapa de baseline.
- **Nativo/externo:** ingestão, LogQL, componentes de armazenamento/consulta e integração Grafana são nativos. Object storage, agentes/collectors e retenção/backup dependem da arquitetura escolhida.
- **Custos/limites:** software OSS; object storage, ingestão, retenção, indexação, replicação, operação e consultas têm custo. Cardinalidade excessiva de labels é risco central: labels de alta cardinalidade (request ID, user ID, trace ID, IP) podem causar explosão de streams e degradar desempenho/custo.
- **Portabilidade/risco:** LogQL e object storage reduzem parte do lock-in; schema de labels, regras de retenção, pipelines de ingestão e APIs precisam de plano de saída.
- **Enquadramento:** candidato **Principal/Complementar** para logs quando houver requisito de stack integrada a Grafana/Prometheus; comparar com backends alternativos antes de fixar arquitetura.
- **Fontes oficiais:** Loki documentation, architecture, Loki OSS/licença.
#### E. Jaeger — tracing distribuído

- **Função:** plataforma de tracing distribuído para receber, armazenar, consultar e visualizar spans e traces de sistemas distribuídos.
- **Capacidades:** collector, query/UI, ingester e modos all-in-one; Jaeger v2 é baseado no framework OpenTelemetry Collector e pode ser configurado em diferentes papéis. Suporta integração com OpenTelemetry e backends de armazenamento compatíveis.
- **Licença:** Apache License 2.0 no projeto Jaeger.
- **Versão de referência:** Jaeger 2.23.0, indicada como latest na página oficial consultada. Jaeger v1 chegou ao fim de vida em 31/12/2025 e não recebe mais atualizações.
- **Nativo/externo:** tracing, ingestão, query e UI são nativos. Persistência durável depende do backend configurado; memória é útil para demonstração, não como persistência de produção. O Collector OpenTelemetry pode ficar à frente para coletar métricas/logs, enriquecer e processar traces.
- **Custos/limites:** OSS; backend, storage, retenção, sampling, ingestão e operação são custos. Jaeger é especializado em traces, não substitui plataforma de métricas ou logs.
- **Portabilidade/risco:** OpenTelemetry/OTLP e storage abstraído ajudam a substituir componentes; instrumentação, sampling e query APIs devem ser mapeados. Não manter arquiteturas Jaeger v1 legadas como baseline.
- **Enquadramento:** candidato **Principal/Alternativa** para trace backend; comparar com Grafana Tempo, que também recebe protocolos OpenTelemetry/Jaeger/Zipkin e usa object storage, antes de escolher.
- **Fontes oficiais:** Jaeger architecture, download e fim de vida v1, repositório/licença.
#### F. Langfuse — observabilidade e avaliação de LLMs/agentes

- **Função:** plataforma para observabilidade de aplicações LLM e agentes, prompt management e avaliação.
- **Capacidades:** traces e graphs de agentes, sessões, usuário, tokens/custos, SDKs, integração OpenTelemetry, datasets, experiments, evaluation scores, LLM-as-a-judge, human annotation, prompt versioning/playground, dashboards e APIs.
- **Licença:** MIT para o core Open Source conforme página oficial de pricing/self-host. Recursos Enterprise, suporte, SSO/RBAC avançado, audit logs, retenção e alguns recursos de armazenamento/gestão são separados.
- **Versão de referência:** Langfuse v4.83.0, release de 19/11/2026, conforme repositório oficial consultado. A linha v4 adiciona mudanças relevantes em APIs e observabilidade; fixar versão e revisar migrações antes de qualquer uso.
- **Nativo/externo:** observabilidade, avaliação, prompts, datasets e APIs centrais são parte do core. Arquitetura self-hosted envolve aplicações Web/Worker, PostgreSQL transacional, ClickHouse para traces/observações/scores, Redis/Valkey para filas/cache e S3/blob storage para eventos e anexos. LLM-as-a-judge exige provedor/modelo externo e gera custo variável. AI Gateway é opcional e identificado como beta na arquitetura consultada.
- **Custos/limites:** core self-hosted MIT anunciado como gratuito e sem limites de uso do produto; infraestrutura e componentes de dados são responsabilidade do operador. Cloud e Enterprise têm planos comerciais; ClickHouse Cloud/BYOC/private pode acrescentar custos.
- **Portabilidade/risco:** SDKs e uso de OpenTelemetry ajudam a exportar/instrumentar; traces, datasets, prompts, scores e anexos precisam de exportação e plano de saída. O stack de dependências é considerável para self-host.
- **Enquadramento:** candidato **Principal** para observabilidade/evaluation de agentes AIO, sujeito a avaliação de custo total, segurança, isolamento multi-tenant e governança de dados.
- **Fontes oficiais:** pricing/self-host, architecture, releases, documentation.
#### G. Arize Phoenix — observabilidade, experimentação e avaliação de IA

- **Função:** plataforma de observabilidade e avaliação de aplicações LLM/RAG/agentes, com tracing baseado em OpenTelemetry/OpenInference.
- **Capacidades:** tracing, evaluations de respostas e retrieval, datasets versionados, experiments, playground, prompt management, debugging, integração com frameworks/model providers e Remote MCP Server para consultar traces/datasets/experiments.
- **Licença:** Elastic License 2.0 (ELv2), conforme documentação oficial de self-hosting. Self-hosting próprio é permitido gratuitamente; ELv2 não é licença aprovada pela OSI e contém restrições específicas, inclusive sobre oferecer o produto como serviço gerenciado concorrente. Não classificar Phoenix como Apache/MIT ou open source OSI sem ressalva.
- **Versão de referência:** arize-phoenix v22.0.1, release de 21/11/2026, conforme página oficial de releases.
- **Nativo/externo:** UI, collector de traces, evaluations, datasets e experiments são parte da plataforma. Storage pode ser SQLite para desenvolvimento/uso single-user ou PostgreSQL para produção, concorrência e backup. Arize AX é oferta gerenciada/comercial separada e usa infraestrutura de dados proprietária.
- **Custos/limites:** self-host Phoenix sem custo de licença, mas exige infraestrutura e operação. Model-based evaluations podem consumir APIs/modelos pagos. Para escala analítica superior, a própria documentação aponta Arize AX com banco OLAP proprietário.
- **Portabilidade/risco:** OpenTelemetry/OpenInference, REST APIs e datasets ajudam a reduzir lock-in. Phoenix é single-tenant por instância segundo a arquitetura consultada; para múltiplas equipes, usar instâncias separadas ou isolamento por schema requer desenho explícito. Recursos futuros de tags não devem ser tratados como disponíveis.
- **Enquadramento:** candidato **Principal/Alternativa** para avaliação e tracing de IA; comparar com Langfuse por profundidade de prompt management, custos, isolamento, licença e modelo de operação.
- **Fontes oficiais:** GitHub Phoenix, license, self-host architecture, releases.
#### H. PostHog — product analytics e plataforma de produto

- **Função:** suíte de analytics e ferramentas de produto, com eventos, comportamento, experimentos e recursos adicionais.
- **Capacidades:** product/web analytics, funnels, retention, session replay, feature flags, experiments, error tracking, surveys, workflows, logs, AI observability e avaliações, com disponibilidade e limites que variam por produto/plano.
- **Licença:** self-hosted hobby deployment anunciado sob MIT. A licença e os termos de cada componente devem ser verificados separadamente antes de redistribuição ou incorporação em oferta comercial.
- **Versão de referência:** self-hosted não tem releases versionadas convencionais segundo a documentação; imagens são atualizadas continuamente a partir do branch master. Isso impede tratar um número de versão fixo como baseline estável sem registrar commit/digest da imagem.
- **Nativo/externo:** suite de analytics e produtos integrados é nativa. Self-hosted exige operar infraestrutura e stack de serviços; Cloud é a modalidade recomendada pelo próprio fornecedor para a maioria dos usuários.
- **Custos/limites:** plano Cloud gratuito consultado oferece mensalmente 1M analytics events, 5K session recordings, 1M feature flag requests, 100K exceptions, 1.500 survey responses e limites para outros produtos; limites são compartilhados por organização conforme produto. Self-hosting não cobra licença no deployment MIT, mas exige infraestrutura, atualizações e operação. O fornecedor informa que self-hosted não tem suporte oficial nem garantias de funcionamento.
- **Portabilidade/risco:** exportação de eventos ajuda, mas taxonomia, SDKs, feature flags, session replay e workflows podem criar acoplamento. O fornecedor não publica CVEs para a distribuição self-hosted porque não há versões fixas e recomenda manter a imagem latest; isso deve ser tratado como risco de atualização/controle de mudanças.
- **Enquadramento:** candidato **Principal/Complementar** para analytics de produto e experimentação; não confundir com observabilidade técnica institucional ou auditoria de agentes.
- **Fontes oficiais:** pricing, self-hosting, documentation.
#### I. Sentry — erros, exceptions e performance de aplicações

- **Função:** plataforma de monitoramento de erros e performance para aplicações, com captura de exceptions, stack traces, releases e regressões.
- **Capacidades:** SDKs por linguagem/plataforma, error tracking, performance tracing, profiling e alertas; recursos de IA/ML como Seer são disponibilizados no serviço comercial e não integram a edição self-hosted segundo a documentação consultada.
- **Licença:** Fair Source License (FSL) no código atual de Sentry. FSL não é licença OSI; a documentação informa conversão para Apache 2.0 após dois anos e restringe revenda do Sentry self-hosted como serviço e uso para competir diretamente com o fornecedor.
- **Versão de referência:** Sentry self-hosted 26.10.0, release de 16/10/2026 na página oficial consultada. A release exige atenção à migração PostgreSQL 14 para 18 e mudanças de armazenamento.
- **Nativo/externo:** SDKs, captura, processamento, UI e self-hosted stack são parte do produto. Self-hosted usa Docker/Compose e diversos serviços de suporte; storage, filas, banco e manutenção ficam sob responsabilidade do operador.
- **Custos/limites:** software self-hosted pode ser instalado sem pagar licença, mas exige recursos mínimos oficiais de 4 CPU cores, 16 GB RAM + 16 GB swap e 20 GB livres, com recomendação de 32 GB RAM. SaaS tem pricing por volume. Self-hosted não inclui billing/spike protection, Spend Allocation, Seer e alguns recursos fechados; suporte é comunitário e sem garantias.
- **Portabilidade/risco:** SDKs e exportações ajudam a sair, mas eventos, issue grouping, dashboards, alert rules e integrações são específicos. A manutenção self-hosted é pesada e pode tornar Cloud comercialmente mais atraente quando o volume cresce.
- **Enquadramento:** candidato **Principal/Complementar** para error tracking e performance; comparar com PostHog Error Tracking e soluções OpenTelemetry, evitando duplicar ingestão sem objetivo claro.
- **Fontes oficiais:** self-hosted docs/licensing, self-hosted releases, documentation.
### 25.3 Matriz preliminar de capacidade

### 25.4 Complementaridade, sobreposição e fronteiras

- **OpenTelemetry × backends:** OpenTelemetry padroniza geração/coleta/transporte; Prometheus, Loki, Jaeger/Tempo, Langfuse e outros armazenam, consultam ou avaliam dados. OTel não substitui esses backends.
- **Prometheus × Grafana:** Prometheus coleta e consulta métricas; Grafana visualiza e correlaciona. Não são concorrentes diretos.
- **Grafana × Loki × Jaeger/Tempo:** Grafana é frontend/exploração; Loki é backend de logs; Jaeger/Tempo são backends de traces. Podem compor stack, mas exigem storage, retenção, segurança e operação.
- **Jaeger × Tempo:** ambos atendem tracing distribuído. Jaeger v2 baseia-se no Collector OpenTelemetry; Tempo enfatiza armazenamento em object storage e integração com Grafana. Avaliar ingestão, query, sampling, custo, retenção, escala e licença antes de escolher.
- **Langfuse × Phoenix:** ambos oferecem tracing/evaluation/datasets/experiments para IA. Langfuse combina prompt management, observabilidade, evaluation e custos, com MIT core e stack self-host mais composta (Postgres, ClickHouse, Redis/Valkey, object storage). Phoenix oferece tracing/evaluation e deployment mais simples com SQLite/PostgreSQL, mas ELv2 e modelo single-tenant devem ser considerados. Não instalar ambos por padrão; comparar com casos de uso representativos.
- **PostHog × Sentry:** ambos podem capturar exceptions/erro; PostHog integra error tracking em suíte de analytics, enquanto Sentry é especializado em error/performance monitoring. Escolher fronteira de propriedade e evitar dois pipelines redundantes.
- **Observabilidade técnica × observabilidade de IA:** traces técnicos de serviços e spans de agentes podem compartilhar OpenTelemetry, mas dados de prompt/resposta, tokens, custos, avaliações e conteúdo do usuário exigem classificação, mascaramento, retenção e controles próprios.
- **Observabilidade × auditoria institucional:** telemetria é evidência operacional, não registro autoritativo de decisão/aprovação. Eventos de governança precisam de ledger/audit trail independente, append-only, com identidade, autoridade, correlação, integridade e retenção.
- **Métricas × analytics de produto:** métricas técnicas medem latência, erros, saturação e disponibilidade; analytics de produto mede eventos, funis, retenção e comportamento. Não misturar taxonomias nem usar analytics comportamental como prova de SLO.
- **OpenTelemetry × Langfuse/Phoenix:** integração OTLP facilita instrumentação e correlação, mas schemas de avaliação, prompt, custo e feedback continuam específicos das plataformas.
### 25.5 Implicações para arquitetura AIO e UTI

1. **Telemetry contract canônico:** padronizar trace_id, span_id, parent_span_id, service.name, service.version, deployment.environment, tenant_id lógico, project_id, agent_id, run_id, workflow_id, correlation_id e timestamps. IDs lógicos não devem depender de IDs internos do fornecedor.
1. **Sinais separados:** traces, metrics, logs, profiles, eventos de produto, avaliações de IA e eventos de auditoria devem ter contratos e políticas de retenção próprios.
1. **OpenTelemetry como camada neutra:** instrumentar e exportar para múltiplos backends quando necessário, sem amarrar aplicações a Grafana, Jaeger, Langfuse ou Phoenix.
1. **Data governance:** definir classificação, mascaramento/redaction, consentimento quando aplicável, retenção, residência, acesso e descarte. Prompts, respostas, dados pessoais, arquivos e headers podem conter segredos.
1. **Sampling e cardinalidade:** definir sampling head/tail, limites de atributos, cardinalidade de métricas/labels, labels de Loki, limites de ingestão e custo. Evitar user IDs, request IDs e trace IDs como labels de alta cardinalidade.
1. **SLO/SLI:** separar indicadores de disponibilidade, latência, erro e saturação de indicadores de produto, qualidade de respostas, groundedness, retrieval relevance, custo por execução e satisfação.
1. **Evaluation contract:** registrar dataset/version, input/output, evaluator/version, score, threshold, human review, model/provider/version, prompt version, latency, tokens, cost, trace/run correlation e resultado. Não tratar LLM-as-a-judge como verdade absoluta; calibrar contra revisão humana.
1. **Agent observability:** registrar agente, papel, versão, ferramenta, chamadas, permissões efetivas, handoffs, retries, budget, decisão e resultado. Mascarar conteúdo sensível e evitar armazenar credenciais ou payloads integrais sem necessidade.
1. **Auditoria independente:** ANOA/AIO governance não devem depender de retenção/availability de Grafana, Langfuse, Phoenix, PostHog ou Sentry. Telemetria pode referenciar eventos de auditoria, mas não os substitui.
1. **Storage e saída:** definir SoR por tipo de sinal, formato de exportação, retenção, backup/restore, replay, export de dashboards/alerts/datasets/evaluations e plano de migração entre backends.
1. **Licença e comercialização:** avaliar AGPLv3 (Grafana/Loki), ELv2 (Phoenix), FSL (Sentry), MIT (Langfuse core/PostHog self-host) e Apache 2.0 (Prometheus/OpenTelemetry/Jaeger), incluindo plugins, extensões, distribuição e oferta como serviço a clientes.
1. **Custo total:** incluir ingestão, cardinalidade, sampling, armazenamento, egress, compute, object storage, ClickHouse/Postgres, retenção, backup, operação, suporte, SaaS e APIs/modelos externos.
1. **Observabilidade do próprio sistema:** monitorar collectors, pipelines, exporters, filas, backends, atraso de ingestão, perda de dados, falhas de export, quotas e alert routing; evitar depender exclusivamente da mesma stack que está sendo monitorada.
### 25.6 Lacunas e evidências necessárias

- Fixar tags/commits/digests e versões de cada SDK, Collector distribution, exporter, plugin, chart e container; algumas ferramentas não têm versão única ou releases fixas para self-host.
- Confirmar licenças de cada componente, plugin, extensão, regra, SDK e integração, em especial AGPLv3, ELv2 e FSL, antes de incorporar em produtos AIO para clientes.
- Comparar Prometheus com alternativas de métricas/long-term storage; Grafana Loki com alternativas de logs; Jaeger com Tempo e outras opções de tracing.
- Comparar Langfuse e Phoenix por traces, avaliação offline/online, datasets, prompt management, multi-tenant, RBAC, mascaramento, retenção, exportação, APIs, custo e qualidade de evidência.
- Validar cobertura de frameworks/SDKs AIOX, Paperclip, Orca e runtimes de agentes sem presumir integrações nativas.
- Avaliar ingestão e custo em escala: volume de spans, métricas, logs, eventos, gravações, retenção e sampling.
- Definir segurança de dados observados: secrets, prompts, PII, tenant isolation, RBAC, audit logs, TLS, encryption at rest, backup e restore.
- Definir SLOs e critérios de avaliação AIO: disponibilidade, confiabilidade, latência, qualidade, groundedness, custo, segurança, experiência do usuário e regressões.
- Avaliar PostHog self-hosted como opção documental, mas registrar que o fornecedor não oferece suporte/garantias para self-host e não usa releases fixas tradicionais.
- Avaliar Sentry self-hosted com custo de infraestrutura e restrições FSL, distinguindo features Cloud/Enterprise ausentes no self-host.
- Planejar exportação/replay de traces, métricas, logs, datasets, avaliações, eventos e dashboards; nenhuma portabilidade ponta a ponta foi testada nesta rodada.
### 25.7 Conclusão da rodada

A família é composta por camadas e domínios distintos:

- **OpenTelemetry:** principal contrato/framework neutro para instrumentação e transporte; não é backend.
- **Prometheus:** principal candidato para métricas técnicas e alertas.
- **Grafana:** principal camada de visualização e exploração; AGPLv3 e plugins exigem atenção de licença.
- **Loki:** candidato para logs em stack Grafana; controlar labels/cardinalidade e object storage.
- **Jaeger:** candidato para tracing distribuído; v2 é baseado em OpenTelemetry Collector, v1 está EOL. Comparar com Grafana Tempo antes de decisão.
- **Langfuse:** candidato forte para observabilidade, prompts e evaluation de agentes; core MIT, mas self-host requer stack de dados relevante.
- **Arize Phoenix:** candidato forte para tracing/evaluation de IA; self-host gratuito, mas ELv2 não é licença OSI e instância é single-tenant por padrão.
- **PostHog:** candidato para analytics de produto, experimentos e session replay; self-host MIT, mas sem suporte/garantias oficiais e sem release fixa tradicional.
- **Sentry:** candidato especializado em erros/performance; self-host FSL e operação pesada, com diferenças relevantes em relação ao SaaS.
**Nenhuma ferramenta foi selecionada, instalada, configurada, integrada ou homologada.** Recomendação documental: adotar OpenTelemetry como eixo neutro de instrumentação a ser especificado; manter escolha de backends em aberto; não confundir telemetria operacional, avaliação de IA, analytics de produto e auditoria institucional. Para AIO, a arquitetura deverá correlacionar esses domínios sem torná-los um único banco ou autoridade.

**Estados:** APPROVED — investigação documental desta família; DOCUMENTED — perfis e matriz preparados; IMPLEMENTED — somente documentação; TESTED — não executado; VERIFIED — pendente de readback desta atualização; SYNCED — não realizado.

**Próxima ação recomendada:** consolidar uma matriz transversal das famílias B, C e D (orquestração, inteligência/memória, dados/backend, identidade/segurança e observabilidade/qualidade), identificando contratos canônicos, sobreposições, dependências e gaps que podem exigir desenvolvimento AIO. A consolidação deverá ser documental e não escolher stack nem autorizar integração.

Sem instalação, configuração, credenciais, integrações, testes dinâmicos, provisionamento ou despesas.

### 25.8 Verificação documental da gravação

- **Readback:** concluído em 2026-11-23; a página canônica foi relida após a inserção.
- **Conferência:** confirmadas a seção 25, os nove perfis individuais (OpenTelemetry, Prometheus, Grafana, Loki, Jaeger, Langfuse, Arize Phoenix, PostHog e Sentry), a matriz preliminar, a análise de complementaridade, as implicações UTI, as lacunas e a conclusão.
- **Estado atualizado:** DOCUMENTED — concluído; VERIFIED — readback do conteúdo inserido confirmado; IMPLEMENTED — somente documentação; TESTED — não executado; SYNCED — não realizado.
- **Limite da verificação:** readback confirma presença e persistência textual no Notion; não constitui auditoria independente de licenças, validação independente de cada versão, teste técnico, homologação de segurança ou prova de integração.
## 26. Consolidação transversal das famílias B, C e D — contratos, complementaridade, dependências e gaps — 2026-11-23

**Autoridade:** CEO. **Natureza:** consolidação documental e arquitetural das pesquisas das seções 21–25. **Escopo reconciliado:** (i) engenharia e orquestração/workflows; (ii) inteligência, modelos e memória; (iii) dados e backend; (iv) identidade, autorização e segurança; (v) observabilidade, avaliação e qualidade. A nomenclatura B/C/D é preservada como agrupamento do programa de garimpo; os cinco domínios são discriminados para não ocultar subfamílias já investigadas.

**Limite:** esta matriz não escolhe stack, fornecedor, runtime, SoR, produto, contrato comercial ou arquitetura de produção. Não homologa ferramentas, não comprova integrações e não autoriza instalação, configuração, credenciais, migração, teste dinâmico ou despesa. A diretriz UTI e a autoridade final do CEO permanecem superiores a qualquer escolha tecnológica.

### 26.1 Resultado executivo

A pesquisa indica que a arquitetura AIO deve ser organizada por **capacidades e contratos canônicos**, não por uma pilha fixa de fornecedores. As ferramentas analisadas são componentes possíveis em diferentes camadas e níveis de maturidade; nenhuma delas deve se tornar dona da identidade AIO, da autoridade de decisão, do registro institucional, dos dados canônicos ou da continuidade do ecossistema.

A composição lógica que emerge, ainda como proposta documental, é:

1. **AIO Institutional Control & Governance:** autoridade, políticas, catálogo lógico, IDs, contratos, SoR/ownership, aprovações, ledger de decisões e limites de execução. Não delegar autoridade institucional a motor de orquestração ou backend de observabilidade.
1. **Operational Orchestration:** scheduling, dispatch, dependências, filas, handoffs, retries, execução e reconciliação de Runs. Paperclip é candidato estratégico já estudado; AIOX e Orca têm papéis e capacidades que precisam ser separados por evidência. Uma Run deve ter uma única autoridade de scheduling/dispatch.
1. **Engineering & Execution Environment:** IDE/ADE, CLI, runtime de agentes, worktrees, terminal, browser, ferramentas de desenvolvimento e execução. Orca Dev e AIOX são candidatos em investigação; compatibilidade declarada não equivale a integração pronta.
1. **Model & Intelligence Gateway:** seleção/roteamento de modelos, inferência, quotas, budgets, telemetria de uso e isolamento de provedores. Ollama/vLLM e LiteLLM têm papéis distintos; modelos e provedores permanecem substituíveis.
1. **Knowledge, Retrieval & Memory:** ingestão, parsing, indexação, retrieval, memória de curto/longo prazo, grafo, proveniência, atualização e reconciliação. Haystack/LlamaIndex, Mem0/Graphiti e Qdrant/Weaviate são opções de capacidades diferentes.
1. **Data & Application Services:** SoR relacional, APIs, autenticação de aplicação, storage, eventos e serviços de backend. PostgreSQL, Supabase, Appwrite, Directus, Baserow/NocoDB e Hasura ocupam papéis diferentes; não devem ser empilhados sem requisito.
1. **Identity, Secrets & Policy Enforcement:** identidade humana/de agente, autenticação, autorização, segredos, políticas, scanning e supply-chain security. Keycloak/authentik, OpenBao/Infisical, OPA/Cedar, Trivy/Semgrep/SOPS são capacidades complementares ou alternativas dentro de domínios específicos.
1. **Observability, Evaluation & Quality:** telemetria, métricas, logs, traces, analytics, avaliação de agentes/LLMs, qualidade e error tracking. OpenTelemetry, Prometheus, Grafana, Loki, Jaeger/Tempo, Langfuse/Phoenix, PostHog e Sentry não são intercambiáveis.
1. **Independent Audit & Economic Intelligence:** ledger de autoridade/decisões, evidências, custo por agente/Run/projeto, qualidade e valor. Telemetria e dashboards podem alimentar esta camada, mas não substituem o registro autoritativo nem provam autorização.
A arquitetura deve permitir que cada capacidade seja fornecida por ferramenta externa, combinação de ferramentas ou componente próprio, desde que contratos, segurança, custo, portabilidade e saída sejam demonstrados.

### 26.2 Matriz de capacidades e candidatos

**Leitura da matriz:** “Principal”, “Complementar”, “Alternativa” e “HOLD” são classificações preliminares por capacidade, não adoção, homologação ou prioridade de compra. “Candidato” não significa que integração ou compatibilidade AIO tenha sido comprovada.

### 26.3 Contratos canônicos transversais necessários

A pesquisa aponta os seguintes contratos lógicos como trabalho arquitetural AIO. São requisitos a especificar; não são schemas congelados nem APIs implementadas.

**CT-01 — Identidade e autoridade**

- Identificadores lógicos para principal, tipo de principal, owner humano, agente, papel, organização e tenant.
- Separar identidade lógica AIO de subject/user IDs, tenant IDs, group IDs e tokens proprietários de cada ferramenta.
- Registrar emissor, método de autenticação, validade, audience, escopo e contexto de delegação.
- CEO e políticas AIO continuam sendo autoridade institucional; IdP autentica, policy engine avalia, motor executa somente o que foi autorizado.
**CT-02 — Run, workflow e execução**

- Identificadores para Run, workflow, task, step, attempt, parent Run, correlation e idempotency.
- Estados canônicos, timestamps, owner, prioridade, budget, deadline, dependências, handoffs, retries, resultado, falha e reconciliação.
- Um único scheduler/dispatcher autorizado por Run. Retry exige idempotência e estado conhecido; OUTCOME_UNKNOWN exige reconciliação antes de repetir.
- IDs e estados internos de Paperclip, AIOX, Orca ou outros engines ficam atrás de adaptadores.
**CT-03 — Tool/Connector invocation**

- Identificadores de tool, versão, conector, operação, provedor, request, Run, principal e contexto de permissão.
- Contrato de entrada/saída versionado, declaração de capacidade, timeout, rate limit, idempotência, classificação de dados, resultado e evidência.
- Separar autorização do agente, credencial do conector e ferramenta executora; nenhuma credencial no frontend ou no contexto textual do agente.
**CT-04 — Modelo, inferência e custo**

- Identificadores de modelo, provedor, versão, rota, prompt e budget; registrar tokens, latência, valor, moeda e fonte.
- Distinguir custo cotado, estimado, observado, faturado e imputado. Registrar fonte, timestamp e método de atribuição.
- Gateway de modelos não é autoridade orçamentária; budget gate e ledger AIO permanecem independentes.
**CT-05 — Conhecimento, memória e proveniência**

- Identificadores de fonte, documento, chunk, memória, entidade, relação e versão; hash, URI de origem, datas de observação/validade/ingestão.
- Registrar origem, proprietário, permissão, classificação, confiança, transformação, versão, validade temporal, referência de citação e política de atualização.
- Retrieval, memória e grafo não podem apagar a origem nem converter inferência em fato sem rotulagem.
- Atualizações preservam histórico e registram conflitos; evitar duplicação e memória órfã.
**CT-06 — Dados, APIs e eventos**

- Identificadores de recurso, domínio, owner, versão de schema, evento, tipo, data de ocorrência/registro e sistema de origem.
- Declarar SoR e ownership por domínio; APIs e projeções não assumem autoridade sobre a fonte.
- Definir exportação de registros, schemas, relações, arquivos, policies, usuários, eventos, histórico e metadados.
- Separar transação, evento de domínio, projeção analítica, cache e índice de busca.
**CT-07 — Policy decision e enforcement**

- Registrar policy/version, subject, action, resource, context, decision, reason code, obligations e decision ID.
- Resultado explícito: allow/deny/indeterminate; falha de identidade/contexto/policy deve ser fail-closed para operações sensíveis.
- Registrar quem pediu, quem decidiu, qual policy/version e onde ocorreu enforcement.
- OPA/Cedar podem avaliar policy, mas o enforcement precisa existir no ponto de execução; policy documental não prova enforcement.
**CT-08 — Telemetria, avaliação e qualidade**

- Correlacionar trace/span/parent span, serviço/versão, ambiente, tenant/projeto/agente/Run/workflow e correlation ID.
- Separar traces, métricas, logs, profiles, eventos de produto, avaliações de IA e registros de auditoria.
- Evaluation record: dataset/versão, referências de input/output, evaluator/versão, score, threshold, revisão humana, modelo/provedor/versão, prompt/versão, latência, tokens, custo e resultado.
- Mascarar prompts, outputs, PII, headers e payloads; telemetria não pode vazar secrets nem tornar-se fonte autoritativa de decisão.
**CT-09 — Auditoria e evidência**

- Identificadores de audit event, ator, autoridade, ação, alvo, referência de decisão/evidência, timestamps, integridade e evento anterior.
- Registro append-only, identidade de origem, autoridade, contexto, correlação e integridade.
- Logs operacionais podem apontar para o ledger, mas não substituí-lo. Retenção, exportação e verificação devem ser independentes do fornecedor de observabilidade.
**CT-10 — Portabilidade e saída**

- Identificadores lógicos, provedor, objeto externo, adaptador, versão de contrato, formato de exportação, timestamp, checksum, migração e rollback.
- Para cada dependência: formato de exportação, completude, limites, custo de saída, dados não portáveis, migração, reconciliação, rollback e destino alternativo.
- Nenhum ID proprietário deve ser a única chave de um objeto AIO.
### 26.4 Fronteiras de autoridade e SoR

### 26.5 Dependências, riscos e controles transversais

1. **Lock-in por identidade:** IDs, grupos, roles, tokens e tenants proprietários podem contaminar todos os domínios. Controle: IDs lógicos AIO e mapeamento versionado.
1. **Lock-in por execução:** scheduler, estados, retries e histórico presos a um motor dificultam substituição. Controle: contrato de Run, adaptadores, export de histórico e plano de reconciliação.
1. **Lock-in por SDK/API:** uso direto de SDK proprietário em cada serviço amplia custo de migração. Controle: gateways/adapters proporcionais, sem criar camada abstrata desnecessária para toda função.
1. **Lock-in por dados:** Auth, Storage, Realtime, Functions, vector stores e metadata podem ser difíceis de exportar juntos. Controle: SoR por domínio, export testável, ownership e inventário de dependências.
1. **Lock-in por memória:** chunks, embeddings, graph edges, scores e IDs internos podem perder significado sem metadados e origem. Controle: guardar texto/fonte original, esquema, versão, proveniência e estratégia de reindexação.
1. **Lock-in por policy:** regras podem depender de sintaxe e runtime específico. Controle: policy-as-code versionada, suite de casos, decisão explicável e adaptador/enforcement identificado.
1. **Lock-in por telemetria:** dashboards, queries, alert rules, datasets e evaluation scores podem ser específicos. Controle: formatos exportáveis, contratos de sinais, datasets independentes e ledger separado.
1. **Exposição de segredos/dados:** logs e traces podem capturar tokens, prompts, PII, headers e payloads. Controle: classificação, minimização, redaction, allowlists, RBAC, retenção e testes negativos autorizados.
1. **Falha de isolamento multi-tenant:** filtros de aplicação, vector metadata ou dashboards não substituem enforcement no banco/backend. Controle: tenant boundary por camada e evidência específica de autorização.
1. **Dependência operacional de self-host:** software sem licença não significa custo total zero; compute, storage, HA, backup, upgrades, incident response e pessoal continuam necessários. Controle: TCO e carga operacional antes de adoção.
1. **Licença incompatível com comercialização:** AGPLv3, ELv2, FSL, SUL/MSCL e plugins proprietários exigem análise jurídica por modo de distribuição/serviço. Controle: SBOM, inventário de licenças por componente, versão e uso pretendido.
1. **Observabilidade confundida com governança:** dashboard ou log pode ser editável, incompleto ou retido por prazo limitado. Controle: ledger institucional independente, evidência referenciada e readback.
1. **Custo invisível de IA:** tokens, retries, loops, tool calls, embeddings, evals e gravações elevam consumo. Controle: budgets, quotas, limite por Run, atribuição e reconciliação.
1. **Atualização e supply chain:** tags mutáveis, imagens latest, plugins e dependências transitivas podem alterar comportamento. Controle: pin de versão/digest, SBOM, assinatura, scanning e change control.
1. **Integração não comprovada:** compatibilidade declarada, CLI, MCP, REST ou webhook não provam fluxo end-to-end. Controle: classificar cada ligação como nativa, extensão oficial, comunidade, customizada, experimental ou não comprovada; homologação exige autorização e evidência.
### 26.6 Gaps de desenvolvimento interno AIO — ainda não decisões de construir

Os gaps abaixo são **candidatos a especificação interna**, não autorização para desenvolver software nem prova de que não exista solução de mercado adequada. Antes de construir, comparar soluções existentes e validar se o gap é estratégico.

**Princípio de decisão:** primeiro usar capacidade existente quando adequada e sustentável; combinar quando houver fronteiras claras; adaptar com contratos neutros quando a diferença for pequena; construir apenas o núcleo estratégico ou gap comprovadamente não atendido. “Construir” pode significar adaptador, contrato, policy, registry ou camada de reconciliação — não necessariamente recriar um produto completo.

### 26.7 Priorização documental para a próxima rodada

**P0 — Contratos e fronteiras**

- Definir glossário e contratos conceituais para Identity, Principal, Agent, Tool, Connector, Run, Workflow, Event, Memory, Source, Dataset, Evaluation, Trace, Policy Decision, Audit Event, Cost Record e SoR.
- Mapear a autoridade por Run e evitar dupla orquestração.
- Definir SoR e ownership por domínio sem selecionar fornecedor.
- Definir separação entre telemetria operacional, avaliação, analytics e ledger institucional.
**P1 — Evidência de substituição**

- Matriz de portabilidade por candidato: dados, schemas, configurações, policies, usuários, credenciais, prompts, datasets, traces, métricas, logs e histórico.
- Plano de saída e dependências para cada candidato Principal ou Complementar.
- Comparação específica de alternativas S3, object storage e long-term metrics/logs, ainda incompleta.
- Revisão de licenças por uso interno, SaaS, distribuição e incorporação em produto AIO.
**P2 — Compatibilidade e risco**

- Mapear adapters e interfaces documentadas entre Paperclip, AIOX, Orca e frameworks/runtimes; não presumir que CLI/MCP/REST equivalem a integração validada.
- Mapear identidade de agentes, credenciais, policy enforcement e permissões efetivas por operação.
- Mapear telemetria/evaluation e segurança dos dados observados.
- Estimar custo total de self-host, cloud e manutenção; sem contratação ou teste.
### 26.8 Conclusão e decisões que permanecem abertas

**Conclusões documentais:**

- AIO deve possuir contratos e autoridade lógica próprios; ferramentas fornecem capacidades substituíveis.
- OpenTelemetry emerge como eixo neutro promissor para instrumentação, mas sua adoção formal e seu contrato AIO ainda não estão aprovados nesta matriz.
- PostgreSQL é base relacional neutra promissora; não há SoR/instância escolhida por esta consolidação.
- Identidade, autenticação, autorização, segredos e execução são fronteiras diferentes e devem continuar separadas.
- Orquestração operacional e autoridade institucional são diferentes; cada Run precisa de um único dispatcher autorizado.
- Observabilidade, avaliação de IA, analytics e auditoria institucional não podem ser fundidos em uma única fonte de verdade.
- O mercado oferece blocos reutilizáveis suficientes para evitar reconstrução indiscriminada; o trabalho AIO provável está em contratos, governança, integração, proveniência, atribuição econômica e portabilidade.
- Não há evidência nesta consolidação de integração end-to-end homologada entre AIOX, Paperclip, Orca, bancos, IdP, policy engines ou plataformas de observabilidade.
**Decisões reservadas ao CEO / não tomadas por esta matriz:**

- seleção/homologação de qualquer fornecedor ou stack;
- designação de autoridade operacional de produção por Run;
- escolha definitiva de SoR e provedores;
- congelamento de schemas/contratos técnicos;
- construção de componentes próprios;
- instalação, integração, concessão de credenciais, migração, testes dinâmicos, deploy, contratação ou gasto;
- aprovação de arquitetura de produção.
**Estados:** APPROVED — consolidação documental autorizada pelo CEO; DOCUMENTED — matriz transversal preparada; IMPLEMENTED — somente documentação; TESTED — não executado; VERIFIED — pendente de readback desta atualização; SYNCED — não realizado.

### 26.9 Verificação documental da gravação

- **Readback:** pendente até releitura após inserção.
- **Critério:** confirmar seção 26, cinco domínios, matriz de capacidades, dez contratos transversais, fronteiras de SoR/autoridade, riscos, gaps, priorização e decisões abertas.
- **Limite:** readback textual não é teste de compatibilidade, auditoria independente, homologação de fornecedor ou validação de arquitetura em runtime.
### 26.10 Verificação documental da gravação

- **Readback:** concluído em 2026-11-23; a página canônica foi relida após a inserção da seção 26.
- **Conferência:** confirmadas a matriz transversal dos cinco domínios, os candidatos por capacidade, os dez contratos conceituais, as fronteiras de autoridade/SoR, os riscos e controles, os gaps potenciais de desenvolvimento, a priorização documental e as decisões reservadas ao CEO.
- **Estado atualizado:** DOCUMENTED — concluído; VERIFIED — readback do conteúdo inserido confirmado; IMPLEMENTED — somente documentação; TESTED — não executado; SYNCED — não realizado.
- **Limite da verificação:** readback confirma presença e persistência textual no Notion; não comprova integração, compatibilidade, portabilidade testada, segurança efetiva, homologação de fornecedores ou funcionamento em runtime.
## 27. ADENDO — OpenCode e estratégia de alocação econômica de modelos — 2026-11-23

**Estado:** APPROVED — inclusão funcional do OpenCode e diretriz de alocação híbrida aprovadas pelo CEO nesta conversa; DOCUMENTED — registro neste adendo; IMPLEMENTED — somente documentação; TESTED — não executado; VERIFIED — readback pendente; SYNCED — não realizado.

### 27.1 OpenCode — classificação funcional

O OpenCode deve ser incluído no radar tecnológico em categoria distinta de servidores e gerenciadores de inferência:

- **Família:** agentes e ferramentas de desenvolvimento.
- **Papel a investigar:** agente/ambiente de programação que consome modelos e provedores de inferência, inclusive endpoints locais quando compatíveis.
- **Não confundir com:** gerenciamento/armazenamento de modelos locais (ex.: Ollama), serving de inferência de alto desempenho (ex.: vLLM) ou gateway/roteador de modelos (ex.: LiteLLM).
- **Relação com OpenBot:** o CEO relata utilizar OpenBot com recurso/capacidade OpenCode e ferramentas gratuitas disponíveis. Este é contexto de uso informado pelo usuário, não uma verificação técnica independente da configuração, dos recursos habilitados ou dos limites de cada ferramenta.
- **Estado do candidato:** DISCOVERED / EVALUATING; nenhuma adoção, integração, conexão ou homologação é inferida.
### 27.2 Diretriz aprovada — alocação híbrida de modelos por tarefa

O CEO aprovou a estratégia de distribuir tarefas conforme complexidade, capacidade necessária, qualidade exigida, privacidade, disponibilidade e custo, evitando consumir modelos premium em atividades que possam ser atendidas adequadamente por alternativas gratuitas, cotas gratuitas ou modelos locais.

Camadas conceituais:

1. **Camada econômica / rotinas:** modelos gratuitos, cotas gratuitas e modelos locais para tarefas rotineiras e de menor complexidade, quando avaliados como adequados — por exemplo, classificação, extração, organização, sumarização, pesquisa preliminar e rotinas delegáveis.
1. **Camada avançada / alta exigência:** Codex, Claude e outros modelos de maior capacidade para programação complexa, arquitetura, raciocínio difícil, análise crítica e tarefas cuja exigência justifique o uso.
1. **Camada de seleção e controle:** política AIO futura para encaminhar cada tarefa segundo classe, risco, qualidade mínima, dados permitidos, contexto, latência, disponibilidade, limites, custo e proveniência do modelo.
A separação é lógica e não exige dois provedores fixos. Modelos e provedores permanecem substituíveis. A seleção não deve depender exclusivamente de rótulos como “gratuito” ou “premium”: adequação deve ser demonstrada por tarefa e critérios de qualidade.

### 27.3 Controles econômicos e de qualidade

- Registrar separadamente software gratuito/open source, plano gratuito, créditos promocionais, cotas sujeitas a limites, uso local e consumo pago.
- Não tratar créditos, cotas ou endpoints gratuitos como ilimitados, permanentes ou garantidos.
- Considerar limites de requisições, tokens/contexto, velocidade, concorrência, disponibilidade, retenção, condições de uso e mudanças de entitlement.
- Definir fallback somente quando permitido pela política e sem alterar silenciosamente privacidade, jurisdição, custo, qualidade, retenção ou risco.
- Escalar tarefas sensíveis, críticas ou de alto impacto quando o modelo econômico não atingir o padrão de qualidade ou segurança.
- Manter orçamento, atribuição de custo e proveniência por tarefa/Run como requisitos da política AIO; nenhum gasto, upgrade ou contratação é autorizado por este adendo.
### 27.4 Itens de investigação ainda necessários

- Verificar documentação oficial, versões, licença, capacidades nativas e provedores suportados pelo OpenCode.
- Investigar a implementação concreta do recurso OpenCode no ambiente OpenBot do usuário, sem presumir que todas as funcionalidades ou provedores estão habilitados.
- Comparar OpenCode com outros agentes/IDEs e separar sobreposição de complementaridade.
- Mapear modelos e endpoints gratuitos/locais/remotos, limites reais e condições de uso.
- Derivar matriz tarefa × criticidade × qualidade mínima × classe de modelo × dados permitidos × custo/limite × fallback.
- Definir evidências e avaliação comparável antes de promover qualquer candidato.
### 27.5 Limites e não autorizações

Este adendo registra uma diretriz arquitetural e uma classificação de pesquisa. Não seleciona fornecedor ou modelo padrão, não configura roteamento, não concede grants ou credenciais, não conecta OpenCode/OpenBot a provedores, não instala ferramentas, não executa agentes, não habilita automações, não autoriza gasto, upgrade, migração, teste dinâmico, deploy ou produção.

**Critério de conclusão documental:** OpenCode classificado na família funcional correta; estratégia híbrida de alocação registrada; diferenças entre agente/desenvolvimento, gerenciamento de modelos, serving de inferência e roteamento preservadas; limites gratuitos e critérios de qualidade explicitados; investigações restantes rastreadas.

### 27.6 Verificação documental da gravação

- Readback realizado após a inserção: seção 27 e subseções 27.1–27.5 localizadas e conferidas no documento canônico.
- **DOCUMENTED:** confirmado.
- **VERIFIED:** readback textual confirmado para o conteúdo inserido.
- **IMPLEMENTED:** somente documentação; nenhuma implementação técnica.
- **TESTED:** não executado.
- **SYNCED:** não realizado.
- Limite: a conferência confirma presença e persistência textual no Notion; não verifica tecnicamente o OpenBot, OpenCode, provedores, modelos, cotas, compatibilidade ou desempenho.
## 28. ADENDO — Hermes Agent (Nous Research) no garimpo tecnológico — 2026-11-23

**Estado:** APPROVED — inclusão do Hermes Agent no radar tecnológico aprovada pelo CEO; DOCUMENTED — registro neste adendo; IMPLEMENTED — somente documentação; TESTED — não executado; VERIFIED — readback pendente; SYNCED — não realizado.

### 28.1 Identificação inequívoca

- **Produto:** Hermes Agent.
- **Autor/desenvolvedor:** Nous Research.
- **Repositório oficial:** https://github.com/NousResearch/hermes-agent
- **Documentação oficial:** https://hermes-agent.nousresearch.com/docs
- **Licença indicada no repositório:** MIT (confirmar a licença da versão/tag efetivamente avaliada antes de qualquer decisão de adoção).
- **Estado no catálogo:** DISCOVERED / EVALUATING — candidato incluído no garimpo, não aprovado para adoção ou execução.
**Desambiguação obrigatória:** este registro trata exclusivamente do **Hermes Agent da Nous Research**. Não é o projeto interno AIO-HERMES-ARCH-001, que possui escopo documental distinto de observação do Hub Runtime e preparação de evidências. Os dois nomes não representam o mesmo produto, componente, autoridade ou arquitetura.

### 28.2 Classificação funcional preliminar

- **Família principal:** Agent Ecosystem — agentes autônomos e ambientes de execução de agentes.
- **Famílias relacionadas:** workflows e automação; memória e Skills; delegação/subagentes; interfaces de comunicação; integração MCP; consumo/roteamento de modelos; backends de execução.
- **Papel a investigar:** plataforma de agente autônomo multifuncional, com capacidades declaradas de memória persistente, criação e evolução de Skills, agendamento Cron, delegação a subagentes, integração MCP, ferramentas e execução em diferentes backends.
- **Não classificar prematuramente como:** autoridade institucional AIO, substituto automático do AIO Hub, motor único de scheduling/dispatch para todas as Runs, ou substituto integral de Paperclip, AIOX, Orca Dev ou OpenCode.
### 28.3 Evidência oficial inicial — não equivale a homologação

A documentação e o repositório oficiais descrevem, entre outras capacidades:

- Interfaces CLI/Desktop e gateway para múltiplas plataformas de comunicação.
- Suporte a diferentes provedores e endpoints de modelos.
- Memória persistente, busca de sessões e sistema de Skills.
- Agendamento de automações por Cron.
- Delegação e paralelismo por subagentes.
- Integração com servidores MCP.
- Ferramentas e backends de terminal/execução, incluindo opções locais e isoladas.
Fontes primárias para investigação:

- Repositório oficial NousResearch/hermes-agent
- Documentação oficial Hermes Agent
As capacidades acima são declarações/documentação do fornecedor. Precisam ser verificadas por versão, configuração, licença, dependências, limites e evidência reproduzível. Não demonstram por si só isolamento suficiente, segurança, qualidade, disponibilidade, custo zero, compatibilidade AIO ou maturidade operacional.

### 28.4 Comparações obrigatórias no garimpo

Investigar Hermes em comparação e possível composição com:

- **Paperclip:** coordenação e orquestração operacional, scheduling/dispatch e governança de Runs.
- **AIOX:** framework/ambiente de engenharia e execução de agentes.
- **Orca Dev:** IDE/ADE, execução paralela e capacidades experimentais de orquestração.
- **OpenCode:** agente/ferramenta de desenvolvimento que consome provedores e modelos.
- **OpenBot:** ambiente atualmente utilizado pelo CEO; investigar a relação concreta com Hermes sem presumir integração ou equivalência.
- **Ollama / vLLM / LiteLLM:** execução/serving/roteamento de modelos, não agentes equivalentes ao Hermes.
A avaliação deve separar capacidades nativas, extensões oficiais, plugins de terceiros, integrações comunitárias, recursos experimentais e itens de roadmap. Para cada sobreposição, registrar se há complementaridade real ou redundância.

### 28.5 Critérios de investigação

1. Confirmar versão/tag, licença e política de releases.
1. Mapear arquitetura, ciclo do agente, estado, sessões, memória e persistência.
1. Avaliar Skills, subagentes, paralelismo, Cron, MCP e gateway.
1. Identificar exatamente quais backends de execução existem e que isolamento oferecem; não confundir workspaces/containers com sandbox de segurança sem evidência.
1. Mapear provedores, modelos locais/remotos, roteamento, fallback, limites e custos.
1. Avaliar segurança: aprovação de comandos, permissões, isolamento, segredos, rede, filesystem, auditoria e riscos de execução de ferramentas.
1. Avaliar operação: observabilidade, recuperação após falha, idempotência, concorrência, versionamento e portabilidade.
1. Comparar requisitos e capacidades com Paperclip, AIOX, Orca Dev, OpenCode e OpenBot.
1. Classificar por capacidade como Principal, Complementar, Alternativa ou Sobreposição não necessária, somente quando houver evidência suficiente.
1. Registrar gaps, dependências, custo total, recursos gratuitos de aprendizagem e plano de saída/substituição.
### 28.6 Limites e não autorizações

A inclusão no catálogo não aprova instalação, execução, criação de Bots/agentes, uso de credenciais, grants, conexão a MCP, integração com OpenBot ou outros componentes, automações agendadas, acesso a dados, testes dinâmicos, gastos, contratação, deploy ou produção. O Hermes permanece candidato em investigação; a autoridade institucional e as regras de uma única autoridade de scheduling/dispatch por Run permanecem inalteradas.

**Critério de conclusão documental:** Hermes Agent identificado sem ambiguidade, classificado na família funcional adequada, fontes oficiais vinculadas, comparações e critérios de investigação registrados, e distinção explícita em relação ao projeto interno AIO-HERMES preservada.

### 28.7 Verificação documental da gravação

- Readback realizado após a inserção: seção 28 e subseções 28.1–28.6 localizadas e conferidas no documento canônico.
- **DOCUMENTED:** confirmado.
- **VERIFIED:** readback textual confirmado para o conteúdo inserido.
- **IMPLEMENTED:** somente documentação; nenhuma implementação técnica.
- **TESTED:** não executado.
- **SYNCED:** não realizado.
- Limite: o readback confirma a presença do registro; não constitui auditoria técnica independente do Hermes Agent nem validação de suas capacidades em runtime.
## 29. ADENDO — Política inteligente de alocação de modelos e recursos de inferência — 2026-11-23

**Decisão:** APPROVED — o CEO aprovou a incorporação da política à Arquitetura de Referência Integrada e sua consolidação documental.
**Fonte arquitetural normativa de trabalho:** ARQ-001 — Arquitetura Consolidada do AIO Digital Office — v1.0, ADENDO 017.
**Relação com registros existentes:** complementa a estratégia híbrida já documentada na seção 27 (OpenCode e alocação econômica de modelos); não a substitui nem altera a classificação funcional de OpenCode, Ollama, vLLM ou LiteLLM.

### 29.1 Política consolidada

A alocação é por tarefa e requisitos, não por fornecedor. O objetivo é selecionar o menor custo total que satisfaça qualidade, segurança, privacidade, latência, disponibilidade, capacidade e limites autorizados.

A classificação considera tipo de trabalho, complexidade, criticidade, qualidade mínima, sensibilidade dos dados, autonomia permitida, contexto/modalidade, latência/throughput/concorrência e limite econômico.

Classes funcionais:

- **E — Econômica/rotineira:** modelos locais, gratuitos ou cotas gratuitas para tarefas de baixo risco, somente se a qualidade e os controles forem adequados.
- **S — Standard/equilibrada:** modelos de capacidade intermediária com equilíbrio de qualidade, contexto, latência e custo.
- **A — Avançada:** modelos de maior capacidade para tarefas complexas ou que reprovem nos critérios de classes inferiores.
- **X — Especializada:** modelos/serviços específicos para modalidade ou competência comprovadamente necessária.
- **H — Humana/CEO ou autoridade competente:** decisões, aprovações, aceitação de risco e tarefas fora da autonomia delegada.
O fluxo elimina candidatos incompatíveis com dados, segurança, licença, contexto, modalidade, disponibilidade, custo ou autorização; compara candidatos elegíveis; seleciona o menor custo total que cumpre os requisitos; avalia o resultado; e escala/faz fallback somente dentro das condições aprovadas.

### 29.2 Recursos e economia

A avaliação inclui CPU/GPU/VRAM/RAM, serving, throughput, filas, concorrência, tokens/contexto, cache, cotas/rate limits, latência, falhas, tráfego, armazenamento, observabilidade, manutenção e custo operacional.

Gratuito, open source, free tier, créditos promocionais, trial, uso local e consumo pago são categorias distintas. Cotas gratuitas não são garantidas. Preço/telemetria desconhecidos são UNKNOWN/UNVERIFIED, nunca zero. Não há teto monetário ou Budget Gate aprovado por este adendo.

### 29.3 Fallback, avaliação e proveniência

Fallback só é permitido se preservar ou cumprir condições aprovadas de privacidade, retenção, jurisdição, custo, qualidade e risco. Falha/timeout não prova ausência de processamento; resultados desconhecidos exigem readback/reconciliação antes de repetição não idempotente. Sem alternativa elegível, parar de forma segura.

A avaliação deve ser comparável por tarefa, critério, versão, provedor e data, incluindo qualidade, segurança, latência, consumo, falhas e regressões. Benchmark isolado ou declaração do fornecedor não equivale a homologação. Registrar modelo/versão, endpoint lógico, política, justificativa, consumo/custo com fonte, resultado, fallback e revisão humana quando exigida; não registrar segredos ou dados sensíveis desnecessários.

### 29.4 Fronteiras de capacidade

- AIO Hub coordena política e autoridade institucional; não é roteador de inferência por presunção.
- M08 mantém catálogo de modelos/provedores/endpoints/gateways/adaptadores; inventário não concede acesso.
- M10 pode consolidar custo/capacidade quando houver SoRs e telemetria comprovados; sua baseline atual não demonstra tais controles em runtime.
- ANOA observa e avalia; dashboards não substituem ledger financeiro nem auditoria institucional.
- LiteLLM é candidato a gateway/roteador; Ollama/LM Studio a gestão/execução local; vLLM a serving; OpenCode/Hermes/OpenBot/Orca/AIOX são agentes, frameworks ou ambientes consumidores de inferência conforme seus papéis individuais. Nenhum deles define unilateralmente orçamento, política institucional ou permissão de dados.
### 29.5 Gaps para homologação

Inventário de versões/licenças/endpoints e limites reais; matriz tarefa × risco × dados × qualidade; avaliação comparativa; capacidade local; provedores autorizados por classificação de dados; orçamento/tetos/exceções; SoRs e telemetria; decisão sobre gateway; segurança/retention/jurisdição/isolation; fallback; reviewers e owners.

### 29.6 Limites

A política é documental. Não configura roteamento, não escolhe modelo/provedor padrão, não conecta endpoints, não concede credenciais/grants, não executa benchmarks ou testes dinâmicos, não consome créditos pagos, não compra compute, não implementa Budget Gate, não ativa automações nem autoriza deploy/produção.

**Estados:** APPROVED — política arquitetural aprovada; DOCUMENTED — adendo inserido; IMPLEMENTED — somente documentação; TESTED — não executado; VERIFIED — readback pendente; SYNCED — não realizado.

### 29.7 Verificação documental do ADENDO 029

- Readback pós-gravação realizado em 2026-11-23: política, classes, recursos/economia, fallback/avaliação, fronteiras, gaps e limites foram localizados no catálogo.
- **DOCUMENTED:** confirmado.
- **VERIFIED:** readback textual confirmado; não equivale a teste dinâmico ou homologação.
- **IMPLEMENTED:** somente documentação.
- **TESTED:** não executado.
- **SYNCED:** não realizado.
## 30. Crosswalk de capacidades tecnológicas com a Arquitetura de Referência Integrada — 2026-11-23

**Fonte arquitetural:** ARQ-001 — Arquitetura Consolidada do AIO Digital Office — v1.0.
**Objetivo:** ligar o inventário das seções 21–29 às camadas, módulos e componentes do AIO Digital Office, preservando o estado de cada candidato e a sequência de fases aprovada.

### 30.1 Resultado

- AIOX: framework de engenharia/agentes; seleção estratégica para engenharia/EEE, Core público MIT e Pro privado, sem homologação/integração.
- Paperclip: control plane operacional candidato preferencial, v2026.1117.0/MIT; Runner experimental; HOLD técnico.
- Orca Dev: ADE/IDE; v1.4.272/MIT; Bots Beta e orquestração Experimental.
- OpenCode: agente/ambiente de programação que consome modelos/provedores; DISCOVERED/EVALUATING.
- Hermes Agent: agente autônomo Nous Research; DISCOVERED/EVALUATING, não confundir com AIO-HERMES-ARCH.
- OpenBot: contexto de uso relatado pelo CEO; capacidades/entitlements ainda não verificados independentemente.
- Ollama/LM Studio: gestão/execução local; vLLM: serving; LiteLLM: gateway/roteamento — funções distintas.
- LangGraph/Haystack/LlamaIndex/Mem0/Graphiti/Qdrant/Weaviate: RAG, orquestração de aplicações, memória e armazenamento em subcapacidades diferentes.
- PostgreSQL/Supabase/Appwrite/Directus/NocoDB/Baserow/Hasura/MinIO: dados/backend/low-code/object storage; sem SoR escolhido; MinIO HOLD.
- Keycloak/authentik/OpenBao/Infisical/OPA/Cedar/Trivy/Semgrep/SOPS: identidade, segredos, policy e segurança; sem seleção/homologação.
- OpenTelemetry/Prometheus/Grafana/Loki/Jaeger/Langfuse/Phoenix/PostHog/Sentry: observabilidade, avaliação, analytics e erros; não substituem ledger institucional.
### 30.2 Precedência

Esta atualização não inicia a composição tecnológica definitiva. A sequência aprovada permanece: arquitetura documental → preparação para homologação → garimpo final/composição tecnológica → implementação progressiva. A matriz de alocação E/S/A/X/H está no ARQ-001 ADENDO 017 e catálogo ADENDO 029.

### 30.3 Limites e estado

Pesquisa inicial e classificação arquitetural apenas; versões/licenças/limites ainda requerem verificação por candidato e versão na fase apropriada. Nenhuma adoção, stack, SoR, credencial, integração, teste, despesa ou implementação foi autorizada.

**Estados:** DOCUMENTED — crosswalk; VERIFIED — readback pendente; IMPLEMENTED — somente documentação; TESTED — não executado; SYNCED — não realizado.

## ADENDO 020 — Posicionamento arquitetural dos componentes AIOX, Orca Dev e Paperclip — 2026-11-24

**Origem:** esclarecimento e aprovação expressa do CEO nesta conversa. As capacidades funcionais atribuídas aos três produtos estão APROVADAS. Este adendo define seu posicionamento arquitetural no AIO Digital Office, sem declarar instalação, integração, configuração, teste ou ativação operacional.

### 1. Decisão de posicionamento

Os três produtos são componentes tecnológicos externos e substituíveis, posicionados na camada institucional **L3 — Componentes estratégicos**, catalogados e governados transversalmente pelo **M08 — Integration & Tool Center**. Não são módulos adicionais, não alteram a contagem oficial de 14 módulos e não se tornam autoridades institucionais do AIO.

### 2. Separação de responsabilidades e autoridade

- **CEO:** autoridade humana final para decisões reservadas, aprovações e riscos.
- **AIO Digital Office / AIO Hub:** autoridade institucional sobre arquitetura global, políticas, prioridades, limites, contratos e governança. Nenhum dos três produtos substitui essa autoridade.
- **Orquestrador Central:** papel lógico de coordenação definido pelo AIO. Decompõe a demanda, determina escopo, dependências, critérios e delegação. Sua implementação concreta permanece sujeita à arquitetura técnica ratificada.
- **Paperclip:** plataforma operacional designada para materializar a gestão e o controle delegado de agentes, objetivos, tarefas, atribuições, acompanhamento e dispatch. Não define políticas institucionais, não concede autoridade por conta própria e não substitui o CEO, o AIO Hub ou o NOA.
- **Orca Dev:** ambiente de trabalho e execução dos agentes/engenheiros. Não assume a coordenação global da organização; sua capacidade nativa de orquestração só pode controlar uma Run quando for explicitamente escolhida como autoridade operacional daquela Run.
- **AIOX:** framework e método de engenharia. Estrutura papéis especializados, templates, tarefas e subworkflows técnicos; não controla a organização global, não substitui Paperclip no controle operacional geral e não recebe autoridade de aprovação.
### 3. Regra de execução conjunta

Cada Run terá **uma única autoridade operacional de scheduling/dispatch por vez**.

Configuração de referência:

1. AIO Hub recebe e enquadra a demanda sob políticas e aprovações AIO.
1. Orquestrador Central prepara a delegação lógica e os limites da Run.
1. Paperclip administra a Run operacional — agentes, objetivos, tarefas, atribuições, dependências, dispatch e acompanhamento — quando selecionado para esse papel.
1. Orca Dev fornece o ambiente de engenharia/execução para os agentes atribuídos pelo plano operacional.
1. AIOX fornece framework, papéis especializados, templates e workflows de engenharia dentro do escopo delegado.
1. Resultados, artefatos, decisões e evidências retornam aos registros e fontes canônicas dos respectivos domínios AIO.
AIOX e Orca podem executar coordenação interna de subworkflows quando delimitada e subordinada à Run delegada. Não podem disputar com Paperclip a autoridade de scheduling/dispatch da mesma Run. Se Orca ou outro motor for selecionado para uma Run específica, Paperclip não poderá despachar/controlar concorrentemente essa mesma Run. A seleção por Run deve ser explícita e rastreável.

### 4. Fronteiras com capacidades AIO existentes

- **NOA:** permanece como domínio lógico de identidade, catálogo, capabilities, lifecycle, owners, escopos e evidências dos agentes. Paperclip pode manter representações operacionais necessárias, mas não se torna a fonte de verdade AIO para identidade ou permissões.
- **M03:** mantém a governança do ecossistema de agentes; os produtos oferecem mecanismos tecnológicos subordinados a seus contratos.
- **M04:** mantém a propriedade dos processos e operações digitais; Paperclip pode executar o controle operacional delegado, sem se tornar o dono institucional dos processos.
- **M05/M11:** mantêm requisitos, ciclo de vida, qualidade e critérios de aceite; AIOX e Orca apoiam engenharia e execução, sem substituir os gates independentes do AIO.
- **M08:** mantém o catálogo neutro de ferramentas, Capability Contracts, adaptadores, compatibilidade, grants, seleção, custos, evidências e plano de saída.
- **ANOA:** mantém observabilidade, avaliação e assurance transversais. Logs e métricas do Paperclip/Orca/AIOX são fontes de eventos, não substitutos automáticos do ANOA.
- **SoRs dos domínios:** permanecem nas fontes canônicas AIO; nenhum dos três passa a ser fonte de verdade corporativa por padrão.
### 5. Regra de substituibilidade

Os três componentes são substituíveis separadamente:

- substituir AIOX não deve exigir reconstruir a autoridade operacional ou o ambiente de execução;
- substituir Orca Dev não deve exigir alterar contratos de engenharia, identidades ou dados canônicos;
- substituir Paperclip não deve exigir reconstruir o framework de engenharia nem tornar o estado operacional inacessível.
Contratos neutros, IDs AIO, exportação, reconciliação de estado, evidências e plano de saída permanecem sob governança do AIO, em conformidade com Universal Tool Freedom e Universal Technology Independence.

### 6. Estados e limites

- **APPROVED:** capacidades funcionais dos três produtos e seus papéis arquiteturais gerais, conforme aprovação expressa do CEO nesta conversa.
- **DOCUMENTED:** posicionamento e fronteiras registrados neste adendo.
- **IMPLEMENTED:** somente a atualização documental; nenhuma implementação tecnológica declarada.
- **TESTED:** não executado.
- **VERIFIED:** depende de readback desta gravação; readback confirma presença textual, não conformidade técnica.
- **SYNCED:** não realizado.
- **Não autorizado por este adendo:** instalação, configuração, integração, grants, credenciais, execução de agentes, migração, gastos, serviços pagos, deploy ou produção. Permanecem sujeitos às autorizações e gates específicos aplicáveis.
### 7. Ação imediata e critério de conclusão

**Ação imediata:** incorporar este posicionamento à visão arquitetural integrada e à matriz de reconciliação, mantendo AIOX, Orca Dev e Paperclip como componentes tecnológicos distintos, com suas capacidades, fronteiras e relações explícitas.

**Responsável:** preparação e reconciliação documental — assistente/agente documental; decisão e aprovação reservadas — CEO.

**Critério de conclusão:** o mapa arquitetural e os registros canônicos mostram os três componentes na camada L3, vinculados ao M08 para catálogo e governança e aos módulos consumidores correspondentes; o fluxo de execução identifica uma única autoridade operacional por Run; as fronteiras com AIO Hub, Orquestrador Central, NOA e ANOA permanecem explícitas.

**Prazo:** não definido.

## CORRIGENDUM — PRECEDÊNCIA AIO HUB × ORQUESTRADOR CENTRAL — 2026-11-24

Esta nota complementa o ADENDO 020 e corrige sua leitura operacional. Qualquer formulação anterior que indique que o AIO Hub recebe demandas operacionais, agenda workflows, distribui tarefas ou despacha agentes fica superada por esta definição, preservando-se o texto histórico.

- **AIO Hub:** capacidade institucional transversal — inteligência organizacional, visão integrada, comando institucional, governança, políticas, prioridades e supervisão. Fica fora da cadeia de execução operacional.
- **Orquestrador Central:** autoridade lógica de coordenação operacional — recebe/decompõe demandas operacionais, organiza dependências, coordena workflows/Runs e prepara/encaminha delegações.
- **Paperclip:** materializa o controle operacional delegado da Run quando designado; não é autoridade institucional nem um segundo Orquestrador Central.
- **Orca Dev:** ambiente IDE/ADE de engenharia e execução.
- **AIOX:** framework e métodos de engenharia, agentes especializados e subworkflows técnicos.
- **M01:** Catálogo Funcional e Coordenação de Módulos; não é scheduler, dispatcher ou runtime.
Uma única autoridade de scheduling/dispatch por Run. AIO Hub não recebe nem despacha Runs. O alinhamento entre AIO Hub e Orquestrador Central é institucional/governança, não uma relação de execução operacional pelo Hub.

**Estados:** APPROVED — correção expressa do CEO; DOCUMENTED — corrigendum append-only; IMPLEMENTED — somente documentação; VERIFIED — readback pendente; TESTED — não executado; SYNCED — não realizado.

## ADENDO 021 — Paperclip: seleção oficial e entrada na infraestrutura — 2026-11-24

**Origem:** declaração expressa do CEO nesta conversa. Este adendo atualiza a disposição de seleção do ADENDO 020 sem remover o histórico.

**Decisão:** Paperclip é a plataforma oficialmente escolhida para o control plane operacional de equipes de agentes do AIO Digital Office. Sua condição de seleção está APROVADA; não deve mais ser descrito como candidato.

**Posição arquitetural:**

- L3 — Componentes estratégicos.
- Governança, catálogo, compatibilidade, contratos e gestão tecnológica sob M08 — Integration & Tool Center.
- Capacidade transversal consumida principalmente por M03 — Agent Ecosystem e M04 — Digital Ops, com apoio a M09/M10 sem substituir seus SoRs.
- Não é módulo adicional; a arquitetura permanece com 14 módulos.
- Materializa a função lógica denominada Orquestrador Central. Não é necessário modelar um produto ou runtime adicional com esse nome.
- Uma única autoridade de scheduling/dispatch por Run. AIOX e Orca Dev podem coordenar subworkflows locais ou Runs distintas, sem concorrência na mesma Run.
**Fronteiras:**

- AIO Hub permanece capacidade institucional de inteligência organizacional, visão integrada, governança, políticas, prioridades e supervisão, fora da cadeia operacional.
- Paperclip substitui a antiga plataforma/função de controle operacional atribuída ao legado IoHub; não substitui a capacidade institucional do AIO Hub.
- AIOX permanece framework de engenharia; Orca Dev permanece IDE/ADE e ambiente de execução.
- NOA preserva identidade/capabilities/lifecycle governance; ANOA preserva observabilidade, avaliação e assurance; SoRs dos domínios permanecem nas fontes canônicas AIO.
**Seleção versus homologação:** a escolha oficial está APROVADA. Auditoria técnica, compatibilidade, segurança, OEI/UTI, portabilidade, custos, grants, versão, instalação, integração, testes e ativação continuam pendentes conforme seus gates. A decisão de escolha não autoriza essas ações.

**Precedência:** este adendo supera, para o estado de seleção, passagens do catálogo que tratavam Paperclip como candidato ou diziam que a escolha da ferramenta permanecia aberta. O histórico anterior permanece preservado.

**Estados:** APPROVED — seleção e posição funcional; DOCUMENTED — este adendo; IMPLEMENTED — somente documentação; TESTED — não executado; VERIFIED — readback textual; SYNCED — não realizado.

## ADENDO 022 — Política de ferramentas: seleção inicial e validação por uso real — 2026-11-24

**Origem:** esclarecimento do CEO de que ainda não utilizou Paperclip, AIOX e Orca Dev na rotina operacional e não conhece integralmente suas capacidades na prática.

A escolha atual dessas ferramentas é uma decisão pragmática para aproveitar capacidades existentes e evitar desenvolvimento do zero, acelerando o AIO Digital Office. A seleção inicial permanece válida, mas não cria obrigação de manter todas as ferramentas na arquitetura definitiva.

### Princípio

**Capacidade antes de ferramenta; contratos antes de dependência; evidência operacional antes de consolidação definitiva.**

A arquitetura deve ser centrada em capacidades e contratos, com ferramentas substituíveis sempre que viável. O uso real poderá demonstrar que:

- as três ferramentas são complementares e necessárias;
- apenas duas são suficientes;
- uma única ferramenta atende às capacidades inicialmente distribuídas entre as três;
- alguma ferramenta precisa ser substituída ou o conjunto ampliado.
Nenhum desses resultados está presumido ou decidido antecipadamente.

### Critérios de avaliação futura

Cobertura funcional real; qualidade e confiabilidade; coordenação de agentes, tarefas, dependências e Runs; interoperabilidade; sobreposição e lacunas; usabilidade e curva de aprendizagem; segurança e governança; auditabilidade; portabilidade e reversibilidade; custos e limites; manutenção; efeito sobre o fluxo de trabalho e tempo do CEO.

As conclusões devem vir de cenários de uso e evidências registrados. Descrições de funcionalidades, demonstrações ou marketing não bastam para comprovar adequação operacional.

### Limites

A diretriz não revoga a seleção oficial atual do Paperclip, AIOX e Orca Dev, não autoriza integração, instalação, configuração, grants, migração, desativação, gastos ou implantação. Mudanças de arquitetura, autoridade ou contratos dependem de decisão explícita do CEO.

**Estados:** APPROVED — princípio de arquitetura adaptável; DOCUMENTED — adendo; IMPLEMENTED — somente documentação; TESTED — avaliação operacional futura pendente; VERIFIED — readback textual; SYNCED — não realizado.

## RATIFICAÇÃO CEO — Tool Catalog — Princípio de arquitetura para seleção e consolidação tecnológica — 2026-11-24

**Decisão expressa do CEO:** APROVADO o princípio de arquitetura denominado **Seleção inicial com validação operacional progressiva e possibilidade de consolidação tecnológica**.

A redação aprovada estabelece que a composição tecnológica inicial é uma seleção pragmática, orientada ao aproveitamento de capacidades existentes e à redução de desenvolvimento próprio. Essa seleção não cria compromisso de permanência de todas as ferramentas.

A adequação e a necessidade de cada ferramenta serão avaliadas progressivamente após o início do uso operacional real. Com base em evidências, poderá ser mantido o conjunto atual, consolidado em duas ferramentas, consolidado em uma, substituído ou ampliado.

**Princípio orientador:** capacidade antes de ferramenta; contratos antes de dependência; evidência operacional antes de consolidação definitiva.

**Consequência arquitetural:** preservar modularidade, contratos, fronteiras de responsabilidade, portabilidade e substituibilidade. Não criar dependências rígidas que impeçam consolidação futura.

**Limites:** esta aprovação ratifica o princípio e a diretriz documental. Não autoriza instalação, configuração, integração, grants, migração, desativação, contratação, gasto, teste técnico ou implantação. Mudanças futuras de arquitetura, autoridade ou contratos serão submetidas à decisão do CEO com evidências.

**Estados:** APPROVED — princípio expressamente ratificado; DOCUMENTED — ratificação registrada; IMPLEMENTED — somente atualização documental; TESTED — avaliação operacional futura; VERIFIED — readback após gravação; SYNCED — não realizado.

# 22. Diretriz CEO — Inventário tecnológico orientado por capacidades e consolidação progressiva — 2026-11-24

**Decisão expressa do CEO: APPROVED.** A arquitetura do AIO Digital Office será orientada pelas capacidades necessárias ao ecossistema, e não pela obrigação de manter uma quantidade fixa de ferramentas. A composição tecnológica inicial será submetida a validação operacional progressiva; ferramentas poderão ser mantidas, combinadas, consolidadas, substituídas ou ampliadas conforme evidências.

**Princípio:** capacidade antes de ferramenta; contratos antes de dependência; evidência operacional antes de consolidação definitiva.

Esta decisão amplia os adendos 19–21 desta página e complementa Universal Tool Freedom, Universal Technology Independence e OEI. Não revoga a escolha inicial do Paperclip, AIOX ou Orca Dev; não transforma a seleção atual em stack definitiva.

## 22.1 Método e unidade de reconciliação

A unidade primária de análise será:

**Capacidade requerida → contrato/resultado esperado → componente lógico responsável → ferramenta(s) candidata(s) → dependências → evidência → decisão.**

A ferramenta não define a capacidade nem recebe autoridade institucional por fornecê-la. A mesma ferramenta pode atender várias capacidades; uma capacidade pode ter mais de uma implementação candidata. A classificação é feita por capacidade, workflow, Run, projeto/tenant e ambiente — nunca globalmente apenas pelo nome do produto.

## 22.2 Taxonomia de necessidade

- **ESSENCIAL — capacidade arquitetural:** necessária para a integridade, governança, continuidade ou funcionamento do AIO Digital Office. Deve existir como responsabilidade/contrato, mas não exige ferramenta dedicada.
- **CONDICIONAL — capacidade de negócio/produto:** necessária quando um projeto, produto, cliente ou modelo operacional demandar. Pode ser fornecida por ferramenta compartilhada ou serviço externo.
- **OPCIONAL — funcionalidade ampliada:** agrega conveniência, produtividade, diferenciação ou sofisticação, mas não é pré-requisito universal da arquitetura.
- **NÃO DEMONSTRADA:** a capacidade ou cobertura foi mencionada, mas não há evidência suficiente para afirmar que uma ferramenta a fornece no nível requerido.
Essencialidade da capacidade não equivale à necessidade de uma ferramenta específica, produto dedicado, módulo adicional ou implementação imediata.

## 22.3 Matriz inicial de capacidades, componentes e candidatas

## 22.4 Componentes transversais e fronteiras de autoridade

- **AIO Hub:** ESSENCIAL como autoridade institucional de inteligência organizacional, visão integrada, políticas, prioridades, limites e supervisão. Não é scheduler, dispatcher nem runtime operacional.
- **Paperclip:** selecionado oficialmente para materializar o control plane operacional central e a função lógica Orquestrador Central. Sua necessidade definitiva será avaliada por uso real; não substitui o AIO Hub institucional.
- **AIOX:** framework de engenharia e métodos/agentes técnicos; pode coordenar subworkflows delimitados. Não recebe autoridade global por padrão.
- **Orca Dev:** IDE/ADE e ambiente de engenharia/execução; capacidades de Bots/orquestração devem respeitar o estado de maturidade documentado por versão.
- **M08:** responsabilidade AIO por catálogo de ferramentas, contratos de capacidade, compatibilidade, adaptadores, dependências, licenças, custos e evidências. O catálogo não concede grants nem ativa ferramentas.
- **M03/NOA:** identidade funcional, catálogo e lifecycle de agentes/capabilities; não confundir com execução de workflows.
- **M02:** conhecimento e memória AIO; não substitui SoRs de domínio.
- **M06:** requisitos de segurança e risco; não presumir que seja, por si só, IdP, policy engine, custodiante de credenciais ou enforcement runtime.
- **M10:** inteligência financeira e de recursos; não substitui ledger ou fonte de cobrança.
- **ANOA:** observabilidade, avaliação e assurance; não substitui Audit Ledger.
- **ATLAS e SMA:** capacidades/sistemas transversais conforme suas fontes; não são módulos extras nem fornecedores de runtime presumidos.
## 22.5 Essencial versus opcional — regra de decisão

1. Preservar como essenciais os contratos/capacidades de identidade e autoridade, governança, segurança, gestão de agentes, coordenação de execução, integração, conhecimento/proveniência, dados/SoR, evidência/auditoria, observabilidade, qualidade e custo.
1. Tratar como condicionais as ferramentas de ERP/CRM, marketing, atendimento, commerce, pagamentos, BI especializado, infraestrutura dedicada e modelos locais: dependem dos produtos, clientes, volume, risco e modelo operacional.
1. Tratar como opcionais as funcionalidades avançadas que não sustentem requisito obrigatório — por exemplo, session replay, analytics avançado, múltiplos vector stores, múltiplos motores de workflow ou camada experimental redundante.
1. Não eliminar uma capacidade essencial porque uma ferramenta atual não a fornece; registrar a lacuna e avaliar alternativa, composição ou componente próprio mínimo.
1. Não adquirir uma ferramenta dedicada quando uma capacidade compartilhada já atende ao contrato com segurança, qualidade e custo aceitáveis.
## 22.6 Sobreposições, lacunas e dependências prioritárias identificadas

**Sobreposições a avaliar por caso de uso:**

- AIOX × Orca Dev: agentes, workflows, execução de engenharia, worktrees e revisão; níveis e fronteiras diferentes.
- Paperclip × AIOX × Orca: coordenação/scheduling em diferentes níveis; preservar uma única autoridade de dispatch por Run.
- n8n × Activepieces × Temporal × Kestra × Airflow × Windmill: automação, workflows duráveis e pipelines, categorias parcialmente sobrepostas.
- Supabase × Appwrite × Directus × Hasura: backend, APIs, Auth e administração de dados, com coberturas diferentes.
- Keycloak × authentik: identidade/SSO; comparar protocolos, operação, políticas e integração.
- Prometheus/Grafana/Loki/Tempo × Langfuse/Phoenix/Sentry: observabilidade geral, IA e aplicação, com complementaridade e sobreposição parcial.
- ERPNext × Odoo × Dolibarr e CRM dedicado: risco de duplicação de SoR, cadastro e processos.
**Lacunas que não podem ser consideradas resolvidas:**

- mapa completo e aprovado de SoRs, owners e custodiantes por domínio;
- contratos versionados, schemas, DestinationContracts e adaptadores concretos;
- identidade, grants, segredos, policy enforcement, isolamento e revogação comprovados;
- exportação, recuperação, migração, rollback e custo de saída por ferramenta crítica;
- custo total real, quotas, limites e entitlements gratuitos por versão/conta;
- benchmark/testes comparáveis e experiência operacional real;
- fonte de auditoria imutável distinta de telemetria;
- evidência de integração entre Paperclip, AIOX, Orca e demais componentes.
**Dependências transversais:** identidade e autorização; dados e SoRs; contratos e adaptadores; execução/runtime; infraestrutura; modelos/provedores; observabilidade e evidências; custos e orçamento; ownership e decisão humana. Dependência lógica não prova integração técnica ativa.

## 22.7 Próxima sequência documental

- **Onda 1 — estrutural:** fechar capacidade/contrato, autoridade, dependências e lacunas de D03–D10, começando por execução/orquestração, agentes, integração, identidade, dados e observabilidade.
- **Onda 2 — negócio e produto:** aprofundar D01–D02 e D11–D12 conforme jornadas reais dos projetos/portfólio.
- **Onda 3 — avaliação por ferramenta:** fichas individuais, versões/commits, licença, capacidades nativas versus beta/roadmap, APIs, segurança, custo total, portabilidade e evidências.
- **Onda 4 — composição:** comparar cenários de manter três, manter duas, consolidar em uma, substituir ou ampliar. Nenhum cenário será adotado sem evidência e decisão do CEO.
- **Onda 5 — fechamento:** atualizar matriz de dependências, inventário, arquitetura e gates; registrar decisões reservadas e incertezas.
## 22.8 Estados, limites e critério de conclusão

- APPROVED: diretriz e ampliação do escopo aprovadas expressamente pelo CEO em 2026-11-24.
- DOCUMENTED: este adendo constitui baseline inicial de reconciliação; não significa cobertura total concluída.
- IMPLEMENTED: somente atualização documental.
- TESTED: não executado; nenhum benchmark, teste dinâmico, instalação ou integração foi realizado.
- VERIFIED: readback necessário após a gravação.
- SYNCED: não realizado.
**Critério de conclusão do inventário:** todas as capacidades exigidas pela arquitetura devem estar relacionadas a módulos/responsáveis, contratos, criticidade, candidatas, evidências por versão, sobreposições, lacunas, dependências, custo/licença, portabilidade e decisão/estado. Itens sem evidência devem permanecer UNKNOWN / NOT DEMONSTRATED, sem promoção automática.

**Limites:** esta diretriz não autoriza instalação, configuração, grants, credenciais, integração, testes dinâmicos, migração, desativação, deploy, produção, contratação, trial, gasto ou serviço pago. Manter modo manual/documental e preservar histórico.

# ONDA 1 — MATRIZ DE CAPACIDADES ESTRUTURAIS D03–D10 — v0.1 DOCUMENTAL — 2026-11-24

**Decisão/escopo:** execução imediata documental autorizada pelo CEO. Esta matriz decompõe as oito dimensões estruturais em 40 capacidades atômicas. Não homologa ferramenta, não declara runtime e não autoriza implementação.

## 1. Convenções

- **Criticidade:** E = ESSENCIAL à arquitetura; C = CONDICIONAL por workload/ambiente; O = OPCIONAL.
- **Responsável:** módulo que responde funcionalmente pela capacidade. **Owner individual/técnico não designado**, salvo evidência documental específica. A accountability executiva do CEO sobre M01–M14 não equivale à designação de operador, custodian ou System Owner.
- **Contrato:** resultado/entrada-saída mínimo esperado; schemas, APIs, SLOs e versões concretas permanecem a especificar.
- **Ferramentas:** candidatas documentais, não lista de produtos homologados. Paperclip, AIOX e Orca Dev mantêm suas decisões de seleção estratégica já aprovadas, sem homologação técnica.
- **Dependências:** X1 identidade/autorização; X2 SoR/dados; X3 contratos/API/adaptadores; X4 runtime/execução; X5 modelos/provedores; X6 infraestrutura/rede; X7 telemetria/evidências; X8 aprovação/autoridade humana; X9 custo/licença/quotas.
- **Evidência atual:** ED = evidência documental; ND = não demonstrada tecnicamente; VT = validação/teste técnico pendente.
## 2. Matriz atômica

### D03 — Engenharia e criação tecnológica (5 capacidades)

### D04 — Agentes, modelos e IA (5 capacidades)

### D05 — Orquestração e automação (5 capacidades)

### D06 — Dados, conhecimento e informação (5 capacidades)

### D07 — Aplicações, backend e integração (5 capacidades)

### D08 — Infraestrutura, execução e distribuição (5 capacidades)

### D09 — Segurança, identidade, privacidade e risco (5 capacidades)

### D10 — Observabilidade, qualidade e economia tecnológica (5 capacidades)

## 3. Quantificação desta primeira decomposição

**Nota de contagem:** as 40 capacidades são unidades de reconciliação, não 40 ferramentas ou 40 sistemas. Uma ferramenta pode cobrir várias capacidades; uma capacidade pode exigir composição de ferramentas. A quantidade exata de produtos candidatos não é fechada porque o catálogo contém alternativas e categorias adicionais em revisão.

## 4. Dependências transversais e caminho crítico

**Caminho crítico documental recomendado:** X1 → X3 → X2 → X4/X6 → X7 → X8/X9. Esta ordem é de dependência lógica para especificação e não autoriza execução.

## 5. Sobreposições principais

1. **D03 × D05:** AIOX, Orca Dev e Paperclip podem tocar tarefas e agentes, mas em níveis distintos. A fronteira de autoridade por Run deve ser explícita.
1. **D03 × D08:** build/artefato e promoção/deploy são contratos adjacentes, mas não devem ser confundidos.
1. **D04 × D10:** avaliação de agente/modelo e observabilidade de operação compartilham sinais, mas têm finalidades e owners diferentes.
1. **D05 × D07:** workflow e integração se encontram em retries, eventos e efeitos; idempotência/readback precisa de contrato comum.
1. **D06 × D07:** SoR e API são complementares; adapter não pode se tornar fonte oficial implícita.
1. **D08 × D10:** métricas de infraestrutura alimentam observabilidade; observabilidade não administra infraestrutura.
1. **D09 × D07/D05:** identidade e policy enforcement são pré-condições para chamadas e dispatch; o motor operacional não concede autoridade a si próprio.
1. **D09 × D10:** audit trail e telemetria precisam de stores, controles e retenções distintos.
## 6. Fronteiras de autoridade preservadas

- AIO Hub: inteligência organizacional, visão integrada, políticas, prioridades, limites e supervisão institucional; fora da cadeia operacional de Runs.
- Paperclip: plataforma selecionada para control plane operacional e função lógica Orquestrador Central; uma autoridade efetiva de scheduling/dispatch por Run.
- AIOX: framework/motor de engenharia, com coordenação interna limitada a subworkflows técnicos delegados.
- Orca Dev: IDE/ADE e ambiente de engenharia/execução; não assume automaticamente coordenação global.
- M08: catálogo, compatibilidade, contratos, adaptadores e governança tecnológica; não concede grants por catalogar.
- M03/NOA: registry/capabilities/lifecycle de agentes; não confundir com ANOA.
- ANOA: capacidade transversal de observabilidade, avaliação, operações e assurance; especificação técnica ANOA-TECH-SPEC-001 permanece Draft, não ratificada.
- M06: política e risco; enforcement efetivo exige componente independente e evidência.
- M02: memória/conhecimento; não substitui SoRs.
- M10: inteligência financeira/de recursos; não substitui ledger/contabilidade.
## 7. Lacunas prioritárias abertas

- Owners, custodians, reviewers e operadores por capacidade/domínio: **NÃO DESIGNADOS / INCOMPLETOS**.
- Contratos versionados e schemas concretos: **PENDENTES**.
- SoRs físicos e autoridade de escrita por domínio: **PENDENTES**.
- DestinationContracts, adaptadores, idempotência e readback: **PENDENTES**.
- Identidade, grants, secrets, enforcement, revogação e isolamento: **NÃO VERIFICADOS**.
- Runtime, ambientes, rede e pipeline AIO: **NÃO HOMOLOGADOS**.
- ANOA técnica: **DRAFT / NÃO RATIFICADA**.
- Audit Ledger imutável e sua separação de telemetria: **EVIDÊNCIA/CONTRATO PENDENTE**.
- Custos, licenças, quotas, limites gratuitos e custo de saída por versão: **PENDENTES**.
- Portabilidade, exportação, recuperação e rollback por ferramenta: **NÃO DEMONSTRADOS**.
- Benchmarks, testes dinâmicos e experiência de uso real: **NÃO EXECUTADOS**.
## 8. Plano de fechamento da Onda 1

1. **O1-A — Owner & Authority Crosswalk:** ligar as 40 capacidades aos responsáveis funcionais, owners, custodians, reviewers e approvers; deixar UNKNOWN onde não houver designação.
1. **O1-B — Contract Decomposition:** decompor os 40 contratos em schemas, operações, eventos, erros, estados, idempotência, readback e critérios de aceite.
1. **O1-C — Tool Capability Crosswalk:** para cada ferramenta candidata, mapear capacidades nativas, via plugin/adaptador, beta/roadmap e não suportadas; capturar versão e fonte.
1. **O1-D — Dependency & Overlap Graph:** identificar dependências obrigatórias/opcionais, alternativas, pontos de falha e sobreposições por workflow/Run.
1. **O1-E — Evidence & Gate Register:** vincular documentos, repositórios, versões, licença, segurança, custo, portabilidade e testes; manter ND sem evidência.
1. **O1-F — CEO Decision Pack:** apresentar apenas decisões realmente reservadas ao CEO, sem interromper a reconciliação das frentes documentais independentes.
## 9. Estado e limites

- APPROVED: execução documental da Onda 1 e escopo D03–D10 aprovados pelo CEO em 2026-11-24.
- DOCUMENTED: matriz inicial de 40 capacidades e contratos mínimos.
- IMPLEMENTED: somente atualização documental.
- TESTED: não executado.
- VERIFIED: depende de readback desta gravação; não é validação técnica das capacidades.
- SYNCED: não realizado.
**Critério de conclusão da Onda 1:** as 40 capacidades terão owner/authority, contrato versionado, ferramentas mapeadas por evidência e versão, dependências, sobreposições, lacunas, custos/licenças, portabilidade, critérios de teste e decisão/estado. Nenhuma capacidade será marcada VERIFIED sem evidência reproduzível.

**Limites:** não instalar, configurar, integrar, conceder grants, criar credenciais, migrar dados, executar testes dinâmicos, contratar, gastar, implantar, publicar ou ativar ferramentas. Manter modo manual/documental, append-only e preservação de histórico.

# O1-A — CROSSWALK DE RESPONSABILIDADES E AUTORIDADES DAS 40 CAPACIDADES — v0.1 DOCUMENTAL — 2026-11-24

**Escopo autorizado:** cruzar as 40 capacidades D03–D10 com responsabilidade funcional, papéis/cadeiras relacionados, autoridade decisória, custódia, revisão independente e estado de nomeação. Esta é uma reconciliação documental; não é ato de nomeação, delegação, grant, ratificação técnica ou ativação operacional.

## 1. Resultado da consulta às fontes

A consulta ao AIO MODULE REGISTRY — Official Module Records retornou os 14 registros M01–M14:

- 13/14 registros estão com o campo **Functional Owner vazio**.
- M04 registra **CEO — provisório; accountability e coordenação documental da preparação M04, sem mandato operacional/runtime**.
- Os 14 registros apresentam Evidence State PARTIAL. A aprovação do registro/módulo não equivale à nomeação de Functional Owner, System Owner, Records Custodian ou operador.
- Nenhum System Owner, Records Custodian, Technical Operator ou Independent Reviewer foi confirmado para as 40 capacidades.
- O modelo SINGLE-FOUNDER OPERATING MODEL, aprovado em 2026-11-22, identifica o CEO como única autoridade humana disponível. Ele permite acumulação provisória e delimitada de responsabilidade documental, mas não transforma o CEO automaticamente em titular de todos os papéis especializados, nem permite chamar sua própria revisão de independente.
- O inventário de agentes registra cadeiras funcionais (incluindo CTO, COO, CFO, CPO, CMO, Orquestrador Central, Security & Risk, Senior Engineer, Process Architect e QA) como APPROVED_ROLE/NOT_CONFIGURED quando aplicável. Cadeira aprovada não é instância, pessoa nomeada, agent_id, grant ou runtime.
- A AIO-AUTH-MATRIX-001 v0.1 permanece PROPOSTA DOCUMENTAL / NÃO RATIFICADA. O catálogo documental de 12 classes de elegibilidade foi aprovado em 2026-11-22, mas isso não cria delegação operacional nem concede autoridade a qualquer titular.
## 2. Regra de leitura do crosswalk

- **Accountable funcional:** módulo que responde pelo domínio/capacidade, conforme a matriz D03–D10. É atribuição de arquitetura, não nomeação individual.
- **Papel relacionado:** cadeira ou função que seria adequada para conduzir/operar a capacidade. A indicação é um mapeamento de desenho e não significa titular designado.
- **Autoridade decisória:** quem pode decidir ou aprovar a matéria. O CEO conserva matérias reservadas; Domain Owner só decide sobre seu domínio após identificação e mandato; papéis técnicos não substituem aprovação de negócio.
- **Custódia/SoR:** a autoridade de domínio e custódia de dados permanece com o produtor/SoR próprio. Onde instância, owner ou custodian não estão comprovados, permanece UNKNOWN / NÃO DESIGNADO.
- **Revisão independente:** obrigatória quando o critério exige independência. O CEO, como único titular humano identificado, não pode ser contado como revisor independente do próprio trabalho.
- **AIO Hub:** autoridade institucional para visão integrada, prioridades, limites e políticas institucionais; não coordena scheduling/dispatch de Runs.
- **Paperclip:** plataforma selecionada para o control plane operacional e scheduling/dispatch por Run; não aprova decisões reservadas, não cria grants e não substitui owner de domínio.
- **Hub Platform Runtime:** fronteira lógica técnica para policy/enforcement e execução protegida; instância, owner e SoRs reais permanecem UNKNOWN/não verificados.
- **M01:** Catálogo Funcional e Coordenação de Módulos; não é dispatcher, runtime ou autoridade global de policy.
- **NOA ≠ ANOA:** NOA refere-se à governança/ciclo de vida de agentes; ANOA é a capacidade transversal de observabilidade/avaliação/assurance.
## 3. Crosswalk das 40 capacidades

### D03 — Engenharia e criação tecnológica

### D04 — Agentes, modelos e IA

### D05 — Orquestração e automação

### D06 — Dados, conhecimento e informação

### D07 — Aplicações, backend e integração

### D08 — Infraestrutura, execução e distribuição

### D09 — Segurança, identidade, privacidade e risco

### D10 — Observabilidade, qualidade e economia tecnológica

## 4. Matriz resumida de autoridades e limites

## 5. Lacunas e disposição

## 6. Disposição do CEO e limites de nomeação

A decisão SINGLE-FOUNDER OPERATING MODEL de 2026-11-22 é aplicada literalmente:

1. O CEO é a única autoridade humana identificada.
1. Pode acumular provisoriamente responsabilidade documental/coordenação quando o escopo for explicitamente delimitado.
1. A acumulação não cria segunda aprovação, independência, certificação técnica ou competência especializada não demonstrada.
1. O CEO não é automaticamente nomeado como cada Domain Owner, System Owner, Records Custodian, Technical Operator ou Reviewer.
1. P07 Security independente e P08 QA independente permanecem BLOQUEADOS enquanto não existir segundo titular humano independente.
1. M04 continua com a atribuição documental provisória já registrada; nenhuma nova nomeação foi feita nesta ação.
## 7. Resultado e estados

- **40/40 capacidades cruzadas** com responsabilidade funcional e autoridade decisória.
- **14/14 módulos consultados** no registro oficial.
- **13/14 Functional Owner fields vazios**; M04 contém atribuição provisória e limitada do CEO.
- **0 System Owners, Records Custodians, Technical Operators ou Independent Reviewers confirmados** para as 40 capacidades nesta passagem.
- **0 novas nomeações, delegações, grants ou alterações de propriedades**.
- **APPROVED:** execução documental O1-A autorizada pelo CEO em 2026-11-24.
- **DOCUMENTED:** crosswalk candidato registrado.
- **IMPLEMENTED:** somente documentação.
- **TESTED:** não executado.
- **VERIFIED:** depende de readback pós-gravação; não significa validação técnica.
- **SYNCED:** não realizado.
**Critério de conclusão documental O1-A:** as 40 capacidades têm módulo accountable, papéis relacionados, autoridade de aprovação, custódia/revisão e estado de designação explícitos; lacunas são rastreáveis e não convertidas em nomeações fictícias.

**Limites:** nenhuma nomeação, alteração de Functional Owner, concessão de grants, credenciais, acesso, configuração, integração, teste dinâmico, gasto, contratação, deploy, publicação, sincronização externa ou alteração de SoR foi realizada.

# O1-B — DECOMPOSIÇÃO DOS 40 CONTRATOS MÍNIMOS — v0.1 DOCUMENTAL — 2026-11-24

**Escopo:** decomposição documental das 40 capacidades D03–D10 em entradas, saídas, operações, eventos, identificadores, estados, autoridade, erros, retry/idempotência, readback e critérios de aceite. Especificação lógica candidata; não congela JSON Schema/OpenAPI/AsyncAPI, banco, endpoints, transporte, APIs, credenciais, SoRs físicos ou DestinationContracts.

## 1. Precedência e fontes reconciliadas

- AIO-TOOL-CATALOG-001 — matriz das 40 capacidades e O1-A.
- AIO-IF-SPEC-001 — 17 famílias AIO-IF e envelope lógico comum; DRAFT / NÃO RATIFICADO.
- AIO-IF-RECON-001 — crosswalk AIO-IF ↔ CT-01..CT-10, CT Cards, autoridade, estados e limites.
- AIO_HUB_INTEGRATION_CONTRACTS_v3.0 — contratos lógicos históricos, subordinados às correções de precedência posteriores.
- AIO_HUB_DATA_ARCHITECTURE_v3.0 — dados federados, SoRs por domínio, schema físico bloqueado.
- AIO-HUB-DEST-REG-001 — inventário inicial com zero destinos confirmados; CEO decidiu manter escopo vazio; AUD9-02 OPEN/P0.
- AIO-TECH-CONTRACT-001 v0.2.9-draft — fail-closed para OUTCOME_UNKNOWN, retry e readback; não ratificado.
- Plano AUD9-01/02 — evidências de fencing e DestinationContracts; provas sandbox/SQLite não provam runtime real.
**Regra de precedência:** AIO-IF são famílias de interface; CT-01..CT-10 são contratos transversais; 40 contratos de capacidade são decomposições locais. Não são equivalentes 1:1. Uma capacidade pode depender de vários CT/AIO-IF; uma família pode atender diversas capacidades.

## 2. Envelope lógico comum

Campos comuns quando aplicáveis: contract_id/version; message_id; correlation_id/causation_id/trace_id; source_module/target_module; domain_id/tenant_id/workspace_id/project_id; entity_type/entity_id; operation; actor_id/actor_type; requested_scope/purpose; authorization_ref/approval_ref/policy_ref; payload_ref ou payload tipado; source_of_truth_ref; occurred_at/observed_at/recorded_at; evidence_refs/integrity_ref; status/error_code. idempotency_key para comandos/repetições; operation_id e IDs Run/Task/Attempt/Dispatch/Cycle/Fencing apenas quando houver execução/efeito.

Campos condicionais não são obrigatórios em toda mensagem. Tipos, cardinalidade, formatos, timezone, serialização, assinatura, limite de payload, retenção, unicidade e compatibilidade permanecem A DEFINIR por contrato ratificado.

## 3. Semântica transversal obrigatória

- Produtor responde somente pelos atributos de seu domínio; consumidor não adquire ownership. SoR é identificado por domínio/entidade/atributo/operação; índice, cache, dashboard, trace ou memória não vira SoR.
- Aprovação humana, autorização técnica, decisão de policy, admissão no destino, dispatch e aceite de negócio são atos distintos. Role/seat não equivale a principal/instância; autenticação não equivale a autorização; catálogo não concede grant.
- Ausência de evidência = UNKNOWN/UNAVAILABLE, nunca zero, ALLOW ou CONFIRMED_NO_EFFECT.
- Lifecycle de entidade é separado de estado de execução. Decisão: ALLOW/DENY/INDETERMINATE. Resultado de efeito: CONFIRMED_COMMITTED/CONFIRMED_NO_EFFECT/PARTIAL_EFFECT/OUTCOME_UNKNOWN/CONFLICTING_EVIDENCE. Evidência: NOT_VERIFIED/PARTIAL/SUFFICIENT/FAILED/STALE/CONFLICT.
- Toda operação com potencial de efeito externo precisa de operation_id, idempotency_key e correlação com Run/Attempt/Dispatch/Cycle quando aplicável. Escopo, formato, unicidade e retenção da chave são A DEFINIR por DestinationContract.
- Fencing token, quando necessário, deve ser validado no ponto do efeito, não somente no scheduler. Timeout, erro de transporte, worker indisponível, lease expirado ou ausência em leitura eventual não provam ausência de efeito.
- Sem DestinationContract e readback autoritativo, manter OUTCOME_UNKNOWN/RECONCILIATION_REQUIRED e bloquear retry automático. Read-only queries podem ser repetidas dentro dos limites da fonte; comandos com efeitos exigem política própria.
- Famílias de erros: IDENTITY_INVALID, AUTHORIZATION_DENIED, AUTHORITY_UNKNOWN, POLICY_INDETERMINATE, SCOPE_MISMATCH, SOURCE_UNKNOWN, SOR_UNKNOWN, SCHEMA_INVALID, VERSION_CONFLICT, OWNER_MISSING, DEPENDENCY_UNAVAILABLE, RATE_LIMITED, TIMEOUT, DUPLICATE, STALE_STATE, OUTCOME_UNKNOWN, READBACK_INCOMPLETE, CONFLICTING_EVIDENCE, BUDGET_EXCEEDED, APPROVAL_REQUIRED. Preservar também o erro bruto do provider por referência.
- Readback deve ocorrer na autoridade do domínio/SoR/provider competente, não em cache do executor. Evidência inclui fonte, identidade/autoridade, versão, escopo consultado, cobertura, tempo, freshness, limitações e resultado. Revisor não pode ser o próprio executor quando independência for exigida.
## 4. Decomposição das 40 capacidades

### D03 — Engenharia e criação tecnológica

#### D03-C01 — Requisitos, arquitetura técnica e especificação

- **Contrato mínimo:** I/O: demanda aprovada, contexto, restrições → requisitos rastreáveis, ADRs, critérios de aceite e plano versionado. Ops/events: submit/revise requirement; RequirementProposed/Approved/Superseded. IDs/states: requirement_id, decision_id, artifact_id, version; DRAFT→REVIEW→APPROVED/REJECTED→SUPERSEDED. Authority: owner/CEO conforme matéria; autor não aprova decisão reservada. Errors: SOURCE_MISSING, SCOPE_CONFLICT, APPROVAL_MISSING, VERSION_CONFLICT. Retry só para leitura; idempotência artifact+version. Readback da fonte e versão; aceite: rastreabilidade completa.
- **Crosswalk:** CT-06, CT-09, CT-10; IF-04, IF-09, IF-16
#### D03-C02 — Repositório, versionamento e integridade de alterações

- **Contrato mínimo:** I/O: repo/ref, branch, diff, identidade e base commit → commit/ref, revisão, histórico e evidência. Ops: inspect/propose/commit/review/tag; CommitCreated/ReviewRecorded/VersionTagged. IDs: repository_id, commit_sha, change_id, review_id; PROPOSED→COMMITTED→REVIEWED/REJECTED. Owner do repo autoriza escrita; review conforme criticidade; CEO em matérias reservadas. Errors: REPO_UNKNOWN, BASE_MOVED, AUTH_DENIED, SIGNATURE_INVALID. Retry condicionado à base; idempotência change_id; nunca repetir commit sem readback. Aceite: commit/diff/autor/review no SoR do repo.
- **Crosswalk:** CT-01, CT-06, CT-09, CT-10; IF-01, IF-04, IF-08, IF-09, IF-16
#### D03-C03 — Execução de engenharia assistida por agentes

- **Contrato mínimo:** I/O: tarefa aceita, agent principal/role, repo/worktree, branch, escopo e limites → alterações, logs, artefatos e estado. Ops: create_worktree/assign/execute/submit/close; EngineeringTaskAssigned/ArtifactProduced/AttemptEnded. IDs: run_id, task_id, attempt_id, agent_instance_id, worktree_id, commit_sha; READY/RUNNING/PAUSED/ESCALATED/TERMINAL. Paperclip coordena Run; AIOX/Orca só subworkflow delegado; CT-01 e policy no efeito. Errors: AGENT_UNAVAILABLE, SCOPE_VIOLATION, WORKTREE_CONFLICT, BUDGET_EXCEEDED, OUTCOME_UNKNOWN. Retry cria attempt correlacionado; evitar commit duplicado. Aceite: diff, testes, proveniência e revisão.
- **Crosswalk:** CT-01, CT-02, CT-03, CT-08, CT-09, CT-10; IF-05, IF-07, IF-08, IF-09, IF-15, IF-16
#### D03-C04 — Testes automatizados, QA e regressão

- **Contrato mínimo:** I/O: commit/artefato, suíte/versão, ambiente, fixtures e critérios → resultado, logs, cobertura, falhas e evidência. Ops: define_suite/run_test/collect/review; TestRunStarted/TestCaseResult/TestRunCompleted/QualityGateDecision. IDs: test_run_id, suite_id/version, commit_sha, environment_id, evidence_id; QUEUED→RUNNING→PASSED/FAILED/INCONCLUSIVE. M11 define critérios; executor não autoaprova; reviewer independente quando exigido. Errors: ENV_UNAVAILABLE, FIXTURE_INVALID, TEST_TIMEOUT, EVIDENCE_INCOMPLETE. Retry só falha transitória identificada; dedup test_run+commit+suite. Readback de log/versão/ambiente; aceite reproduzível.
- **Crosswalk:** CT-08, CT-09, CT-10; IF-07, IF-08, IF-09, IF-16
#### D03-C05 — Build, artefatos e release controlado

- **Contrato mínimo:** I/O: commit aprovado, dependências, SBOM, versão e autorização → artefato imutável, digest, provenance, release manifest e rollback plan. Ops: build/attest/package/propose_promotion/record_rollback; BuildCompleted/ArtifactAttested/ReleaseProposed. IDs: build_id, artifact_digest, sbom_id, release_id, environment_id; BUILT→ATTESTED→APPROVAL_PENDING→RELEASED/REJECTED/ROLLED_BACK. CEO aprova produção/publicação; M11 qualidade, M04 promoção. Errors: BUILD_FAILED, SBOM_MISSING, SIGNATURE_INVALID, APPROVAL_MISSING, DESTINATION_UNKNOWN. Retry build por build_id; promoção só com readback do destino. Aceite: artefato ligado a commit, dependências, aprovação e destino.
- **Crosswalk:** CT-02, CT-03, CT-08, CT-09, CT-10; IF-05, IF-07, IF-08, IF-09, IF-16, IF-17
### D04 — Agentes, modelos e IA

#### D04-C01 — Registro e ciclo de vida de agentes

- **Contrato mínimo:** I/O: role/capability aprovada, identidade, versão, owner, projeto e evidência → registro versionado e eventos; registro não prova instância ativa. Ops: register/update/propose_activation/suspend/retire; AgentRegistered/CapabilityChanged/AgentStateChanged. IDs: agent_record_id, agent_instance_id se houver, role_id, capability_id, version; PROPOSED/REGISTERED/CONFIGURED/ACTIVE/SUSPENDED/RETIRED, cada estado exige prova. M03/NOA lifecycle; M08 catálogo; CEO nomeia autoridade. Errors: ROLE_UNAPPROVED, IDENTITY_UNKNOWN, OWNER_MISSING, DUPLICATE_AGENT. Retry por record+version; readback no registry. Aceite: role, identidade, owner, escopos e estado distintos.
- **Crosswalk:** CT-01, CT-06, CT-09, CT-10; IF-01, IF-02, IF-14, IF-16, IF-17
#### D04-C02 — Catálogo de capacidades, ferramentas e permissões por agente

- **Contrato mínimo:** I/O: agent/role, capability, tool/operation, inputs/outputs, scope, dados e risco → capability record e policy refs; catálogo não concede grant. Ops: define/map/classify/request_grant/revoke_reference; CapabilityDefined/ToolMapped/GrantRequested. IDs: capability_id/version, tool_id, operation_type, policy_ref, grant_ref; DRAFT→REVIEW→APPROVED/REJECTED; grant lifecycle separado. M03 define, M06 requisitos, M08 catálogo, Hub Runtime enforcement se homologado. Errors: CAPABILITY_UNDEFINED, TOOL_UNMAPPED, SCOPE_TOO_BROAD, GRANT_MISSING, POLICY_INDETERMINATE. Não repetir decisão indeterminada; idempotência capability+version. Readback de autoridade/escopo/validade; aceite separa catálogo/aprovação/grant.
- **Crosswalk:** CT-01, CT-03, CT-06, CT-07, CT-09; IF-01, IF-05, IF-06, IF-12, IF-14, IF-15
#### D04-C03 — Acesso a modelos, roteamento e inferência

- **Contrato mínimo:** I/O: tarefa, finalidade, modelo/versão elegível, policy, contexto de dados e limite de custo → resposta, provider/model version, latência, unidades e provenance. Ops: request/route/invoke/record_usage; InferenceRequested/ModelSelected/InferenceCompleted/UsageRecorded. IDs: inference_id, provider_id, model_id/version, prompt_template_id/version, usage_id, run_id; REQUESTED→ROUTED→COMPLETED/FAILED/INDETERMINATE. M03 runtime, M07 avaliação, M10 custo, M08 integração; CEO aprova provedores pagos/trials/gastos. Errors: MODEL_UNAVAILABLE, POLICY_DENIED, DATA_SCOPE_DENIED, QUOTA_EXCEEDED, COST_UNKNOWN. Retry limitado a falha transitória; readback de usage quando disponível; custo ausente = NOT_MEASURED.
- **Crosswalk:** CT-01, CT-03, CT-04, CT-08, CT-09, CT-10; IF-01, IF-04, IF-05, IF-07, IF-08, IF-13, IF-16
#### D04-C04 — Memória, recuperação e contexto

- **Contrato mínimo:** I/O: fonte original, ACL, finalidade, classificação, versão e retenção → index/knowledge asset/context package com source refs e freshness. Ops: ingest/index/retrieve/correct_or_supersede; SourceIngested/AssetIndexed/ContextRetrieved/AssetSuperseded. IDs: source_id, source_record_id, asset_id, chunk_id, retrieval_id, context_package_id; DISCOVERED→AUTHORIZED→INDEXED→STALE/SUPERSEDED/REVOKED. M02 organiza; source owner mantém SoR; M08 integra; CT-01 autoriza ingest/read/reuse. Errors: SOURCE_UNKNOWN, PERMISSION_DENIED, ACL_STALE, PROVENANCE_MISSING, RETENTION_EXPIRED. Retry por source/version/hash; retrieval read-only. Readback sempre aponta fonte original; aceite ACL/proveniência/versão.
- **Crosswalk:** CT-01, CT-05, CT-06, CT-09, CT-10; IF-01, IF-04, IF-09, IF-16, IF-17
#### D04-C05 — Avaliação, segurança comportamental e qualidade de modelos/agentes

- **Contrato mínimo:** I/O: versão agente/modelo, dataset autorizado, critérios e baseline → scores, falhas, revisão e decisão de avaliação. Ops: define/execute/compare/review; EvaluationStarted/MetricRecorded/EvaluationCompleted/ReviewRecorded. IDs: evaluation_id, subject_version, dataset_id/version, metric_id, reviewer_ref; PLANNED→RUNNING→RESULT_READY→REVIEWED/INCONCLUSIVE. M07/M11/M06 e ANOA; reviewer independente quando exigido; avaliação não concede permissão. Errors: DATASET_UNAUTHORIZED, METRIC_UNDEFINED, BASELINE_MISSING, REVIEWER_NOT_INDEPENDENT. Retry por evaluation_id; readback de dataset/método/versão. Aceite reproduzível e limitações explícitas.
- **Crosswalk:** CT-01, CT-08, CT-09, CT-10; IF-07, IF-08, IF-09, IF-16
### D05 — Orquestração e automação

#### D05-C01 — Entrada, classificação e aceitação de solicitações

- **Contrato mínimo:** I/O: request autenticada, origem, objetivo, escopo, prioridade, restrições e prazo → request aceita/rejeitada/aguardando esclarecimento. Ops: submit/classify/accept/reject/clarify; RequestSubmitted/Validated/Accepted/Rejected. IDs: request_id, requester_principal, project_id, policy_ref, decision_id; SUBMITTED→VALIDATING→ACCEPTED/REJECTED/CLARIFICATION_REQUIRED. AIO Hub define política/prioridade institucional; Paperclip intake operacional; aceite não é approval nem dispatch. Errors: IDENTITY_UNVERIFIED, SCOPE_MISSING, AUTHORITY_MISSING. Retry idempotente por request_id. Readback do registro e decisão; aceite origem, escopo, owner e autoridade.
- **Crosswalk:** CT-01, CT-02, CT-07, CT-09; IF-01, IF-02, IF-05, IF-06, IF-07
#### D05-C02 — Decomposição e planejamento de tarefas

- **Contrato mínimo:** I/O: request aceita, objetivo, workflow template/version, dependências, orçamento e critérios → grafo de tarefas, sequência, responsáveis e artefatos. Ops: create_plan/decompose/link_dependency/assign_candidate/revise; PlanCreated/TaskCreated/DependencyLinked/PlanRevised. IDs: workflow_id/version, run_id, task_id, dependency_id, plan_version; DRAFT→VALIDATED→APPROVED_FOR_SCHEDULING/REJECTED. Paperclip coordena Run global; AIOX/Orca apenas subworkflow técnico. Erros: DEPENDENCY_CYCLE, OWNER_UNKNOWN, BUDGET_MISSING, PLAN_VERSION_CONFLICT. Retry por plan_version; readback do grafo. Aceite: dependências válidas e UNKNOWN explícito.
- **Crosswalk:** CT-01, CT-02, CT-06, CT-09, CT-10; IF-05, IF-07, IF-08, IF-16
#### D05-C03 — Scheduling, atribuição e dispatch de Runs

- **Contrato mínimo:** I/O: Run autorizada, task ready, dispatcher, worker elegível, prioridade, budget, fencing e destino se houver efeito → assignment/dispatch/ack/status. Ops: reserve/schedule/assign/dispatch/ack; ReservationCreated/TaskAssigned/DispatchIssued/DispatchAcknowledged. IDs: run_id, task_id, attempt_id, reservation_id, dispatch_id, idempotency_key, fencing_token; READY→STARTING→DISPATCHED→RUNNING/OUTCOME_UNKNOWN. Paperclip selecionado; uma autoridade efetiva por Run; AIO Hub não agenda Runs. Errors: DISPATCHER_UNVERIFIED, RESERVATION_CONFLICT, FENCING_STALE, AUTHORIZATION_INDETERMINATE, WORKER_UNAVAILABLE. Sem retry cego; fencing no ponto de efeito é requisito, não implementação. Readback dispatcher/Run/worker; aceite dispatch único e autorizado.
- **Crosswalk:** CT-01, CT-02, CT-03, CT-07, CT-09; IF-05, IF-06, IF-07, IF-08, IF-15, IF-16
#### D05-C04 — Estado, dependências, handoffs, retries e recuperação

- **Contrato mínimo:** I/O: workflow/run/task/attempt events, predecessor state, retry policy, deadline e readback → transição, handoff, recovery decision. Ops: transition/handoff/request_retry/cancel/reconcile; StateTransitioned/TaskHandedOff/RetryRequested/RunEscalated. IDs: run_id, task_id, attempt_id, cycle_id, operation_id, correlation_id; estados qualificados por entidade, UNKNOWN distinto de FAILED. M03/M04; retry de efeito externo depende de DestinationContract. Errors: INVALID_TRANSITION, STALE_STATE, DUPLICATE_EVENT, OUTCOME_UNKNOWN, CONFLICTING_EVIDENCE. Sem DestinationContract, bloquear retry automático; readback autoritativo. Aceite: transição auditável sem inferir ausência de efeito.
- **Crosswalk:** CT-02, CT-03, CT-06, CT-08, CT-09, CT-10; IF-07, IF-08, IF-15, IF-16, IF-17
#### D05-C05 — Aprovações, gates e escalonamento humano

- **Contrato mínimo:** I/O: ação exata, recurso, payload/version, ator, risco, policy e validade → approval decision, gate state e escalonamento. Ops: request/approve/reject/expire/escalate; ApprovalRequested/Granted/Rejected/Expired/Escalated. IDs: approval_id, approver_id, object_id, action, payload_hash, policy_version, expires_at; PENDING→APPROVED/REJECTED/EXPIRED/REVOKED. CEO em matérias reservadas; delegação exige grant; Paperclip só consome estado. Approval não é grant/policy. Errors: APPROVER_UNAUTHORIZED, SCOPE_MISMATCH, PAYLOAD_CHANGED, APPROVAL_EXPIRED. Não repetir decisão; idempotência approval+payload hash. Readback da aprovação/validade; aceite binding exato.
- **Crosswalk:** CT-01, CT-02, CT-07, CT-09; IF-05, IF-06, IF-12, IF-14, IF-15
### D06 — Dados, conhecimento e informação

#### D06-C01 — Definição de SoR, ownership e domínio de dados

- **Contrato mínimo:** I/O: domínio/atributo/operação, fonte candidata, owner, custodian, política e consumidores → registro SoR/authority, escopo de escrita, retenção e reconciliação. Ops: register_sor/assign_owner/declare_write_authority/supersede; SoRDeclared/OwnerAssigned/AuthorityChanged. IDs: domain_id, entity_type, attribute_id, sor_id, owner_ref, custodian_ref, version; CANDIDATE→CONFIRMED/REJECTED/SUPERSEDED. Domain Owner confirma; CEO nomeações/mudanças reservadas. Errors: SOR_UNKNOWN, OWNER_MISSING, AUTHORITY_CONFLICT, SCOPE_OVERLAP. Sem retry de conflito; idempotência domain+entity+attribute+version. Readback do registro mestre; aceite granular, não banco universal.
- **Crosswalk:** CT-05, CT-06, CT-09, CT-10; IF-04, IF-09, IF-13, IF-16, IF-17
#### D06-C02 — Modelagem, schemas e versionamento de dados

- **Contrato mínimo:** I/O: entidade, domínio, atributos, tipos, invariantes, relações e compatibilidade → schema lógico versionado, migration plan e compatibility matrix. Ops: propose/validate/publish/deprecate; SchemaProposed/Validated/Versioned/Deprecated. IDs: schema_id/version, entity_type, field_id, migration_id; DRAFT→REVIEW→RATIFIED→DEPRECATED. M08 contratos; módulo dono; M11 qualidade; schema físico bloqueado até gates. Errors: TYPE_MISMATCH, REQUIRED_FIELD_MISSING, INVARIANT_FAILED, BREAKING_CHANGE_UNAPPROVED. Retry validation read-only; migration não repetir sem backup/transação/readback. Aceite: compatibilidade e owner explícitos.
- **Crosswalk:** CT-06, CT-09, CT-10; IF-04, IF-09, IF-16, IF-17
#### D06-C03 — Ingestão, sincronização autorizada e reconciliação

- **Contrato mínimo:** I/O: source ref, dataset, consent/authority, scope, mapping, version, timestamp e dedup → ingest record, validation report, diff e outcome. Ops: authorize/ingest/validate/reconcile/record_sync; IngestStarted/BatchAccepted/ConflictDetected/ReconciliationCompleted. IDs: ingest_id, source_id, batch_id, record_id, source_record_id, correlation_id; PROPOSED→AUTHORIZED→INGESTED/PARTIAL/REJECTED/CONFLICT. Owner fonte autoriza; CEO autoriza sync externa; nenhuma sync nesta fase. Errors: SOURCE_UNAUTHORIZED, SCHEMA_INVALID, DUPLICATE_RECORD, PARTIAL_BATCH, SOURCE_STALE, CONFLICT. Retry só batch idempotente/cursor autoritativo. Readback origem/destino/contagens; aceite proveniência e divergências.
- **Crosswalk:** CT-01, CT-03, CT-05, CT-06, CT-09, CT-10; IF-02, IF-04, IF-09, IF-10, IF-11, IF-16, IF-17
#### D06-C04 — Indexação, busca e recuperação de conhecimento

- **Contrato mínimo:** I/O: source record autorizada, ACL, versão, classificação, chunking/index profile e freshness → resultados, scores, trechos e source refs. Ops: index/search_lexical/search_vector/retrieve/invalidate; IndexCreated/SearchExecuted/ContextRetrieved/IndexInvalidated. IDs: index_id/version, source_record_id, chunk_id, query_id, retrieval_id; INDEX_PENDING→INDEXED→STALE/INVALIDATED. M02 indexa; SoR mantém autoridade; CT-01 em ingest/retrieve/reuse. Errors: ACL_DENIED, SOURCE_NOT_FOUND, INDEX_STALE, PROVENANCE_BROKEN. Retry index por source/version; search read-only. Readback fonte original/freshness; aceite ACL e provenance sem índice virar SoR.
- **Crosswalk:** CT-01, CT-05, CT-06, CT-08, CT-09; IF-01, IF-04, IF-09, IF-16, IF-17
#### D06-C05 — Retenção, exportação, backup e recuperação de dados

- **Contrato mínimo:** I/O: SoR/domain, classificação, retention, legal hold, export format, backup schedule, RPO/RTO aprovados → retention record, export manifest, backup/recovery report. Ops: set_retention/request_export/create_backup/verify_backup/plan_restore; RetentionChanged/ExportPrepared/BackupRecorded/RecoveryVerified. IDs: sor_id, retention_policy_id, export_id, backup_id, recovery_id; REQUESTED→APPROVED→COMPLETED/FAILED; recovery NOT_TESTED/TESTED. CEO aprova política global/export/gasto; Domain Owner autoriza escopo; custodian executa sob mandato. Errors: LEGAL_HOLD, EXPORT_SCOPE_DENIED, BACKUP_INCOMPLETE, RPO_UNDEFINED. Retry por snapshot id; restore só com autorização. Readback manifest/hashes/contagens; aceite RPO/RTO e prova de restore.
- **Crosswalk:** CT-01, CT-05, CT-06, CT-09, CT-10; IF-04, IF-09, IF-13, IF-14, IF-16, IF-17
### D07 — Aplicações, backend e integração

#### D07-C01 — Catálogo e versionamento de APIs/contratos

- **Contrato mínimo:** I/O: interface, producer/consumer, operation, schema, auth, errors, version, compatibility e owner → contrato catalogado e validation report. Ops: register/validate/publish/deprecate; ContractRegistered/Validated/Versioned/BreakingChangeProposed. IDs: contract_id/version, producer_id, consumer_id, operation_id, schema_ref; DRAFT→REVIEW→RATIFIED→DEPRECATED. M08 catálogo; produtores decidem semântica; CEO mudança material. Errors: OWNER_MISSING, SCHEMA_MISSING, VERSION_CONFLICT, BREAKING_CHANGE. Retry validation read-only; publicação idempotente contract+version. Readback registry; aceite: status de contrato não confundido com integração.
- **Crosswalk:** CT-03, CT-06, CT-07, CT-09, CT-10; IF-05, IF-07, IF-09, IF-16
#### D07-C02 — Identidade de serviço e contexto de autorização

- **Contrato mínimo:** I/O: service principal, issuer, audience, tenant/project, operation, resource, scope e token/attestation ref → authorization context e decision ref. Ops: resolve_identity/validate_token/bind_context/request_policy; ServiceIdentityResolved/ContextBound/PolicyDecisionRecorded. IDs: service_principal_id, issuer_id, session_id, context_id, decision_id; VALID/EXPIRED/REVOKED/UNKNOWN; ALLOW/DENY/INDETERMINATE. M06 requisitos; M08 integra; Hub Runtime boundary lógica, sem IdP/grant verificado. Errors: UNKNOWN_ISSUER, AUDIENCE_MISMATCH, TOKEN_EXPIRED, TENANT_UNKNOWN, POLICY_INDETERMINATE. Sem retry para auth inválida; revalidar no efeito. Readback issuer/session/policy; aceite identidade ≠ autorização.
- **Crosswalk:** CT-01, CT-03, CT-07, CT-09; IF-01, IF-02, IF-05, IF-06, IF-14, IF-15
#### D07-C03 — Adaptadores e conectores de ferramentas/destinos

- **Contrato mínimo:** I/O: tool/operation, provider, destination_id, contract version, credential ref, mapping, rate limits e readback → invocation result normalizado e evidence refs. Ops: register_adapter/validate_mapping/admit_destination/invoke/normalize; AdapterRegistered/DestinationAdmitted/InvocationStarted/ProviderResultObserved. IDs: adapter_id/version, destination_id, operation_type, invocation_id, operation_id, idempotency_key; NOT_CONFIGURED→CANDIDATE→REVIEWED→ADMITTED/REJECTED. M08 catálogo; Destination Owner/provider governa destino; CEO decidiu manter inventário sem destinos. Errors: DESTINATION_UNKNOWN, CONTRACT_MISSING, CREDENTIAL_UNAVAILABLE, RATE_LIMITED, PROVIDER_ERROR. Sem retry externo sem idempotência/readback. Aceite owner, identity, auth, error, readback e versão por operação.
- **Crosswalk:** CT-01, CT-03, CT-06, CT-07, CT-09, CT-10; IF-05, IF-07, IF-08, IF-11, IF-12, IF-14, IF-15, IF-16, IF-17
#### D07-C04 — Eventos, webhooks e mensageria

- **Contrato mínimo:** I/O: event schema/version, producer, subscription, ordering/delivery guarantee, retention, retry/DLQ → event envelope, delivery receipts, replay/failure records. Ops: publish/subscribe/ack/replay/dead_letter; DomainEventPublished/DeliveryAttempted/DeliveryAcknowledged/DeadLettered. IDs: event_id, message_id, subscription_id, sequence_id, correlation_id, causation_id; PUBLISHED→DELIVERED/RETRY_PENDING/DEAD_LETTERED. Producer autoriza evento; M08 integra; M04 processo. Errors: SCHEMA_INVALID, SUBSCRIBER_UNKNOWN, ORDERING_GAP, DELIVERY_TIMEOUT, DUPLICATE_EVENT. At-least-once exige consumer idempotente; ordering/retention A DEFINIR. Readback broker/offset; aceite semântica delivery/replay declarada.
- **Crosswalk:** CT-02, CT-03, CT-06, CT-08, CT-09; IF-07, IF-08, IF-09, IF-15, IF-16
#### D07-C05 — Idempotência, retries, readback e reconciliação de efeitos

- **Contrato mínimo:** I/O: destination+operation, payload hash, idempotency key, dispatch/attempt, readback authority/window → effect outcome, reconciliation state e evidence. Ops: register_intent/admit_effect/query_readback/reconcile/classify/compensate; EffectIntentRecorded/EffectObserved/ReadbackCompleted/OutcomeClassified. IDs: operation_id, dispatch_id, attempt_id, cycle_id, idempotency_key, fencing_token, readback_id; COMMITTED/NO_EFFECT/PARTIAL/UNKNOWN/CONFLICT. DestinationContract por destino/operação; registry sem destinos confirmados; AUD9-02 OPEN/P0. Errors: OUTCOME_UNKNOWN, READBACK_INCOMPLETE, KEY_SCOPE_UNKNOWN, FENCING_STALE, EVIDENCE_CONFLICT. Timeout/ausência não prova NO_EFFECT; bloquear retry automático. Aceite: prova autoritativa, temporalidade, cobertura, idempotência e compensação.
- **Crosswalk:** CT-01, CT-02, CT-03, CT-06, CT-07, CT-09, CT-10; IF-05, IF-07, IF-08, IF-09, IF-11, IF-15, IF-16, IF-17
### D08 — Infraestrutura, execução e distribuição

#### D08-C01 — Ambientes, configuração e segregação

- **Contrato mínimo:** I/O: environment, tenant/project, classification, config refs, network/storage boundaries e scope → environment manifest, config version e isolation evidence. Ops: define/bind_config/validate_segregation/record_change; EnvironmentDefined/ConfigVersioned/SegregationReviewed. IDs: environment_id, tenant_id, config_id/version, change_id; PROPOSED→DEFINED→REVIEWED→APPROVED/REJECTED. M04/M08/M06; CEO aprova produção/exposição/custo. Errors: ENV_UNKNOWN, CONFIG_SECRET_EXPOSED, TENANT_BOUNDARY_MISSING, POLICY_DENIED. Retry validação; escrita exige change_id; readback sem revelar segredos. Aceite fronteiras e segregação evidenciadas.
- **Crosswalk:** CT-01, CT-03, CT-06, CT-07, CT-09, CT-10; IF-01, IF-02, IF-10, IF-16, IF-17
#### D08-C02 — Runtime de serviços e workers

- **Contrato mínimo:** I/O: workload spec/version, image/artifact digest, identity, resource limits, health/readiness e lifecycle policy → runtime instance ref, status e health events. Ops: schedule/start/stop/restart/health_check; WorkloadStarted/HealthChanged/WorkloadStopped/CrashObserved. IDs: workload_id, runtime_instance_id, artifact_digest, environment_id, worker_id; DEFINED→SCHEDULED→RUNNING/DEGRADED/STOPPED/FAILED. M04 operação; M03 agentes; M08 plataforma; CEO produção/custos. Errors: IMAGE_UNTRUSTED, IDENTITY_MISSING, RESOURCE_LIMIT, HEALTHCHECK_FAILED, RUNTIME_UNKNOWN. Restart idempotente por workload+desired version; registro não prova ativo. Readback runtime real; aceite health, isolation, identity e logs em ambiente autorizado.
- **Crosswalk:** CT-01, CT-02, CT-03, CT-08, CT-09, CT-10; IF-05, IF-07, IF-08, IF-15, IF-16
#### D08-C03 — Rede, ingresso, DNS e comunicação segura

- **Contrato mínimo:** I/O: endpoint, hostname/domain, certificate, routing/network zones, exposure approval e TLS policy → ingress config, route status e certificate evidence. Ops: propose_route/validate_dns/bind_certificate/publish_ingress/revoke; RouteProposed/DNSValidated/CertificateBound/IngressChanged. IDs: domain_id, endpoint_id, route_id, cert_ref, change_id; PROPOSED→VALIDATED→APPROVED→ACTIVE/REVOKED. M04/M06/M08; CEO aprova exposição pública/domínio/custo. Errors: DNS_UNVERIFIED, CERT_INVALID, ROUTE_CONFLICT, EXPOSURE_NOT_APPROVED, TLS_POLICY_FAILED. Retry DNS read-only; publicação requer idempotência/readback; nenhuma mudança autorizada. Aceite DNS/cert/route/TLS e aprovação.
- **Crosswalk:** CT-01, CT-03, CT-07, CT-09, CT-10; IF-01, IF-05, IF-11, IF-15, IF-16
#### D08-C04 — CI/CD, promoção e rollback de releases

- **Contrato mínimo:** I/O: artifact digest, source commit, SBOM, tests, approvals, target environment e rollback manifest → promotion record, deployment outcome, rollback evidence. Ops: validate_release/request_promotion/promote/rollback; PromotionRequested/DeploymentObserved/RollbackInitiated/RollbackCompleted. IDs: release_id, artifact_digest, environment_id, deployment_id, rollback_id; BUILT→GATED→APPROVED→PROMOTED/FAILED/ROLLED_BACK. M05 constrói; M11 QA; M04 operação; CEO aprova produção. Errors: GATE_OPEN, APPROVAL_MISSING, ARTIFACT_MISMATCH, DEPLOYMENT_UNKNOWN, ROLLBACK_UNAVAILABLE. Sem retry cego; reconciliar estado alvo. Readback ambiente/digest; aceite evidência em ambiente autorizado.
- **Crosswalk:** CT-01, CT-02, CT-03, CT-08, CT-09, CT-10; IF-05, IF-07, IF-08, IF-16, IF-17
#### D08-C05 — Capacidade, backup de infraestrutura e recuperação

- **Contrato mínimo:** I/O: resource inventory, workload, thresholds, backup policy, RPO/RTO e budget aprovado → capacity report, backup manifest, recovery plan/test evidence. Ops: measure_capacity/set_threshold/record_backup/verify_backup/plan_recovery; CapacityMeasured/ThresholdBreached/BackupRecorded/RecoveryPlanned. IDs: resource_id, workload_id, backup_id, snapshot_id, recovery_plan_id; AVAILABLE/CONSTRAINED/EXHAUSTED; backup CREATED/VERIFIED/STALE. M04/M10/M06; CEO orçamento/risco; RPO/RTO não definidos. Errors: METRIC_NOT_MEASURED, BACKUP_INCOMPLETE, STORAGE_QUOTA, RPO_UNDEFINED, RESTORE_NOT_TESTED. Retry backup por snapshot; restore exige autorização. Readback manifest/hash/contagens; aceite recuperação demonstrada separadamente.
- **Crosswalk:** CT-04, CT-06, CT-08, CT-09, CT-10; IF-04, IF-07, IF-08, IF-13, IF-16, IF-17
### D09 — Segurança, identidade, privacidade e risco

#### D09-C01 — Identidade e ciclo de vida de pessoas/agentes/serviços

- **Contrato mínimo:** I/O: principal type, issuer, subject, role/seat, owner, status, source/proof → identity lifecycle record e revocation events. Ops: register/verify/suspend/revoke; PrincipalRegistered/IdentityVerified/IdentitySuspended/IdentityRevoked. IDs: principal_id, identity_id, issuer_id, subject_id, role_id, lifecycle_version; PROPOSED→REGISTERED→VERIFIED→SUSPENDED/REVOKED. M06 requisitos; M03 agentes; M08 serviços; CEO nomeia/delega. Errors: PRINCIPAL_COLLISION, ISSUER_UNKNOWN, ROLE_NOT_APPROVED, OWNER_MISSING. Retry por issuer+subject; readback Identity SoR. Aceite: humano/agente/serviço e role/instance distintos.
- **Crosswalk:** CT-01, CT-06, CT-07, CT-09, CT-10; IF-01, IF-02, IF-14, IF-15, IF-16
#### D09-C02 — Autenticação e workload identity

- **Contrato mínimo:** I/O: principal, issuer, credential ref, audience, challenge/session, tenant e freshness → authenticated context ou rejection evidence. Ops: authenticate/validate_token/attest_workload/refresh/terminate; AuthenticationSucceeded/Failed/SessionRefreshed/SessionRevoked. IDs: authn_id, principal_id, issuer_id, session_id, token_jti_hash; AUTHENTICATED/EXPIRED/REVOKED/FAILED/UNKNOWN. M06 define; Identity Provider/Runtime executa quando designado; segredo nunca no contrato. Errors: INVALID_SIGNATURE, UNKNOWN_ISSUER, AUDIENCE_MISMATCH, EXPIRED, REPLAY_DETECTED. Sem retry para falha de identidade; refresh exige issuer válido. Readback issuer/session; aceite autenticidade/freshness demonstradas.
- **Crosswalk:** CT-01, CT-07, CT-09; IF-01, IF-02, IF-05, IF-14, IF-15
#### D09-C03 — Autorização, políticas e enforcement independente

- **Contrato mínimo:** I/O: principal/context, action, resource, target, purpose, data scope, approval/grant e policy version → ALLOW/DENY/INDETERMINATE com razões/evidências. Ops: evaluate/bind/enforce/revalidate/revoke; PolicyEvaluated/DecisionBound/EnforcementDenied/GrantRevoked. IDs: decision_id, policy_id/version, grant_id, resource_id, action_id, target_id, operation_id; ALLOW/DENY/INDETERMINATE. CEO política institucional/exceções; M06 requisitos; Hub Platform Runtime boundary lógica, sem instância verificada. Errors: POLICY_UNAVAILABLE, AUTHORITY_UNKNOWN, SCOPE_MISMATCH, GRANT_REVOKED, BINDING_CHANGED. INDETERMINATE fail-closed; revalidar no ponto do efeito. Readback policy/decision/effect; aceite enforcement independente e binding exato.
- **Crosswalk:** CT-01, CT-03, CT-07, CT-09; IF-01, IF-02, IF-05, IF-06, IF-12, IF-14, IF-15, IF-17
#### D09-C04 — Segredos, chaves e credenciais

- **Contrato mínimo:** I/O: secret metadata, owner/custodian, purpose, scope, version, expiry e access request → secret reference, rotation/revocation events e audit; nunca secret value em log. Ops: request_access/issue_reference/rotate/revoke/audit; SecretAccessGranted/SecretRotated/SecretRevoked. IDs: secret_id, secret_version, custodian_id, access_request_id, key_ref; ACTIVE/ROTATION_DUE/REVOKED/EXPIRED. M06 policy; M08 integração; M04 infraestrutura; CEO privilégios/exceções/custo. Errors: CUSTODIAN_UNKNOWN, ACCESS_DENIED, SECRET_EXPIRED, ROTATION_FAILED, KEY_UNAVAILABLE. Sem retry de acesso negado; rotação idempotente secret+version. Readback metadata/rotation, nunca valor; aceite custodian, ACL, version, expiry e audit.
- **Crosswalk:** CT-01, CT-03, CT-07, CT-09, CT-10; IF-01, IF-05, IF-14, IF-15, IF-16
#### D09-C05 — Privacidade, segregação, auditoria de segurança e incidentes

- **Contrato mínimo:** I/O: data classification, processing purpose, tenant boundary, retention, event/incident/evidence → privacy/security decision, incident record, audit refs e remediation status. Ops: classify/evaluate/open/contain/notify/close; ClassificationChanged/IncidentOpened/ContainmentRecorded/IncidentClosed. IDs: data_class_id, incident_id, audit_event_id, policy_ref/version, evidence_id; OPEN/CONTAINED/INVESTIGATING/RESOLVED/CLOSED. M06 segurança; M04 operação; ANOA sinais; CEO aceita risco material; Audit Ledger distinto de telemetria. Errors: CLASSIFICATION_UNKNOWN, RETENTION_CONFLICT, CROSS_TENANT_ACCESS, INCIDENT_OWNER_UNKNOWN, AUDIT_GAP. Sem retry de contenção sem playbook/approval; readback SoR incidente/audit. Aceite segregação, retenção, custódia e independência.
- **Crosswalk:** CT-01, CT-06, CT-07, CT-08, CT-09, CT-10; IF-01, IF-02, IF-08, IF-09, IF-14, IF-15, IF-17
### D10 — Observabilidade, qualidade e economia tecnológica

#### D10-C01 — Coleta de logs, métricas e eventos

- **Contrato mínimo:** I/O: signal definition, source, timestamp, environment, tenant/project, classification, sampling e retention → telemetry estruturada e freshness/quality metadata. Ops: emit_log/record_metric/publish_event/validate_signal; LogEmitted/MetricRecorded/SignalDropped/TelemetryIngested. IDs: signal_id, event_id, trace_id, source_id, schema_version; RECEIVED/ACCEPTED/DROPPED/STALE/NOT_MEASURED. ANOA transversal; M04 operação; M08 integra; M06 proteção. Errors: SCHEMA_INVALID, SOURCE_UNKNOWN, PII_EXPOSURE, CLOCK_SKEW, INGESTION_GAP. Retry at-least-once com dedup event_id; readback telemetria não prova efeito nem audit record. Aceite cobertura/freshness/classificação/retention.
- **Crosswalk:** CT-06, CT-08, CT-09; IF-07, IF-08, IF-09, IF-16
#### D10-C02 — Tracing e correlação ponta a ponta

- **Contrato mínimo:** I/O: request/run/task/attempt/invocation/event refs, trace context, parent/causation e timestamps → spans, trace graph e correlation report. Ops: start_trace/create_span/link_event/close/reconcile; TraceStarted/SpanRecorded/TraceCompleted/TraceGapDetected. IDs: trace_id, span_id, parent_span_id, correlation_id, causation_id, run_id, operation_id; OPEN/COMPLETE/PARTIAL/EXPIRED. ANOA; M03/M04/M08 producers; envelope AIO-IF. Errors: TRACE_CONTEXT_MISSING, ORPHAN_SPAN, CLOCK_SKEW, TRACE_GAP, CROSS_TENANT_LINK. Retry span por span_id; não inferir causalidade temporal. Readback graph/fontes; aceite correlação preservada e gaps explícitos.
- **Crosswalk:** CT-02, CT-03, CT-08, CT-09; IF-07, IF-08, IF-09, IF-15, IF-16
#### D10-C03 — Avaliação contínua, regressão e qualidade operacional

- **Contrato mínimo:** I/O: service/agent/model version, SLO/criteria, dataset, baseline, incident/trace evidence e reviewer → evaluation report, trend, regression e gate recommendation. Ops: define_slo/schedule_eval/compare/record_regression/review; EvaluationScheduled/RegressionDetected/QualityReviewed. IDs: evaluation_id, subject_version, dataset_version, metric_id, gate_id, reviewer_ref; PLANNED→RUNNING→PASS/FAIL/INCONCLUSIVE→REVIEWED. ANOA observa/avalia; M07 inteligência; M11 qualidade; M06 segurança; independência quando exigida. Errors: BASELINE_MISSING, DATASET_INVALID, SLO_UNDEFINED, REVIEWER_NOT_INDEPENDENT. Retry controlado; readback dataset/método/resultado; aceite métricas reproduzíveis e thresholds aprovados.
- **Crosswalk:** CT-08, CT-09, CT-10; IF-07, IF-08, IF-09, IF-16
#### D10-C04 — Alertas, incidentes e resposta operacional

- **Contrato mínimo:** I/O: signal/threshold, severity model, service owner, runbook, escalation policy e incident evidence → alert, ack, incident timeline e closure evidence. Ops: evaluate_alert/notify/ack/escalate/resolve/close; AlertFired/AlertAcknowledged/IncidentEscalated/IncidentResolved. IDs: alert_id, incident_id, runbook_id/version, owner_ref, event_id; FIRING→ACKNOWLEDGED→INVESTIGATING→MITIGATED→RESOLVED/CLOSED. M04 incidente operacional; M06 segurança; ANOA sinais; CEO risco material. Errors: OWNER_UNKNOWN, RUNBOOK_MISSING, ALERT_STALE, NOTIFICATION_FAILED, SEVERITY_UNDEFINED. Retry notificação idempotente; contenção externa depende de autoridade. Readback timeline/owner/decisões; aceite ack/escalonamento/resolução rastreáveis.
- **Crosswalk:** CT-01, CT-02, CT-08, CT-09; IF-05, IF-06, IF-07, IF-08, IF-15
#### D10-C05 — Custo, consumo, quotas e valor por workload

- **Contrato mínimo:** I/O: provider usage/billing, model/tool/workload, run/project, period, currency, pricing version e source confidence → observed/estimated/imputed/proxy cost, quota e decision support. Ops: ingest_usage/normalize/allocate/compare_budget/alert; UsageObserved/CostEstimated/QuotaBreached/BudgetThresholdReached. IDs: usage_id, provider_id, workload_id, run_id, cost_entry_id, pricing_version; OBSERVED/ESTIMATED/IMPUTED/PROXY/NOT_MEASURED. M10 analisa; CEO aprova gasto; CFO role não configurada; billing SoR UNKNOWN. Errors: BILLING_SOURCE_UNKNOWN, CURRENCY_MISSING, RATE_CARD_STALE, USAGE_UNATTRIBUTED, QUOTA_UNKNOWN. Retry por provider event id; estimativa não é cobrança. Readback provider/ledger; aceite fonte, método, moeda, período e confiança comparáveis.
- **Crosswalk:** CT-04, CT-06, CT-08, CT-09, CT-10; IF-04, IF-07, IF-08, IF-13, IF-16
## 5. Matriz de cobertura transversal CT

## 6. Limites técnicos e lacunas consolidadas

1. AIO-IF-SPEC-001, AIO-IF-RECON-001 e CT crosswalk permanecem DRAFT/não ratificados integralmente; as 40 decomposições não ratificam contratos globais.
1. Nenhum schema físico, API executável, endpoint, banco, transporte, IdP, PDP/PEP, broker, runtime ou pipeline é congelado.
1. AIO-HUB-DEST-REG-001 mantém zero destinos confirmados. O CEO decidiu manter o escopo inicial vazio; não preencher exemplos fictícios.
1. AUD9-02 permanece OPEN/P0; sem DestinationContract concreto, não declarar ADMITTED/CONNECTED/VERIFIED e não autorizar retry externo.
1. AUD9-01 permanece aberto para prova no runtime real; provas sandbox/SQLite são referência, não evidência de produção.
1. SoRs físicos, owners/custodians, operadores e reviewers independentes continuam UNKNOWN/não designados conforme O1-A.
1. Schema físico da arquitetura de dados continua bloqueado; 14 domínios federados preservam autoridade de cada produtor.
1. ANOA-TECH-SPEC permanece Draft; telemetria não substitui Audit Ledger.
1. Paperclip é selecionado para control plane operacional, mas runtime/integração não verificados; AIO Hub permanece institucional e fora do dispatch de Runs.
1. Não houve instalação, configuração, grants, credenciais, integração, migração, teste dinâmico, gasto, contratação, deploy ou sincronização externa.
## 7. Critério de conclusão documental O1-B

- 40/40 capacidades possuem contrato mínimo decomposto nos campos previstos.
- Cada capacidade referencia CT-xx e AIO-IF aplicáveis, sem equivalência 1:1 presumida.
- Estados, autoridade, SoR, retry, idempotência, readback e aceite estão explícitos ou marcados UNKNOWN/A DEFINIR.
- Contratos com efeitos externos respeitam fail-closed e ausência de DestinationContract.
- Lacunas e dependências alimentam O1-C, O1-D e O1-E sem reabrir silenciosamente decisões anteriores.
## 8. Estado

- **APPROVED:** execução documental O1-B aprovada pelo CEO em 2026-11-24.
- **DOCUMENTED:** 40 decomposições candidatas registradas.
- **IMPLEMENTED:** somente documentação.
- **TESTED:** nenhum teste técnico executado por esta etapa.
- **VERIFIED:** readback textual pós-gravação; não é ratificação técnica nem integridade criptográfica.
- **SYNCED:** não realizado.
**Critério de conclusão:** 40/40 cards presentes, referências CT/AIO-IF, limites e lacunas documentados, readback concluído.

**Limites:** modo manual/documental, append-only. Nenhuma nomeação, grant, credencial, configuração, integração, teste dinâmico, migração, gasto, contratação, deploy, publicação ou produção.

## O1-C — TOOL CAPABILITY CROSSWALK — v0.1 DOCUMENTAL — 2026-11-24

**Escopo aprovado:** cruzar o inventário de ferramentas candidatas com as 40 capacidades D03–D10 de O1-B, identificando cobertura funcional documentada, complementaridade, alternativas, sobreposição, lacunas e evidências pendentes. Trabalho documental/read-only; sem instalação, configuração, grant, integração, benchmark ou teste técnico.

### 1. Método, taxonomia e limites

- Unidade: **capacidade + caso de uso + workflow/Run + tenant/projeto + ambiente**. Não atribuir cobertura global a uma marca.
- Resultados: **ATENDE DOCUMENTALMENTE**, **ATENDE PARCIALMENTE**, **NÃO ATENDE**, **DESCONHECIDO** ou **N/A**. “Atende documentalmente” significa que a função aparece nas fontes consultadas; não significa teste, integração ou homologação.
- Papéis por caso de uso: **Principal**, **Complementar**, **Alternativa** ou **Sobreposição não necessária**. Não há ranking global.
- Capacidade nativa, recurso experimental/beta, extensão, integração customizada e roadmap devem ser separados. Quando a fonte não demonstra o requisito, a conclusão permanece parcial/desconhecida.
- Custo/licença: Open Source, source-available, Community/self-hosted, Free tier, Freemium, Trial, Paid/commercial e self-hosted cost são categorias distintas. “Open source” não significa custo total zero; Free-first exige entitlement real confirmado.
- Evidência: documentação e perfis existentes no Tool Catalog, especialmente seções 19–21 e fontes oficiais nelas citadas. Data de corte documental: 2026-11-24. Para candidatas sem versão/edição/commit fixados, vigência e entitlement **NÃO CONFIRMADOS**. Documentação de fornecedor comprova declaração, não desempenho real.
- Esta matriz é triagem comparativa inicial; não equivale à ficha completa obrigatória M08-SK-01 para cada ferramenta.
### 2. Crosswalk das 40 capacidades

#### D03 — Engenharia e criação tecnológica

#### D04 — Agentes, modelos e inteligência artificial

#### D05 — Orquestração e automação

#### D06 — Dados, conhecimento e informação

#### D07 — Aplicações, backend e integração

#### D08 — Infraestrutura, execução e distribuição

#### D09 — Segurança, identidade, privacidade e risco

#### D10 — Observabilidade, qualidade e economia tecnológica

### 3. Leitura transversal da composição

**3.1 Núcleo de engenharia e agentes**

- **AIOX**: framework de engenharia, agentes especializados, squads e workflows técnicos. Não é automaticamente control plane institucional nem substituto de todos os runtimes.
- **Orca Dev**: IDE/ADE, worktrees, sessões e execução de coding agents; orchestration estruturada documentada como experimental na baseline. Não é SoR institucional.
- **Paperclip**: plataforma oficialmente escolhida para control plane operacional; objetivos, agentes, tasks, approvals, budgets e activity. Runner nativo aparece como experimental/limitado na baseline. Mantém-se a única autoridade scheduling/dispatch por Run quando designado.
- **OpenHands, SWE-agent, OpenCode, Cline, Roo Code, Continue e Aider**: alternativas/complementos para execução de engenharia; não presumir equivalência funcional ou isolamento entre si.
- Não há adapter/contrato pronto Paperclip↔AIOX, Paperclip↔Orca ou AIOX↔Orca confirmado. CLI, shell, MCP ou APIs são caminhos possíveis, não prova de integração.
**3.2 Orquestração e automação**

- Paperclip é control plane de agentes; Temporal é candidato a workflow durável; Airflow é pipeline de dados; Kestra/Windmill são workflow/job automation; n8n/Activepieces são automação e integração. Dify/Flowise são construtores de aplicações LLM; LangGraph é framework/runtime de agentes. Não tratar estas categorias como intercambiáveis.
- Por Run, uma única autoridade operacional de scheduling/dispatch. Subworkflows podem ser coordenados internamente quando encapsulados e subordinados.
**3.3 Dados, backend e conhecimento**

- PostgreSQL/Supabase/Appwrite/Directus/Hasura podem fornecer camadas de dados/backend, mas não definem por si mesmos SoR, owner, custodian ou autoridade de escrita.
- Qdrant/Weaviate/pgvector são opções de indexação vetorial; Haystack/LlamaIndex são frameworks de ingestão/recuperação; Mem0/Zep são candidatas a memória. Não introduzir banco vetorial separado sem requisito comprovado.
- MinIO/storage e backup tooling cobrem partes de retenção/exportação; recuperação e RPO/RTO exigem política, operação e teste específico.
**3.4 Segurança e observabilidade**

- Keycloak/authentik: IAM; OPA/Cedar: policy decision; OpenBao/Infisical/SOPS: segredos/configuração. São camadas complementares; nenhuma é governança institucional AIO pronta.
- OpenTelemetry: instrumentação; Prometheus: métricas; Grafana/Loki: visualização/logs; Tempo/Jaeger: tracing; Langfuse/Phoenix: avaliação/observabilidade de IA; Sentry: erros de aplicação. ANOA e Audit Ledger mantêm funções distintas.
### 4. Sobreposições e decisões que NÃO devem ser antecipadas

1. **AIOX × Orca × coding agents:** sobreposição em execução e workflow técnico; decidir por evidência de uso real, curva de aprendizagem, qualidade, isolamento, integração e tempo do CEO.
1. **Paperclip × AIOX × Orca:** coordenação em níveis diferentes; não permitir dispatch concorrente da mesma Run. AIO Hub permanece institucional, fora da cadeia operacional.
1. **n8n × Activepieces × Temporal × Kestra × Airflow × Windmill:** categorias e semânticas diferentes; selecionar por classe de workflow, não por popularidade.
1. **Supabase × Appwrite × Directus × Hasura:** sobreposição em backend/API, com diferenças de modelo, dependências e licenças.
1. **Qdrant × Weaviate × pgvector:** alternativas de indexação; banco vetorial dedicado só se qualidade, escala e operação justificarem.
1. **Keycloak × authentik; OpenBao × Infisical; Prometheus/Grafana/Loki/Tempo × Langfuse/Phoenix/Sentry:** avaliar por subcapacidade e arquitetura, não como pacotes equivalentes.
1. **ERPNext × Odoo × Dolibarr; Twenty × SuiteCRM × EspoCRM; Chatwoot × Zammad; Mautic × Listmonk:** pertencem a capacidades D11/D12 em grande parte, fora das 40 capacidades estruturais O1-B. Permanecem no radar global, sem decisão nesta etapa.
### 5. Lacunas e capacidades não cobertas por uma ferramenta isolada

- Autoridade institucional, decisões do CEO, SoR ownership, custódia, classificação de dados, segregação de funções e aprovação não são delegados a um produto apenas por possuir feature semelhante.
- Contracts/adapter registry AIO, DestinationContracts por operação, identidade e grants AIO, policy enforcement no ponto de efeito, fencing, readback autoritativo e Audit Ledger independente continuam exigindo desenho e evidência próprios.
- D06-C01 (SoR/ownership), D07-C05 (idempotência/readback end-to-end), D09-C05 (privacidade/incident/audit lifecycle) e partes de D10-C04/C05 não têm cobertura completa demonstrada por uma ferramenta candidata.
- Nenhum ambiente AIO, IdP, PDP/PEP, runtime, broker, banco, backup, telemetria, pipeline ou destino foi homologado por esta O1-C.
- Nenhum custo real, entitlement de conta/plano, TCO ou capacidade sob carga foi medido nesta rodada.
### 6. Prioridade de avaliação individual subsequente

**Prioridade 1 — composição inicial escolhida:** Paperclip, AIOX e Orca Dev. Preservar a escolha inicial do Paperclip e testar a complementaridade somente em fase técnica separada, com autorização própria.

**Prioridade 2 — blocos estruturais:** LiteLLM + Ollama/vLLM; Qdrant/pgvector + Haystack/LlamaIndex; Temporal/Kestra/n8n/Activepieces; PostgreSQL/Supabase/Appwrite/Directus; Keycloak/authentik + OPA/Cedar + OpenBao/Infisical; OpenTelemetry + Prometheus/Grafana/Loki/Tempo; Langfuse/Phoenix.

**Prioridade 3 — capacidade de entrega de produto e negócio:** Next.js/React/Expo, Coolify/Docker/Kubernetes, PostHog, ERP/CRM, atendimento, marketing e commerce. A cobertura D11/D12 deverá ser tratada em etapa própria; não misturar sua seleção com a avaliação das 40 capacidades D03–D10.

A prioridade indica ordem de investigação, não adoção, contratação, instalação ou decisão final.

### 7. Critérios de passagem para avaliação aprofundada

Para cada candidata priorizada: versão/tag/commit; licença e edição; interfaces; capacidades nativas versus beta/extensão/customização; dependências; segurança/dados/jurisdição; autenticação/autorização; quotas/limites; preço/entitlement e TCO; exportação/portabilidade/saída; compatibilidade com contratos AIO; evidência e confiança; lacunas; alternativa e recomendação não vinculante. Testes só em fase e ambiente autorizados.

### 8. Estado e conclusão O1-C

- **APPROVED:** escopo documental O1-C aprovado pelo CEO em 2026-11-24.
- **DOCUMENTED:** 40/40 capacidades cruzadas com candidatas e classificação de cobertura documental.
- **IMPLEMENTED:** somente documentação.
- **TESTED:** nenhum teste técnico, benchmark, integração ou instalação executado.
- **VERIFIED:** readback textual pós-gravação; não é homologação técnica nem verificação independente.
- **SYNCED:** não realizado.
**Conclusão:** a composição inicial pode ser montada com blocos especializados; não há evidência para uma única ferramenta cobrir as 40 capacidades. O princípio orientador permanece: capacidade antes de ferramenta; contratos antes de dependência; evidência operacional antes de consolidação definitiva. As escolhas futuras continuam reversíveis e reservadas ao CEO.

**Limites preservados:** sem alteração de seleções aprovadas; sem grants, credenciais, configuração, integração, migração, testes dinâmicos, gastos, contratação, publicação ou deploy. Neon permanece excluído.

## O1-D — Perfis aprofundados de evidência das ferramentas prioritárias — 2026-11-24

**Escopo:** avaliação documental, baseada em fontes públicas oficiais, de Paperclip, Synkra AIOX e Orca (orca.dev), cruzada com as capacidades D03–D10. Esta rodada aprofunda as três ferramentas centrais da composição inicial. Não constitui homologação técnica, benchmark, teste operacional ou decisão de permanência definitiva.

**Método:** separar capacidade declarada/documentada, inferência de aderência ao AIO, evidência de funcionamento no ambiente AIO e lacuna. A documentação do fornecedor sustenta o que o produto declara oferecer; não prova desempenho, segurança efetiva, integração ou comportamento em produção. Data de consulta: 2026-11-24. Versões são registradas somente quando identificáveis nas fontes consultadas.

### O1-D.1 — Paperclip

- **Identidade:** Paperclip, repositório oficial paperclipai/paperclip; aplicação open-source descrita como control plane para equipes/organizações de agentes.
- **Versão observada:** versão/release exata não fixada nesta consulta; branch principal e documentação pública consultadas em 2026-11-24. Não inferir versão instalada.
- **Licença:** LICENSE oficial declara MIT.
- **Arquitetura declarada:** servidor Node.js + interface React; uma instância pode gerir organizações, agentes, objetivos, estrutura hierárquica, tarefas/Issues, Runs, aprovações, orçamentos, custos e histórico/atividade.
- **Execução:** adaptadores para runtimes/CLIs locais, comandos/processos, chamadas HTTP/webhook e plugins de adapter. O trabalho do agente ocorre no runtime/adaptador do servidor; CLI e UI controlam/observam o control plane. CLI de control plane requer identidade/credencial.
- **Deployment declarado:** laptop/local, Docker e servidor; documentação também descreve configuração de segredos e Tailscale. A topologia concreta, isolamento e hardening para o AIO permanecem sem avaliação.
- **Interfaces/capacidades relevantes:** UI, API, CLI, adapters, tarefas hierárquicas, objetivos, atribuições, dependências/blockers, handoffs/reviews, approvals, budgets/costs, activity e Runs.
- **Aderência preliminar:** D05 — forte aderência documental a control plane operacional, coordenação, atribuição e acompanhamento; D04 — suporte à gestão/ativação de agentes e adapters, sem substituir catálogo de modelos, inferência, memória ou avaliação de modelos; D03 — acompanha execução de coding agents, mas não é IDE nem framework de engenharia. Relações com M03/M04/M09/M10 são funcionais e não substituem seus SoRs.
- **Fronteira AIO:** permanece selecionado oficialmente como componente L3 de control plane operacional e materialização da função lógica Orquestrador Central. Não é AIO Hub institucional, não é módulo adicional e não substitui M01. A seleção aprovada não obriga permanência definitiva após uso real.
- **Segurança/identidade — declarado:** documentação CLI distingue Board Operator e Agent; Board API tokens com expiração/revogação e agent API keys limitadas a empresa/agente; credenciais exibidas uma vez em determinados fluxos. Isso não comprova que o modelo de autorização corresponda aos contratos AIO nem que os controles tenham sido auditados.
- **Custos:** licença MIT não equivale a operação sem custo. Infraestrutura, banco, armazenamento, modelos, adapters, serviços externos e manutenção podem gerar custos. Nenhum TCO ou entitlement gratuito foi verificado.
- **Portabilidade:** API, CLI, adapters e dados estruturados indicam pontos potenciais de integração/exportação; exportação completa, restauração, reversibilidade e custo de saída do cenário AIO não foram testados.
- **Limitações/lacunas:** não comprovados schema/SoR compatíveis com AIO, isolamento multi-tenant exigido, policy enforcement institucional, DestinationContracts, integração com ANOA/Audit Ledger, idempotência ponta a ponta, readback de efeitos externos, recuperação, limites/custos reais e integração com AIOX/Orca.
- **Conclusão não vinculante:** forte candidato funcional — e ferramenta oficialmente selecionada — para o control plane operacional; manter a seleção de referência, condicionando homologação a contratos, segurança, deployment, integração e experiência operacional real.
Fontes oficiais consultadas:

- https://github.com/paperclipai/paperclip
- https://github.com/paperclipai/paperclip/blob/master/LICENSE
- https://github.com/paperclipai/paperclip/blob/master/doc/PRODUCT.md
- https://docs.paperclip.ing/
- https://docs.paperclip.ing/reference/cli/overview/
### O1-D.2 — Synkra AIOX

- **Identidade:** Synkra AIOX — repositório oficial SynkraAI/aiox-core; framework AI-Orchestrated System for Full Stack Development. Confirmado como a ferramenta AIOX da avaliação histórica do AIO, não um produto homônimo.
- **Versão observada:** package.json consultado informa @aiox-squads/core 5.4.1; releases públicas consultadas incluem v5.4.1 (15/08/2026). Fixar tag/commit exato antes de qualquer avaliação de código ou adoção técnica.
- **Licença:** arquivo LICENSE declara MIT. Metadado de licença do GitHub aparece como “Other”; registrar a divergência de metadados e usar o texto da licença do repositório como evidência primária, sujeito a revisão jurídica se necessário. O próprio LICENSE inclui avisos de atribuição e marca registrada BMad não licenciada.
- **Arquitetura declarada:** framework distribuído por npm/CLI, baseado em agentes especializados, tarefas, templates, workflows, squads e integração com ferramentas/IDEs. O namespace npm migrou para @aiox-squads/core, preservando comandos de CLI.
- **Capacidades relevantes:** planejamento e decomposição de engenharia; agentes Analyst/PM/Architect/Developer/QA/DevOps e outros; workflows de especificação, greenfield/brownfield, ciclo de história, QA; templates/checklists; instalação e integração com IDE/CLI; hooks e validações de estrutura/agents.
- **Aderência preliminar:** D03 — forte aderência documental a framework/método de engenharia, agentes e QA; D04 — organiza agentes e instruções, mas não é provedor de modelos/inferência nem substitui memória/RAG; D05 — pode coordenar subworkflows de engenharia, mas não substitui o control plane operacional global selecionado; D06 — arquivos/templates/contexto não substituem SoRs ou governança de dados; D09/D10 — checklists e scripts de validação não certificam segurança independente nem observabilidade institucional.
- **Compatibilidade desigual:** README documenta paridade de hooks diferente por IDE: Claude Code como referência completa, Gemini alta, Codex parcial/limitada, Cursor e GitHub Copilot sem hooks de ciclo de vida equivalentes; outros ambientes usam workarounds/workflows. Não assumir paridade universal.
- **Fronteira AIO:** framework de engenharia especializado, subordinado aos contratos, políticas, agentes, identidades e gates do AIO. Agentes internos e hierarquias do AIOX não recebem autoridade institucional nem dispatch global. A avaliação histórica de adoção AIOX permanece como seleção estratégica, não como homologação técnica.
- **Custos:** licença MIT do core não elimina custos de modelos/provedores, IDEs, serviços, execução, manutenção ou eventuais extensões/edições. Entitlements gratuitos atuais não foram verificados.
- **Portabilidade:** distribuição npm, arquivos Markdown/YAML, CLI e repositório Git favorecem inspeção e versionamento. Compatibilidade entre versões, migração de configuração, sincronização de IDEs e saída completa exigem teste futuro.
- **Limitações/lacunas:** contagem e catálogo canônico de agentes/workflows devem ser fixados por tag/commit; divergências históricas entre README, curso e docs; hooks não equivalentes em todas as IDEs; não há prova de integração com Paperclip/Orca, execução no ambiente AIO, controles AIO de grants/policy, nem QA independente.
- **Conclusão não vinculante:** manter como framework de engenharia selecionado para referência; testar sua necessidade real contra Orca e Paperclip após autorização de teste, com foco em sobreposição de planejamento, delegação, tarefas e subworkflows.
Fontes oficiais consultadas:

- https://github.com/SynkraAI/aiox-core
- https://github.com/SynkraAI/aiox-core/blob/main/package.json
- https://github.com/SynkraAI/aiox-core/blob/main/LICENSE
- https://github.com/SynkraAI/aiox-core/releases
- https://github.com/SynkraAI/aiox-core/blob/main/docs/README.md
### O1-D.3 — Orca (orca.dev)

- **Identidade:** Orca — Agent Development Environment/agent IDE, domínio orca.dev, fornecedor Lovecast Inc. d/b/a Stably AI; repositório oficial stablyai/orca. A identidade corresponde à ferramenta Orca Dev referida no inventário atual.
- **Versão observada:** não fixada nesta consulta; documentação e repositório consultados em 2026-11-24. Exigir release/tag/commit específico antes de avaliação técnica.
- **Licença:** repositório e página oficial declaram MIT/open source.
- **Arquitetura declarada:** ambiente de engenharia que reúne worktrees Git, editor, terminais, browser, sessões de agentes, revisão de diffs e execução local/remota. Suporta agentes CLI de terceiros e modos de execução em desktop, host SSH, Orca Server remoto e VM/sandbox por workspace.
- **Capacidades relevantes:** múltiplos agentes em worktrees isoladas; terminais e sessões; chat/CLI; revisão e comentários de diffs; integração Git/PR; bots acionados por serviços conectados; coordenador que pode dividir uma tarefa em workers; CLI, plugins e automações.
- **Aderência preliminar:** D03 — forte aderência a IDE/ADE, worktrees, terminais, agentes de código e revisão; D05 — coordenação local/subworkflows e automações delimitadas, não prova de autoridade global equivalente ao Paperclip; D08 — execução local, SSH, servidor remoto e cloud VM por workspace; D07 — integrações com serviços e webhooks, sujeitas a permissões e configuração. Não substitui os domínios D04/D06/D09/D10.
- **Fronteira AIO:** ambiente de engenharia/execução; pode controlar sessões e subworkflows dentro do ambiente, mas não se torna SoR de tarefas corporativas, policy gate, autoridade de dispatch global ou AIO Hub. Concorrência com Paperclip deve ser avaliada por Run e por fronteira de autoridade.
- **Segurança/privacidade — declarado:** modelo local-first; política de privacidade datada de 10/11/2026 descreve tratamento de dados de conta, conexões remotas/relay, integrações conectadas, notificações, compartilhamento, cloud sandboxes, suporte/diagnóstico e telemetria de uso quando habilitada. A política declara que projetos locais não são enviados como telemetria de uso, mas recursos online/integrações/sandboxes processam dados necessários. Portanto, “local-first” não significa ausência total de processamento externo.
- **Deployment:** local, SSH para host controlado, Orca Server em máquina controlada e ambientes Cloud VM/sandbox definidos por receitas; o provedor de cloud e a conta são do usuário (BYO), com cobrança externa potencial.
- **Custos:** licença MIT; modelos, assinaturas de agentes, hosts, VPS, cloud VM/sandbox, integrações e serviços externos podem ter custos próprios. Página de preços específica não foi localizada/confirmada; não declarar custo total zero.
- **Portabilidade:** worktrees e Git preservam fluxo baseado em repositório; dependências de estado de sessão, plugins, serviços conectados, pairing/relay e receitas de ambiente exigem avaliação de exportação e recuperação.
- **Limitações/lacunas:** versão e política de suporte por release não fixadas; limites de bots, quotas, retenção, telemetria e relay precisam ser validados por versão/plano; segurança de integrações e sandbox requer threat model; não há prova de integração Paperclip/AIOX no ambiente AIO nem de isolamento/rollback alinhados aos contratos AIO.
- **Conclusão não vinculante:** forte aderência como ADE/ambiente de engenharia e execução paralela; avaliar se suas capacidades de coordenação local reduzem a necessidade de partes do AIOX ou de operações específicas no Paperclip, sem atribuir autoridade global.
Fontes oficiais consultadas:

- https://orca.dev/
- https://orca.dev/docs/ways-to-run
- https://orca.dev/docs/first-session
- https://orca.dev/privacy
- https://github.com/stablyai/orca
### O1-D.4 — Matriz de fronteiras e sobreposição observada

**Regra de composição:** autoridade única de scheduling/dispatch para cada Run. Subcoordenação interna pode existir quando delimitada, registrada e subordinada; não pode gerar concorrência de autoridade nem contornar approvals, policy gates, limites de dados ou auditoria AIO.

### O1-D.5 — Evidência, confiança e pendências comuns

- **Confiança alta** para identidade, licença declarada e funcionalidades explicitamente descritas em repositórios/documentação oficial; **média** para aderência inferida às capacidades AIO; **não avaliada** para desempenho, segurança efetiva, custo total, confiabilidade e compatibilidade em runtime AIO.
- Nenhuma documentação oficial examinada comprova que qualquer uma das três ferramentas esteja instalada, conectada, configurada, integrada ou operando no AIO Digital Office.
- Não foram executados benchmarks, testes de segurança, testes de contrato, testes de recuperação, testes de interoperabilidade ou cenários operacionais reais.
- Pendências para fase técnica futura: fixar releases/commits; obter SBOM e dependências; revisar permissões e threat models; mapear dados/telemetria/jurisdição; conferir planos/quotas/preços; definir testes de contrato e portabilidade; testar cenários de concorrência de dispatch; observar qualidade e custo em uso real.
- As demais famílias estruturais (model serving/agents, bancos e RAG, workflow engines, IAM/policy/secrets, observabilidade/telemetria/audit) permanecem no crosswalk O1-C como candidatas. Esta rodada não declara avaliação profunda de cada produto dessas famílias.
### O1-D.6 — Conclusão da rodada

A composição inicial tem três componentes com focos distinguíveis e sobreposição parcial:

1. Paperclip — coordenação operacional central e control plane.
1. AIOX — método/framework e subworkflows de engenharia.
1. Orca — ambiente de engenharia, worktrees e execução paralela.
A documentação pública sustenta a existência dessas capacidades, mas não responde ainda se as três ferramentas serão necessárias na prática. A decisão de composição definitiva permanece aberta e dependente de uso real, evidência e aprovação do CEO.

**Estados:**

- APPROVED: continuidade documental O1-D dentro da Onda 1, conforme autorização de continuidade da fase; não há nova seleção de fornecedor nesta rodada.
- DOCUMENTED: três perfis aprofundados e matriz de fronteiras.
- IMPLEMENTED: somente documentação.
- TESTED: não executado.
- VERIFIED: readback textual pós-gravação requerido para os registros atualizados.
- SYNCED: não realizado.
**Limites:** sem instalação, configuração, credenciais, grants, integração, testes dinâmicos, migração, desativação, contratação, gasto, publicação ou deploy. Seleções anteriores permanecem inalteradas. Neon continua excluído.

## O1-E — Avaliação aprofundada das famílias tecnológicas e estruturais — 2026-11-24

**Escopo:** aprofundamento documental das famílias ainda não avaliadas individualmente após O1-C/O1-D, relacionadas às capacidades D03–D10. Rodada cobre cinco famílias: (1) inferência/model serving e runtime de agentes; (2) dados, busca vetorial e RAG; (3) workflow e automação; (4) identidade, policy e secrets; (5) observabilidade, avaliação e assurance. Não é inventário exaustivo de todos os produtos do crosswalk nem homologação técnica.

**Procedimento:** aplicado AIO-M08-SK-01 v0.1.2-DRAFT, aprovado documentalmente: capability-first, provider-neutral, evidence-first, open candidate set, separação entre declaração do fornecedor e evidência operacional, custo/termos/licença separados, avaliação de portabilidade e fail-closed. Fontes oficiais consultadas em 2026-11-24; consulta recente não implica vigência confirmada. Versões exatas não fixadas salvo quando expressamente indicado. A aderência às capacidades AIO é avaliação documental/inferida, não teste.

### O1-E.1 — Família IA, inferência, gateway e runtime de agentes (D04; apoio D03/D05/D10)

**Ollama — runtime local de modelos**

- Papel documental: executar modelos locais no computador/servidor e expor API própria e compatibilidades OpenAI/Anthropic para aplicações, IDEs e agentes; documentação também descreve modelos cloud, que não devem ser confundidos com inferência local.
- Licença observada no repositório: MIT para o software Ollama. Model weights e termos dos modelos/provedores têm licenças próprias e devem ser avaliados separadamente.
- Aderência: execução local e interface de inferência; não é por si só gateway corporativo completo, catálogo institucional de agentes, policy engine, memória/RAG ou control plane de Runs.
- Limites: suporte efetivo depende de modelo, hardware, memória, quantização e versão; qualidade/latência/throughput no hardware AIO não avaliados. Recursos cloud podem envolver processamento externo e custo.
- Fontes: https://docs.ollama.com/ ; https://github.com/ollama/ollama/blob/main/LICENSE ; https://ollama.com/blog
**vLLM — engine de serving de alto desempenho**

- Papel documental: engine/API server de inferência online e offline, com API compatível com OpenAI, scheduling de requests, continuous batching, cache KV, paralelismo e suporte a modelos/hardware conforme matriz oficial.
- Licença do repositório: Apache-2.0.
- Aderência: camada de serving/inferência e capacidade de escalar modelos compatíveis; não substitui gateway de políticas/custos multi-provider, agente de negócio, workflow control plane ou SoR.
- Limites: exige avaliação de GPU/CPU, drivers, memória, arquitetura/modelo, throughput, latência e operação distribuída. Chave de API documentada não equivale a IAM/SSO, autorização por agente/projeto e segregação AIO completas.
- Fontes: https://docs.vllm.ai/en/latest/ ; https://docs.vllm.ai/en/latest/design/arch_overview/ ; https://github.com/vllm-project/vllm/blob/main/LICENSE
**LiteLLM — SDK e gateway de modelos**

- Papel documental: normalizar chamadas a diversos provedores; proxy com virtual keys, budgets, rate limits, roteamento e custo por chave/time/organização; recursos MCP/agent gateway descritos pelo fornecedor.
- Licença: MIT para partes fora de diretórios Enterprise; conteúdo Enterprise tem licença separada. Recursos SSO/SCIM, audit logs administrativos, secret rotation e multi-region são descritos como Enterprise em parte da documentação.
- Aderência: gateway lógico para provedores/modelos, contabilização e controle de consumo; potencial apoio D04/D10 e integração D07.
- Limites: gateway não substitui policy institucional AIO, autorização end-to-end, SoR financeiro ou auditoria independente. Não presumir que todo recurso divulgado esteja na edição comunitária; validar matriz por release/plano.
- Fontes: https://docs.litellm.ai/ ; https://www.litellm.ai/about ; https://github.com/BerriAI/litellm/blob/main/LICENSE
**LangGraph — runtime de workflows agentic stateful**

- Papel documental: framework/runtime de baixo nível para agentes long-running e stateful, com grafo de estado, persistência/checkpoints, retomada, streaming e human-in-the-loop; não exige LangChain.
- Licença do repositório consultado: MIT.
- Aderência: runtime e subworkflows de agentes (D04/D05), quando explicitamente delimitados; não é automaticamente o Orquestrador Central global nem substitui Paperclip.
- Limites: persistência do framework não define SoR empresarial, aprovação institucional, dispatch global, identity/grants, audit ledger ou assurance. Requer arquitetura e operação próprias.
- Fontes: https://docs.langchain.com/oss/python/langgraph/overview ; https://github.com/langchain-ai/langgraph/blob/main/LICENSE
**Síntese da família:** Ollama e vLLM são runtimes/engines de inferência com perfis diferentes; LiteLLM é camada de gateway/abstração e custos; LangGraph é runtime de fluxo de agente stateful. Não são quatro alternativas equivalentes. A composição pode usar um ou mais conforme hardware, modelo, volume, requisitos de roteamento, controle e fluxo. Nenhum foi selecionado/homologado nesta rodada.

### O1-E.2 — Família dados, busca, vetores e RAG (D06; apoio D04/D07/D10)

**PostgreSQL — banco relacional/SoR potencial**

- Papel documental: banco objeto-relacional SQL com transações ACID, extensibilidade, integridade e ecossistema amplo; pode servir como SoR de domínios se o modelo, ownership e governança forem definidos.
- Licença: PostgreSQL License, permissiva; não é licença de ferramenta SaaS.
- Aderência: forte como tecnologia de persistência relacional e transacional. Não declarar PostgreSQL como SoR AIO aprovado para todos os domínios; a designação de cada SoR continua pendente.
- Limites: operação segura depende de backup/restore, HA, controle de acesso, schema migration, monitoramento, capacity planning e custódia. PostgreSQL sozinho não é vetor/RAG ou catálogo de conhecimento completo.
- Fontes: https://www.postgresql.org/about/ ; https://github.com/postgres/postgres/blob/master/COPYRIGHT
**Qdrant — banco de busca vetorial**

- Papel documental: engine de busca vetorial com pontos, vetores e payloads, filtros, busca híbrida/multimodal, APIs REST/gRPC e opções local, self-hosted, cloud, hybrid/private.
- Licença do repositório: Apache-2.0.
- Aderência: índice/serviço de retrieval semântico para D06/D04; complementar a um SoR, não substituto automático do banco transacional ou repositório documental.
- Limites: qualidade depende de embeddings, chunking, filtros, dataset, indexação e parâmetros; backups, consistência, isolamento, retenção e recuperação precisam ser dimensionados. Recursos gerenciados/cloud podem ter preço.
- Fontes: https://qdrant.tech/documentation/ ; https://github.com/qdrant/qdrant/blob/master/LICENSE
**Weaviate — banco vetorial com objetos e vetores**

- Papel documental: armazena objetos e embeddings; suporta semantic/hybrid search, APIs e deployment Docker/Kubernetes/cloud/embedded.
- Licença: não fixada nesta rodada; requer conferência da licença do repositório e de componentes/serviços por versão antes de qualquer decisão.
- Aderência: alternativa de vector database e retrieval. Documentação reconhece trade-offs de ANN recall/latência e modelo de consistência distribuída; FAQ recomenda outro datastore primário quando serializabilidade estrita é necessária.
- Limites: não assumir que seja SoR transacional universal. Precisão de busca e comportamento distribuído dependem de parâmetros, dataset e arquitetura; benchmarks próprios ainda necessários.
- Fontes: https://docs.weaviate.io/weaviate ; https://docs.weaviate.io/weaviate/more-resources/faq
**LlamaIndex — framework de ingestão/retrieval**

- Papel documental: framework de conexão a fontes, parsing/indexação, retrieval e integração com múltiplos vector stores; documentação enumera mais de 20 opções e cobertura desigual de recursos por backend.
- Licença/versão: não fixadas nesta rodada; avaliar pacotes e módulos específicos.
- Aderência: camada de composição RAG, não banco, não SoR e não memória corporativa automaticamente governada.
- Limites: suporte a filtros, hybrid search, delete, async e armazenamento de documentos varia por integração; não presumir paridade entre conectores.
- Fonte: https://developers.llamaindex.ai/python/framework/module_guides/storing/vector_stores/
**Síntese da família:** separar SoR transacional, object/document storage, vector index e framework de ingestão/retrieval. Um banco vetorial não deve se tornar fonte mestre de dados por conveniência. M02/AIO Second Brain não substitui SoRs; ORB continua separado; dados federados e ownership por domínio permanecem necessários.

### O1-E.3 — Família workflow, automação e execução durável (D05; apoio D03/D07)

**Temporal — durable execution**

- Papel documental: plataforma open source para workflows escritos em código, com estado durável, task queues, timers, signals, retries e retomada após falhas; self-hosted service ou Temporal Cloud.
- Licença do repositório: MIT. Temporal Cloud é serviço comercial e não é gratuito por ser o core open source.
- Aderência: processos de longa duração e críticos que exigem execução durável, retomada e estado consistente; pode ser engine subjacente de workflows, mas não é automaticamente a interface organizacional/control plane Paperclip.
- Limites: exige SDKs, workers, infraestrutura, modelagem de workflows e disciplina de versionamento; não fornece por si só autoridade institucional, catálogo de agentes, approvals AIO ou governança de pessoas.
- Fontes: https://docs.temporal.io/ ; https://www.temporal.io/ ; https://github.com/temporalio/temporal/blob/main/LICENSE
**n8n — automação low-code**

- Papel documental: automação visual por workflows e integrações; pode ser self-hosted com Docker/Compose ou serviço cloud; edição Community self-hosted sem chave de licença e edições pagas com recursos adicionais.
- Licença: Sustainable Use License para o conteúdo abrangido, com limites de uso; arquivos .ee e diretórios EE sob licença Enterprise. Não classificar como open source OSI/MIT/Apache. Uso comercial, embedding/OEM e prestação de serviço devem ser avaliados contra os termos exatos.
- Aderência: integração, automação de aplicações, webhooks e rotinas de negócio; não substitui automaticamente execução durável de missão crítica nem control plane Paperclip.
- Limites: condições de licença materialmente diferentes de projetos permissivamente licenciados; limites e recursos variam por edição. Self-hosting transfere ao operador patching, backups, segurança e disponibilidade.
- Fontes: https://docs.n8n.io/hosting/ ; https://github.com/n8n-io/n8n/blob/master/LICENSE.md
**Activepieces — automação e integrações**

- Papel documental: candidata de automação visual, integrações e fluxos com componentes AI/MCP segundo o inventário O1-C.
- Evidência insuficiente nesta rodada para fixar versão, escopo exato de licença, limites da Community Edition, recursos Enterprise e custos atuais. Estado: NÃO AVALIADA EM PROFUNDIDADE; não atribuir paridade com n8n ou Temporal.
- Fonte inicial para pesquisa futura: https://www.activepieces.com/docs ; licença/repositório e matriz de planos precisam de confirmação oficial.
**Síntese da família:** Temporal atende a workflows de código com execução durável; n8n/Activepieces focam automação e integrações visuais. Paperclip coordena organização de agentes, tarefas e Runs; não deve ser confundido com engine genérica de automação. Podem coexistir se cada Run tiver uma única autoridade de scheduling/dispatch e subworkflows tiverem fronteiras e evidências claras.

### O1-E.4 — Família identidade, policy e secrets (D09; apoio D07/D08)

**Keycloak — Identity and Access Management**

- Papel documental: identity provider, SSO/federação e serviços de autorização para aplicações e serviços; documentação inclui instalação, administração, APIs e Authorization Services.
- Licença do repositório: Apache-2.0.
- Aderência: identidade/autenticação/federação; não é sozinho policy engine universal, secret manager ou registro de grants AIO.
- Limites: modelagem de realms, clients, roles, scopes, federation, hardening, HA e lifecycle exigem arquitetura; não presumir que identidade autenticada equivale a autorização por capability/action/data/project.
- Fontes: https://www.keycloak.org/documentation ; https://github.com/keycloak/keycloak/blob/main/LICENSE.txt
**OPA — policy decision engine**

- Papel documental: engine geral de policy-as-code; separa decisão de política do mecanismo de enforcement; recebe input estruturado e retorna decisões/objetos.
- Licença: Apache-2.0.
- Aderência: avaliação de políticas para serviços, gateways, Kubernetes, CI/CD e outros pontos de enforcement.
- Limites: OPA decide; o sistema consumidor precisa aplicar corretamente a decisão. Sem PEP integrado, contexto confiável, versionamento, revisão e auditoria, a política não se impõe sozinha. Rego e distribuição de bundles exigem governança.
- Fontes: https://www.openpolicyagent.org/docs/latest/ ; https://github.com/open-policy-agent/opa/blob/main/LICENSE
**OpenBao — secrets management**

- Papel documental: serviço de secrets com auth methods, secrets engines, audit devices, API e agentes/proxies.
- Licença do repositório: MPL-2.0.
- Aderência: cofre e lifecycle de segredos, credenciais dinâmicas e trilhas de auditoria do próprio serviço, conforme engines e configuração.
- Limites: não é IAM corporativo completo nem policy engine de autorização de negócio; operação de unseal, storage, HA, backup, recovery, key management e rotação exige desenho especializado.
- Fontes: https://www.openbao.org/docs/ ; https://github.com/openbao/openbao/blob/main/LICENSE
**Infisical — secrets e configuração**

- Papel documental: candidato a secrets manager para credenciais/configurações por projeto e ambiente; evidência desta rodada não suficiente para comparar detalhadamente edição comunitária, Enterprise, licença, limites, deployment e auditoria.
- Estado: NÃO AVALIADO EM PROFUNDIDADE; confirmar versão, licença aplicável, recursos e termos oficiais antes de qualquer shortlist.
- Fonte inicial: https://infisical.com/docs
**Síntese da família:** três funções distintas: Keycloak autentica/federa identidades; OPA avalia policy e depende de enforcement point; OpenBao/Infisical gerenciam segredos. Nenhum dos três, isoladamente, implementa o modelo completo de identidade, autoridade, grants, policy, secrets, revogação e auditoria exigido pelo AIO.

### O1-E.5 — Família observabilidade, avaliação e assurance (D10; apoio D04/D05/D08)

**OpenTelemetry — padrão/toolkit de instrumentação**

- Papel documental: APIs, SDKs, convenções e protocolo para gerar, coletar e exportar traces, metrics e logs; não é backend, banco de telemetria ou dashboard.
- Licença do Collector consultado: Apache-2.0.
- Aderência: camada neutra de instrumentação e transporte; favorece portabilidade entre backends.
- Limites: a especificação OTLP cobre entrega entre pares; garantias end-to-end através de pipelines multi-hop estão fora do escopo. Reenvios após falha podem duplicar dados. Telemetria não é Audit Ledger.
- Fontes: https://opentelemetry.io/docs/what-is-opentelemetry/ ; https://opentelemetry.io/docs/specs/otlp/ ; https://github.com/open-telemetry/opentelemetry-collector/blob/main/LICENSE
**Prometheus — métricas e alertas**

- Papel documental: coleta e armazenamento de métricas time-series, modelo multidimensional, PromQL, service discovery e alerting.
- Licença: Apache-2.0.
- Aderência: saúde e performance de infraestrutura/serviços; não fornece, por si só, logs completos, tracing distribuído, avaliação LLM ou registro de decisão/auditoria.
- Limites: retenção, escala, HA e armazenamento de longo prazo exigem arquitetura complementar; cardinalidade de labels pode gerar custos e problemas operacionais.
- Fontes: https://prometheus.io/docs/introduction/overview/ ; https://github.com/prometheus/prometheus/blob/main/LICENSE
**Grafana Alloy / Loki / Tempo — coleta e backends**

- Papel documental: Alloy coleta e encaminha métricas/logs/traces/profiles; Loki armazena logs indexando labels/metadados e chunks; Tempo armazena/consulta traces via OTLP e outros protocolos.
- Licença: não consolidada por componente nesta rodada; verificar repositório/edição de cada componente antes de decisão.
- Aderência: stack de telemetria técnica, não assurance institucional completa.
- Limites: self-hosting transfere disponibilidade, escala, retenção, segurança e manutenção ao operador; dados de telemetria podem conter prompts, identificadores e dados pessoais se instrumentação não for minimizada.
- Fontes: https://grafana.com/docs/alloy/latest/introduction/ ; https://grafana.com/docs/loki/latest/ ; https://grafana.com/docs/tempo/latest/api_docs/
**Langfuse — observabilidade/eval de aplicações LLM**

- Papel documental: tracing de chamadas, prompts/respostas, tokens, custos, latência, retrieval, tool calls, avaliações e experimentos; self-hosting via Docker Compose ou Kubernetes.
- Licença: core MIT; partes Enterprise em diretórios ee sob licença comercial separada. A licença deve ser verificada por componente e release.
- Aderência: D04/D10 para engenharia e qualidade de aplicações LLM; não substitui métricas de infraestrutura, Audit Ledger ou aprovação institucional.
- Limites: self-host de produção depende de PostgreSQL, Redis/Valkey, ClickHouse e object storage; Docker Compose é descrito para uso local/teste sem HA/backups/escalabilidade. Integração com LLM para avaliações pode transmitir dados ao provedor escolhido.
- Fontes: https://langfuse.com/docs/observability/overview ; https://langfuse.com/docs/deployment/self-host ; https://github.com/langfuse/langfuse/blob/main/LICENSE ; https://github.com/langfuse/langfuse/blob/main/ee/LICENSE
**Phoenix — tracing e avaliação de AI**

- Papel documental: tracing via OpenTelemetry/OpenInference, avaliação de traces/spans, dataset experiments, human labels e prompt engineering.
- Aderência: avaliação de qualidade de agentes/LLMs e investigação de runs; complementar a OTel e backends de infraestrutura.
- Limites: OpenInference é convenção semântica AI sobre OpenTelemetry; Phoenix não é fonte autoritativa de eventos de negócio, controle de acesso institucional ou Audit Ledger. Licença/plano e custos de serviços associados devem ser fixados por deployment.
- Fontes: https://arize.com/docs/phoenix ; https://arize.com/docs/phoenix/tracing/concepts-tracing/otel-openinference/overview
**Síntese da família:** distinguir instrumentação/coletores, métricas, logs, traces, avaliação LLM e auditoria imutável. OTel/Prometheus/Grafana/Langfuse/Phoenix podem compor observabilidade, mas não substituem Audit Ledger, registro de aprovação, evidência de readback ou ANOA. ANOA permanece função transversal de observabilidade/assurance/governança operacional; nenhuma destas ferramentas foi ratificada como sua implementação.

### O1-E.6 — Matriz consolidada de papéis e não equivalência

### O1-E.7 — Achados transversais e riscos

1. **Licença não é custo total:** MIT/Apache/MPL/permissivas não eliminam infraestrutura, hardware, modelos, operação, backups, suporte ou custo de saída.
1. **Open source não é categoria única:** n8n Community usa Sustainable Use License com restrições; Langfuse tem core MIT e componentes Enterprise comerciais; LiteLLM separa código MIT e diretórios Enterprise. Verificar árvore, release e uso pretendido.
1. **Self-hosted não significa gratuito nem seguro:** requer capacidade operacional, patching, hardening, backups, HA, monitoramento, resposta a incidentes e responsabilidade pela disponibilidade.
1. **Dados e telemetria:** prompts, respostas, documentos, IDs e tool outputs podem ser dados confidenciais; minimização, redaction, retenção e residência precisam estar nos contratos.
1. **Sem substituição automática:** produtos de famílias diferentes são complementares por desenho; sobreposição só pode ser julgada por capacidade/Run e evidência.
1. **SoR e Audit Ledger separados:** vector DB não vira SoR; telemetria não vira ledger; painel de tracing não prova autorização, efeito ou readback.
1. **Versão/vigência:** consultas realizadas em 24/11/2026; páginas sem release fixada ficam CONSULTADAS NA DATA DE CORTE — VIGÊNCIA NÃO CONFIRMADA. Licenças foram lidas no branch principal quando acessível; não equivalem a parecer jurídico de artefato binário específico.
### O1-E.8 — Cobertura e pendências

**Famílias aprofundadas nesta rodada:** cinco de cinco no nível de família; perfis representativos de produtos acima.

**Produtos ainda não avaliados individualmente:** Activepieces, Infisical, Weaviate quanto a licença por versão, LlamaIndex quanto a licença/versão, Grafana stack por componente/licença, além de demais candidatas do O1-C (Haystack, Mem0, Zep, Supabase, Appwrite, Directus, Kestra, Airflow, Windmill, Cedar, authentik, Sentry, Arize Phoenix deployment/licença e outros). A inclusão em O1-C ou nesta visão familiar não significa perfil completo.

**Questões AIO ainda abertas:** SoR por domínio; classificação e residência de dados; escala/volume/concurrency; hardware disponível; custo máximo aprovado (não informado); ownership e custódia; policy decision/enforcement architecture; secret lifecycle; retenção/imutabilidade de audit; RPO/RTO; multi-tenancy/isolation; contratos de adapters; requisitos de export/exit; deployment e threat model.

**Próxima fase segura:** consolidar lacunas e priorizar por dependência/criticidade para O1-F — Capability Coverage & Gap Closure Plan (documental), sem iniciar configuração ou testes dinâmicos.

### O1-E.9 — Estado da rodada

- APPROVED: continuidade documental das famílias tecnológicas da Onda 1, autorizada pelo CEO em 2026-11-24.
- DOCUMENTED: cinco famílias aprofundadas e matriz de não equivalência, com perfis representativos e links de fontes oficiais.
- IMPLEMENTED: somente documentação.
- TESTED: não executado.
- VERIFIED: readback após gravação.
- SYNCED: não realizado.
**Limites:** nenhuma ferramenta foi instalada, configurada, conectada, integrada, concedida acesso, testada dinamicamente, benchmarked, contratada, comprada, migrada, implantada ou colocada em produção. Nenhum grant/segredo/credencial foi criado. Nenhum custo foi assumido. Neon permanece excluído.

# O1-F — CAPABILITY COVERAGE & GAP CLOSURE PLAN — v0.1 DOCUMENTAL — 2026-11-24

**Autoridade:** execução documental APROVADA pelo CEO em 2026-11-24. Esta etapa consolida O1-A, O1-B, O1-C, O1-D e O1-E para responder: das 40 capacidades D03–D10, quais têm cobertura documental, quais dependem de composição e governança AIO, quais permanecem parciais e o que precisa ser definido, construído ou validado para fechar as lacunas.

**Precedência e nomenclatura:** o roteiro inicial da Onda 1 chamou O1-F de “CEO Decision Pack”. Por determinação atual do CEO, O1-F passa a ser operacionalmente definido como Capability Coverage & Gap Closure Plan. As decisões reservadas ao CEO continuam separadas e serão apresentadas como gates/decisões dentro do plano; não se presume aprovação de qualquer decisão técnica futura.

**Natureza:** consolidação documental e plano de fechamento de lacunas. Não é arquitetura técnica homologada, seleção definitiva de stack, nomeação, autorização de execução, implementação, teste, benchmark, integração ou deploy.

## 1. Base consolidada O1-A a O1-E

**Princípio mantido:** capacidade antes de ferramenta; contratos antes de dependência; evidência operacional antes de consolidação definitiva.

## 2. Resultado consolidado de cobertura — 40 capacidades

A classificação abaixo preserva a taxonomia original do O1-C. As categorias são mutuamente exclusivas para fins de contagem desta fotografia documental:

- **ATENDE DOCUMENTALMENTE:** função explicitamente documentada no candidato; não significa execução verificada.
- **ATENDE DOCUMENTALMENTE POR SUBCAPACIDADE:** apenas parte do contrato tem suporte documental; requer composição ou trabalho adicional.
- **ATENDE PARCIALMENTE:** ferramentas cobrem partes, mas faltam elementos do contrato, governança, integração ou evidência.
- **ESCOLHA INICIAL DOCUMENTADA:** candidato selecionado para a função lógica, sem runtime/integridade operacional comprovados.
- **NÃO COBERTO POR FERRAMENTA ISOLADA:** a capacidade depende de decisão, ownership e governança organizacional, não de um produto isolado.
- **NÃO DEMONSTRADO END-TO-END:** há primitivas/funções parciais, mas não existe prova do resultado completo no destino.
### 2.1 Matriz de cobertura por capacidade

### 2.2 Leitura por dimensão

## 3. O que o AIO precisa definir ou construir como capacidade própria

**Distinção obrigatória:** “capacidade própria do AIO” significa responsabilidade lógica, institucional, contratual ou de governança que não pode ser terceirizada implicitamente a uma ferramenta. Não significa decisão já tomada de desenvolver software próprio. A forma de materialização — processo, contrato, configuração, componente existente, adaptador ou desenvolvimento — permanece a definir.

### 3.1 Responsabilidades lógicas próprias do AIO

1. **Governança e autoridade:** quem pode propor, decidir, aprovar, executar, revisar e revogar; separação entre CEO, módulos accountable, System Owners, custodians, operadores e reviewers.
1. **Capability Catalog e CapabilityContracts:** finalidade, entradas/saídas, ações permitidas, dados, riscos, limites, dependências, aceite e evidências por versão.
1. **Contratos institucionais e de integração:** ratificação AIO-IF/CT, envelope comum, semântica de estados, eventos, erros, idempotência e compatibilidade.
1. **Authority/Approval Binding:** vincular cada decisão à identidade, escopo, finalidade, payload, versão, validade e efeito autorizado; aprovação não equivale a grant ou dispatch.
1. **SoR e ownership por domínio:** definir fonte autoritativa, owner, custodian, política de escrita, retenção, exportação e reconciliação.
1. **DestinationContracts:** contrato específico por destino/operação, com autorização, chave de idempotência, confirmação, readback e procedimento para OUTCOME_UNKNOWN.
1. **Audit Ledger e Evidence Governance:** trilha de decisões e efeitos, integridade, proveniência, retenção e acesso; telemetria não substitui esse ledger.
1. **Security & Privacy Governance:** classificação de dados, segregação, política, revogação, incidentes, revisão independente e requisitos de privacidade.
1. **Quality & Assurance:** critérios de aceite, suites, datasets, thresholds, SLOs e revisão; ANOA permanece capacidade transversal, não produto já implementado.
1. **Financial/Resource Intelligence:** modelo de custo por provider, workload, projeto, moeda e período, quotas e limites; ferramenta de tracing não é ledger financeiro.
1. **Portabilidade e reversibilidade:** export, backup, restore, migração, rollback e evidência de saída por componente e domínio.
### 3.2 Capacidades que podem ser supridas por componentes existentes

- Inferência/serving, gateway de modelos e runtime de agentes.
- Banco relacional, object storage, vector search e framework RAG.
- Durable workflow, automação visual e conectores.
- IAM/federação, policy decision engine e secrets manager.
- Containers/runtime, ingress/rede, CI/CD e ferramentas de backup.
- Telemetria, métricas, logs, traces, LLM tracing/evaluation e error tracking.
Os exemplos documentados em O1-C/O1-D/O1-E são candidatos ou referências. Não são escolhas finais nem evidência de instalação/integração.

### 3.3 Capacidades compostas — AIO + ferramentas + contratos

- Agente autenticado e autorizado a executar uma capability em um projeto/tenant.
- Run operacional coordenada pelo Paperclip com executor técnico especializado, sem autoridade concorrente de dispatch.
- Workflow durável com approval binding, idempotência, destino autorizado e readback.
- RAG com ACL, proveniência, freshness, retenção e SoR externo ao índice vetorial.
- CI/CD com policy gates, revisão, provenance/SBOM, aprovação e rollback.
- Observabilidade com correlação distribuída, minimização de dados e encaminhamento a assurance/Audit Ledger.
- Cost intelligence consolidando consumo técnico com registros financeiros autoritativos.
Essas capacidades exigem contratos, integrações e evidência. Nenhuma composição foi validada em runtime AIO.

## 4. Gap Register — lacunas e prioridades de fechamento

Prioridades abaixo são propostas de planejamento documental/arquitetural, não novas decisões de arquitetura ou autorização de implementação. P0 identifica bloqueadores/gates já explicitamente presentes no histórico; P1/P2 são ordenação recomendada pela dependência.

**Precedência de bloqueio:** GF-03, GF-04, GF-05 e GF-07 não podem ser contornados por fallback silencioso, ferramenta alternativa ou aprovação genérica. Sem contrato/destino/autoridade/readback, operações com efeito externo permanecem bloqueadas ou MANUAL_ONLY conforme a disposição aplicável. G01–G12 e AUD9-01/AUD9-02 mantêm seus estados originais; esta consolidação não os fecha.

## 5. Sequência recomendada de fechamento

## 6. Decisões reservadas ao CEO — não presumidas

- Nomear ou ratificar System Owners, Records Custodians, Technical Operators e Independent Reviewers.
- Ratificar autoridade, políticas, grants e limites institucionais.
- Ratificar SoRs físicos e políticas de escrita por domínio.
- Aprovar DestinationContracts e autorizar qualquer efeito externo.
- Definir limites de custo, quotas, hardware, planos e eventuais serviços pagos.
- Aprovar ambiente e escopo de testes técnicos, integrações, grants e implantação.
- Decidir a composição final de Paperclip, AIOX, Orca e demais ferramentas após uso real e evidência.
- Aprovar qualquer mudança de arquitetura, substituição, desativação ou consolidação.
A seleção oficial do Paperclip permanece vigente. AIOX e Orca mantêm seus papéis documentais atuais. Esta etapa não altera as decisões anteriores nem conclui a auditoria técnica REL-001.

## 7. Conclusão executiva

**Resposta à questão central:** as 40 capacidades têm cobertura documental mapeada, mas isso não significa que as 40 estejam prontas para operação. Apenas uma capacidade tem cobertura documental direta no sentido estrito; cinco têm suporte documental por subcapacidade; 31 permanecem parciais; uma tem uma escolha inicial documentada; uma depende de governança e decisão de SoR; e uma não tem evidência end-to-end. Não há capacidade tecnicamente homologada nesta Onda 1.

**O que o AIO precisa construir:** primeiro, seu próprio sistema de contratos, autoridade, ownership, SoR governance, approval binding, destination contracts, audit/evidence, assurance e cost governance. Isso define o comportamento e os limites do ecossistema. Ferramentas existentes podem fornecer primitivas técnicas; desenvolvimento próprio de software só deve ser decidido após a lacuna ser especificada e a alternativa avaliada.

**O que ainda não sabemos:** a composição mínima de ferramentas, o custo real, a capacidade sob carga, o comportamento integrado, os SoRs finais, os owners/custodians e a adequação técnica em execução real.

## 8. Estado da O1-F

- **APPROVED:** consolidação documental O1-F autorizada pelo CEO em 2026-11-24.
- **DOCUMENTED:** plano de cobertura e fechamento de lacunas; matriz 40/40; 14 gaps; sequência recomendada e decisões reservadas.
- **IMPLEMENTED:** somente documentação.
- **TESTED:** não executado.
- **VERIFIED:** pendente de readback desta gravação.
- **SYNCED:** não realizado.
**Limites:** nenhuma ferramenta foi instalada, configurada, integrada, concedida acesso, testada dinamicamente, benchmarked, contratada, comprada, migrada, desativada ou implantada. Nenhum grant, segredo, credencial, SoR ou DestinationContract foi criado/ratificado por esta etapa. Nenhum gasto ou sincronização externa ocorreu. Neon permanece excluído.

**Readback O1-F — 2026-11-24:** após a gravação, o conteúdo O1-F foi recuperado nas três páginas de destino: AIO-TOOL-CATALOG-001 (seção O1-F localizada), INV-001 (resumo O1-F localizado) e AIO-REC-MATRIX-001 (Checkpoint 26 localizado). Resultado: READBACK 3/3. Este readback confirma presença textual dos registros, não validação técnica, integridade criptográfica ou sincronização externa. Estado atualizado: VERIFIED — readback documental 3/3; TESTED — não executado; SYNCED — não realizado.

# O1-F.1 — Documentary Gap Closure Pack — GF-03 / GF-04 / GF-05 / GF-07 — 2026-11-24

**Authorization:** the CEO approved immediate documentary closure work for GF-03, GF-04, GF-05 and GF-07 on 2026-11-24. Scope is documentary reconciliation, decomposition, source mapping, evidence requirements, acceptance criteria and dependency planning. It does not authorize technical implementation, tests, credentials, grants, external integrations, destination selection, spending or deployment.

**Identifier clarification:** the selected gaps are GF-03, GF-04, GF-05 and GF-07 from the O1-F Gap Register. GF-05 must not be confused with interface/security Gate G05 (Run & Execution). In the gate taxonomy, the four gaps map across G01–G12 as specified below.

## 1. Executive disposition

**Important status reconciliation:** a historical UAA-R03 note in AIO-AUTH-MATRIX-001 says AUD9-01/02 “FECHADOS COM CONDIÇÃO”. That note is not evidence that the technical acceptance criteria were satisfied. The specialized Hub P0 Blocker Register's latest acceptance section, AIO-IF-RECON-001's latest gate matrix and the O1-F baseline retain AUD9-01/02 OPEN/P0. Accordingly, this pack does not administratively reopen or close either blocker; it records the current evidence-based technical status as OPEN/P0. The CEO's interim Engineering/CTO decision authority (effective 2026-10-31) is recognized; absence of a separately instantiated CTO is not treated as a pending approval. Independent Security/QA review remains a separate unfilled requirement.

## 2. GF-03 — DestinationContracts & protected external effects

**Gap statement:** there are zero confirmed real destinations and zero concrete DestinationContracts in the Destination Contract Registry. The destination scope is intentionally zero by prior CEO decision. No destination may be inferred from a product name, connector availability, workspace page or tool catalog.

### 2.1 Required documentary elements

1. Destination and operation inventory: stable destination/operation ID, business purpose, source of truth, environment, criticality, expected effect and supported/manual-only/unsupported classification.
1. Destination authority: named business/destination owner, authenticated technical identity, readback authority, permission boundary, credential custodian and revocation path.
1. Least-privilege and separation: per-destination/per-operation/per-environment scopes; distinct read, write, approve and execute permissions; explicit denial for unapproved actions.
1. Versioned DestinationContract: request schema, canonical payload and digest, commit point, atomicity boundary, consistency window, fencing/idempotency requirements, readback query and authority, timeout/error semantics, partial-effect/compensation behavior, retries, retention, correlation, owner, approval and conformance evidence.
1. Effect protection: destination or trusted gateway must apply fencing and idempotency atomically at the effective boundary. If it cannot, operation remains manual-only/unsupported unless a separately approved mitigation is documented.
1. Authoritative readback: CONFIRMED_COMMITTED requires authenticated destination-native evidence matching destination, operation, idempotency key, payload digest and correlation ID. Timeout, delay or absence cannot be interpreted as CONFIRMED_NO_EFFECT.
1. Failure and reconciliation: timeout, 5xx, rate limit, transport reset, unknown, conflict, partial effect, consistency delay and retry exhaustion have explicit outcomes; no blind retry after possible effect. Compensation is a separate authorized operation.
1. Per-operation conformance: positive and negative tests, identity/permission checks, duplicate/stale token, commit/readback, partial effects and consistency; independent review and formal homologation.
### 2.2 Current evidence and missing items

- Destination Registry: TEMPLATE / NO CONFIRMED DESTINATIONS; zero concrete contracts.
- Destination Readiness Gap: owner, identity, permissions, readback authority, consistency, fencing and test evidence are absent, unknown or not provided.
- AUD9-02 subdeliverables HUB-P0-902-01..902-09 already define acceptance and evidence requirements. This pack consolidates and links them; it does not create destination-specific values.
- No provider, endpoint, tenant, account, owner, identity, credential, permission, retention period or readback query is selected or confirmed.
**Documentary exit criterion for GF-03:** requirements, source references, empty destination/operation template, owner/authority fields, per-operation contract fields, outcome semantics, evidence checklist and manual-only rule are documented and cross-referenced. **Technical exit remains:** every supported destination/operation has a real approved contract, confirmed owner/identity/permissions/readback, verified effect protection, conformance evidence and independent review. Until then AUD9-02 remains OPEN/P0 and no external effect is authorized.

## 3. GF-04 — Identity, policy & enforcement

**Gap statement:** no AIO IdP/issuer, Session SoR, Tenant Registry/SoR, Membership SoR, Grant Authority, Policy SoR/PDP/PEP, credential custodian or operational grant has been ratified/verified for this scope. Provider capabilities observed in a prototype do not establish the AIO institutional identity or authority plane.

### 3.1 Required documentary elements

1. Principal and issuer: canonical subject/principal identifiers, issuer, audience, trust roots, token/session lifecycle, expiry, refresh, revocation and authenticated readback.
1. Tenant and context: authoritative tenant/membership source, context binding, anti-spoofing validation, isolation boundary and negative cross-tenant evidence.
1. Grants and delegation: authorized issuer, principal, beneficiary, capability/action, resource/tenant/environment scope, purpose, validity, constraints, delegation chain, expiry, revocation and immutable audit reference.
1. Policy: policy SoR, versioning, decision inputs, PDP responsibility, PEP enforcement points, default-deny/fail-closed, decision freshness, conflict handling and auditable reason/result.
1. Credentials and connectors: service identity, custodian, least-privilege scopes, storage boundary, issue/rotation/revocation, non-disclosure, destination binding and readback.
1. Separation: CEO/institutional approval, functional accountability, technical execution, policy enforcement, custody and independent Security review are distinct. CEO approval does not itself create a technical grant or execute an operation.
1. Conformance: valid/expired/revoked identity; invalid audience/issuer; missing or spoofed tenant; absent/excessive/revoked grant; policy deny; stale policy; revocation race; cross-tenant access; credential rotation and denied destination action.
### 3.2 Current evidence and missing items

- AIO-AUTH-MATRIX-001 v0.1 remains a documentary draft; its role/class matrices are not a live authorization system.
- AIO-IF-RECON-001 maps G01 Identity & Session, G02 Tenant & Membership, G03 Grants & Delegation, G04 Policy & Enforcement, G06 Tool/Connector/Credentials and G10 Independent Security Review as NOT READY/UNKNOWN or otherwise not satisfied.
- AIO-AUTH-REVIEW-001 records P06-T01/T02 OPEN/EVIDENCE PENDING; no IdP/issuer, Session/Tenant SoR, Policy Engine, Grant Authority, owner, reviewer or custodian named; no technical/Security/QA opinion received.
- CEO is the interim Engineering/CTO decision authority, but no separate technical operator, policy custodian or independent reviewer is thereby created.
- No grant, credential, secret, runtime policy, provider connection or permission change was made.
**Documentary exit criterion for GF-04:** trust/identity vocabulary, principal and tenant model, authority/delegation schema, policy decision/enforcement boundary, credential lifecycle, SoR/owner evidence fields, threat scenarios and conformance checklist are documented with decision points isolated. **Technical exit remains:** ratified sources/providers and authorities, effective enforcement, revocation, tenant isolation, positive/negative tests and independent Security acceptance. Gates remain open until evidence.

## 4. GF-05 — Audit Ledger & evidence integrity

**Gap statement:** the AIO does not have a verified operational Audit Ledger SoR, owner, event schema, integrity mechanism, retention policy or independent read path. Logs, metrics, traces, LLM observability and ANOA are not substitutes for an authoritative audit record.

### 4.1 Required documentary elements

1. Authority and SoR: purpose and scope of the Audit Ledger; authoritative writer, SoR, owner, custodian, independent reader and prohibited competing writers.
1. Event taxonomy: at minimum decision, approval, authority/grant issue or revocation, policy decision, dispatch, attempt, destination effect, readback, reconciliation, recovery, exception, incident and administrative closure.
1. Event envelope: immutable event ID, event type, schema/version, subject/actor and issuer, tenant/project/resource scope, operation/attempt/run/cycle/dispatch/correlation IDs as applicable, source, event time and ingestion time, causation/parent references, decision/policy/contract versions, outcome and evidence references.
1. Integrity and provenance: append-only semantics, authenticated source, signature/digest or equivalent tamper-evidence, chain/sequence strategy, clock/time assumptions, trusted verifier and evidence provenance. Cryptographic mechanism remains undecided.
1. Retention and access: retention/legal hold, minimization/redaction, classification, access controls, export, backup/restore, deletion exceptions and audit of reads; all values remain TBD until authorized.
1. Independent assurance: reviewer identity and independence, evidence acquisition outside the executor's control, reproducible verification, tamper/omission tests and readback.
1. Separation: operational telemetry (OpenTelemetry/logs/metrics/traces), AI evaluation, ANOA assurance and the Audit Ledger have distinct purposes and authorities. Cross-links/correlation are allowed; replacing one with another is not.
1. Failure handling: unavailable ledger, partial writes, duplicate events, clock skew, missing evidence, tamper detection and retention/restore failures have explicit fail-closed or degraded-mode policy.
### 4.2 Current evidence and missing items

- AIO-IF-RECON-001 Gate G08 requires Audit Ledger SoR/owner, event schema, append-only, correlation, retention and independent reading; status NOT READY/UNKNOWN.
- G10 Independent Security Review and G11 QA & Reproducibility are NOT READY; G12 Cross-contract depends on G01–G11.
- No verified Audit Ledger instance, source, owner/custodian, event schema, signing/verifier service, retention, trusted read path or independent reviewer is confirmed.
- OTel, Prometheus/Grafana, Langfuse and Phoenix are documented technology families only; they do not close this gap or instantiate ANOA.
**Documentary exit criterion for GF-05:** Ledger authority/SoR decision template, event envelope, integrity/provenance requirements, access/retention decision fields, threat scenarios, independent-read procedure and evidence checklist are documented. **Technical exit remains:** SoR/owner approved, append-only behavior and integrity verified, provenance/readback independently reproduced, retention/recovery tested and Security/QA acceptance obtained.

## 5. GF-07 — Idempotency, fencing & recovery

**Gap statement:** end-to-end idempotency and recovery across durable orchestration and real destinations are not demonstrated. GF-07 is cross-cutting: it uses AUD9-01 for durable authority/execution and AUD9-02 for destination-specific effect protection. It does not duplicate GF-03: GF-03 defines each destination's contract; GF-07 defines the shared execution/intent/recovery invariants that every applicable contract must honor.

### 5.1 Required documentary elements

1. Intent identity: stable operation ID, tenant/destination/operation scope, canonical payload digest and idempotency key; same key + same digest means one logical effect; same key + different intent is hard conflict.
1. Attempt identity: retry creates a new attempt ID while preserving operation ID and idempotency key; history is append-only and never overwritten.
1. Single dispatch authority: exactly one effective scheduler/dispatcher per Run; STARTING does not authorize dispatch; subworkflow engines cannot compete for the same Run.
1. Durable reservation and outbox: reservation, state transition and dispatch intent share an atomic durable boundary; claim/lease/expiry do not independently authorize a retry.
1. Fencing: monotonic per-scope token; stale workers/tokens are rejected atomically at the protected effect boundary; token/epoch must not regress or be reused after failover/restore.
1. Outcome semantics: distinguish NOT_DISPATCHED, POSSIBLY_DISPATCHED/OUTCOME_UNKNOWN, CONFIRMED_COMMITTED, CONFIRMED_NO_EFFECT, PARTIAL_EFFECT and CONFLICT according to authoritative evidence. Unknown is not no-effect.
1. Retry/reconciliation: no blind retry after possible dispatch/effect; reconcile first using authenticated destination readback. Partial effects/conflicts block further automatic effects.
1. Crash/failover/restore/replay: preserve operation/key/token monotonicity, prevent duplicate effects, invalidate stale workers, quarantine if monotonicity cannot be proven and keep dispatch disabled until safe recovery.
1. Compensation: separate operation with its own contract, authority, idempotency, fencing and readback; never implicit rollback.
1. Conformance and assurance: race, stale worker, duplicate, different payload, crash before/after commit, lost response, timeout, partial effect, consistency delay, restore/replay, revocation race and evidence tamper cases; durable selected engine and real adapter/destination; independent reviewer.
### 5.2 Current evidence and missing items

- Hub P0 Blocker Register defines 9 subdeliverables for AUD9-01 (HUB-P0-901-01..09) and 9 for AUD9-02 (HUB-P0-902-01..09), each with criteria, evidence and dependencies.
- AUD9-01 is OPEN/P0. PostgreSQL 18 CI evidence strengthened the reference model, but does not prove crash/failover/restore, durable operational authority or enforcement at the actual effect boundary. PR #4 remains OPEN/DRAFT/UNMERGED per the register.
- AUD9-02 is OPEN/P0: no concrete destination contracts, destination owners/identities/permissions or authenticated remote readback.
- A reference-stack test is not proof in the selected AIO runtime or destination. AC-01..AC-22 durable end-to-end evidence remains incomplete; the register explicitly requires all applicable scenarios and independent assurance.
- AIO-TECH-CONTRACT-001 v0.2.9-draft is not ratified; it documents invariants but does not freeze schemas or select engine/provider.
- AIO-TECH-REMEDIATION-009 identifies no ratified engine-specific lease/clock/failover semantics, no DestinationContracts, no verified dispatcher runtime and no reproducible durable crash/failover/restore/stale-worker tests.
**Documentary exit criterion for GF-07:** shared invariants, state/outcome model, ID/key/digest semantics, dependency graph, recovery decision table, manual-only rule and test/evidence matrix are reconciled across AUD9-01/02 and CT/IF. **Technical exit remains:** selected and ratified engine/adapter/destination, durable implementation, reproducible AC evidence, crash/failover/restore/replay, destination readback, independent review and formal acceptance.

## 6. Cross-gap dependency and gate map

**Gate naming warning:** G05 in AIO-IF-RECON-001 is Run & Execution / CT-02. The O1-F gap GF-05 is Audit & Evidence integrity. They are different identifiers and scopes. Similarly GF-07 is not a single G07 gate; it spans G05/G06/G12 and assurance gates.

## 7. Documentary work completed and remaining decision inputs

**Completed in this documentary pass:** four gap statements reconciled; requirement decomposition consolidated; canonical sources cross-referenced; evidence absent/unknown separated from evidence merely documented; documentary and technical exit criteria stated; gate dependencies mapped; status conflicts preserved and dispositioned conservatively.

**Not completed:** no real destination/operation list, owner designation, provider/engine choice, identity or policy SoR, Audit Ledger SoR, retention value, credentials, grants, contract ratification, schema freeze, runtime test, independent review or technical homologation.

**CEO-reserved decisions (not requested again in this documentary phase):** destination/operation scope and external-effect authorization; SoR/provider/engine choices where architecture or risk is material; named owners/custodians/reviewers and acceptance of residual risk; retention/legal choices; cost limits and any paid service; transition to technical tests/integrations/deployment.

**Parallel work:** unrelated O1-F gaps and independent reconciliation streams remain in progress; this focused pack does not pause, close, replace or reorder them.

## 8. State

- **APPROVED:** immediate documentary work on GF-03/GF-04/GF-05/GF-07 approved by CEO, 2026-11-24.
- **DOCUMENTED:** requirement decomposition, evidence map, acceptance criteria and dependency crosswalk consolidated.
- **IMPLEMENTED:** documentation only.
- **TESTED:** no new technical tests executed in this pass.
- **VERIFIED:** pending readback of this addendum.
- **SYNCED:** not performed.
- **Technical blockers:** AUD9-01 OPEN/P0; AUD9-02 OPEN/P0; G01–G12 retain their individual source statuses; no gate is closed by this addendum.
**Limits:** no provider, destination, endpoint, SoR, identity, grant, credential, secret, runtime policy or permission was created/selected/configured; no external contact, integration, effect, dynamic test, spending, migration, merge, deployment or production action was performed. Neon remains excluded.

**O1-F.1 Readback — 2026-11-24:** o adendo desta página foi recuperado após a gravação. READBACK documental confirmado. Isto confirma presença textual, não implementação, teste, validação técnica ou sincronização externa. Estados desta atualização: DOCUMENTED; IMPLEMENTED — somente documentação; TESTED — nenhum teste técnico novo; VERIFIED — readback textual; SYNCED — não.

## Fechamento documental N3 — AIO-N3-STRUCTURAL-CLOSURE-001 — 2026-11-24

Foi criado como página subordinada a este índice o AIO-N3-STRUCTURAL-CLOSURE-001 — Fechamento Documental da Estrutura e Infraestrutura v0.1. O pacote define as soluções documentais N3 para GF-01..GF-14 e consolida contratos/interfaces, efeitos externos, autoridade/governança, infraestrutura de referência, sistemas transversais, 14 módulos, 14 domínios de dados, Portal, observabilidade, custo, qualidade, continuidade e dependências de fases futuras.

**Precedência:** aditivo à arquitetura e aos registros existentes; não substitui ARQ-001 nem altera os estados técnicos dos gates. As indefinições N3 passam a ter regra documental explícita; UNKNOWN/NOT DESIGNATED é estado controlado, não lacuna de desenho. Decisões reservadas continuam com o CEO. Paperclip permanece oficialmente escolhido; AIO Hub permanece institucional e fora do scheduling/dispatch.

**Estados:** DOCUMENTED — pacote criado; IMPLEMENTED — somente documentação; TESTED — nenhum teste técnico; VERIFIED — readback pendente; SYNCED — não declarado. AUD9-01/02 e gates técnicos mantêm seus estados de origem.

## ADENDO — Registro de ferramenta selecionada: Herdr — 2026-11-24

**Decision ID:** CEO-HERDR-SELECT-DEC-001
**Catalog key:** `herdr-agent-session-runtime`
**Decision state:** APPROVED — SELECTED ARCHITECTURALLY
**Lifecycle technical state:** NOT INSTALLED / NOT CONFIGURED / NOT INTEGRATED / NOT TESTED / NOT HOMOLOGATED

### Ficha de catálogo

### Critérios e ressalvas de adoção

- Não tratar Herdr como plataforma de governança de agentes, IAM, approval center, control plane, workflow engine ou observabilidade institucional.
- O servidor Herdr deve permanecer ativo para preservar processos; reinício do servidor/máquina interrompe processos. Restauração de layout não garante retomada interna de cada agente.
- Histórico de tela pode conter prompts, tokens e saídas sensíveis; revisão de segurança e política de retenção é pré-condição para uso operacional.
- Confirmar versão/commit, licença, dependências, telemetria, rede, isolamento, exportação/saída e compatibilidade dos agentes antes de qualquer homologação.
- Não declarar compatibilidade Herdr–Orca com base apenas na possibilidade arquitetural de coexistência.
- Um único dispatcher por Run; Herdr não recebe autoridade de scheduling/dispatch.
Fontes: site oficial, repositório, documentação de agentes, automação, estado de sessão e persistência/remoto.

**Estados:** seleção APPROVED; registro DOCUMENTED após gravação; implementação técnica não autorizada/não realizada; TESTED não executado; VERIFIED limitado a readback documental; SYNCED não declarado.

## ADENDO — Perfil operacional aprofundado Herdr — 2026-11-24

### Capability map

### Padrão de uso AIO recomendado

Selecionar Herdr por capability e escopo quando o problema exigir gerenciamento de sessões/terminais persistentes. Selecionar Orca separadamente para ADE/worktree/desenvolvimento. Selecionar Paperclip como dispatcher quando designado para a Run. Registrar as três seleções em EngineSelection/EngineBinding sem fundir seus papéis ou IDs.

### Critérios de adequação e limites

- Adequado para gerenciamento de sessões e processos de agentes CLI.
- Não comprovado como control plane, scheduler, workflow engine, policy enforcement, identity provider, audit ledger ou observability platform.
- Não há prova documental suficiente de integração nativa Herdr–Orca.
- Estado do agente é dependente da integração individual; não substituir estado canônico da Run.
- Persistência depende do servidor ativo; restart pode interromper processos e exige reconciliação.
- Conteúdo de terminal pode ser sensível; histórico de tela desativado por padrão segundo documentação consultada, mas política AIO ainda deve definir coleta, retenção e redaction.
### Estado de maturidade

SELECTED ARCHITECTURALLY; DOCUMENTED CAPABILITY PROFILE; NOT INSTALLED; NOT CONFIGURED; NOT INTEGRATED; NOT TESTED; NOT HOMOLOGATED. Versão/commit e custo total continuam a fixar antes de qualquer gate técnico.

## ADENDO — Perfil de reutilização AIOX × Orca ADE — 2026-11-24

**Propósito:** complementar os perfis individuais de AIOX e Orca já registrados neste catálogo com a regra de composição e reaproveitamento, sem criar ferramenta nova nem declarar integração.

**Regra de seleção:** quando uma especialização AIOX existente atender aos requisitos, reutilizar/adaptar em vez de reconstruir. Quando Orca já cobrir a capacidade de ambiente/execução, não desenvolver outro ADE equivalente sem gap comprovado. Construir somente adaptadores, controles AIO e capacidades proprietárias que não sejam cobertas adequadamente.

**Estado da integração:** AIOX–Orca, AIOX–Paperclip, Paperclip–Orca e Orca–Herdr permanecem NÃO VERIFICADAS. A matriz é documental e não autoriza importação, instalação, configuração, grants, credenciais, execução, testes, gastos ou deploy.

## Reconciliação individual de provedores — Engenharia, Dados, Infraestrutura, QA e Operações — 2026-11-24

Estado: DOCUMENTADO / análise documental read-only. Esta matriz cruza D03–D10 deste catálogo, papéis do Agent Registry, perfis AIOX/Orca/Paperclip/Herdr e capacidades institucionais/projetos. Não constitui homologação, contratação, seleção final de stack ou autorização técnica.

### A. Engenharia de software e aplicações

### B. Dados, informação e analytics

### C. Infraestrutura, plataforma e confiabilidade

### D. QA, testes, validação e assurance

### E. Operações empresariais, comerciais e relacionamento

### Crosswalk de papéis AIOX e internos

### Conclusões e disposição

1. Engenharia: base reutilizável relevante, mas não existe cadeia full-stack homologada. Backend e data engineering têm papéis/candidatos, não cobertura ponta a ponta comprovada.
1. Dados: tecnologias e papéis candidatos; SoRs, ownership, pipelines, ACL, backup e recuperação não estão fechados.
1. Infraestrutura: Orca, Herdr e Paperclip cobrem domínios diferentes; nenhum é provedor completo de cloud/SRE/infraestrutura.
1. QA: AIOX/Apex oferecem QA de engenharia potencial; CAP-M11-QA é função institucional independente sem instância/reviewer comprovados.
1. Operações: DPF, M04, Process Architect, HUMANOVA, M09/M10 e Kaizen fornecem estrutura documental/funcional parcial; ERP, CRM, atendimento e procurement seguem sem provedor AIO homologado.
Classificações:

- DOCUMENTED_INTERNAL_CAPABILITY: DPF, M04/M08/M11, Agent Registry, Tool Catalog, Process Architect, CAP-M11-QA, CAP-IO-COACH, HUMANOVA MOS, somente no escopo documental.
- EXTERNAL_PROVIDER_CANDIDATE: AIOX, squads, Orca, Paperclip, Herdr, GitHub/Forgejo, Supabase/Appwrite/Directus, Airbyte/Dagster, Docker/Coolify/Kubernetes, Playwright/Vitest/Jest/pytest/Semgrep/Trivy, ERPNext/Odoo/Twenty/Chatwoot/Mautic/Listmonk e ferramentas de observabilidade.
- ROLE_NOT_ISSUED: dev, architect, data-engineer, devops e qa AIOX; papéis internos sem instância individualizada.
- NOT_VERIFIED: conexão, instalação, runtime, licença por versão, disponibilidade, grants, compatibilidade e testes, salvo evidência específica em fonte própria.
- TRUE_CAPABILITY_GAP: nenhum confirmado nesta rodada.
Próxima reconciliação documental: verificar documentação oficial, release/licença, dependências, limites, custos, segurança, portabilidade e aderência dos candidatos, começando por backend/data; depois CI/CD/infra; QA; ERP/CRM/atendimento. Sem instalação, conexão ou teste.

Limites: nenhuma ferramenta instalada, importada, ativada, conectada ou testada; nenhum agente/identidade/grant criado; nenhum serviço contratado; nenhuma integração ou deploy realizado. Não presumir gratuidade ou disponibilidade.

## 25. Avaliação individual aprofundada — Backend, banco de dados e engenharia de dados — 2026-11-24

**Estado:** DOCUMENTADO — análise de fontes AIO existentes e documentação oficial pública; sem seleção final de stack, instalação, conta, conexão, integração, teste ou contratação.

**Escopo autorizado:** PostgreSQL, Supabase, Appwrite, Directus, Airbyte e Dagster. Comparação de função, arquitetura, licenciamento, limites gratuitos, segurança, portabilidade, multi-tenancy e aderência aos contratos AIO.

### 25.1 Correção de versão e fonte canônica

O perfil 23.2.A preserva a referência histórica PostgreSQL 18, mas ela deixou de ser a versão major atual: PostgreSQL 19 foi lançado em 19/11/2026. A licença do projeto continua PostgreSQL License, permissiva e sem tarifa de licença de software. A versão 19 é a mais recente no corte desta análise; sua adoção em baseline não é recomendada automaticamente, pois exige compatibilidade de extensões, drivers, provedores e ciclo de suporte. O patch exato e a janela de suporte devem ser fixados antes de qualquer escolha.

Fontes oficiais:

- https://www.postgresql.org/about/news/postgresql-19-released-3449/
- https://www.postgresql.org/about/press/faq/
- https://www.postgresql.org/about/licence/
### 25.2 Perfis individuais

#### A. PostgreSQL — motor relacional e SoR

- **Papel:** banco relacional transacional; SQL, constraints, índices, transações, JSON/JSONB, replicação, WAL, RLS e mecanismos de backup/recuperação.
- **Licença:** PostgreSQL License, permissiva; sem custo de licença do motor. Extensões, drivers, imagens, ferramentas e serviços gerenciados exigem verificação própria.
- **Hospedagem:** self-managed ou serviço gerenciado por terceiros. O software gratuito não torna gratuitos compute, storage, rede, backups, replicação, monitoramento, suporte e administração.
- **Segurança:** roles, privilégios e RLS nativos. RLS precisa ser habilitada e policies corretamente definidas; superuser, BYPASSRLS e normalmente owner podem contornar políticas. Não confiar apenas em filtros da aplicação.
- **Portabilidade:** SQL, drivers, dump/restore e ecossistema maduro favorecem independência de provedor; extensões e serviços proprietários podem reduzir portabilidade.
- **Aderência AIO:** alta para SoR relacional e contratos de dados portáveis; não oferece por si só Auth de aplicação, API REST/GraphQL, storage de objetos, workflow ELT, Data Studio ou operação gerenciada.
- **Limite estratégico:** o banco é camada de persistência, não backend completo nem arquitetura multi-tenant pronta.
- **Estado:** CANDIDATO DE REFERÊNCIA para SoR relacional, não baseline técnica ratificada.
#### B. Supabase — backend integrado baseado em PostgreSQL

- **Papel:** plataforma que combina PostgreSQL completo com Auth, Storage, Realtime, Edge Functions, APIs e Studio. O banco não é abstraído como formato proprietário.
- **Licença:** plataforma composta por vários repositórios/serviços; verificar licença por componente e versão. O repositório principal consultado declara Apache 2.0, mas isso não autoriza assumir licença uniforme para todos os serviços, conteúdo, hosted service ou dependências.
- **Cloud gratuito:** plano Free consultado declara dois projetos, 500 MB de database por projeto, 1 GB de Storage, 5 GB egress, 50.000 MAU, 500.000 invocações de Edge Functions e 2 milhões de mensagens Realtime; projetos podem ser pausados após uma semana de inatividade. Backups automáticos e PITR não estão incluídos no Free. Quotas são limites, não garantia de adequação a cliente/produção.
- **Self-host:** Docker Compose oficial, mas a instância self-hosted é um único projeto e não tem paridade completa com Cloud. A documentação enumera ausência de branching, métricas avançadas, backups/PITR gerenciados, analytics/vector buckets, ETL e Management API. Operador assume hardening, updates, HA, backup, DR, monitoramento e disponibilidade.
- **Segurança:** Data API deve ser protegida por RLS e privilégios mínimos; Edge Functions podem mediar lógica privilegiada. Chaves/segredos administrativos não podem chegar ao frontend. Separar autenticação, autorização, RLS, roles de banco e policy AIO.
- **Portabilidade:** PostgreSQL e SQL reduzem lock-in do SoR; Auth, Storage, Functions, Realtime, SDKs e policies exigem plano próprio de exportação/substituição.
- **Aderência AIO:** candidato a acelerar backend de aplicações quando a combinação de Auth + Postgres + Storage + Realtime + Functions for realmente necessária. Não substitui arquitetura de dados federada, M08, autoridade AIO nem governança de tenants.
- **Custo:** Free possui quotas e pausas; planos pagos e excedentes não estão autorizados. Self-host continua com custo de infraestrutura e operação.
- **Estado:** CANDIDATO BaaS PRINCIPAL/COMPLEMENTAR; sem escolha de provedor ou conta aprovada.
Fontes oficiais:

- https://supabase.com/docs/guides/database/overview
- https://supabase.com/docs/guides/self-hosting
- https://supabase.com/docs/guides/database/secure-data
- https://supabase.com/docs/guides/platform/billing-on-supabase
- https://supabase.com/pricing
- https://github.com/supabase/supabase/blob/master/LICENSE
#### C. Appwrite — backend/BaaS modular

- **Papel:** Auth, Databases, Storage, Functions, Messaging, Sites/Hosting e Realtime; REST, WebSocket, GraphQL, S3, SDKs, CLI e Console.
- **Dados:** TablesDB (relacional estruturado por API Appwrite), DocumentsDB (documentos), VectorsDB (embeddings) e bancos nativos PostgreSQL/MySQL com conexão SQL direta em infraestrutura dedicada. A escolha entre API abstraída e SQL direto altera portabilidade e acoplamento.
- **Licença:** repositório principal Appwrite sob BSD 3-Clause; confirmar SDKs, extensões e componentes por repositório/versão.
- **Self-host:** suportado oficialmente por Docker e Kubernetes/Helm; o operador assume provisionamento, updates, hardening, HA, backup, escalabilidade, observabilidade, filas, workers, storage e recuperação.
- **Cloud gratuito:** página de preços consultada declara 5 GB de bandwidth, 2 GB de storage, 750 mil executions, 75 mil MAU, 1 database, 1 bucket e 2 functions por projeto; máximo de 2 projetos e pausa após uma semana sem atividade. Changelog de 08/01/2026 confirma limite de 2 Functions no Free. Ao exceder limites do Free, o projeto congela e o Console fica read-only até remoção de recursos, novo ciclo ou upgrade.
- **Custo:** PostgreSQL gerenciado nativo está em infraestrutura dedicada e é pago; a tabela oficial lista compute dedicado a partir de US$ 10/mês por banco. Não é alternativa de custo zero garantido para workload persistente.
- **Segurança:** permissões em nível de tabela/linha e bucket/arquivo; permissões vazias por padrão em recursos criados via Console/Server SDK. Atenção crítica: Server SDK com API key pode acessar recursos independentemente das permissões por recurso, conforme scopes da chave. Chaves administrativas precisam de escopo mínimo, proteção e mediação server-side.
- **Portabilidade:** BSD favorece uso do core; TablesDB/DocumentsDB/VectorsDB e APIs Appwrite criam acoplamento de aplicação. PostgreSQL nativo com SQL reduz esse acoplamento, mas o plano gerenciado é dedicado/pago.
- **Aderência AIO:** alternativa de BaaS integrado, especialmente se SDK/API/abstração Appwrite forem requisitos. Sobrepõe boa parte do escopo Supabase; não empilhar os dois sem requisitos que justifiquem duas camadas de Auth/API/Storage/Functions.
- **Estado:** CANDIDATO ALTERNATIVO BaaS; não selecionado.
Fontes oficiais:

- https://github.com/appwrite/appwrite
- https://appwrite.io/docs/products/databases
- https://appwrite.io/docs/advanced/self-hosting
- https://appwrite.io/docs/advanced/security/permissions
- https://appwrite.io/pricing
- https://appwrite.io/changelog/entry/2026-01-08
#### D. Directus — API e Data Studio sobre banco existente

- **Papel:** conecta a banco SQL existente e oferece REST, GraphQL, SDK, realtime, Auth, Files, Flows e Data Studio. O banco subjacente continua sendo o SoR; Directus atua como camada de API/gestão.
- **Licença:** Monospace Sustainable Core License (MSCL), não MIT/Apache. Core gratuito sem licença dentro dos limites; funcionalidades/limites superiores dependem de licença ou elegibilidade ao Open Innovation Grant (OIG).
- **OIG:** página oficial consultada declara acesso completo gratuito para indivíduos e organizações com menos de US 5 milhões de receita anual e menos de 50 empregados, mediante inscrição/aceite; self-host sem custo de software, Cloud com taxa de hospedagem anunciada de US 99/mês. Elegibilidade AIO NÃO VERIFICADA; não presumir grant nem ativá-lo.
- **Cloud:** Core 0 exibido com limites (3 seats, 25 collections, 5 flows); Team exibido a US 499/mês em compromisso anual ou US$ 599 mensal, além de Enterprise custom. Não considerar qualquer plano pago nesta fase.
- **Self-host:** exige competência para operar Docker, servidor, banco, Redis/cache quando aplicável, backups, monitoramento, CDN/balanceamento e atualizações; software gratuito não elimina infraestrutura nem trabalho operacional.
- **Segurança:** políticas por collection/action, item e field; políticas combinam de forma aditiva em vários casos. Administrador tem controle irrestrito; permissões do Public Role podem expor dados a visitantes, bots e scripts não autenticados. Necessita modelagem e revisão rigorosas.
- **Portabilidade:** forte separação entre dados e camada de gestão, pois o banco existente pode continuar sendo SoR; roles, policies, flows, extensões e metadata precisam ser exportados/reconstruídos para saída.
- **Aderência AIO:** camada complementar para expor e administrar dados existentes, sem substituir PostgreSQL ou se tornar autoridade canônica. Avaliar especialmente se o AIO precisar de Data Studio/REST/GraphQL para operadores e clientes.
- **Estado:** CANDIDATO COMPLEMENTAR; MSCL/OIG exigem validação de elegibilidade e direitos comerciais antes de uso em produtos/clientes.
Fontes oficiais:

- https://directus.com/docs/getting-started/overview
- https://directus.com/docs/self-hosting/overview
- https://directus.com/docs/guides/auth/access-control
- https://directus.com/pricing
- https://directus.com/oig
#### E. Airbyte — ingestão e replicação ELT/ETL

- **Papel:** mover dados entre fontes e destinos por conectores; adequado a ingestão, replicação, sincronização, CDC conforme conector e modo, não a ser SoR nem backend de aplicação.
- **Licença:** Airbyte Core sob Elastic License 2.0 (ELv2), não licença OSI permissiva. O fornecedor declara que o uso, cópia, modificação e operação são permitidos, mas proíbe oferecer o software a terceiros como serviço hospedado/gerenciado que dê acesso substancial às funcionalidades; também há restrições sobre funções protegidas por license key e avisos.
- **Uso em serviços AIO:** a FAQ do fornecedor declara que uma agência pode usar Airbyte para atender necessidades de clientes e ingerir dados de clientes, desde que não ofereça o Airbyte como serviço gerenciado nem exponha sua UI/API como produto. Portanto, serviço de integração executado internamente para entregar resultados ao cliente é distinto de revender/hostear Airbyte para acesso direto do cliente. Revisão jurídica por modelo de negócio e conector continua necessária.
- **Conectores:** os conectores oficiais têm licenciamento que pode variar; fontes estratégicas de API/banco/warehouse podem também estar sob ELv2. Não presumir que todos os conectores são permissivos ou que a licença do Core resolve os direitos de cada conector.
- **Self-managed:** plano Core gratuito/self-managed pode rodar localmente ou em infraestrutura própria; isso não elimina custo de compute, storage, rede, operação e manutenção.
- **Cloud:** Standard consultado inicia em US 20/mês e oferece trial de 14 dias; Plus começa em US 189/mês; Pro é custom. Trial não é opção gratuita permanente e não está autorizado iniciar plano.
- **Aderência AIO:** candidato a camada de ingestão/replicação para D06-C03 e integrações autorizadas, especialmente se conectores existentes cobrirem fontes reais. Não substitui orquestração de dependências complexas, transformação/modelagem, data quality, SoR, autorização AIO ou reconciliação de efeitos.
- **Estado:** CANDIDATO DE INGESTÃO; Core self-managed sujeito à ELv2 e análise de cada conector; Cloud pago não considerado.
Fontes oficiais:

- https://docs.airbyte.com/platform
- https://docs.airbyte.com/community/licenses/license-faq
- https://docs.airbyte.com/community/licenses/elv2-license
- https://airbyte.com/pricing
- https://airbyte.com/blog/update-on-airbytes-license
#### F. Dagster — orquestração de pipelines e ativos de dados

- **Papel:** desenvolvimento, execução e observabilidade de ativos de dados e pipelines; organiza dependências, materializações, checks, freshness, lineage, metadados, retries e execução de jobs. Não é, por si só, banco nem catálogo universal de conectores/replicação.
- **Licença:** repositório Dagster OSS sob Apache 2.0. Recursos e serviços Dagster+ têm planos/termos comerciais separados.
- **Self-host OSS:** pode ser operado na infraestrutura própria; exige provisionamento, armazenamento de metadados, daemon/webserver, executor, workers, logs, monitoramento, updates, backup e operação.
- **Dagster+:** página oficial consultada lista Solo a US 10/mês mais créditos e compute, Starter a US 100/mês mais uso e Pro sob consulta; trial de 30 dias não é plano gratuito permanente. Não autorizado contratar ou iniciar trial.
- **Aderência AIO:** candidato a orquestrar pipelines de dados e dependências por asset, registrar lineage/qualidade/freshness e coordenar tarefas de transformação. Complementa Airbyte: Airbyte movimenta dados; Dagster agenda/orquestra e acompanha assets/pipelines. Pode também orquestrar Python/dbt sem Airbyte.
- **Limite:** não substitui o scheduler/dispatcher exclusivo de uma Run operacional AIO; seu escopo é pipeline de dados. A fronteira DPF/M08/Paperclip deve permanecer explícita.
- **Estado:** CANDIDATO DE ORQUESTRAÇÃO DE DADOS; OSS Apache 2.0 documentalmente confirmado; operação/compatibilidade não testadas.
Fontes oficiais:

- https://github.com/dagster-io/dagster
- https://github.com/dagster-io/dagster/blob/master/LICENSE
- https://dagster.io/pricing
### 25.3 Matriz comparativa por função

### 25.4 Matching com capacidades e contratos AIO

### 25.5 Regras arquiteturais obrigatórias

1. PostgreSQL pode ser o SoR relacional; Supabase, Appwrite e Directus não devem reivindicar autoridade de dados sem Domain Owner e SoR explicitamente definidos.
1. Não escolher Supabase e Appwrite simultaneamente como BaaS padrão. São alternativas com sobreposição relevante; só coexistem por requisito distinto e documentado.
1. Directus é camada sobre banco existente; não criar segundo SoR por conveniência de Studio.
1. Airbyte é camada de movimentação de dados; Dagster é camada de orquestração de pipelines. São complementares, não concorrentes diretos.
1. Airbyte ELv2 exige gate de modelo comercial: não oferecer aos clientes acesso substancial à UI/API Airbyte como managed service; revisar licença dos conectores individualmente.
1. Dagster OSS e Dagster+ devem ser tratados separadamente; não iniciar trial nem plano pago.
1. Nenhum plano gratuito é SLA, HA, backup testado, capacidade permanente ou autorização de produção.
1. Multi-tenant exige isolamento comprovável de banco/schema/row, credenciais, storage, logs, backups, índices, caches, funções e pipelines. Row-level policy do provedor não substitui a política institucional AIO nem a revisão independente.
1. Toda operação de dados deve preservar SoR, lineage/provenance, timestamps, idempotência, consentimento/escopo, retenção, exportação e readback.
1. Neon continua excluído. Nenhum custo, conta, grant, trial, integração ou deploy autorizado.
### 25.6 Resultado e decisão documental

- **PostgreSQL:** CANDIDATO DE REFERÊNCIA para camada relacional/SoR; versão major atual PostgreSQL 19, sem seleção de patch ou provedor.
- **Supabase:** CANDIDATO BaaS integrado baseado em PostgreSQL; adequado a avaliação de aceleração de aplicações, sujeito a quotas, pausa, segurança, licença por componente e custos de operação.
- **Appwrite:** CANDIDATO BaaS alternativo; maior acoplamento se APIs abstratas forem usadas; banco PostgreSQL nativo dedicado é pago.
- **Directus:** CANDIDATO complementar Data Studio/API; MSCL/OIG e limites comerciais precisam de confirmação.
- **Airbyte:** CANDIDATO ELT/replicação; ELv2 e direitos de conectores são gates comerciais obrigatórios.
- **Dagster:** CANDIDATO de orquestração de pipelines; OSS Apache 2.0 pode ser estudado sem Dagster+.
Nenhuma stack foi escolhida ou aprovada para implantação. Não foi declarado TRUE_CAPABILITY_GAP: há provedores candidatos para cada subfunção, mas cobertura técnica e adequação aos requisitos reais ainda não foram testadas. A lacuna atual é de decisão/contrato/evidência por domínio, não uma prova de inexistência de ferramentas.

### 25.7 Próximos passos documentais

1. Construir uma matriz de requisitos de backend por perfil de produto (AIO interno, produto próprio e cliente externo), antes de escolher BaaS.
1. Identificar SoR, owner, custodian, classificação de dados, jurisdição, retenção, RPO/RTO e isolamento exigidos por domínio.
1. Comparar os conectores Airbyte necessários de fato, individualmente por licença e capacidade, e mapear as transformações/orquestrações necessárias para Dagster.
1. Confirmar elegibilidade MSCL/OIG do Directus sem submeter inscrição ou aceitar termos.
1. Manter bloqueado schema físico e DestinationContracts até os gates já registrados na Data Architecture e Integration Contracts serem resolvidos/ratificados.
**Critério de conclusão desta rodada:** perfis individuais, fontes, limites, licenças, complementaridade e mapeamento D06/D07 documentados. Readback após gravação necessário. Implementação, teste, integração e sincronização técnica continuam NÃO REALIZADOS.

## O1-C — SUPLEMENTO DE EVIDÊNCIA AIOX CORE / TEAM OS / AIOX COMMUNITY PARA AS 40 CAPACIDADES D03–D10 — 2026-11-24

**Relação com O1-C existente:** o crosswalk geral de ferramentas já contém 40/40 capacidades. Este suplemento não o duplica; acrescenta evidência específica dos workflows/tasks AIOX Core, Team OS Finance/Brand e AIOX Community. Baselines e commits são os indicados no AIO-AGENT-REGISTRY-001, ADENDO 25.

### D03 — Engenharia e criação tecnológica

### D04 — Agentes, modelos e IA

### D05 — Orquestração e automação

### D06 — Dados, conhecimento e informação

### D07 — Aplicações, backend e integração

### D08 — Infraestrutura, execução e distribuição

### D09 — Segurança, identidade, privacidade e risco

### D10 — Observabilidade, qualidade e economia tecnológica

### Resultado do suplemento

- 40/40 IDs receberam classificação específica quanto à evidência encontrada nesta rodada.
- Nenhum resultado “ATENDE DOCUMENTALMENTE” significa runtime, integração, teste ou homologação.
- BLOQUEADO indica que a implementação inspecionada contradiz o requisito de governança; NÃO DEMONSTRADO indica ausência de evidência neste escopo, não inexistência global.
- AIO Hub permanece autoridade institucional; Paperclip dispatcher único por Run; AIOX framework/subworkflow de engenharia; Orca IDE/ADE; Herdr gestão de sessões/terminais/processos; ANOA assurance/observabilidade. Nenhuma integração/homologação foi realizada.
- APPROVED: continuidade documental O1-C.
- DOCUMENTED: suplemento AIOX/Team OS/Community para 40/40 IDs.
- IMPLEMENTED: somente documentação.
- TESTED: não executado.
- VERIFIED: readback textual após gravação pendente.
- SYNCED: não realizado.
### Readback — Suplemento O1-C AIOX/Team OS/Community — 2026-11-24

Fetch posterior confirmou a presença do suplemento de evidência para D03-C01 a D10-C05 (40/40 IDs), incluindo classificações e limites de adoção. VERIFIED por readback textual; TESTED e SYNCED não realizados.

## O1-C — SUPLEMENTO 2 — Team OS Instagram e Community internals — 2026-11-24

Evidência incremental para o crosswalk 40/40 D03–D10 já registrado:

- D03-C01/C04: Brand workflow checkpoints, Deep Research PRISMA/GRADE, Education MEC veto e Legal Analyst precedents demonstram métodos documentais e gates específicos de domínio; não comprovam QA institucional nem revisão profissional.
- D04-C01/C02/C04: Instagram 3 agentes/10 Skills, Community 104 agent files diretos e smart-memory project; são definições estáticas com permissionMode acceptEdits e MCPs declarados, não grants ou identities AIO.
- D05-C03/C04/C05: Dispatch DAG/parallel waves e Kaizen workflows têm orquestração/estado próprios; não substituem Paperclip, e hooks/auto-archive não podem ultrapassar aprovação humana nem a política append-only.
- D06-C01/C03/C05: memória project, Apify, Meta, ManyChat, Exa e marketplace são dependências externas; nenhum SoR institucional, sync ou backup foi homologado.
- D07-C02/C03/C04: Apify MCP, Meta MCP, Graph API MCP e /youtube/Orbit são dependências distintas; existência declarada não comprova conexão, credenciais ou permissão.
- D08-C02/C03/C04: SEO, Apex e Squad Creator podem escrever website, branches/PR e workspace; worktrees não são sandbox e nenhum deploy foi autorizado.
- D09-C03/C04/C05: hooks locais, MCPs e permissões acceptEdits não demonstram policy enforcement, secret lifecycle ou auditoria institucional.
- D10-C01/C03/C05: métricas orgânicas PULSE, pesquisa Apify e custos Kaizen/Apify são sinais locais; não substituem ANOA nem M10 billing SoR.
Classificação: PARCIAL/REFERÊNCIA DOCUMENTAL; nenhuma capacidade externa executada ou testada. APPROVED: continuidade documental; DOCUMENTED: suplemento; IMPLEMENTED: somente documentação; VERIFIED: readback pendente; TESTED/SYNCED: não realizados.

### Readback — O1-C Suplemento 2 — 2026-11-24

Fetch posterior confirmou o suplemento de evidência Team OS Instagram e Community para os domínios D03–D10. VERIFIED por readback textual; TESTED e SYNCED não realizados.

## O1-C — SUPLEMENTO 3 — Team OS Legal — evidência D03–D10 — 2026-11-24

- D03-C01/C04: legal-research, legal-contract-drafting e legal-clause-library fornecem especificação, rastreabilidade e gate de versão; IUSTITIA é QA do texto, advogado inscrito valida juridicamente.
- D04-C01/C02/C04: 8 agentes e 11 Skills, memory: project e permissionMode acceptEdits; definições locais, não identidade/grant/ACL AIO.
- D05-C01/C05: gates PRUDENTIA/IUSTITIA e confirmação por arquivo/destinatário são padrões úteis; não delegam aprovação do CEO nem autorizam envio automaticamente.
- D06-C01/C02/C03/C05: FIDES mantém registro contratual e mapa LGPD local; dados sensíveis fora de smart-memory; SoR jurídico AIO, backup, retenção e integração não demonstrados.
- D07-C01/C02/C03: assinatura, envio e registros dependem de ferramentas externas declaradas em legal-context; nenhuma API, conta ou integração comprovada.
- D09-C01/C03/C04/C05: LGPD, base legal, retenção, consentimento, incidente e dados sensíveis são método documental; enforcement, vault, audit ledger e privacy operations AIO não testados.
- D10-C01/C03/C04: ledger de contratos, evidência de assinatura e veredictos dão modelo de auditoria; não são telemetria ANOA nem incident response AIO.
Classificação: ATENDE DOCUMENTALMENTE para método/artefatos; PARCIAL para integração, segurança, identidade e operação. APPROVED: continuidade documental; DOCUMENTED: suplemento; IMPLEMENTED: somente documentação; VERIFIED: readback pendente; TESTED/SYNCED: não realizados.

### Readback — O1-C Suplemento 3 — 2026-11-24

Fetch posterior confirmou o suplemento de evidência Team OS Legal para D03–D10. VERIFIED por readback textual; TESTED e SYNCED não realizados.

## O1-C — SUPLEMENTO 4 — Team OS LinkedIn — evidência D03–D10 — 2026-11-24

- D03-C01/C04: tese, brief, pauta e PASS editorial por versão/destino; método documental, não QA institucional.
- D04-C01/C02: 3 agentes/8 Skills; permissionMode acceptEdits e hooks locais, não grants AIO.
- D05-C01/C05: fluxo de aprovação STRATA e execução manual RELAY; aprovação específica não se converte em autorização institucional automática.
- D06-C03/C04: métricas dependem de export manual; nenhuma ingestão/sincronização ou SoR foi conectada.
- D07-C02/C03: preset v1 sem MCP LinkedIn; integração/API não demonstrada.
- D08-C02/C04: publicação manual pelo usuário; sem deploy/automação de distribuição.
- D09-C03/C05: política editorial e proibição de spam são método; enforcement técnico externo não testado.
- D10-C01/C03/C05: métricas orgânicas exportadas e hipóteses de algoritmo; sem telemetria ANOA ou custos M10 integrados.
Classificação: PARCIAL/REFERÊNCIA DOCUMENTAL. APPROVED: continuidade documental; DOCUMENTED: suplemento; IMPLEMENTED: somente documentação; VERIFIED: readback pendente; TESTED/SYNCED: não realizados.

### Readback — O1-C Suplemento 4 — 2026-11-24

Fetch posterior confirmou o suplemento de evidência Team OS LinkedIn para D03–D10. VERIFIED por readback textual; TESTED e SYNCED não realizados.

## O1-C — SUPLEMENTO 5 — Team OS PM — evidência D03–D10 — 2026-11-24

- D03-C01/C04: templates de processo, sprint planning, retrospectivas e QA; método documental, sem comprovar gate institucional.
- D04-C01/C02/C04: 10 agentes, quatro Skills, memory: project e permissionMode acceptEdits; tool lists e prompts não constituem grants AIO.
- D05-C01/C02/C03/C04/C05: intake, planejamento, operações, meeting routing e status transitions; pm-reporter é roteador de reuniões, não dispatcher institucional; nenhum fluxo possui prova de idempotência ou approval binding AIO.
- D06-C01/C02/C03/C05: Supabase é database de projeto multi-tenant; schema discovery e context file são locais; SoR AIO, retenção de transcrição, backup/restore e segregação de tenant não demonstrados.
- D07-C02/C03: Supabase REST/CLI e service_role key usados por múltiplos agentes; integração não homologada e least privilege não comprovado.
- D09-C01/C02/C03/C04/C05: credencial compartilhada, grants de clientes, transcrições e dados de tenant criam risco; hooks locais não substituem policy enforcement, vault, audit e privacy controls.
- D10-C01/C02/C03/C05: snapshots/updates, time tracking e QA são métricas locais; billing/telemetria e ANOA não integrados.
Classificação: PARCIAL/REFERÊNCIA DOCUMENTAL; o acesso Supabase e qualquer escrita externa estão bloqueados sem autorização. APPROVED: continuidade documental; DOCUMENTED: suplemento; IMPLEMENTED: somente documentação; VERIFIED: readback pendente; TESTED/SYNCED: não realizados.

### Readback — O1-C Suplemento 5 — 2026-11-24

Fetch posterior confirmou o suplemento de evidência Team OS PM para D03–D10. VERIFIED por readback textual; TESTED e SYNCED não realizados.

## F0-IMP-001 — Fase 0: Baseline técnico e preparação da implementação — 2026-11-24

**Decisão do CEO:** APPROVED — autorização restrita à preparação documental da implementação real. Esta aprovação não autoriza instalação, configuração, ativação de recursos experimentais, integração, grants, credenciais, execução de agentes, testes dinâmicos, gastos ou deploy.

**Objetivo:** fechar uma baseline técnica reproduzível e um plano de implementação por gates, revalidando os inventários existentes sem reiniciar nem duplicar as rodadas anteriores.

### Escopo aprovado

1. Auditoria final de AIOX Core, Team OS, Paperclip, Orca Dev e Herdr.
1. Fixação de versões por release/tag e commit imutável, registrando divergências entre release, manifesto e pacote publicado.
1. Reconciliação de licenças, proveniência de componentes importados, dependências diretas/transitivas, requisitos de runtime, entitlements e custos.
1. Continuidade dos inventários individuais de agentes, Skills, tasks, workflows, hooks, presets, plugins e componentes, a partir dos últimos lotes já registrados.
1. Matriz de compatibilidade por capacidade e modo de execução; distinguir compatibilidade documental, plausível, não comprovada, incompatível e testada.
1. Classificação de cada recurso como ESTÁVEL, EXPERIMENTAL/BETA, CONDICIONAL, DEPRECIADO ou NÃO COMPROVADO.
1. Preparação do plano de implementação real, com gates, critérios de aceite, dependências, rollback e decisões reservadas ao CEO.
### Snapshot inicial de versões — provisório, ainda não congelado

**Importante:** este snapshot não é ainda a baseline congelada. Em particular, a divergência AIOX e a ausência de release/tag imutável do Team OS precisam ser resolvidas ou explicitamente aceitas como exceção documental pelo CEO.

### Achados preliminares de compatibilidade

### Classificação preliminar de estabilidade

- **Versões estáveis identificadas:** releases/tag AIOX Core 5.4.1 (com divergência a resolver), Paperclip 2026.1117.0, Orca 1.4.274 e Herdr 0.9.5; Team OS com conteúdo v2.8.0 e commit fixado, mas sem tag de release imutável confirmada.
- **Experimental/Beta:** Claude Code Agent Teams; recursos Orca Bots identificados como Beta; providers/funcionalidades específicas do Paperclip Runner devem ser classificados por provider, sem generalizar o status do produto inteiro.
- **Licença/proveniência com ressalva:** o Team OS é MIT, mas seu Third-Party Notices identifica Skills sem licença upstream localizada ou com origem incompleta; bloquear redistribuição/propagação desses itens até regularização. A licença MIT do pack não substitui as licenças dos componentes importados.
- **Risco de segurança:** a configuração full-auto do adapter Claude Code no Paperclip não pode ser aceita como padrão operacional AIO. Exigir modo fail-closed, permissões explícitas e isolamento antes de qualquer piloto.
### Entregáveis e critérios de conclusão da Fase 0

1. Baseline de versões com release/tag, commit SHA, package/manifest, lockfile, data da consulta e hash quando disponível.
1. Inventário reconciliado AIOX Core e Team OS, com IDs únicos e cobertura quantitativa por família.
1. Matriz de licenças/proveniência, incluindo itens bloqueados, obrigações de atribuição e restrições de redistribuição.
1. SBOM/dependency map documental, requisitos de runtime, versões mínimas, dependências transitivas, entitlements e custos conhecidos/desconhecidos.
1. Matriz de compatibilidade por par e por modo (Paperclip Runner/CLI, Orca ADE, Team OS interactive Agent Teams, Herdr session manager).
1. Catálogo estável × experimental × condicional × não comprovado.
1. Registro de riscos, gates técnicos, critérios de aceite, rollback e decisões reservadas ao CEO.
1. Readback dos registros documentais e reconciliação das fontes de autoridade.
**Condição de saída:** Fase 0 só poderá ser declarada CONCLUÍDA quando as divergências críticas forem resolvidas ou aceitas explicitamente, as fontes estiverem fixadas, os inventários tiverem cobertura declarada e os gates de implementação estiverem documentados. A conclusão da Fase 0 não significa que a implementação foi aprovada ou executada.

**Estados:** APPROVED — escopo documental; DOCUMENTED — plano e snapshot inicial; IMPLEMENTED — somente documentação quando registrada; TESTED — nenhum teste técnico nesta atualização; VERIFIED — depende de readback após gravação; SYNCED — não realizado.

### Fontes primárias consultadas

- AIOX Core — releases · package npm · termos/licença
- Team OS — repositório · LICENSE · Third-Party Notices · CHANGELOG
- Paperclip — release · LICENSE · Claude Code adapter
- Orca — release · LICENSE · CLI overview
- Herdr — release · LICENSE · Cargo.toml
- Claude Code — Agent Teams
**Limite desta atualização:** snapshot e plano documental inicial. Nenhum repositório foi alterado; nenhum componente foi instalado, configurado, executado, integrado ou testado no ambiente AIO.

## DEC-CEO-F0-002 — Aceitação da dependência nativa do Team OS em Claude Code Agent Teams — 2026-11-24

**Posicionamento do CEO:** a dependência do Team OS em Claude Code Agent Teams não é considerada, por si só, um problema, risco prioritário ou impedimento para adoção. Trata-se de uma dependência tecnológica nativa e esperada do modo de funcionamento do Team OS.

**Correção da avaliação anterior:** retirar a classificação dessa dependência como “risco de compatibilidade prioritário”. A natureza experimental/interativa do Agent Teams deve permanecer registrada como característica de maturidade do runtime, não como motivo automático para rejeitar, bloquear ou rebaixar o Team OS.

**Verificação que permanece válida:** documentar como o runtime Agent Teams será disponibilizado e coordenado dentro de uma Run Paperclip, incluindo limites do adapter, modo de invocação, lifecycle, sessões, permissões, telemetria e recuperação. Isso é uma questão de desenho/compatibilidade da composição, não um questionamento sobre a adequação do Team OS.

**Regra arquitetural mantida:** Paperclip é o dispatcher único da Run; Team OS fornece equipe especializada no runtime compatível; AIOX Core fornece engenharia/arquitetura e coordenação técnica conforme ownership definido. Evitar coordenadores concorrentes na mesma unidade de trabalho.

**Estado:** posicionamento do CEO registrado; nenhuma integração, teste, instalação ou ativação de Agent Teams autorizada por este registro.

## O1-H.8 — Plano Mestre de Continuidade Documental das Fases 0–4 — 2026-11-24

**Finalidade:** consolidar em uma sequência única as atividades documentais aprovadas para preparar a futura implementação da infraestrutura AIO, preservando dependências, entregáveis, critérios de saída e limites de autorização.

**Autoridade e escopo:** CEO aprovou as Fases 0–4 exclusivamente para documentação e planejamento documental. Este plano organiza o trabalho aprovado; não concede autorização técnica adicional.

### 1. Sequência e dependências

A ordem lógica é F0 → F1 → F2 → F3 → F4. Atividades documentais sem dependência bloqueante podem ser preparadas em paralelo, mas nenhum entregável poderá ser declarado fechado antes de suas entradas necessárias estarem reconciliadas.

### 2. Pacotes de trabalho e entregáveis

**F0 — Fechar baseline técnica**

- Reconciliar versão publicada, tag, commit, manifesto/package e lockfile do AIOX Core; registrar a fonte de versão adotada e eventual exceção.
- Fixar o snapshot do Team OS por commit imutável; reconciliar contagens de agentes, Skills e squads com manifests/arquivos da mesma revisão.
- Concluir proveniência e licenças de Skills e componentes de terceiros; manter itens sem origem/licença suficiente sinalizados e não redistribuíveis até regularização.
- Completar mapa de dependências, requisitos de runtime, estabilidade, recursos experimentais, custos conhecidos/desconhecidos e obrigações de licença.
- Atualizar matriz de compatibilidade documental, distinguindo COMPLEMENTAR, SOBREPOSIÇÃO, NÃO COMPROVADO e INCOMPATIBILIDADE CONFIRMADA.
- Preservar a decisão DEC-CEO-F0-002: dependência Team OS → Claude Code Agent Teams é aceita pelo CEO e não é risco prioritário nem impedimento; a composição/lifecycle com Paperclip permanece questão de desenho a documentar, sem presumir incompatibilidade.
- **Saída:** baseline versionada e rastreável, divergências resolvidas ou explicitamente mantidas como exceções, inventários com cobertura declarada e gates futuros registrados.
**F1 — Fechar arquitetura e responsabilidades**

- Consolidar fronteiras institucionais AIO Digital Office/AIO Hub e papéis de AI Core/AIOX, Team OS, Paperclip, Orca Dev/ADE, Herdr, ANOA e QA AIO.
- Documentar política de escolha de motor/coordenador por Run, incluindo capacidade requerida, limites, critérios de seleção, exclusões e registro da decisão.
- Manter a regra de um único dispatcher efetivo por Run; distinguir dispatcher, framework/equipe especializada, ADE, gestão de sessões e assurance.
- Definir ownership lógico por capacidade, integração e compatibilidade; nenhum item crítico deve ficar sem responsável definido ou explicitamente A DEFINIR.
- Reconciliar os 14 módulos M01–M14 e as 17 famílias AIO-IF-01–17 com ferramentas, capacidades, contratos e responsabilidades, sem criar módulos adicionais.
- Registrar sobreposições, conflitos, lacunas, decisões reservadas e requisitos específicos de uso interno versus capacidade futura para clientes.
- **Saída:** ADR/registro de fronteiras, catálogo de papéis, política de seleção por Run, RACI/ownership e matriz M01–M14 × ferramentas × AIO-IF.
**F2 — Especificar contratos comuns e segurança**

- Definir envelope comum de solicitação de trabalho: identificador, origem, objetivo, contexto, escopo, prioridade, restrições, prazo quando definido e critérios de aceite.
- Definir identidade lógica e atribuição de agentes: IDs AIO, papel, capacidades declaradas, owner, vínculo ao projeto/tenant, escopo autorizado e proveniência; separar identidade de autenticação e autorização.
- Definir modelos de Task, dependência, Run, tentativa, executor, coordenador e estados, com correlação e idempotência.
- Definir mandato e aprovação: autoridade, objeto, versão, escopo, limites, validade, evidência e revogação; nenhuma ferramenta pode aprovar ou ampliar sua própria autorização.
- Definir resultados, artefatos e evidências: referência, hash quando aplicável, origem, versão, executor, timestamp, critérios de verificação e aceite.
- Definir catálogo de eventos, transições de estado, erros, cancelamentos, retries, timeout e reconciliação.
- Definir custos e atribuição: orçamento, estimativa, consumo, moeda, unidade, fornecedor, Run/Task responsável, limites e alertas; valores desconhecidos devem permanecer identificados como desconhecidos.
- Definir trilha de auditoria e correlação ponta a ponta entre solicitação, mandato, aprovação, Run, tarefas, eventos, custos, resultado e evidências.
- Documentar modelo de ameaças e requisitos de least privilege, fail-closed, isolamento por projeto/cliente, gestão de segredos, rede/filesystem/MCP, retenção, revogação, backup, recuperação e saída/portabilidade.
- **Saída:** contratos neutros versionados, glossário e schemas conceituais, matriz de estados/eventos, modelo de identidade/autorização, threat model e critérios de conformidade. Os contratos devem permitir trocar motores sem reconstruir módulos AIO.
**F3 — Especificar integrações e adaptadores**

- Produzir diagrama lógico e especificação por par de integração, identificando direção, protocolo/canal candidato, payloads, IDs, mapeamentos, lifecycle e ownership.
- AIOX Core ↔ runtimes: invocação de comandos/Skills/workflows, contexto, resultados e correlação de Tasks/Runs.
- Team OS ↔ Claude Code Agent Teams: disponibilização do runtime, composição de equipes, lifecycle, sessões, permissões, telemetria e retorno de resultados; dependência aceita pelo CEO.
- Paperclip ↔ executores: despacho, atribuição, acompanhamento, eventos, estados, cancelamento e retorno; preservar Paperclip como dispatcher único no cenário de referência.
- Orca Dev/ADE ↔ ambientes de execução: workspace/worktree, terminal, CLI, browser, revisão e artefatos; não assumir dispatch concorrente na mesma Run.
- Herdr ↔ sessões: gestão complementar de sessão/processo, detach/reattach e limites de continuidade; uso condicional, não obrigatório.
- AIO Hub ↔ registros institucionais: mandatos, IDs, aprovações, políticas, controles, audit trail e readback; AIO Hub não se torna dispatcher operacional.
- Para cada adaptador, especificar autenticação, autorização, isolamento, idempotência, retries, timeout, erros, observabilidade, custos, versionamento, compatibilidade, fallback manual e critérios de aceite.
- **Saída:** especificações de adaptadores, matriz de integração e compatibilidade, contratos mapeados, fluxos de sequência, riscos e critérios de futura homologação. Nenhuma conexão ou ativação nesta fase.
**F4 — Especificar laboratório isolado**

- Definir opções de ambiente local/privado, fronteiras de isolamento e critérios de seleção sem provisionar recursos.
- Especificar repositório descartável, dados sintéticos, ausência de dados/segredos reais e limites de saída de rede.
- Definir credenciais temporárias de teste, sem privilégio, escopo restrito, rotação e revogação; não criar credenciais nesta fase.
- Documentar controles de filesystem, rede, processos, MCP, logs, custos, retenção e acesso.
- Definir backup, ponto de restauração, recuperação, rollback, descarte e critérios de encerramento.
- Definir gates de entrada/saída, plano de evidências e aprovação específica exigida antes de qualquer provisionamento ou experimento.
- **Saída:** pacote documental de laboratório isolado pronto para futura decisão específica; não significa ambiente criado ou autorizado.
### 3. Critérios globais de conclusão documental

- Cada fase tem entregáveis identificados, fonte/proveniência e responsável lógico.
- Dependências e lacunas estão explícitas; não há compatibilidade presumida sem evidência.
- As fronteiras AIO Digital Office/AIO Hub e a regra de um dispatcher por Run permanecem consistentes.
- Os 14 módulos e as 17 famílias AIO-IF estão cobertos na reconciliação aplicável.
- Contratos e adaptadores são neutros e orientados à substituição, sem dependência proprietária direta nos módulos.
- Cada integração futura tem critérios de aceite, segurança, evidências e caminho de rollback documentados.
- Divergências não resolvidas são registradas como pendências, não ocultadas por uma declaração genérica de conclusão.
- Cada gravação documental é seguida de readback. Readback verifica presença textual, não prova execução técnica.
### 4. Limites de autorização

A aprovação das Fases 0–4 é exclusivamente documental. Permanecem NÃO AUTORIZADOS sem decisão específica posterior: instalação, configuração, criação de repositórios ou credenciais, provisionamento de laboratório, grants, conexão de serviços, ativação de adaptadores, execução de agentes, testes técnicos, homologação, gastos, publicação, deployment e uso de dados reais.

### 5. Próxima sequência documental

1. Continuar o fechamento da F0, priorizando divergência AIOX, snapshot imutável Team OS, proveniência/licenças e matriz de compatibilidade.
1. Em seguida, fechar as lacunas formais da F1: seleção por Run, RACI/ownership e matriz dos 14 módulos × ferramentas × 17 famílias AIO-IF.
1. Elaborar F2 em blocos de contratos, identidade/autorização, execução/estados, resultados/evidências, custos/auditoria e segurança.
1. Elaborar F3 por adaptador, usando os contratos F2 como referência obrigatória.
1. Elaborar F4 por requisitos de isolamento, segurança, recuperação e gates de entrada/saída.
**Responsável pela decisão e aprovação:** CEO. Responsáveis de execução documental por artefato: A DEFINIR, sem atribuição fictícia.

**Estado em 2026-11-24:** escopos F0–F4 APROVADOS para documentação; este plano mestre PROPOSTO como estrutura de execução documental; IMPLEMENTED e VERIFIED somente após registro e readback; TESTED não realizado; SYNCED não realizado. Nenhuma implementação técnica autorizada.

## O1-H.9 — Aprovação documental da Fase 5: Piloto Contratado — 2026-11-24

**Autoridade:** CEO.
**Decisão:** APROVADO — exclusivamente o escopo de documentação e planejamento da Fase 5.
**Denominação registrada:** “Piloto Contratado”, conforme apresentada pelo CEO.
**Limite:** esta aprovação não autoriza iniciar o piloto, contratar serviços, assumir compromissos financeiros, provisionar ambientes, instalar/configurar ferramentas, ativar integrações, conceder permissões, executar agentes ou realizar testes técnicos.

### Objetivo da Fase 5

Documentar um piloto ponta a ponta com um produto interno de pequeno escopo, para que, em etapa posterior e mediante autorização específica, seja possível avaliar empiricamente se os componentes selecionados funcionam em conjunto e se a operação pode ser conduzida com controle, rastreabilidade e evidências.

### Escopo a especificar documentalmente

O plano do piloto deverá cobrir o ciclo operacional completo:

1. Recebimento e registro da demanda.
1. Análise, delimitação e planejamento do trabalho.
1. Seleção, criação lógica e atribuição de agentes, com papéis e permissões definidos.
1. Decomposição em Tasks e Runs, dependências e coordenação.
1. Execução pelos componentes selecionados, com autoridade de dispatch única por Run.
1. Comunicação e transferência de contexto entre agentes, incluindo correlação e registro de mensagens/eventos relevantes.
1. Medição e atribuição de custos por componente, agente, Task e Run, com limites e critérios de interrupção a definir.
1. Controle de qualidade e verificação independente por evidências.
1. Tratamento de falhas: detecção, classificação, contenção, retry/recuperação quando autorizados, escalonamento e registro de causa/impacto.
1. Captura de logs, eventos, estados, artefatos, proveniência e evidências.
1. Avaliação do resultado e aceite do produto/owner, preservando decisões reservadas ao CEO.
1. Relatório final com resultados, limitações, custos, falhas, evidências e recomendação fundamentada sobre os componentes.
### Entregáveis documentais

- Critérios de seleção do produto interno piloto e justificativa de escopo reduzido.
- Termo de abertura/mandato do piloto, com objetivo, owner, limites, critérios de sucesso e decisões reservadas.
- Arquitetura e composição proposta dos componentes, com um único dispatcher por Run.
- Plano operacional ponta a ponta e matriz de responsabilidades.
- Plano de Tasks/Runs, atribuições de agentes e protocolo de comunicação.
- Plano de observabilidade, qualidade, custos e limites de consumo.
- Plano de falhas, interrupção segura, recuperação e rollback.
- Matriz de evidências e critérios objetivos de aceite técnico e de produto.
- Plano de avaliação e relatório final modelo, incluindo limitações e questões não comprovadas.
- Lista de autorizações específicas necessárias antes de qualquer execução.
### Dependências

A Fase 5 depende da conclusão e reconciliação documental das Fases 0–4:

- F0: baseline técnica, versões, licenças, proveniência e dependências.
- F1: arquitetura, ownership, seleção de motor por Run e reconciliação dos 14 módulos/17 famílias AIO-IF.
- F2: contratos comuns, identidade, autorização, estados, evidências, custos e segurança.
- F3: especificações dos adaptadores e interfaces.
- F4: requisitos do laboratório isolado, segurança, backup e rollback.
Se alguma dependência não estiver concluída, o plano deverá marcar o item como pendente/bloqueado e não presumir compatibilidade.

### Critérios de sucesso a definir no plano

O piloto deverá possuir critérios mensuráveis para: conclusão do fluxo ponta a ponta; correlação correta entre demanda, mandato, agentes, Tasks e Runs; comunicação rastreável; custos atribuídos e dentro dos limites aprovados; qualidade e aceite do resultado; falhas detectadas e tratadas conforme procedimento; evidências suficientes para reproduzir e auditar o ocorrido; e confirmação técnica das integrações efetivamente exercitadas. Os valores-limite e metas permanecem A DEFINIR, sem inventar orçamento, prazo ou produto piloto.

### Gate de execução posterior

Ao concluir a documentação, deverá ser submetida ao CEO uma decisão separada para autorizar ou não o piloto real. Essa decisão futura deverá identificar produto, ambiente, componentes/versões, escopo, dados, credenciais, custos máximos, responsáveis, duração, efeitos permitidos, critérios de parada, rollback e evidências exigidas. A aprovação documental atual não substitui esse gate.

### Estados

- Aprovação CEO do escopo documental da Fase 5: **APROVADO**.
- Planejamento e especificação detalhada: **A EXECUTAR**.
- Implementação/preparação técnica do piloto: **NÃO AUTORIZADA**.
- Execução do piloto e testes ponta a ponta: **NÃO AUTORIZADOS / NÃO REALIZADOS**.
- Contratação, gastos ou compromissos financeiros: **NÃO AUTORIZADOS**.
- Readback deste registro: a confirmar após gravação.
- TESTED e SYNCED: **NÃO REALIZADOS**.
**Próximo passo documental:** após consolidar as pendências das Fases 0–4, elaborar o plano detalhado da Fase 5 e submetê-lo à revisão do CEO antes de qualquer pedido de autorização para execução.

## O1-H.10 — Aprovação documental da Fase 6: Homologação — 2026-11-24

**Autoridade:** CEO.
**Decisão:** APROVADO — exclusivamente o escopo de documentação e planejamento da Fase 6.
**Objetivo:** definir o processo de homologação progressiva da infraestrutura interna AIO Digital Office, com validação por etapas, evidências e critérios objetivos.

### Escopo aprovado para documentação

1. **Incorporação gradual:** definir ondas e gates para incorporar componentes e capacidades à infraestrutura interna, sem ativação automática.
1. **Homologação de compatibilidades:** homologar cada compatibilidade/adaptador individualmente, com escopo, versões, pré-condições, critérios de aceite, evidências, limitações e responsável definidos.
1. **Expansão para projetos próprios:** estabelecer critérios para selecionar e incorporar projetos e produtos internos após as compatibilidades relevantes terem sido homologadas.
1. **Medição de desempenho e custo:** especificar métricas, método de coleta, atribuição por componente/Run/projeto, limites, tolerâncias e relatórios. Valores e metas permanecem A DEFINIR até decisão documentada.
1. **Validação de substituição de ferramentas:** documentar como avaliar substituição, equivalência funcional, compatibilidade contratual, migração/exportação, mapeamento de IDs e estados, continuidade, segurança, licença/proveniência, custos, rollback e aceite.
1. **Procedimentos operacionais:** documentar SOPs, runbooks, responsabilidades, rotinas de operação, monitoramento, tratamento de incidentes/falhas, escalonamento, recuperação, encerramento e manutenção dos registros.
### Entregáveis documentais

- Plano de homologação por ondas e gates.
- Matriz de compatibilidades e status de homologação, com evidências por combinação de componentes/versões.
- Critérios de entrada, saída, aceite, reprovação, suspensão e reavaliação.
- Plano de expansão progressiva para projetos próprios.
- Catálogo de métricas de desempenho, qualidade, disponibilidade operacional e custo, com metodologia de medição.
- Protocolo de avaliação e substituição de ferramentas, incluindo rollback e preservação de contratos neutros AIO.
- Conjunto de SOPs/runbooks e matriz de responsabilidades.
- Registro de limitações, exceções, riscos residuais, dependências e decisões pendentes.
- Relatório de homologação por etapa e modelo de decisão para avanço à etapa seguinte.
### Dependências e sequência

A Fase 6 sucede a Fase 5 e depende de evidências suficientes do piloto controlado e da reconciliação das Fases 0–4. A aprovação documental desta fase permite especificar o método de homologação; não declara que qualquer compatibilidade já foi homologada.

Sequência de referência:

- F0–F4: baseline, arquitetura, contratos/segurança, projeto de integração e laboratório isolado.
- F5: piloto controlado e comprovação ponta a ponta, somente após autorização específica para execução.
- F6: homologação progressiva de compatibilidades, expansão interna, medição, validação de substituição e consolidação de procedimentos.
A homologação deverá ser individualizada por compatibilidade e versão. O êxito de uma combinação não comprova automaticamente outras combinações, versões, módulos, projetos ou ambientes.

### Gates e critérios de homologação

Cada etapa deverá exigir, no mínimo:

- escopo e combinação de componentes/versões identificados;
- pré-requisitos, contratos, permissões e limites definidos;
- critérios mensuráveis de funcionamento, qualidade, segurança, custo e continuidade;
- evidências rastreáveis e reproduzíveis;
- falhas, limitações e riscos residuais documentados;
- plano de interrupção, recuperação e rollback;
- decisão explícita de aceite antes de avançar para a próxima onda.
A substituição de ferramenta deverá preservar a autoridade institucional do AIO Hub, os contratos neutros AIO, os registros, os IDs lógicos, a proveniência e a continuidade dos projetos. Nenhuma ferramenta operacional assume autoridade institucional por ser homologada.

### Limites de autorização

A aprovação atual cobre apenas documentação e planejamento. Não autoriza:

- homologar tecnicamente, executar testes ou declarar compatibilidades aprovadas;
- instalar, configurar, ativar ou integrar ferramentas;
- expandir a operação para projetos reais;
- substituir componentes em uso;
- contratar serviços, gastar recursos ou assumir compromissos;
- conceder credenciais, permissões ou grants;
- publicar, implantar ou produzir efeitos externos.
Cada etapa prática futura deverá ser submetida a autorização específica do CEO, com escopo, ambiente, componentes/versões, orçamento/limites, responsáveis, critérios de parada e evidências definidos.

### Estados

- Aprovação CEO do escopo documental da Fase 6: **APROVADO**.
- Plano detalhado de homologação e SOPs: **A EXECUTAR**.
- Homologações técnicas: **NÃO REALIZADAS / NÃO AUTORIZADAS**.
- Expansão para projetos próprios: **NÃO AUTORIZADA**.
- Substituição efetiva de ferramentas: **NÃO AUTORIZADA**.
- Desempenho e custos medidos em homologação: **NÃO REALIZADOS**.
- TESTED e SYNCED: **NÃO REALIZADOS**.
**Próximo passo documental:** elaborar a matriz de homologação por compatibilidade, definir os gates e estruturar o conjunto de SOPs, mantendo a execução técnica condicionada a autorização posterior.

## O1-H.11 — Aprovação documental da Fase 7: Prontidão para Clientes — 2026-11-24

**Autoridade:** CEO.
**Decisão:** APROVADO — exclusivamente o escopo de documentação e planejamento da Fase 7.
**Objetivo:** preparar os requisitos organizacionais, técnicos, operacionais, jurídicos e de privacidade necessários para que o AIO Digital Office possa, futuramente, prestar serviços e administrar operações de terceiros com controles adequados.

### Princípio e justificativa da sequência

A capacidade de executar um projeto interno, mesmo que venha a ser comprovada no piloto e na homologação, **não demonstra por si só prontidão para administrar dados, operações, credenciais, interesses e responsabilidades de clientes**. A operação para terceiros introduz obrigações, riscos, limites de acesso, segregação, suporte e responsabilidades que precisam ser avaliados separadamente.

A Fase 7 sucede a homologação da Fase 6. A capacidade de atender clientes somente poderá ser considerada disponível após evidências de homologação pertinentes, conclusão dos requisitos desta fase e aprovação específica do CEO. A aprovação documental da Fase 7 não representa autorização para iniciar atendimento comercial ou operacional a terceiros.

### Escopo aprovado para documentação

1. **Preparação da operação comercial de terceiros:** documentar modelo de atendimento, escopo de serviços, qualificação e onboarding de clientes, limites de atuação, responsabilidades e critérios para aceitar, suspender ou encerrar um atendimento.
1. **Isolamento por cliente:** especificar segregação de dados, projetos, ambientes, agentes, credenciais, artefatos, logs, custos e permissões; prevenir acesso ou uso cruzado não autorizado.
1. **Proteção e governança de dados:** documentar classificação, finalidade, minimização, acesso, retenção, descarte autorizado, exportação, confidencialidade, tratamento de dados pessoais e gestão de solicitações dos titulares, conforme aplicável.
1. **Controles de responsabilidade:** definir owners, matriz de responsabilidades, limites de autoridade, aprovações, obrigações, critérios de aceite, escalonamento e registro de decisões por cliente.
1. **Auditoria e rastreabilidade:** especificar trilhas de auditoria, proveniência, correlação entre cliente, contrato/mandato, projeto, agentes, Tasks, Runs, alterações, custos e entregáveis, com integridade e retenção definidas.
1. **Gestão de credenciais e acessos:** documentar emissão, custódia, uso mínimo necessário, segregação, rotação, expiração, revogação, resposta a exposição e proibição de compartilhamento indevido. A documentação não autoriza criar ou conceder credenciais.
1. **Recuperação e continuidade:** estabelecer requisitos de backup, restauração, continuidade, recuperação de falhas, contingência, comunicação, RTO/RPO quando aplicáveis e critérios de encerramento seguro.
1. **Custos por cliente:** definir modelo de atribuição e apuração de custos por cliente, projeto, componente, agente, Task e Run; limites, alertas, transparência, reconciliação e tratamento de excedentes. Valores e políticas comerciais permanecem A DEFINIR.
1. **Suporte e incidentes:** documentar canais e níveis de suporte, classificação, prioridade, registro, resposta, escalonamento, comunicação ao cliente, contenção, recuperação, análise posterior e lições aprendidas.
1. **Revisão jurídica e privacidade:** preparar os temas e documentos para avaliação por profissionais jurídicos/privacidade competentes, incluindo contratos, escopo e limites do serviço, confidencialidade, propriedade intelectual, proteção de dados, papéis das partes, suboperadores/fornecedores, transferências internacionais quando aplicáveis, retenção, responsabilidade, incidentes e encerramento. A documentação interna não substitui parecer jurídico nem validação regulatória.
### Entregáveis documentais

- Modelo operacional e comercial para serviços a terceiros, com catálogo/limites de serviços e processo de onboarding/offboarding.
- Modelo de isolamento por cliente e matriz de segregação de dados, ambientes, identidades, agentes, credenciais e artefatos.
- Política de dados, privacidade, confidencialidade, retenção e tratamento de solicitações.
- Matriz de responsabilidades, autoridade, aprovações e aceite por cliente.
- Modelo de auditoria, rastreabilidade, proveniência e retenção de evidências.
- Procedimento de gestão de credenciais e ciclo de vida de acessos.
- Plano de continuidade, backup, recuperação e encerramento seguro.
- Modelo de custos e relatórios por cliente, com limites e reconciliação.
- SOPs de suporte, incidentes, comunicação e escalonamento.
- Pacote de questões e minutas para revisão jurídica e de privacidade por profissionais competentes.
- Matriz de prontidão para clientes, com requisitos, evidências, responsáveis, pendências e gates de aprovação.
- Relatório de prontidão por serviço/cliente e modelo de decisão de liberação.
### Dependências e gates

A Fase 7 depende:

- da conclusão documental e, quando autorizadas, das evidências práticas das Fases 0–5;
- da homologação progressiva pertinente da Fase 6;
- da definição do serviço, do tipo de cliente, dos dados e dos ambientes abrangidos;
- da revisão jurídica e de privacidade aplicável;
- de critérios de aceite e evidências de segregação, segurança, suporte, continuidade, custos e responsabilidade.
A prontidão não será declarada em bloco apenas porque um projeto interno funcionou. Deverá ser avaliada por serviço, escopo, ambiente e perfil de cliente. Requisitos não demonstrados deverão permanecer pendentes ou bloqueados.

### Limites de autorização

A aprovação atual cobre apenas documentação e planejamento. Não autoriza:

- oferecer, vender, contratar ou iniciar serviços para terceiros;
- receber, importar, processar ou armazenar dados reais de clientes;
- criar ambientes ou tenants, separar infraestrutura em produção ou conceder acessos;
- emitir, armazenar, compartilhar ou revogar credenciais reais;
- executar auditorias técnicas, testes de isolamento, continuidade ou incidentes;
- contratar assessoria, serviços, ferramentas ou assumir gastos;
- aprovar contratos, termos, políticas externas ou compromissos jurídicos;
- publicar declarações de conformidade, certificação ou prontidão;
- realizar deploys, integrações ou mudanças em produção.
Cada atividade prática e cada eventual liberação comercial/operacional dependerá de autorização específica do CEO, após análise das evidências e das revisões competentes. A revisão jurídica deverá ser realizada por profissional habilitado quando necessária; não presumir que a documentação produzida internamente seja aconselhamento ou validação jurídica.

### Estados

- Aprovação CEO do escopo documental da Fase 7: **APROVADO**.
- Plano detalhado de prontidão e pacote documental: **A EXECUTAR**.
- Homologação da infraestrutura para clientes: **NÃO DECLARADA**.
- Atendimento comercial ou operacional a terceiros: **NÃO AUTORIZADO**.
- Uso de dados reais de clientes: **NÃO AUTORIZADO**.
- Revisão jurídica/privacidade externa: **PENDENTE / A DEFINIR**.
- Testes técnicos de isolamento, credenciais, continuidade e incidentes: **NÃO REALIZADOS / NÃO AUTORIZADOS**.
- TESTED e SYNCED: **NÃO REALIZADOS**.
**Próximo passo documental:** elaborar a matriz de prontidão para clientes, vinculando cada requisito a evidência objetiva, responsável, dependências, critério de aceite e gate de aprovação, sem iniciar atendimento a terceiros.

## F0–F4 — Continuidade documental executada, baseline e composição técnica — 2026-11-29

**Origem:** autorização do CEO nesta sessão para avançar continuamente nas pendências da frente Arquitetura e Engenharia do Ecossistema. **Modo:** documental, read-only/evidence-first. **Data de corte:** 2026-11-29.

### 1. Escopo, precedência e limites

Este adendo executa a reconciliação documental das Fases F0–F4, sem substituir decisões, contratos ou registros especializados.

- AIO Hub permanece autoridade institucional transversal; não é dispatcher operacional.
- Paperclip permanece selecionado como control plane/dispatcher operacional, com uma única autoridade de dispatch efetiva por Run.
- AIOX Core permanece framework de engenharia e método de agentes/workflows.
- Team OS permanece camada complementar de equipes especializadas, Agent Teams e Skills no runtime Claude Code. A dependência nativa em Claude Code Agent Teams foi aceita pelo CEO em DEC-CEO-F0-002; não é motivo automático de rejeição.
- Orca Dev permanece IDE/ADE e ambiente de engenharia/workspaces/worktrees.
- Herdr permanece runtime de sessões/terminais/processos; não é dispatcher.
- NOA mantém registry, organização e governança do ciclo de vida dos agentes; não cria grants por nome, prompt, squad ou frontmatter.
- ANOA permanece capacidade transversal de observabilidade/avaliação/assurance; não substitui Audit Ledger nem fontes primárias.
**Limites:** nenhum repositório foi alterado; nenhum componente foi instalado/configurado/ativado; nenhuma integração, credencial, grant, execução de agente, teste dinâmico, CI, gasto, contratação, deploy ou efeito externo foi realizado. Neon permanece excluído. Os resultados abaixo são evidência documental, não homologação.

### 2. F0 — Baseline técnica reconciliada

**Reconciliação AIOX — BASE-02:** a divergência foi explicada documentalmente. O release v5.4.1 foi publicado no npm, mas o artefato/tag de origem contém package.json 5.4.0 devido a uma atualização local de versão que não persistiu em main. O commit 4ef6530 documenta a sincronização posterior de package.json, manifests e lockfile para 5.4.1. Estado: **DOCUMENTALMENTE RESOLVIDO PARA IDENTIFICAÇÃO DA REFERÊNCIA**, mantendo a divergência da tag registrada. Isso não congela uma versão para instalação.

**Segurança AIOX — BASE-01:** docs/security.md lista somente 2.1.x como suportada e versões inferiores como não suportadas; não declara suporte para 5.4.1. Não inferir que 5.4.1 está coberta. Estado: **OPEN / BLOQUEADOR PARA HOMOLOGAÇÃO**, até declaração oficial do mantenedor ou política atualizada.

**Team OS — BASE-04/05:** commit e manifesto agora estão fixados por SHA, mas o commit é unsigned; a origem GitHub é rastreável, não há verificação criptográfica de assinatura. O Third-Party Notices identifica pelo menos seis Skills sem licença upstream localizada: startup-financial-modeling, ai-ml-data-science, ai-ml-timeseries, data-analytics-engineering, data-lake-platform e data-sql-optimization. deep-research declara MIT no README de origem, mas o repositório upstream não tem arquivo LICENSE; presentation-design declara MIT e autor, mas não registra URL de origem. **Não redistribuir os seis itens sem licença localizada** até regularização. BASE-04 fica PARCIAL; BASE-05 fica PARCIAL/OPEN para auditoria individual e documentação de origem.

**Licenças e dependências:** MIT do pack não substitui licenças de componentes importados. AIOX MIT não concede direitos sobre marcas BMad. Paperclip/Orca MIT e Herdr Apache-2.0 devem ser acompanhados das obrigações das respectivas dependências. Não foi gerado SBOM completo nem auditado todo o grafo transitivo nesta rodada.

**Custos/entitlements:** NÃO MEDIDOS. Open source não significa custo operacional zero; AIOX Pro, Claude Code/modelos, infraestrutura e serviços auxiliares podem ter condições/limites próprios. Nenhum plano pago ou gasto foi autorizado.

**Fontes primárias:**

- AIOX main commit · release v5.4.1 · npm @aiox-squads/core · Security Policy · LICENSE
- Team OS pinned commit · VERSION · pack-manifest · Third-Party Notices
- Paperclip release · Orca release · Herdr release
### 3. F1 — Matriz de composição, responsabilidades e fronteiras

**Regras de composição:**

1. Um único dispatcher efetivo por Run: Paperclip quando selecionado. Dispatch interno de AIOX/Team OS fica restrito a subworkflows delegados e não cria uma segunda autoridade de Run.
1. Team OS é complemento especializado do AIOX, não substituto nem concorrente global. AIOX fornece estrutura/método de engenharia; Team OS fornece equipes especializadas e Agent Teams no Claude Code.
1. A dependência Team OS → Claude Code Agent Teams foi aceita pelo CEO em DEC-CEO-F0-002. O desenho de invocação/lifecycle dentro de uma Run Paperclip permanece por especificar e comprovar.
1. Orca e Herdr têm sobreposição parcial em terminais/sessões. Não controlar o mesmo processo por duas autoridades sem contrato explícito; usar Herdr apenas quando sua capacidade específica for necessária e não estiver coberta adequadamente pelo ambiente escolhido.
1. Team OS Smart Memory não se torna SoR AIO. Rotinas de compactação/arquivamento/movimentação só podem atuar em cópias operacionais isoladas; memória institucional AIO mantém append-only, proveniência e histórico. Não propagar automaticamente conteúdo para projetos AIO.
1. Skills/hooks/checkpoints de frameworks são controles locais, não substitutos de policy enforcement, grants, aprovação CEO ou QA independente AIO.
### 4. Matriz de compatibilidade documental por par

A classificação NÃO TESTADO/NÃO VERIFICADO não significa incompatibilidade. Nenhuma compatibilidade foi homologada tecnicamente.

### 5. F2 — Contratos comuns: modelo documental candidato

Os 40 contratos locais D03–D10 e o crosswalk CT-01..CT-10 / AIO-IF-01..17 já foram decompostos. AIO-IF-SPEC-001, AIO-IF-RECON-001 e AIO-TECH-CONTRACT-001 permanecem DRAFT / NOT RATIFIED conforme suas fontes. Este adendo não congela schemas nem ratifica contratos.

**Envelope de trabalho (TaskEnvelope) — campos mínimos candidatos:**

- task_id, run_id, attempt_id, parent_task_id e correlation_id;
- project_id / workspace_id e tenant_id somente quando designados por fonte autorizada;
- origin, objective, context_refs, scope, priority e deadline quando definidos;
- constraints, permitted_capabilities, policy_ref e approval_ref;
- assigned_engine_binding, expected_outputs e acceptance_criteria;
- status, timestamps, error_class e provenance_refs.
**Vínculo de execução (EngineBinding) — modelo candidato por Run:**

- run_id e seleção explícita de um único dispatcher;
- framework/equipe especializada, ADE/workspace e session manager opcionais e distintos;
- produto, versão, release/tag, commit SHA, provider/adapter e modo de execução;
- capabilities requeridas, limites, restrições, origem da decisão e referência de aprovação;
- IDs de correlação e política de falha/recuperação.
**Evidência de execução (ExecutionEvidence) — campos mínimos candidatos:**

- evidence_id, task_id, run_id, attempt_id, actor/agent_instance_id quando emitido;
- ferramenta/versão/commit, ambiente, workspace/worktree e scope;
- artefatos, hashes quando disponíveis, logs redigidos, timestamps e source refs;
- critérios avaliados, resultado, defeitos, exceções, reviewer e aceite;
- readback do destino somente quando houver destino autorizado e fonte de leitura definida.
**Regras fail-closed:** sem identidade/mandato/policy/approval necessários, não executar; OUTCOME_UNKNOWN não autoriza retry cego; ausência de resposta não prova ausência de efeito; sem DestinationContract e readback autoritativo, nenhum efeito externo; agentes não aprovam suas próprias exceções; telemetria não substitui Audit Ledger.

### 6. F3 — Projeto de integração documental

Cada adapter futuro deve ser isolado por capability/provider, versionado, idempotente quando produzir efeito, normalizar erros, preservar correlation/provenance, definir timeout e readback, e permitir substituição sem alterar contratos institucionais. Não há integração implícita entre ferramentas.

### 7. F4 — Especificação do laboratório isolado (não construído)

**Objetivo futuro:** provar contratos e compatibilidade sem tocar em projetos, dados ou destinos reais.

- ambiente descartável local, separado de desenvolvimento/produção;
- repositórios e workspaces de teste descartáveis, dados sintéticos e identidades de teste;
- sem credenciais reais, clientes, destinos externos, integrações ativas, dados pessoais ou serviços pagos;
- sem rede externa por padrão; exceções futuras exigem escopo e autorização específicos;
- sem Neon; sem Dropbox/Box como destino de efeito neste laboratório;
- snapshots antes/depois, artefatos e logs redigidos, evidência append-only e rollback/recriação do ambiente;
- um dispatcher por Run, limites de recursos e interrupção manual imediata;
- nenhum teste será executado até autorização técnica específica.
**Casos de prova futuros:** ciclo Task/Run/Attempt; dispatch único; isolamento de worktree; Team OS Agent Teams no runtime Paperclip; reconexão e perda de sessão Herdr; concorrência e cancelamento; timeout e OUTCOME_UNKNOWN; idempotência/fencing; readback; memória append-only; redaction; isolamento de projeto/tenant; audit trail; recuperação/restore; limites de custo; rollback. Cada teste exige versão, commit, ambiente, fixture, resultado esperado, evidência e aprovador.

### 8. Reclassificação dos 14 gaps — estado documental versus gate técnico

### 9. Estado das Fases F0–F4 e próximos bloqueios

- **F0 — Baseline técnica:** PARCIALMENTE DOCUMENTADA. BASE-02 resolvido documentalmente para identificação de AIOX 5.4.1. BASE-01 permanece OPEN; Team OS 2.8.0 fixado por commit unsigned, sem release 2.8.0 localizada; licenças de terceiros incompletas; SBOM e TCO não concluídos.
- **F1 — Arquitetura/responsabilidades:** DIREÇÃO E FRONTEIRAS DOCUMENTADAS; matriz completa M01–M14 × ferramentas × AIO-IF e nomeações continuam pendentes, sem inferir owners.
- **F2 — Contratos/segurança:** DECOMPOSIÇÃO DOCUMENTAL AVANÇADA; ratificação, schemas, identity/enforcement e DestinationContracts permanecem não ratificados/ausentes.
- **F3 — Projeto de integração:** FRONTEIRAS E ADAPTER MAP DOCUMENTADOS; especificações executáveis e compatibilidade real não demonstradas.
- **F4 — Laboratório isolado:** ESPECIFICADO DOCUMENTALMENTE; não criado, provisionado ou executado.
**Precedência de gates:** para o escopo atual, AUD9-01/02 ficam CLOSED WITH CONDITION somente em MANUAL_ONLY / ZERO DESTINATIONS. Para qualquer automação, destino real ou operação com efeito, ambos permanecem OPEN/P0 conforme AIO-REC-MATRIX-001, adendo de 29/11. Nenhum G01–G12 é fechado por este adendo.

### 10. Critério de continuidade autônoma

Próximas ações documentais já determinadas, sem nova confirmação intermediária:

1. aprofundar a auditoria de proveniência/licenças dos seis itens Team OS bloqueados, buscando upstream quando a origem puder ser identificada; sem redistribuir ou alterar o pack;
1. concluir SBOM/dependency map documental a partir dos manifests/lockfiles disponíveis e registrar arquivos ausentes;
1. decompor a matriz M01–M14 × ferramentas × AIO-IF por capacidades existentes, sem criar módulos, owners ou IDs de agente;
1. especificar adapter contracts e conformance matrix para os pares classificados, mantendo DRAFT;
1. detalhar o laboratório isolado e os critérios de aceite/rollback, sem provisionar ou executar;
1. reconciliar os resultados com INV-001 e AIO-REC-MATRIX-001 por adendos append-only.
**Estados desta atualização:** APPROVED — continuidade documental conforme autorização do CEO; DOCUMENTED — baseline, matriz de fronteiras, compatibilidade, contratos candidatos, integração e laboratório especificados; IMPLEMENTED — somente documentação após gravação; TESTED — nenhum teste técnico executado; VERIFIED — depende do readback; SYNCED — não realizado.

## BASE-05 — Investigação adicional de proveniência/licenças do Team OS — 2026-11-29

**Método:** leitura read-only do histórico Git, README, Third-Party Notices e arquivos upstream identificáveis. Nenhum arquivo do Team OS foi alterado e nenhum conteúdo foi redistribuído.

### 1. Itens com origem recuperada

### 2. Itens ainda sem origem/licença suficiente

As cinco Skills abaixo foram convertidas de symlinks para diretórios reais no commit Team OS 65743d28b3e775abdaaf26aaf0dcae1c7fff7193. O diff mostra que os symlinks apontavam para ../../.agents/skills/<skill>, mas o caminho .agents/skills não está presente no repositório público no parent consultado. O conteúdo atual e seus arquivos data/sources.json foram encontrados, porém não demonstram a origem nem a licença do material-base.

- ai-ml-data-science
- ai-ml-timeseries
- data-analytics-engineering
- data-lake-platform
- data-sql-optimization
**Disposição:** manter bloqueio de redistribuição/propagação dessas cinco Skills até que o mantenedor forneça upstream, titular e licença verificáveis. Os arquivos data/sources.json são referências bibliográficas de conteúdo, não prova de licença/autoria da Skill.

### 3. Caso separado — deep-research

Origem identificada: 199-biotechnologies/claude-deep-research-skill. O README upstream declara “MIT - modify as needed”, mas o repositório não expõe arquivo LICENSE e a metadata GitHub não informa SPDX. O histórico Team OS mostra adaptação local e posterior reescrita/ajuste de método. Classificação: **MIT declarado no README, licença formal incompleta**; manter em revisão jurídica e não presumir que o texto do README substitui todas as obrigações de licença.

### 4. Correção necessária no Third-Party Notices (proposta, não aplicada)

- Adicionar URL e referência upstream de wshobson/agents para startup-financial-modeling, com atribuição MIT.
- Adicionar URL de jwynia/agent-skills para presentation-design e registrar que MIT aparece no frontmatter da Skill upstream, sem LICENSE raiz localizada.
- Manter os cinco itens data/ML com origem/licença não confirmadas e bloqueio de redistribuição.
- Manter deep-research separado como licença declarada em README, sem LICENSE formal localizado.
A correção acima é uma proposta documental. Não houve commit, branch, PR ou edição no GitHub.

### 5. Estado atualizado de BASE-05

- **Parcialmente resolvido:** duas origens foram recuperadas e suas declarações/licenças documentadas.
- **OPEN:** cinco Skills data/ML sem origem/licença verificável.
- **OPEN / revisão jurídica:** deep-research, declaração MIT sem arquivo LICENSE.
- **OPEN / ação do mantenedor:** atualizar Third-Party Notices no repositório para refletir as duas origens recuperadas e preservar os itens bloqueados.
**Critério de conclusão:** cada item importado precisa ter origem/commit, titular, licença aplicável, alterações/adaptações e obrigações de atribuição registradas. Até isso ocorrer, os itens sem evidência suficiente não devem ser propagados ou redistribuídos.

**Estados:** DOCUMENTED — investigação e classificação; IMPLEMENTED — somente este registro; TESTED — não aplicável; VERIFIED — readback pendente; SYNCED — não realizado.

## Correção de precedência — OpenBot First e estado de adoção EEE — 2026-11-29

**Fonte de precedência:** Untitled, incluindo a decisão CEO “OpenBot First” e a clarificação de que AIOX/Paperclip entram posteriormente quando houver necessidade comprovada.

A classificação desta página deve ser lida assim:

1. **OpenBot:** plataforma primária atual por decisão do CEO (27/11). O blueprint de setup foi aprovado, mas o setup não está IMPLEMENTED/TESTED/VERIFIED; não declarar runtime ou dispatcher ativo sem evidência.
1. **AIOX Core:** framework de engenharia mantido na arquitetura-alvo e previamente selecionado; introdução posterior quando houver gap demonstrado de padronização/qualidade que OpenBot não feche. Preferir capacidades gratuitas; recursos Pro e custos exigem autorização específica.
1. **Paperclip:** selecionado como futuro control/run layer (decisão de 24/11), mas sua introdução é posterior e condicionada à necessidade operacional. Não está instalado/configurado. A regra “um dispatcher por Run” é invariante da arquitetura-alvo; não significa que Paperclip esteja despachando Runs atualmente.
1. **Team OS:** camada complementar aprovada como direção de aproveitamento, não substitui OpenBot/AIOX/Paperclip/NOA. Sua dependência nativa de Claude Code Agent Teams foi aceita; integração com OpenBot ou Paperclip permanece não demonstrada.
1. **Orca Dev:** ADE/workspaces/worktrees como recurso de engenharia futuro; não presumir instalação ou integração.
1. **Herdr:** gestão de sessões/terminais/processos como recurso complementar futuro; não presumir instalação ou integração.
**Correção da linguagem anterior:** onde o adendo F0–F4 descreve Paperclip como “dispatcher único por Run”, leia-se “dispatcher operacional-alvo quando Paperclip for introduzido e selecionado para a Run”. No estágio OpenBot First, não há prova documental de Paperclip ativo nem de um dispatcher operacional homologado. AIO Hub continua fora da cadeia de dispatch.

### EEE × M01–M14 × AIO-IF — crosswalk funcional documental

Fonte de mapeamento: seção 5 de AIO-IF-SPEC-001 — Global Module Interface Contracts AIO-IF-01–17 — v0.1 Draft. AIO-IF continua DRAFT/NOT RATIFIED; P/C indica participação funcional proposta, não permissão nem owner nomeado.

**Leitura transversal:** EEE é capacidade de seleção/uso de motores e frameworks, não um novo módulo M15. M08 cataloga; M03 governa agentes por meio de NOA; M06 define segurança; M11 define lifecycle/qualidade; AIO Hub mantém autoridade institucional; OpenBot First governa a sequência de adoção.

**Estados:** DOCUMENTED — correção de precedência e crosswalk funcional; IMPLEMENTED — somente documentação; TESTED — não executado; VERIFIED — readback pendente; SYNCED — não realizado.

## F0 — Inventário estático de manifests, lockfiles e artefatos de segurança — 2026-11-29

**Escopo:** leitura read-only de árvores Git, manifests, lockfiles e nomes de documentos de segurança nos cinco componentes prioritários. Contagens são inventário estático, não SBOM completo, análise de CVEs ou validação de licenças transitivas.

**Interpretação:**

1. AIOX, Paperclip, Orca e Herdr têm lockfiles fixados no snapshot consultado; Team OS não tem um lockfile global que represente todas as dependências de suas Skills.
1. Paperclip e Orca são monorepos extensos; a contagem de manifests inclui adapters, plugins, exemplos, ferramentas e pacotes auxiliares, não apenas o caminho de execução selecionado para AIO.
1. Os lockfiles são evidência de resolução de versões, não prova de ausência de vulnerabilidades, licença compatível, suporte, segurança de runtime ou custo.
1. Os commits de release consultados de Paperclip, Orca e Herdr e o commit Team OS são unsigned; AIOX main 4ef6530 tem assinatura válida. A rastreabilidade por SHA permanece útil, mas não equivale a assinatura autenticada.
1. Nenhum npm audit, cargo audit, scanner de CVE, geração CycloneDX/SPDX, análise de transitive license ou build foi executado nesta rodada.
**Pendências F0/GF-13/GF-14 atualizadas:**

- AIOX: dependências diretas e lockfile quantificados; auditoria de licença/CVE transitiva e suporte 5.4.1 permanecem OPEN.
- Team OS: manifest do pack e requirements SEO identificados; falta SBOM por Skill, lockfile, origem/licença dos cinco itens data/ML e resolução do deep-research.
- Paperclip/Orca: manifests e lockfiles identificados; falta selecionar baseline exata de todos os adapters/pacotes que realmente seriam usados, revisar licenças transitivas e executar scanner autorizado.
- Herdr: lockfile quantificado; falta auditoria de crates vendor/transitivos e política de segurança/suporte.
- Todos: custos, entitlements, runtime, hardening, isolamento e compatibilidade permanecem não verificados.
**Critério para SBOM completo:** gerar inventário SPDX ou CycloneDX por versão/commit e artefato distribuível, com componente, versão, PURL, hash, licença declarada, origem, dependências diretas/transitivas, exceções e vulnerabilidades conhecidas; validar contra os manifests/lockfiles e preservar o relatório. Isso exige ferramenta/ambiente e execução técnica futura; não foi feito aqui.

**Estados:** DOCUMENTED — manifests/lockfiles e security files localizados e contados; IMPLEMENTED — somente documentação; TESTED — nenhum teste/scanner executado; VERIFIED — readback pendente; SYNCED — não realizado.

## F3–F4 — Adapter Contract Matrix e Plano de Conformance do Laboratório — v0.1 Draft — 2026-11-29

**Natureza:** proposta documental derivada dos contratos AIO-IF-01..17 e CT-01..10. Não cria APIs, schemas finais, SDKs, destinos, owners, grants, runtime ou integrações. Mantém OpenBot First como estratégia de adoção.

### 1. Invariantes para qualquer adapter EEE

1. O adapter traduz contrato neutro AIO para interface específica do provedor; nenhum módulo importa SDK, estados ou IDs proprietários diretamente.
1. O adapter não cria identidade, grant, tenant, SoR ou autoridade. Recebe referências emitidas por fontes autorizadas.
1. Uma única autoridade de scheduling/dispatch por Run; a seleção do dispatcher é explícita e vinculada à Run.
1. AIO Hub mantém autoridade institucional; M01 mantém catálogo/coordenação funcional; o runtime aplica policy/enforcement; o motor operacional coordena execução quando adotado.
1. Task/Run/Attempt/Invocation/Effect/Session/Workspace têm IDs distintos e correlation/causation refs.
1. SUCCEEDED do executor não equivale a aceite de negócio, QA, VERIFIED ou SYNCED.
1. OUTCOME_UNKNOWN, timeout ou perda de sessão não autoriza retry cego; readback e reconciliação são necessários.
1. Memória operacional de framework não substitui M02/ORB nem pode alterar fontes AIO append-only.
1. Telemetria não substitui Audit Ledger; evidência original permanece no SoR produtor.
1. Adapter desativado por padrão; sem contrato ratificado, identidade/policy, ambiente e autorização, permanecer read-only/manual.
### 2. Adapter candidates — responsabilidades e contrato mínimo

### 3. Estados e erros normalizados candidatos

- Estados de task: ACCEPTED, QUEUED, RUNNING, WAITING_APPROVAL, BLOCKED, PARTIAL, SUCCEEDED, FAILED, CANCELLED, TIMED_OUT, UNKNOWN.
- Estados de Run: PLANNED, ADMITTED, DISPATCHED, ACTIVE, PAUSED, ESCALATED, TERMINAL, RECONCILIATION_REQUIRED.
- Erros: IDENTITY_MISSING, POLICY_DENIED, APPROVAL_REQUIRED, CONTEXT_AMBIGUOUS, CAPABILITY_UNAVAILABLE, VERSION_INCOMPATIBLE, ADAPTER_UNAVAILABLE, WORKSPACE_CONFLICT, SESSION_LOST, BUDGET_EXCEEDED, OUTCOME_UNKNOWN, READBACK_INCOMPLETE, PROVENANCE_MISSING.
- Retry: criar Attempt novo e correlacionado somente quando a semântica da operação permitir; não repetir efeitos externos com outcome desconhecido.
- Cancelamento: cancelar a unidade delegada sem converter automaticamente a Run inteira em CANCELLED; registrar estado de cada attempt.
- Readback: confirmar artefato/estado na fonte autorizada; logs de console ou mensagem do agente não bastam para verificar efeito.
### 4. Conformance matrix — critérios futuros por adapter

### 5. F4 — Laboratório isolado: gates de entrada e saída

**Entrada obrigatória antes de executar qualquer prova:**

- autorização específica do CEO para o escopo de teste, ambiente, repositórios e ferramentas;
- baseline/commit/artefato fixado e suporte/licença delimitados;
- ambiente local descartável, sem dados reais, credenciais de produção ou destinos externos;
- identidade sintética, projeto de teste e fixtures versionadas;
- rede externa bloqueada por padrão; qualquer exceção exige aprovação específica;
- critérios de aceite, rollback/recriação, logs redigidos e armazenamento de evidências definidos;
- reviewer de QA/Security designado sem conflito; se inexistente, não declarar assurance independente.
**Saída obrigatória:** relatório por teste com ID, versão/commit, ambiente, fixture, resultado esperado/obtido, evidência, defeito, risco residual, rollback e decisão de gate. Nenhum PASS agregado pode ocultar caso não executado ou não verificável.

### 6. Plano de testes candidato — não executado

**Estado desta emissão:** F3 — matriz de adapters DOCUMENTED em nível candidato; F4 — plano de conformance DOCUMENTED, laboratório não construído. Nenhum teste, build, scanner, integração ou provisionamento foi executado. AIO-IF/CT continuam DRAFT/NOT RATIFIED; nenhum gate técnico foi fechado.

## Registro de fechamento residual — F0–F4 / BASE / GF-01..GF-14 — 2026-11-29

Este registro converte os achados já reconciliados em ações residuais rastreáveis. Não reabre entregas documentais já feitas nem declara fechamento técnico por inferência.

### 1. Baseline residual EEE

### 2. Registro de fechamento dos gaps GF

### 3. Sequência lógica de fechamento

1. **F0 residual:** BASE-01/03/04/05/06/08 e SBOM; BASE-02 não será refeito.
1. **Ownership e contratos:** GF-01 → GF-02 → GF-06, com decisões reservadas separadas.
1. **Segurança e evidência P0:** GF-04 + GF-05 antes de qualquer prova com efeito; GF-03 continua zero destino até decisão específica.
1. **Confiabilidade:** GF-07 + GF-08 + GF-09.
1. **Operação transversal:** GF-10 + GF-11 + GF-12 + GF-13.
1. **Assurance:** GF-14, após gates anteriores e designação independente.
**Responsáveis:** assistente — pesquisa, reconciliação e preparação documental; CEO — decisões e autorizações reservadas; owners, technical operators, custodians e independent reviewers — NÃO DESIGNADOS até decisão explícita. **Prazos:** não definidos.

**Critério de encerramento da frente:** todas as pendências classificadas como resolvidas com evidência ou explicitamente bloqueadas por decisão/owner/autoridade externa; contratos e arquitetura consistentes; gates técnicos aprovados por evidência independente; nenhuma execução ou sincronização presumida.

**Estado:** registro de ações residuais DOCUMENTED; nenhum GF técnico fechado por esta tabela; nenhuma implementação, teste, contratação, integração ou deploy executado.

## GF-01 — Crosswalk de responsabilidades por papéis institucionais — candidato documental — 2026-11-29

**Fonte de precedência:** Untitled. O Blueprint define papéis/capacidades e um mapeamento provisório dos 14 módulos; não comprova instâncias, nomeações, owners técnicos, grants ou runtime.

### 1. Papéis aplicáveis à frente EEE

### 2. Matriz candidata por pacote de trabalho

### 3. Aplicação ao mapeamento modular provisório

O Blueprint já relaciona, provisoriamente, M01 a AG-01/AG-ORCH/AG-04/AG-06; M03 a NOA/AG-06/AG-18/AG-15/AG-17; M04 a AG-02/AG-08/AG-12; M05 a AG-04/AG-12/AG-13/AG-14; M06 a AG-15/AG-16/AG-17; M08 a AG-06/AG-07/AG-13; M11 a AG-14/AG-16/AG-17; e M14 a AG-11/AG-03/AG-04. Os demais módulos seguem o mapeamento do Blueprint. Este registro não altera esse mapeamento nem converte papéis em owners.

### 4. Lacunas que permanecem deliberadamente abertas

- Papéis são categorias organizacionais, não instâncias de agente autenticadas.
- Nenhum titular humano/técnico, System Owner, Records Custodian, Technical Operator ou Independent Reviewer foi nomeado por esta matriz.
- O usuário/CEO continua sendo a única autoridade humana final; não criar CTO/CMO/CFO agentes separados por inferência.
- AG-17 precisa ser independente de quem executa e prepara a evidência; independência real ainda depende de nomeação/estrutura válida.
- AG-18/ANOA requer reconciliação do mandato com a especificação canônica, ainda Draft.
- NOA governa catálogo/lifecycle; não executa nem concede permissões.
- AG-13/AG-16 não recebem autorização de implementar ou testar por constarem nesta matriz.
**Estado GF-01:** PARCIALMENTE DOCUMENTADO — papéis e responsabilidades candidatas mapeados. Nomeações, ownership formal e grants permanecem OPEN e reservados ao CEO.

## Corrigendum — Precedência do fechamento documental N3 sobre o backlog GF — 2026-11-29

**Motivo:** reconciliação desta lista residual com o documento já existente AIO-N3-STRUCTURAL-CLOSURE-001 — Fechamento Documental da Estrutura e Infraestrutura v0.1, especialmente a seção 3, que já define a solução documental N3 para GF-01..GF-14.

**Correção de leitura:** o registro residual anterior não deve ser interpretado como necessidade de reescrever os modelos N3 já concluídos. Para GF-01..GF-14, a solução documental N3 está definida; as pendências restantes são decisões de nomeação/ratificação, seleção de fontes reais, implementação e evidência técnica. A tabela anterior permanece como histórico do plano, mas esta precedência evita duplicar documentos.

### Estado correto por gap após reconciliação

### Precedência para continuidade

1. Não duplicar AIO-N3-STRUCTURAL-CLOSURE-001, O1-F/O1-F.1, AIO-IF-SPEC-001 ou os planos LAB já registrados.
1. Tratar GF-03 como sem pendência operacional enquanto o escopo permanecer MANUAL_ONLY / ZERO DESTINATIONS.
1. Tratar GF-07 como gate OPEN/P0 somente para automação/efeitos futuros; não reabrir o escopo manual por inferência.
1. Priorizar as pendências de evidência e decisão que realmente restam: BASE-01/03/04/05/06/08; nomeações/ratificações; SoRs reais; identidade/enforcement; ledger operacional; custos; adapters; reviewers e testes autorizados.
1. Não marcar GF-01..GF-14 como tecnicamente fechados por existir solução N3 documental.
**Estado:** DOCUMENTED — corrigendum de precedência; IMPLEMENTED — somente registro; TESTED — não executado; VERIFIED — readback pendente; SYNCED — não realizado.

## BASE-05 — Atualização de proveniência das cinco Skills data/ML — 2026-11-29

**Nova evidência:** a busca global localizou o arquivo arquivado e o metadata.json das cinco Skills no repositório majiayu000/claude-skill-registry-data. Os cinco metadata.json, no commit a55bce3d3d0e7a2c7ff560a169d461fcf4ac85cf, declaram:

- autor: vasilyu1983 / Vasiliy Uvarov;
- upstream: vasilyu1983/AI-Agents-public;
- copyright: Copyright (c) 2025 Vasiliy Uvarov;
- license: MIT;
- distribution: compatible; license_class: compatible;
- source_url individual para cada arquivo em frameworks/shared-skills/skills/.
**Skills e fontes declaradas:**

- ai-ml-data-science — upstream path · archive metadata
- ai-ml-timeseries — upstream path · archive metadata
- data-analytics-engineering — upstream path · archive metadata
- data-lake-platform — upstream path · archive metadata
- data-sql-optimization — upstream path · archive metadata
**Limites da evidência:** o repositório upstream vasilyu1983/AI-Agents-public retornou 404 na consulta atual; não foi possível conferir diretamente seu LICENSE ou confirmar o estado do repositório. O NOTICE do registry declara expressamente que o arquivo de archive não concede licença: os campos de metadata registram os termos do upstream e a licença permanece a do autor original. Os cinco arquivos Team OS foram comparados com os arquivos arquivados e não são byte-identical; são adaptações/localizações, então a atribuição deve declarar adaptação/tradução e manter a referência de origem.

**Disposição BASE-05 corrigida:** os cinco itens deixam de ser classificados como “sem origem/licença encontrada”. Passam a **ORIGEM E LICENÇA MIT DECLARADAS EM METADATA UPSTREAM-ARCHIVE; FONTE ORIGINAL NÃO ACESSÍVEL PARA VERIFICAÇÃO DIRETA**. A classificação “distribution compatible” é evidência do pipeline do registry, não licença concedida pelo registry. Antes de redistribuição externa, preservar atribuição, aviso MIT e revisão jurídica do fato de a fonte original estar indisponível.

**Proposta de Third-Party Notices:** acrescentar autor/copyright 2025 Vasiliy Uvarov, licença MIT declarada, URLs individuais e nota de que o Team OS contém adaptação/tradução; manter link do arquivo de metadata/commit do archive como evidência secundária. Não afirmar que o registry é titular ou licenciador.

**Estado BASE-05:** MAIS COMPLETO, MAS NÃO FECHADO. Duas fontes adicionais já haviam sido recuperadas (wshobson/agents e jwynia/agent-skills); cinco agora têm origem/licença declaradas em metadata; deep-research continua com MIT declarado apenas em README e sem LICENSE formal; Third-Party Notices do Team OS ainda não foi atualizado. Nenhuma alteração no GitHub foi realizada.


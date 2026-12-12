# AIO_HUB_INTEGRATION_CONTRACTS_v3.0

**Source:** Notion  
**Source ID:** `409fd84ad77781ce8c32f897f4ee7c12`  
**Source URL:** https://app.notion.com/p/409fd84ad77781ce8c32f897f4ee7c12  
**Observed:** 2026-12-06  
**Authority:** Original Notion page remains canonical. This is an additive snapshot for engineering reference.

---

**Identificador:** AIO-HUB-INTEGRATION-CONTRACTS-003
**Versão:** 3.0 \| **Estado:** contratos lógicos; DestinationContracts concretos pendentes

## Regras comuns

Cada integração define owner, sistema, ambiente, destino, operações, identidade, escopo, permissões, dados, erros, idempotência, readback, limites, logs, retenção, versão e critérios de aceite. CONNECTED/VERIFIED só após chamada real, resultado e readback datados.

## Contratos internos

- CEO ↔ Orquestrador: request, contexto, limites e resultado esperado; Orquestrador retorna plano, tarefas, gates, evidências e limitações.
- Orquestrador ↔ agentes/diretorias: handoff com task\_id, capability, owner, input\_refs, ações permitidas/negadas, approval\_ref, risco, aceite e prazo; retorno com status, outputs, erros, evidências e readback.
- Jarvis ↔ Orquestrador: Jarvis prepara e clarifica; Orquestrador classifica, planeja e coordena.
- Workflow ↔ Approval Center: aprovação retorna PENDING, APPROVED\_WITH\_LIMITS, REJECTED, EXPIRED ou REVOKED; decisão não dispara execução automaticamente.
- IO Coach ↔ departamentos: dados de uso/custos/qualidade com fonte, período, método e incerteza.

## Execution Trace

Eventos mínimos: REQUEST\_RECEIVED, CONTEXT\_RETRIEVED, PLAN\_CREATED, PERMISSION\_CHECKED, APPROVAL\_REQUESTED/GRANTED/REJECTED/EXPIRED/REVOKED, TASK\_ASSIGNED, ACTION\_STARTED/SUCCEEDED/FAILED/PARTIAL, READBACK\_COMPLETED, BLOCKED, ESCALATED e TASK\_CLOSED. Cada evento é correlacionado por event\_id, trace\_id, task\_id, project\_id, actor, timestamp, ação, escopo, decisão de permissão, policy\_version, referências, estado e erro.

## DestinationContract

Um contrato por par destination\_id + operation\_type deve definir:

1. Autoridade oficial de leitura e readback.
2. Idempotency key, escopo e retenção.
3. Consistência, janela de visibilidade e cutoff.
4. Paginação, filtros, tombstones, retenção e cobertura histórica.
5. Semântica de positivo, ausência confirmada, parcialidade e conflito.
6. Validade temporal da evidência.
7. Read-before-retry.
8. Compensação, owner e aprovação.
9. Limites de retry e bloqueios.

CONFIRMED\_NO\_EFFECT exige prova contratual completa. Timeout, HTTP error, worker indisponível ou lease expirado não provam ausência de efeito.

## Estados e bloqueios

NOT\_CONFIGURED → SPECIFIED → AWAITING\_CREDENTIALS → CONNECTED → TESTED → VERIFIED; falhas: ERROR, BLOCKED, EXPIRED, DISABLED. Não armazenar credenciais no AIO Hub.

AUD9-02 permanece aberto até DestinationContracts reais serem preenchidos e ratificados por owners e Security/Risk. AUD9-01 permanece aberto até ADR e prova de fencing. AUD9-03..08 continuam abertos conforme auditoria.

## ADENDO — OEI Contract Pack v0.2 — contratos neutros, adaptador e propriedade dos dados

**Data:** 2026-11-23
**Estado:** DOCUMENTADO — CANDIDATO v0.2 para ratificação; não implementado e não testado.
**Autoridade:** CEO — princípio OEI e direção arquitetural aprovados; schemas técnicos finais ainda não ratificados.
**Escopo:** fronteira AIO Hub → camada de compatibilidade/adaptador → motor operacional, com aplicação prioritária aos gates OEI-01 e OEI-06 e dependências OEI-02/03/04/11.

### 1. Regra arquitetural

O AIO Hub é uma capacidade transversal de inteligência organizacional, comando, controle e coordenação institucional. Não é o motor de execução de workflows nem depende de um fornecedor específico.

A relação de integração fica definida em três domínios:

1. **AIO — autoridade institucional:** mantém direção, prioridades, políticas, responsabilidades, aprovações, contratos canônicos, IDs lógicos e referências às fontes oficiais. Os módulos mantêm os SoRs de seus próprios domínios.
2. **AIO Compatibility & Adapter Layer — fronteira técnica sob governança AIO:** recebe contratos canônicos, valida versão/contexto, aplica os controles delegados à fronteira, traduz os contratos para o motor escolhido, normaliza estados/eventos/erros, preserva correlação e produz referências de evidência. É uma capacidade técnica transversal, não um novo módulo nem uma autoridade institucional concorrente. O catálogo de ferramentas e conectores relaciona-se ao M08; a autoridade e os limites permanecem no AIO.
3. **Orchestration Engine — motor operacional:** executa somente capacidades delegadas, como fila, decomposição operacional, atribuição, dependências, scheduling, handoffs, lifecycle de execução e acompanhamento de runs. Não decide estratégia, não cria aprovações, não concede grants AIO e não se torna SoR global.

**Regra de dependência:** M02–M14 e qualquer responsabilidade AIO consomem contratos neutros. Nenhum módulo importa SDK, API, schema, ID ou estado proprietário do Paperclip. Somente o adaptador específico pode conhecer a interface proprietária do motor.

### 2. Contratos canônicos AIO — envelope lógico v0.2

Os contratos abaixo são independentes do fornecedor. Os campos são uma definição lógica para documentação; não são ainda schemas JSON, endpoints ou APIs executáveis.

| Contrato | Campos mínimos | Autoridade e regra |
| --- | --- | --- |
| **AIO.WorkRequest v1** | request\_id, contract\_version, tenant\_ref, project\_ref, module\_ref, objective, work\_type, requested\_scope, constraints, priority, requester\_ref, input\_refs, dependency\_refs, approval\_refs, policy\_ref, idempotency\_key, correlation\_id, created\_at, expires\_at | Criado pelo AIO ou owner do domínio. O motor não altera objetivo, prioridade estratégica, tenant ou escopo autorizado. |
| **AIO.AgentAssignment v1** | assignment\_id, task\_id, logical\_agent\_ref, capability\_ref, allowed\_actions, resource\_scope, data\_scope, execution\_context\_ref, authorization\_ref, valid\_from, expires\_at | O AIO autoriza identidade lógica, capacidade e escopo. O motor apenas materializa a atribuição operacional. |
| **AIO.ExecutionCommand v1** | command\_id, task\_id, command\_type, authorization\_ref, expected\_state, idempotency\_key, fencing\_token, issued\_at, expires\_at, correlation\_id | Start/pause/resume/cancel só são aceitos após validação de autorização, estado esperado e fencing no ponto protegido. |
| **AIO.WorkState v1** | task\_id, normalized\_status, owner\_ref, dependency\_refs, progress\_ref, observed\_at, reason\_code, engine\_instance\_ref, source\_event\_ref | O motor publica observações de execução. O estado de negócio permanece sob o owner do domínio AIO; estado interno do motor não substitui o SoR. |
| **AIO.ApprovalReference v1** | approval\_id, approver\_ref, action, object\_ref, purpose, scope, payload\_version/hash, limits, decision, decided\_at, expires\_at, evidence\_ref | A decisão é registrada no serviço/registro de aprovação AIO. O motor recebe somente referência e escopo aprovado; não cria nem amplia aprovação. |
| **AIO.ExecutionEvent v1** | event\_id, trace\_id, request\_id, task\_id, actor\_ref, event\_type, occurred\_at, observed\_at, engine\_ref, policy\_version\_ref, authorization\_ref, result\_ref, error\_ref, integrity\_ref | Eventos do motor são evidência operacional correlacionável, não autoridade de negócio. |
| **AIO.ResultEvidence v1** | result\_id, task\_id, outcome, artifact\_refs, evidence\_refs, checks, limitations, produced\_by, produced\_at, domain\_acceptance\_ref | Sucesso técnico não equivale a aceite de negócio ou QA independente. Owner do domínio/M11 registra o aceite aplicável. |
| **AIO.FailureAndUnknown v1** | failure\_id, task\_id, error\_class, retryability, side\_effect\_possible, last\_known\_state, reconciliation\_required, correlation\_id, evidence\_refs | OUTCOME\_UNKNOWN ou efeito possível bloqueia retry até reconciliação autoritativa. |
| **AIO.EngineCapabilityProfile v1** | engine\_id, engine\_version, supported\_contract\_versions, capability\_map, unsupported\_features, semantic\_differences, security\_controls, export\_capabilities, limits, evidence\_refs, assessed\_at | Permite comparar Paperclip e futuros motores pela mesma rubrica. Declarações do fornecedor sem evidência ficam NÃO DEMONSTRADAS. |
| **AIO.MigrationPackage v1** | package\_id, schema\_version, source\_engine\_ref, target\_engine\_ref, export\_time, logical\_records, external\_id\_mappings, dependencies, histories, approvals\_refs, evidence\_refs, artifact\_refs, checksums, omissions, exceptions | Exporta registros e relações portáveis. Segredos não são exportados em claro; credenciais são reemitidas por custodiante aprovado. Toda omissão é explícita e reconciliada. |

### 3. Identificadores, estados e compatibilidade

- IDs canônicos são opacos e geridos no namespace AIO; IDs de Paperclip ou de qualquer motor ficam em campos de referência externa com mapeamento reversível.
- Nenhum identificador do fornecedor pode ser a única chave de um registro AIO.
- Vocabulário normalizado de execução: REQUESTED, AUTHORIZATION\_PENDING, AUTHORIZED, QUEUED, RUNNING, BLOCKED, AWAITING\_APPROVAL, SUCCEEDED, FAILED, PARTIAL, CANCELLED, OUTCOME\_UNKNOWN e RECONCILIATION\_REQUIRED.
- Aceite de negócio e aceite de qualidade são estados separados do resultado técnico do motor.
- Toda mudança incompatível exige nova versão do contrato, tabela de compatibilidade, política de depreciação e janela de coexistência.
- Campos desconhecidos, sem mapeamento ou sem suporte não podem ser descartados silenciosamente; devem gerar incompatibilidade, exceção ou bloqueio.

### 4. Fronteira do adaptador

**Entrada:** contratos AIO versionados, identidade técnica validada, contexto de tenant/projeto, escopo, referências de aprovação e autorização, idempotency key e correlation/trace IDs.

**Responsabilidades do adaptador:**

- validar schema e versão do contrato AIO;
- validar identidade, tenant/contexto e autorização no limite sob sua responsabilidade;
- traduzir contratos neutros para comandos e objetos do motor;
- mapear IDs externos para IDs lógicos AIO;
- normalizar estados, eventos, erros e resultados;
- preservar correlation\_id, trace\_id, idempotency\_key e fencing\_token;
- impedir ampliação de escopo, privilégio ou validade;
- declarar capacidades ausentes, perda semântica, dados não portáveis e incompatibilidades;
- devolver evidência e readback ao AIO;
- suportar desativação e substituição sem alteração dos consumidores AIO.

**Proibições do adaptador:**

- não é autoridade de negócio nem substitui o CEO;
- não concede aprovação, grant ou exceção por inferência;
- não transforma papel/grant do motor em permissão AIO;
- não mantém cópia concorrente do SoR dos módulos;
- não permite caminho paralelo ao PEP/Execution Gateway aprovado;
- não faz fallback para outro motor sem autorização, compatibilidade, idempotência e reconciliação;
- não oculta logs, campos, eventos ou limitações que afetem auditoria ou migração.

**Responsabilidade do motor:** filas, scheduling, leases, heartbeats, execução de workflows e estado operacional interno. Esses dados podem ser SoR do próprio motor para sua operação, mas são projeções/referências quando consumidos pelo AIO. O motor não é fonte de verdade para decisões, aprovações, políticas ou dados de negócio AIO.

### 5. Matriz lógica de propriedade e SoR

| Classe de dado/registro | Owner lógico AIO proposto | Papel do motor | Estado do SoR físico |
| --- | --- | --- | --- |
| Direção, prioridades estratégicas e decisões reservadas | CEO / AIO Digital Office | Apenas recebe instruções autorizadas | Registro decisório AIO; instância física por registro |
| Políticas e requisitos de segurança | M06 Security & Risk, sob autoridade institucional AIO | Aplica somente decisões/políticas recebidas | Registry/pipeline de policy ainda não comprovado |
| IDs de módulos, projetos, tarefas e agentes lógicos | AIO Digital Office e owners de domínio; M01 em reconciliação | Mantém IDs externos mapeados | Registry canônico e SoR físico a confirmar por entidade |
| Definições de agentes e capacidades | M03 Agent Ecosystem | Mantém projeção operacional/instâncias | Registry AIO vs instâncias runtime precisam de separação e readback |
| Atribuição autorizada e escopo | AIO/owner do domínio | Materializa assignment e execução | Registro de autorização AIO a confirmar |
| Scheduling, filas, leases, heartbeats e estado interno de run | Motor operacional | SoR operacional do próprio motor | Paperclip quando selecionado; não é SoR AIO de negócio |
| Estado de negócio de tarefas/processos | Módulo owner do domínio; AIO Hub coordena e agrega | Reporta execução e observações | SoR específico por domínio ainda precisa ser mapeado |
| Aprovações humanas e limites | CEO/autoridade designada; registro AIO | Armazena apenas referência/projeção necessária | Approval Register/SoR físico a confirmar |
| Dados e artefatos de domínio | Módulo produtor M02–M14, conforme domínio | Acesso temporário e mínimo quando autorizado | SoR de cada módulo; não transferido ao motor |
| Conectores, ferramentas e metadados técnicos | M08 Integration & Tool Center | Usa bindings delegados | Catálogo M08; segredos sob custodiante aprovado |
| Credenciais e segredos | Custodiante/secret manager aprovado; governança M06 | Consome referência ou segredo efêmero mínimo | Secret manager real não identificado; não presumir Paperclip como custodiante |
| Custos e consumo | M10 Financial & Resource Intelligence, reconciliado com fonte do provedor | Produz telemetria/estimativas de execução | Fonte de billing/provedor e SoR financeiro a mapear |
| Logs brutos e estado de execução | Motor para registros internos; AIO/ANOA para trilha institucional referenciada | Produz logs/eventos exportáveis | Retenção, exportação e SoR efetivo ainda não comprovados |
| Evidência e aceite de domínio/qualidade | Owner do domínio e M11 para QA independente | Fornece artefatos e evidências | Registro de aceite AIO/M11 a confirmar |

**Regra de propriedade:** produzir ou transportar um dado não transfere sua propriedade. Projeções, caches e espelhos devem identificar fonte, owner, observed\_at, versão, validade, referência original e método de reconciliação.

### 6. Cinco proteções OEI convertidas em critérios verificáveis

| Proteção | Critério de aceite | Evidência necessária |
| --- | --- | --- |
| **P1 — Independência arquitetural** | Nenhum módulo depende diretamente de SDK, API, schema, ID ou estado proprietário do motor; somente o adaptador específico conhece a interface do fornecedor. | Inventário estático de dependências/imports/configurações, mapa de chamadas e busca por referências proprietárias; resultado por módulo e versão. |
| **P2 — Interfaces e contratos padronizados** | Contratos AIO versionados, com semântica, estados, erros, idempotência e compatibilidade definidos; capacidades não suportadas são explícitas. | Schemas versionados, tabela de mapeamento Paperclip↔AIO, contract tests positivos/negativos e relatório de compatibilidade. |
| **P3 — Portabilidade e migração** | Exportação/importação preserva IDs lógicos, relações, estados relevantes, tarefas, atribuições, histórico, aprovações, evidências e artefatos; toda perda é identificada. | Manifesto de export/import, contagens, hashes quando aplicável, reconciliação de relações, lista de omissões e teste de migração autorizado. |
| **P4 — Segurança preservada (OEI-06)** | A troca não enfraquece identidade, menor privilégio, isolamento de tenant, SoD, aprovação explícita, revogação, auditoria ou enforcement no ponto de efeito. | Threat model, matriz ator×ação×recurso×tenant, configuração de identidade, grants e approvals, testes positivos/negativos, evidência de revogação, logs e kill switch. |
| **P5 — Continuidade operacional** | A substituição preserva tarefas em andamento e resultados desconhecidos, evita efeitos duplicados e permite corte, reconciliação, rollback e recuperação sem reconstruir módulos. | Runbook, mapa de tarefas ativas, fencing monotônico, estratégia de coexistência/cutover, simulação de rollback e evidência de recuperação. |

### 7. OEI-06 — critérios mínimos de segurança

A segurança deve ser aplicada fora do modelo e revalidada no ponto de efeito protegido. O motor não pode ser seu próprio aprovador nem fonte final de autorização AIO.

1. **Identidade:** identidade humana, agente, serviço, worker e conector são distintas, autenticadas e individualizáveis; issuer/audience, validade e revogação são verificáveis; agente não herda automaticamente privilégios humanos.
2. **Menor privilégio e autorização:** deny-by-default; grants limitados por ator, ação, recurso, projeto, tenant e tempo; PDP decide e PEP aplica; nenhuma chamada protegida depende apenas de papel, prompt ou contexto declarado.
3. **Isolamento:** tenant/workspace/projeto são vinculados a contexto validado; contexto ausente, ambíguo ou incompatível bloqueia; isolamento precisa cobrir API, adapter, runtime, dados, arquivos, logs e conectores.
4. **Aprovação e SoD:** aprovação humana é explícita e vinculada à ação, objeto, finalidade, payload/versão, limites, aprovador e validade; solicitante/executor não aprova a própria ação quando SoD é exigida; aprovação não dispara execução automaticamente.
5. **Segredos:** referências e broker de credenciais; menor exposição, duração limitada, rotação e revogação; não registrar segredos em logs, traces ou artefatos; a plataforma não pode prometer proteção após injeção no processo sem isolamento comprovado.
6. **Revogação e fail-closed:** revogação invalida grants derivados e bloqueia novas ações em adapter, motor e destino; falha de identidade, policy, aprovação, fencing ou readback resulta em bloqueio; Kill Switch deve atuar independentemente do agente interrompido.
7. **Auditoria e evidência:** eventos correlacionados registram ator, ação, objeto, tenant, decisão, policy\_version, approval\_ref, timestamps, resultado, erro e readback; trilha protegida contra alteração silenciosa e exportável.

### 8. Aplicação preliminar ao Paperclip — sem homologação

A auditoria REL-001, baseline documental Paperclip v2026.1117.0, sustenta que há capacidades parciais em tarefas, agentes, grants, approvals, secrets, MCP gateway, logs, custos e export/import. Não demonstra conformidade OEI integral.

Lacunas conhecidas que permanecem abertas:

- dependências diretas dos módulos em APIs/IDs/schemas do motor não foram inspecionadas em código AIO;
- adaptador AIO independente não foi localizado nem testado;
- ownership e SoR físico de várias entidades AIO permanecem UNKNOWN;
- export/import do Paperclip omite classes relevantes (incluindo approvals, cost history e activity log, conforme REL-001);
- backup depende de banco, master key e object store; workspaces/uploads podem exigir tratamento separado;
- permissões amplas, bypasses de gateway e caminhos não mediados precisam de cobertura e evidência;
- segredo após injeção no processo não é protegido pelo Paperclip por si só;
- isolamento completo entre tenants, adapters e runtimes não está demonstrado;
- revogação ponta a ponta, enforcement em cada ponto de efeito, retenção e exportação de auditoria não foram testados;
- cutover, migração completa, fencing e rollback não foram simulados.

**Estado dos gates:** OEI-01 permanece NÃO DEMONSTRADO até inspeção estática de dependências AIO e fronteira confirmada; OEI-06 permanece PARCIAL até matriz completa e evidência dos controles; OEI-02/03/04/05/07/11/12 permanecem abertos conforme suas lacunas. Nenhum gate recebe aprovação por declaração do fornecedor.

### 9. Decisão de adoção e limites

A seleção do Paperclip como motor operacional atual foi aprovada pelo CEO em 2026-11-23, com a condição arquitetural obrigatória de substituibilidade OEI. Esta decisão supersede a classificação anterior de “apenas candidato” quanto à escolha estratégica.

A decisão de seleção não converte evidência parcial em homologação: instalação, configuração, integração, credenciais, grants, execução de agentes, testes dinâmicos, migração, deployment e operação técnica continuam sem comprovação e dependem de autorização específica e fechamento dos gates aplicáveis.

### 10. Próxima etapa e critério de conclusão

**Ação imediata:** consolidar os contratos lógicos e a matriz de propriedade como base de ratificação; depois mapear cada contrato às capacidades do Paperclip e preparar a matriz OEI-06 de controle/evidência, sem execução técnica.

**Responsável:** agente documental/arquitetural do AIO; CEO para decisões reservadas; responsáveis técnicos e de Security/QA ainda não designados.

**Critério de conclusão:** contratos neutros versionados; fronteira AIO/adaptador/motor sem sobreposição; owner lógico e SoR físico identificados ou explicitamente UNKNOWN por registro; cinco proteções com critérios verificáveis; lacunas e evidências exigidas por gate registradas; nenhum módulo dependente de estrutura proprietária do Paperclip.

**Estados:** APPROVED — princípio OEI, Hub transversal e seleção do Paperclip atual; DOCUMENTED — este pacote candidato após readback; IMPLEMENTED — não tecnicamente; TESTED — não executado; VERIFIED — somente readback documental; SYNCED — não realizado.

## ADENDO — Reenquadramento do legado técnico AIO Hub frente ao Paperclip — 2026-11-23

A leitura somente leitura do repositório privado wfjajara/aio-hub encontrou documentação anterior para uma arquitetura própria de coordenação, reservation authority, leases/fencing, transactional outbox, dispatcher, destination adapters e execution trace. Esses artefatos são drafts e não provam runtime.

**Direção recomendada para evitar duplicação:**

1. Paperclip é o motor operacional selecionado para scheduling, filas, decomposição/distribuição de tarefas, dependências, handoffs, lifecycle de agentes e acompanhamento de runs, sempre dentro dos contratos AIO.
2. AIO Hub permanece capacidade institucional transversal; não se transforma em scheduler, queue, worker manager ou segundo workflow engine.
3. AIO mantém contratos canônicos, IDs lógicos, política/autoridade, aprovação, escopo, identidade de confiança, ownership dos dados, evidência institucional e decisão de aceitação.
4. A Compatibility & Adapter Layer traduz os contratos e aplica/revalida os controles AIO que lhe couberem; M08 cataloga ferramentas/adapters, sem adquirir autoridade institucional.
5. AIO-PEP/Execution Gateway e mecanismos de fencing/idempotência/readback só devem ser mantidos como controles mínimos na fronteira de efeito protegido quando Paperclip e o destino não demonstrarem garantia equivalente. Não reconstruir scheduler, fila ou orquestrador paralelo.
6. Se não houver fencing efetivo no destino, idempotência suficiente e readback autoritativo, o efeito externo permanece manual ou bloqueado. Um check local no adaptador não elimina a corrida entre validação e aceitação remota.

**Reenquadramento do legado:** os drafts [coordination-and-dispatch.md](http://coordination-and-dispatch.md), [ADR-001-coordination-reservation-fencing.md](http://ADR-001-coordination-reservation-fencing.md), DIGITAL-ENGINEERING-01 e [AUD9-01-completion-evidence-matrix.md](http://AUD9-01-completion-evidence-matrix.md) devem ser reavaliados para separar:

- responsabilidades institucionais AIO que permanecem;
- enforcement, autorização e evidência que precisam existir na fronteira AIO;
- scheduling/orquestração operacional que pode ser delegado ao Paperclip;
- invariantes de reservation/fencing que precisam ser exigidos do motor/destino ou mantidos em um componente mínimo, caso não sejam cobertos.

Nenhum desses drafts foi ratificado ou implementado nesta revisão. AUD9-01 não é fechado por esta decisão; seu escopo deve ser reconciliado com Paperclip sem presumir que a solução original precise ser integralmente construída. AUD9-02 continua separado e obrigatório para cada destino/operação com efeito.

**Critério de aceite desta fronteira:** demonstrar que Paperclip realiza a orquestração operacional delegada, enquanto autoridade, aprovação, políticas, dados de domínio, evidência e controles de efeito continuam sob contratos AIO; nenhum módulo ou serviço AIO duplica o motor; nenhum efeito externo ocorre sem enforcement e readback suficientes.

**Estado:** DOCUMENTADO como direção de reconciliação; nenhuma implementação, alteração de repositório, teste, homologação ou fechamento de AUD9-01/AUD9-02 realizado.

## ADENDO — Proibição de acoplamento estrutural dos 14 módulos ao Paperclip — 2026-11-23

**Regra obrigatória:** nenhum dos 14 módulos AIO é convertido em módulo, empresa, departamento, workspace, team, agent, project ou estrutura proprietária do Paperclip. A arquitetura AIO não será reorganizada para caber na hierarquia interna do motor.

- AIO-M01–M14 permanecem IDs e domínios institucionais sob autoridade AIO.
- Entidades Paperclip (company, agent, project, issue, task, goal, workflow, approval e IDs internos) são objetos operacionais do motor ou projeções mapeadas; não se tornam identidades canônicas AIO.
- Agentes Paperclip são instâncias/identidades operacionais mapeadas para referências lógicas AIO; não substituem o registry e a governança de M03.
- Tarefas, issues e projetos Paperclip são referências de execução; não substituem os SoRs dos módulos.
- AIO pode mapear uma capacidade ou tarefa para um agente/workflow Paperclip por meio do adaptador, sem criar dependência estrutural.
- A substituição do motor deve preservar M01–M14 sem renomear, fundir, dividir, reconstruir ou reestruturar módulos.

**Critério de aceite:** nenhum módulo depende de entidade/hierarquia Paperclip; todos os vínculos são via IDs lógicos AIO e referências externas mapeadas; o crosswalk M01–M14 × capacidades Paperclip é apenas compatibilidade funcional, não propriedade ou incorporação.

**Estado:** DOCUMENTADO como regra OEI; inspeção de dependências por módulo ainda pendente; nenhum módulo foi convertido ou integrado.

## ADENDO — Crosswalk do legado AIO Hub × Paperclip — classificação de responsabilidades — 2026-11-23

Este crosswalk é documental e preliminar. Ele impede que o legado técnico seja reconstruído integralmente em paralelo ao Paperclip.

| Componente/responsabilidade histórica AIO Hub | Classificação-alvo | Limite e decisão de arquitetura |
| --- | --- | --- |
| Central Orchestrator — direção, prioridade, coordenação institucional e escalonamento | **KEEP-AIO / AIO Hub** | Preservar coordenação institucional e governança. Não manter scheduler/workflow engine paralelo. A função/agent role não é uma segunda autoridade técnica de execução. |
| Workflow decomposition, task scheduling, queue, assignment, dependencies, handoffs e run lifecycle | **DELEGATE-PAPERCLIP** | Paperclip executa a orquestração operacional delegada; não altera autoridade, prioridade estratégica ou escopo aprovado. |
| Module/capability catalog e IDs institucionais | **KEEP-AIO** | Registry AIO é autoridade; Paperclip recebe referências mapeadas. M01 permanece em reconciliação. |
| Coordination Authority — reservation/lease/fencing | **ADAPTER-BOUNDARY / DESTINATION-REQUIRED — decisão por operação** | Não duplicar o task lifecycle do Paperclip. Exigir fencing/atomicidade no motor ou no destino quando a operação exigir exclusão/segurança; se não demonstrado, manter ação manual/bloqueada. AUD9-01 aberto. |
| Transactional outbox e dispatch intent | **ADAPTER-BOUNDARY — somente se necessário** | Não construir outbox/dispatcher universal em paralelo. Para efeitos externos, definir commit boundary, idempotência e reconciliação por destino; a solução deve ser proporcional ao efeito. |
| Dispatcher de workflow | **DELEGATE-PAPERCLIP** | O motor despacha tarefas operacionais. AIO não duplica distribuição de tarefas; revalidação de autorização no ponto de efeito permanece obrigatória. |
| Engine Adapter / Compatibility Layer | **ADAPTER-BOUNDARY** | Um adaptador por motor, contratos neutros, mapeamento de IDs/estados/eventos, compatibilidade, erros e exportação. Só esta fronteira conhece API/SDK proprietário. |
| Destination Adapter / DestinationContract | **DESTINATION-REQUIRED** | Contrato por destino/operação para idempotência, visibilidade, readback, ausência de efeito, compensação e limites de retry. AUD9-02 permanece separado. |
| Policy Decision, approvals, identity trust e grants AIO | **KEEP-AIO / ENFORCE AT EFFECT BOUNDARY** | M06 define/revisa controles; AIO mantém autoridade e aprovação; PDP/PEP/gateway valida e aplica. Paperclip não cria nem amplia autorização. |
| Worker/agent execution e runtime lifecycle | **DELEGATE-PAPERCLIP** | Paperclip administra execução operacional; identidade lógica, capability e escopo continuam definidos no AIO/M03. |
| Execution Trace | **SPLIT OWNERSHIP** | Paperclip conserva logs/eventos operacionais próprios; AIO/ANOA mantém trilha institucional correlacionada, referências e readback. Não duplicar todos os logs sem finalidade. |
| Reservation history e decisões institucionais | **KEEP-AIO** | AIO mantém decisões, aprovações, escopo e histórico institucional. O motor mantém apenas o histórico operacional próprio. |
| Custos e telemetria | **SPLIT OWNERSHIP** | Paperclip fornece observações; M10 reconcilia com fonte de cobrança/provedor e política AIO. Estimativa do motor não é SoR financeiro final. |
| Kill Switch, revogação e fail-closed | **KEEP-AIO / ENFORCEMENT BOUNDARY** | AIO define autoridade de interrupção e revogação; o mecanismo efetivo deve bloquear novas ações independentemente do agente e propagar ao motor/destino. Cobertura real ainda não demonstrada. |

### Regras de classificação

- **KEEP-AIO:** autoridade, política, contrato, ID lógico, SoR de domínio, aprovação, controle institucional e evidência.
- **DELEGATE-PAPERCLIP:** orquestração operacional, gestão de tarefas, scheduling, distribuição e acompanhamento de execução.
- **ADAPTER-BOUNDARY:** tradução, compatibilidade, enforcement de entrada/saída, mapeamento e correlação.
- **DESTINATION-REQUIRED:** garantias que só o destino pode provar, como idempotência real, fencing efetivo, janela de visibilidade e readback.
- **RETIRE-FROM-TARGET-DESIGN:** componente duplicado de workflow/scheduler/dispatcher AIO que não tenha responsabilidade institucional ou controle de segurança exclusivo. Retirar do desenho-alvo não autoriza apagar arquivos ou histórico.

**Conclusão:** a arquitetura não precisa reconstruir um motor de orquestração completo. Deve preservar autoridade AIO e controles de efeito, delegando o lifecycle operacional ao Paperclip. Qualquer componente de reserva/fencing permanece condicionado à prova de necessidade e equivalência; AUD9-01/02 não são fechados por este crosswalk.

**Estado:** crosswalk DOCUMENTADO como proposta de reenquadramento; owners/SoRs e equivalência técnica ainda precisam de evidência; sem implementação ou teste.

## ADENDO — OEI-01 / OEI-06 — Matrizes complementares de ownership, SoR, permissões e efeitos — 2026-11-23

**Estado:** DOCUMENTADO — MATRIZES CANDIDATAS v0.1; não ratificadas como configuração técnica, não implementadas e não testadas.
**Base:** contratos neutros v0.2; AIO-IF-01–17; Boundary & Ownership Closure Matrix; auditoria REL-001; decisões CEO vigentes sobre AIO Hub transversal, Paperclip como motor operacional atual e OEI obrigatório.
**Objetivo:** tornar explícitos os limites de autoridade, ownership e evidência para OEI-01 (independência arquitetural) e OEI-06 (preservação de segurança).

### A. Matriz de propriedade e responsabilidade dos dados

Regra: ownership funcional AIO não equivale a titularidade técnica de um banco/serviço físico. Onde a instância concreta não foi identificada, o SoR físico permanece UNKNOWN. Projeções, índices, caches, traces do motor e dashboards não substituem a fonte oficial do domínio.

| Entidade / classe de dados | Owner institucional / domínio | Custodiante ou operador lógico | SoR físico atual | Papel do Paperclip | Evidência / lacuna |
| --- | --- | --- | --- | --- | --- |
| Direção estratégica, decisões reservadas e mandatos | CEO / AIO Digital Office | Registro institucional autorizado | Notion para decisões efetivamente registradas; demais registros UNKNOWN | Nenhum ownership; recebe somente instruções delegadas | Decisões recuperadas; custódia/backup e registro operacional universal não homologados |
| Políticas, requisitos e riscos de segurança | M06 Security & Risk, sob autoridade institucional AIO | Responsável de segurança a nomear | UNKNOWN | Consumidor de políticas traduzidas; não é autoridade de policy | Política e matriz documental disponíveis; issuer, versionamento runtime e PEP reais não comprovados |
| Contratos canônicos, IDs lógicos e compatibilidade | AIO Hub / arquitetura transversal; catálogo técnico relacionado a M08 | Architecture/Integration custodian a nomear | Notion para contratos documentais; registry executável UNKNOWN | IDs e schemas Paperclip são mapeamentos externos | Contratos v0.2 documentados; schemas executáveis e registry ainda não ratificados |
| Dados de negócio de cada módulo | Respectivo owner M02–M14; M01 permanece em reconciliação separada | Custodiante por módulo a nomear | SoR próprio de cada domínio; instâncias físicas UNKNOWN nesta matriz | Sem ownership; apenas referências mínimas necessárias para executar tarefas | Inventário por módulo e repositórios completos não disponíveis; não inferir inexistência |
| Identidade humana, sessão e autenticação | AIO / serviço de identidade aprovado; M06 define requisitos | Identity custodian a nomear | IdP/session store UNKNOWN | Identidade interna do motor não substitui identidade AIO | IF-01/ACC-TR-02: issuer, session SoR, MFA, expiração e revogação não demonstrados |
| Tenant, membership e vínculo de organização | AIO; M09 fornece contexto de negócio; M06 define isolamento | Tenant/membership custodian a nomear | Tenant Master e Membership SoR UNKNOWN | Company/workspace IDs do Paperclip são referências operacionais, não prova de membership AIO | IF-02/IF-14/ACC-TR-03: registros reais, status, membership e isolamento pendentes |
| Agentes, capacidades e identidade lógica de agente | M03 Agent Ecosystem; autoridade/grants no AIO | Agent registry custodian a nomear | Registry AIO operacional UNKNOWN; definições documentais dispersas | Pode manter instâncias runtime e metadados operacionais | Separação registry/capability/grant/runtime não comprovada end-to-end |
| Work requests, atribuições e dependências | AIO define intenção, escopo e autorização; motor administra execução delegada | Adaptador AIO e operador do motor | AIO request record UNKNOWN; Paperclip task/issue store é SoR apenas do objeto operacional Paperclip | SoR operacional de seus próprios tasks, runs, queues e dependências | Exportabilidade, semântica de estado e reconciliação cross-engine não demonstradas |
| Estado de execução técnico e heartbeats | Motor para seu runtime; AIO mantém estado institucional normalizado | Operador do motor; adaptador reconcilia | Paperclip runtime store para estado interno; SoR global AIO UNKNOWN | Fonte operacional interna, não SoR de negócio | Fencing, stale worker rejection, transições e readback ainda sem prova |
| Aprovações e decisões de autorização | CEO/aprovador delegado conforme mandato AIO; M06 revisa controles | Approval/records custodian a nomear | Registro AIO universal de approvals UNKNOWN; decisões CEO documentadas no Notion conforme registro | Não cria, amplia nem revoga aprovação AIO; armazena somente referência/projeção quando aplicável | IF-06: approval issuer, payload binding, validade, revogação e SoD runtime pendentes |
| Grants, roles, entitlements e delegações | AIO; M06 política; owner do domínio limita recursos | IAM/grant custodian a nomear | Grant registry/IdP/entitlement SoR UNKNOWN | Grants internos são válidos apenas no escopo próprio do Paperclip | ACC-TR-04: issuer, escopo, expiração, revogação e enforcement efetivo não comprovados |
| Segredos, tokens e credenciais | AIO Security; custodiante autorizado por sistema | Secrets custodian a nomear | Secret manager efetivo UNKNOWN | Pode consumir credenciais injetadas conforme configuração, mas não é SoR global AIO | TTL, rotação, revogação, exposição pós-injeção e restore precisam de prova |
| Integrações, conectores e DestinationContracts | M08 Integration & Tool Center; domínio destino mantém seus dados | Integration custodian e destination owner a nomear | Cada destino é SoR dos próprios dados; inventário físico ainda incompleto | Pode iniciar tarefas via adaptador; não é dono dos dados externos | Destinos, owners, idempotência, readback e compensação ainda não fechados |
| Eventos, traces e auditoria | AIO governa auditoria; motor produz eventos operacionais; M06/M11/M07 consomem conforme mandato | Audit custodian e reviewer independente a nomear | Audit store AIO e retention registry UNKNOWN; Paperclip activity/MCP audit é evidência local do motor | SoR apenas dos logs internos que gera, não da trilha institucional completa | Cobertura, integridade, retenção, acesso, export e correlação global pendentes |
| Artefatos, resultados e evidências | Módulo produtor é owner; M11 é autoridade de QA/aceite de qualidade | Custodiante do repositório de cada artefato | Repositório original por artefato; nem todos identificados | Pode guardar outputs operacionais ou links, sem substituir original | Hashes, proveniência, retenção, export e readback por destino pendentes |
| Custos, budgets, billing e contabilidade | M10 é owner de análise/reconciliação; Finance/Commercial owns ledgers e obrigações | Finance records custodian a nomear | Billing/accounting ledger UNKNOWN; dados internos do Paperclip são telemetria de custo operacional | Pode reportar usage/cost de execução, não é ledger financeiro AIO | Fonte financeira, completude, atraso, reconciliação e limites hard-stop pendentes |
| Histórico, migração e mapeamento de IDs | AIO controla pacote lógico e reconciliação; cada domínio aprova seus registros | Migration custodian e domain owners | SoR original por entidade; migration manifest AIO ainda não implementado | Exporta dados que sua interface suporta; não define o conjunto oficial de migração | Export completeness, omissões, checksums, approvals, history e rollback não testados |

**Conclusão da matriz A:** ownership lógico está proposto para as classes acima; a maioria dos SoRs físicos, custodians e titulares individuais permanece UNKNOWN / NOT APPOINTED. Não escolher Paperclip, Notion, GitHub, Base44 ou outro fornecedor como SoR global por conveniência. A fonte física deve ser ratificada por domínio, atributo e operação com evidência da instância real.

### B. Matriz de permissões, autoridade e efeitos — OEI-06

| Ação / efeito | Autoridade que decide | Enforcement obrigatório (ponto de efeito) | Papel permitido ao Paperclip | Critério verificável / evidência ainda faltante |
| --- | --- | --- | --- | --- |
| Criar/alterar objetivo, prioridade estratégica ou escopo institucional | CEO ou autoridade formalmente delegada | AIO command/policy boundary antes de despacho | Transportar e executar apenas o escopo aprovado | Request ligado a decisão/mandato versionado; rejeitar ampliação; evidência de binding e deny |
| Criar ou atualizar tarefa operacional delegada | Owner do domínio/AIO conforme grant; motor controla lifecycle interno | Adaptador valida tenant, módulo, capability, policy, autorização e validade antes de criar/alterar | Permitido dentro do escopo delegado | Matriz action × resource × tenant; prova de menor privilégio e negação fora do escopo |
| Atribuir agente e capability | AIO/M03 sob política M06 | AIO authorization boundary + validação no adaptador; motor aplica apenas a instância delegada | Materializar assignment e executar | Identidade lógica, capability, tenant, recurso, validade e autorização vinculados; teste negativo pendente |
| Ler dados de módulo | Owner do domínio e policy AIO | PEP no serviço/destino que serve o dado, não apenas na UI ou no motor | Ler somente payload mínimo/referências autorizadas | Evidência por destino de autorização no ponto de leitura; scopes e isolamento multiempresa pendentes |
| Alterar dados de negócio de módulo | Owner do domínio; aprovação adicional conforme criticidade | PEP no SoR/destino; aprovação vinculada a payload/versão antes do efeito | Executar comando autorizado sem se tornar owner | Prova de domínio, pre-effect binding, idempotência, readback e audit trail por operação |
| Aprovar ação sensível, financeira, externa ou de produção | CEO/aprovador com mandato e SoD | Approval service AIO + verificação atômica no ponto de efeito | Não aprova em nome do AIO; recebe referência válida | Aprovação específica a ator/ação/objeto/tenant/ambiente/limites/versão/validade; revogação e replay rejection |
| Conceder, ampliar ou revogar grants | Autoridade AIO/IAM definida; CEO para exceções reservadas | Grant issuer/PEP AIO e destino; propagação/revogação comprovada | Administra apenas grants internos do próprio motor, se delegados | Nenhum grant AIO derivado de role Paperclip; prova de revogação e deny pós-revogação |
| Acessar segredos | Custodiante de segredo sob política M06 | Secret manager e boundary de execução; minimização, TTL e redaction | Consumir apenas segredo necessário ao run autorizado | Prova de scope, TTL, rotação, revogação, logs sem segredo e comportamento pós-injeção |
| Executar MCP/plugin/tool ou integração externa | AIO/M08 + M06; aprovação específica conforme efeito | Gateway/PEP AIO e, novamente, autorização no destino | Invocar somente binding/operation allowlisted e aprovada | Inventário de caminhos alternativos/bypass, identidade do caller, policy decision, audit e deny comprovados |
| Efeito financeiro, compra, billing ou mudança de plano | CEO e autoridade financeira/comercial delegada | Approval + Finance/Commercial SoR + provider antes do efeito | Sem autonomia de compra; execução somente com aprovação específica | Payload/valor/moeda/fornecedor/limite/validade vinculados; prova do estado no ledger/destino |
| Publicação, domínio, DNS, deploy ou produção | CEO/autoridade de release; M06/M11 gates pertinentes | Provider/registrar/deployment target com PEP e aprovação | Não publicar/deploy por decisão autônoma do motor | Target, commit, ambiente, domínio, aprovação, rollback e readback do provider |
| Exportar, migrar, reter ou encerrar tenant | CEO/Legal/owner conforme direitos; M06 e custodians | SoR de cada domínio + export manifest + legal hold/retention controls | Exportar dados operacionais suportados sob pacote aprovado | Manifest completo, omissões, checksums, reconciliação, aprovações e prova de não exclusão indevida |
| Cancelar, pausar, retomar ou retry de execução | AIO policy/owner; motor conforme estado técnico e mandato | Estado esperado + idempotency + fencing + reconciliação antes de retry | Operar lifecycle interno sem contornar autorização | Rejeitar stale fencing token, duplicidade e retry em OUTCOME\_UNKNOWN; evidência dinâmica pendente |
| Ler/alterar configuração administrativa do motor | Administrador autorizado do motor, sob mandato AIO | Admin boundary do Paperclip + segregação de funções + auditoria | Restrito a operadores explicitamente nomeados | Nenhum agente herda admin por default; inventário de grants efetivos e revisão independente pendentes |
| Acesso de suporte / break-glass | Security/CEO conforme severidade e mandato | Grant temporário, purpose-bound, aprovação, logging e revogação no sistema alvo | Sem acesso privilegiado implícito | Prova de identidade, escopo, duração, aprovação, trilha e revogação; SoR de incident/support UNKNOWN |

**Regra de segurança:** o adaptador é uma fronteira de validação e tradução, não substitui o PEP do destino. Uma verificação apenas no adaptador não prova enforcement quando existem APIs diretas, outros adapters, configuração manual, MCP externo, credenciais locais ou caminhos fora do gateway. Para cada efeito, a autorização precisa ser verificada no ponto que efetivamente altera o recurso.

### C. Cinco proteções OEI convertidas em critérios verificáveis

| Proteção | Critério de aceite documental/técnico | Evidência mínima requerida | Estado |
| --- | --- | --- | --- |
| P1 — Identidade e isolamento | Principal autenticado, tenant membership e contexto validados separadamente; nenhum ID de tenant isolado prova membership; negação cross-tenant | Matriz principal × tenant × recurso × operação; issuer/claims; evidência de enforcement em cada serviço/destino; testes negativos autorizados | NOT DEMONSTRATED |
| P2 — Menor privilégio e segregação de funções | Grants limitados por ação/recurso/tenant/ambiente/tempo; executor não aprova o próprio efeito; sem defaults administrativos amplos | Export de permissões efetivas por agente/adapter/runtime; policy version; SoD matrix; deny evidence; revisão independente | PARTIAL / NOT VERIFIED |
| P3 — Aprovação vinculada ao efeito | Approval ligada a ator, ação, objeto, tenant, ambiente, payload hash/versão, limites, validade e policy version; não reutilizável após mudança/revogação | Registro de approval issuer; assinatura/proveniência; pre-effect binding; replay/mismatch/revocation evidence | NOT DEMONSTRATED |
| P4 — Segredos e revogação | Segredos minimizados, scoped, TTL/rotacionáveis; revogação impede novos efeitos; exposição pós-injeção documentada e mitigada | Secret manager e configuração reais; rotação/revogação; prova de deny pós-revogação; inspeção de logs/processo/sandbox | PARTIAL / NOT VERIFIED |
| P5 — Enforcement, auditoria e readback | Todo efeito passa por PEP no destino; bypasses inventariados; evento correlacionado e íntegro; readback autoritativo confirma efeito/ausência; falha ambígua bloqueia retry | DestinationContract por operation; logs do PEP/destino; trace; idempotency/fencing; readback e reconciliação; testes negativos após autorização | NOT DEMONSTRATED |

### D. Dependências de evidência e decisões não inferidas

1. OEI-01 continua NÃO DEMONSTRADO até obter inventário de código/repositórios dos módulos M01–M14 e provar que consumidores AIO não importam SDK/API/schema/IDs/estados Paperclip. A documentação neutra não prova independência implementada.
2. OEI-06 permanece PARCIAL / NÃO VERIFICADO. A matriz define critérios, mas não demonstra configuração real de IAM, PEP, tenant isolation, approvals, secrets, SoD, revocation ou audit.
3. SoRs físicos, System Owners, Records Custodians, Technical Operators e Independent Reviewers permanecem UNKNOWN / NOT APPOINTED quando não há fonte e mandato identificados.
4. Paperclip permanece motor operacional atual APROVADO como escolha arquitetural; sua homologação técnica e ativação continuam condicionadas ao fechamento dos gates. Não confundir seleção com prova de segurança.
5. Nenhum dos 14 módulos pode ser transformado em hierarquia, workspace, departamento ou objeto proprietário Paperclip. M01 e a composição nominal dos 14 seguem reconciliação documental separada; esta matriz não resolve M01.
6. Nenhuma instalação, integração, credencial, grant, teste dinâmico, exportação, migração, deployment ou efeito externo foi executado por este adendo.

### E. Resultado e estados

- **APPROVED:** escopo documental das matrizes autorizado pelo CEO nesta sessão.
- **DOCUMENTED:** matrizes complementares v0.1 registradas.
- **IMPLEMENTED:** somente atualização documental; nenhuma implementação técnica.
- **TESTED:** não realizado.
- **VERIFIED:** readback textual pós-gravação requerido; não equivale a verificação nativa/criptográfica nem a validação técnica.
- **SYNCED:** não realizado.
- **Gaps:** permanecem abertos até evidência específica por entidade, operação, adapter e destino.

## ADENDO — Matriz aprofundada de evidências por operação, motor, adaptador e destino — 2026-11-24

**Estado:** DOCUMENTADO — aprofundamento documental; não implementado nem testado.
**Base:** Paperclip v2026.1117.0 como baseline documental da auditoria REL-001; OEI Contract Pack v0.2; contratos lógicos desta página; matrizes de ownership/SoR e proteções P1–P5.
**Regra de leitura:** “componente documentado” significa que a capacidade aparece na documentação versionada do Paperclip; não significa que esteja configurada, completa ou comprovada em runtime. “Adaptador proposto” descreve o contrato lógico AIO, não código existente. “Destino UNKNOWN” significa que ainda não há DestinationContract concreto, owner ratificado, PEP identificado e autoridade de readback demonstrada.

### 1. Critérios de evidência por operação

Uma operação só poderá ser considerada elegível para fechamento quando a cadeia abaixo estiver identificada, sem lacuna material:

1. **Intenção e autoridade:** request/operation ID canônico AIO, módulo owner, ator, tenant/projeto, escopo, política vigente e aprovação vinculada ao objeto/efeito quando exigida.
2. **Componente do motor:** recurso Paperclip efetivamente envolvido (API/rota, tarefa, grant, execution policy, gateway, adapter/runtime, secret provider, evento), versão e semântica documentada.
3. **Fronteira adaptadora:** contrato AIO versionado, mapeamento de IDs/estados, validação de contexto/escopo, idempotência, correlação e fencing quando aplicável. Hoje é desenho lógico candidato; implementação UNKNOWN.
4. **Destino e enforcement:** sistema que recebe a ação, recurso/rota/objeto e PEP que efetivamente aceita ou rejeita o efeito. O controle no Paperclip ou no adaptador não substitui enforcement no destino.
5. **Feedback autoritativo:** receipt/evento do destino, consulta de readback com cobertura/frescor definidos, correlação com a intenção e reconciliação de resultado.
6. **Prova preservável:** fonte, versão/commit, arquivo/rota/componente, referência/linha quando disponível, data, cobertura, limitações e nível de verificação (documental, código estático, teste autorizado).

### 2. Matriz operação × destino

| ID / operação crítica | Domínio AIO / módulos envolvidos | Destino e objeto | Componente Paperclip documentado (não presumir configuração) | Adaptador AIO — responsabilidade proposta | Enforcement no destino / autoridade | Feedback e readback exigidos | Situação documental e critério |
| --- | --- | --- | --- | --- | --- | --- | --- |
| OP-01 Ler dados de negócio | M02, M04, M07, M09–M14 conforme domínio produtor | SoR do módulo ou sistema de negócio; instância/objeto ainda UNKNOWN por operação | REST API, agente/API key ou JWT, grants/escopo, task/run e logs | Resolver contrato de leitura, identidade lógica, tenant, filtros, minimização, proveniência e correlação; não copiar SoR | PEP/read authorization do SoR; owner/custodian por destino UNKNOWN | Resposta do SoR com identidade da fonte, filtros, paginação/cobertura, timestamp/version e referência do registro | DOCUMENTÁVEL: contrato e campos de evidência. FECHAMENTO técnico exige inventário de destinos, PEP, owners, permissões efetivas e teste de leitura autorizado |
| OP-02 Criar/alterar registro de negócio | M04, M05, M09–M14; owner específico do registro | SoR do domínio; entidade e endpoint UNKNOWN | REST API, grants, tarefa, adapter/runtime, activity/audit events | Validar intenção, digest, schema, escopo, approval\_ref, idempotency\_key e read-before-retry | PEP do SoR deve validar identidade, escopo, estado e autorização no commit; UNKNOWN | Receipt/ID do destino + readback do objeto e versão; confirmar conteúdo efetivamente persistido | DOCUMENTÁVEL: envelope, semântica e oráculo. BLOQUEADO tecnicamente até DestinationContract e prova do PEP/readback |
| OP-03 Criar/editar/atribuir tarefa operacional | M03, M04; M01/AIO Hub mantém coordenação institucional transversal | Paperclip para task operacional; AIO mantém request/mandato canônico | Tasks/issues, dependências, atribuição de agentes, checkout/lease, API e eventos de lifecycle | Mapear task\_id lógico↔ID externo; preservar owner, módulo, escopo, autorização e estado normalizado | Paperclip controla seu objeto operacional; autoridade de criação/escopo institucional continua AIO; API e grants efetivos precisam de validação | Readback da tarefa no Paperclip, actor, company/tenant, campos, atribuição, dependências e evento correlacionado | DOCUMENTÁVEL em nível de contrato e lifecycle. Fechamento técnico exige configuração real, matriz de grants, isolamento e readback de API |
| OP-04 Atribuir agente/capacidade | M03, M04; M06 controla política | Paperclip agent/assignment e runtime associado | Organograma de agentes, papéis, grants, atribuição de tarefas, agent JWT/API key | Resolver logical\_agent\_ref/capability\_ref, allowed\_actions, resource/data scope, validade e autorização AIO; impedir que ID Paperclip seja canônico | PEP de cada recurso/destino chamado pelo agente; grant do Paperclip é camada operacional, não autorização global AIO | Readback de agente, empresa, capability, grants efetivos, runtime e task assignment; reconciliar com registro lógico AIO | DOCUMENTÁVEL: crosswalk e contrato. OEI-01/OEI-06 continuam abertos até prova de independência, menor privilégio e enforcement efetivo |
| OP-05 Chamar ferramenta/API externa | M08, M03, M06; módulo consumidor | API/serviço externo e recurso específico UNKNOWN | Connections, adapters HTTP/webhook/process, tool gateway quando a chamada passa por ele | Exigir catálogo M08, contract\_ref, provider/resource/action, scope, approval, idempotência, correlação e classificação de conteúdo não confiável | PEP do provedor/API e controles de credencial/escopo; gateway Paperclip não cobre automaticamente caminhos externos ou manuais | Receipt do provedor + consulta independente ao recurso; logs correlacionados; tratar timeout como OUTCOME\_UNKNOWN | DOCUMENTÁVEL: classes e oráculos. BLOQUEADO até inventário por ferramenta, rota, credencial, PEP e cobertura de todos os caminhos |
| OP-06 Chamada MCP | M08, M03, M06 | Servidor MCP específico, ferramenta e recurso; lista concreta UNKNOWN | MCP Tool Gateway, profiles/bindings/policies (allow, block, require\_approval, rate\_limit, trust\_rule), MCP endpoint e clientes/adapters | Fixar servidor/tool/resource allowlist, identidade, contexto, approval\_ref, payload digest, limites e correlação; não permitir bypass ao gateway exigido | Enforcement no gateway apenas para chamadas mediadas por ele; endpoint MCP/clients externos e caminhos manuais requerem PEP próprio no destino | Tool result + event/audit, identidade, servidor, ferramenta, recurso, parâmetros autorizados e readback do efeito no destino | DOCUMENTÁVEL: distinção gateway vs caminhos não mediados. G08 só fecha tecnicamente com inventário completo e evidência por caminho/destino |
| OP-07 Acessar/usar segredo | M03, M06, M08; owner do segredo | Secret provider e consumidor (agent/runtime/host remoto) | Secret references, local\_encrypted, providers externos, strict mode, injeção no consumidor | Passar somente secret\_ref e escopo; nunca valor em contrato/log; registrar finalidade, consumidor, validade e revogação | PEP do secret manager + identidade do workload; após injeção, o consumidor pode ler/copiar o valor; não presumir proteção pós-entrega | Auditoria do secret manager, identidade/escopo, versão, rotação/revogação e evidência de não exposição em logs conforme política | DOCUMENTÁVEL: limites e fluxo. Fechamento técnico exige provider real, custody, rotação/revogação, restore e validação do consumidor |
| OP-08 Solicitar/decidir aprovação | CEO/owner do domínio, M06; todos os módulos conforme efeito | Approval record AIO e objeto/efeito de destino | Paperclip Execution Policy/approval por issue, approver e estado operacional | Criar ApprovalReference AIO ligada a ator, objeto, ação, purpose, payload hash, limites, validade e revogação; decisão não dispara execução sozinha | Autoridade AIO/CEO ou approver formal; PEP no destino revalida aprovação imediatamente antes do efeito | Readback do registro de aprovação AIO + prova de que o destino recebeu/revalidou exatamente a mesma referência/digest | DOCUMENTÁVEL: separação aprovação/execução e campos. G05 permanece parcial; aprovação Paperclip não prova SoD/aprovação AIO universal |
| OP-09 Conceder/revogar grant/permissão | M06, M03, M08; owner do recurso | Paperclip company/agent/user/resource ou sistema de destino | Roles, grants explícitos, instance admin, permission engine | Mapear política AIO para grant mínimo temporário; registrar solicitante/aprovador, escopo, motivo, expiração e revogação | PEP do recurso deve aplicar grant e negar após revogação; Paperclip grants são próprios da plataforma e não substituem PEP externo | Readback de grants efetivos antes/depois, ator, escopo, validade e teste de negação autorizado | DOCUMENTÁVEL: matriz de permissões. Não fechar G02/G04/G05 sem inventário de grants efetivos, revogação e evidência técnica por recurso |
| OP-10 Compra, pagamento, contratação ou cobrança | M09, M10; CEO e owner financeiro; M06 | Banco, gateway, ERP, marketplace ou provedor de cobrança; todos UNKNOWN | Cost tracking/budgets/hard stops do Paperclip são telemetria/limite operacional, não autorização financeira AIO | Tratar como efeito financeiro de alto impacto: pedido, fornecedor, valor/moeda, limite, beneficiário, approval\_ref, idempotência e conciliação | PEP financeiro/bancário e autoridade legal/financeira independente; nenhum destino identificado ou autorizado nesta matriz | Confirmação do provedor financeiro + extrato/ledger independente e reconciliação de valor, moeda, beneficiário e status | DOCUMENTÁVEL: requisito de dupla evidência e aprovação. Sem DestinationContract e autorização específica, operação não elegível; nenhum efeito autorizado |
| OP-11 Publicar, enviar comunicação ou disponibilizar conteúdo | M05, M11, M12, M13, M14; owner de conteúdo/destino | CMS, rede, email, canal ou portal; destino UNKNOWN | API/adapters, tasks, approvals, plugins/connections quando usados | Exigir versão/digest final, audiência, canal, janela, classificação, approval\_ref e chave de idempotência | PEP do canal/CMS valida identidade, publicação e escopo; aprovação editorial AIO não substitui enforcement do destino | ID/receipt de publicação/envio + readback público/privado conforme canal, destinatários/cobertura e versão publicada | DOCUMENTÁVEL: envelope/aceite. Fechamento técnico exige destino e prova de publicação/recall/visibilidade |
| OP-12 Deploy, alterar configuração ou ambiente | M04, M05, M06, M08, M11; CEO para produção | Repositório, CI/CD, cloud, runtime ou ambiente; UNKNOWN | Process/HTTP adapters, connections, tasks, grants; sem prova de integração CI/CD específica | Distinguir artefato, ambiente, change request, aprovação, janela, plano de rollback, digest e autorização de destino | PEP de repo/CI/cloud/produção; controles AIO não substituem IAM/proteções do ambiente | Pipeline receipt, commit/artifact digest, deployment ID, configuração efetiva, health/readback e rollback evidence | DOCUMENTÁVEL: critérios e cadeia. Não autorizado nesta fase; exige aprovação específica e validação técnica independente |
| OP-13 Exportar/migrar dados e histórico | M02, M03, M09–M11, M14; owners dos SoRs | Paperclip export/import e SoRs dos módulos/destinos | Export/import de organização, DB, uploads/workspaces e registros operacionais; documentação aponta omissões | Gerar MigrationPackage neutro, mapping de IDs, checksum, relações, histórico, aprovações, omissões e exceções; segredos não exportados em claro | Owner/SoR de origem e destino, controle de acesso e validação de integridade; destino de migração UNKNOWN | Inventário antes/depois, checksums, contagens, relações, omissões, reconciliação e aceite dos owners | DOCUMENTÁVEL: pacote/omissões conhecidas. Fechamento técnico exige ensaio autorizado, cobertura e reconciliação; export Paperclip não equivale a portabilidade completa |
| OP-14 Retry, reprocessar, cancelar ou retomar | M03, M04, M06; owner da operação | Task/run Paperclip e destino original do efeito | Lifecycle de tasks/runs, lease/checkout, estados e eventos | Manter operation\_id/idempotency\_key, attempt\_id, fencing e estado OUTCOME\_UNKNOWN; read-before-retry e bloquear repetição quando efeito incerto | PEP do destino valida autorização, fence e deduplicação no ponto do efeito; engine lifecycle sozinho não prova ausência de efeito | Readback autoritativo do destino, estado do run e reconciliação por operation\_id; registrar PARTIAL/UNKNOWN/CONFLICT | DOCUMENTÁVEL: máquina de estados e oráculos. AUD9-01/AUD9-02 bloqueiam prova de não envio/efeito e retry seguro |
| OP-15 Configurar empresa, políticas, adapters ou administração | M03, M06, M08; CEO/owner de plataforma | Configuração Paperclip, tenant/company, gateway, runtime ou destino | Company/instance admin, roles/grants, settings, gateway profiles e adapters | Separar policy AIO de configuração do motor; versionar change, approver, escopo, diff, validade e rollback | PEP administrativo do sistema alterado; instance admin não equivale a autoridade AIO e requer controle separado | Readback do diff/config efetiva, identidade do admin, policy version e logs de alteração | DOCUMENTÁVEL: ownership e trilha. Fechamento técnico exige configuração real, menor privilégio e evidência de enforcement |
| OP-16 Break-glass / exceção emergencial | M06, CEO, owner do destino; qualquer módulo afetado | Sistema efetor específico, UNKNOWN | Não há mecanismo universal de break-glass AIO comprovado na documentação consultada | Não tratar ausência de mecanismo como permissão; exigir identidade individual, justificativa, escopo mínimo, prazo, approval/exception\_ref e reconciliação pós-evento | PEP do destino deve permitir somente exceção formal e auditável; mecanismo/owner UNKNOWN | Evento imutável, notificação, evidência do efeito, revogação automática/confirmada e revisão independente | DOCUMENTÁVEL: requisitos. Não demonstrado/sem autorização; não pode ser considerado disponível |
| OP-17 Criar/alterar agente, runtime ou conexão | M03, M06, M08; CEO/owner técnico | Paperclip agent/runtime/connection ou provider externo | Agents, adapters, runtime management, connections, plugins e grants | Validar capability, trust level, runtime, data scope, connector scopes, policy, approval e provenance; impedir privilégio implícito | PEP de Paperclip para objetos internos e PEP do provider para conexões externas; plugin é código confiável do host, não sandbox rígido | Readback de configuração, grants, secret refs, runtime, connection scopes, audit events e destino externo | DOCUMENTÁVEL: fronteiras e requisitos. G07/G08/G04 permanecem sem fechamento técnico até evidência por adapter/runtime |
| OP-18 Fechar tarefa e aceitar resultado | M03, M04, M11 e módulo de domínio que recebe o resultado | Paperclip task/run + SoR/artefato do domínio | Task lifecycle, artifacts, activity log, run/session logs e approval/review | Separar SUCCEEDED técnico, RESULT\_EVIDENCE e domain\_acceptance; mapear critérios e evidências ao owner do domínio | Owner do domínio/M11 aceita qualidade/resultado; Paperclip não é autoridade de aceite de negócio | Readback do artefato no SoR, checks independentes, aceite atribuível, versão e limitações | DOCUMENTÁVEL: distinção de estados. Fechamento técnico exige prova do artefato/destino e aceite de domínio independente |

### 3. Cobertura dos 14 módulos — sem alterar o inventário

| Módulo preservado | Operações desta matriz que podem afetá-lo | Regra de ownership/evidência |
| --- | --- | --- |
| M01 — definição histórica “AIO Hub — Command & Orchestration” | Todas as operações como capacidade transversal; não é destino nem motor | AIO Hub conserva autoridade institucional. M01 continua em reconciliação; esta matriz não o renomeia, remove ou substitui |
| M02 — AIO Second Brain | OP-01, OP-02, OP-13, OP-18 | Registros/memória e proveniência sob autoridade AIO; Paperclip Memory/Knowledge não substitui o SoR |
| M03 — Agent Ecosystem | OP-03, OP-04, OP-05, OP-06, OP-07, OP-09, OP-14, OP-15, OP-17, OP-18 | Identidades lógicas/capacidades AIO; Paperclip mantém somente IDs/estado operacional externo mapeado |
| M04 — Digital Ops | OP-01 a OP-05, OP-11 a OP-15, OP-18 | Operações e processos de domínio; motor executa delegação e devolve evidência |
| M05 — Universal Product Factory | OP-02, OP-11, OP-12, OP-18 | Produto/artefato e lifecycle permanecem com owners AIO; publicação/deploy exigem destinos explícitos |
| M06 — Security & Risk | OP-01 a OP-18, como política/assurance transversal | Define requisitos e avalia evidência; PEP deve existir no ponto do efeito e não pode ser presumido |
| M07 — Decision Intelligence | OP-01, OP-02, OP-18 | Dados e decisões dependem de SoRs de domínio e proveniência; decisão reservada não migra para o motor |
| M08 — Integration & Tool Center | OP-05, OP-06, OP-07, OP-09, OP-12, OP-15, OP-17 | Mantém catálogo e contratos técnicos; não se torna autoridade institucional nem custodiante presumido de segredos |
| M09 — Organization Management | OP-01, OP-02, OP-10, OP-13, OP-18 | SoRs de negócio/portfolio permanecem nos owners do domínio; operação financeira requer controle independente |
| M10 — Financial & Resource Intelligence | OP-01, OP-02, OP-10, OP-13, OP-18 | Custos do Paperclip são dados operacionais; reconciliação financeira depende de fonte de cobrança/ledger independente |
| M11 — Product Lifecycle & Quality Management | OP-02, OP-11, OP-12, OP-13, OP-18 | Critérios de qualidade/aceite e evidência do produto não são substituídos pelo status SUCCEEDED do motor |
| M12 — Customer & Partner Experience | OP-01, OP-02, OP-05, OP-11, OP-18 | Dados de clientes/parceiros exigem SoR, escopo e canal identificados; sem presumir integração |
| M13 — Growth & Market Intelligence | OP-01, OP-02, OP-05, OP-11, OP-18 | Fonte externa e destino de publicação precisam de proveniência, permissão e readback |
| M14 — Innovation & Research | OP-01, OP-02, OP-05, OP-06, OP-13, OP-18 | Fontes, artefatos e resultados de pesquisa preservam proveniência e direitos; Paperclip não é repositório canônico |

### 4. Regra de classificação da evidência

- **D0 — requisito documentado:** controle, contrato ou critério descrito; não prova implementação.
- **D1 — fonte documental versionada:** componente/semântica identificado em documentação fixada por release; não prova configuração efetiva.
- **S1 — código estático inspecionado:** rota/componente/PEP identificado em commit fixado; não prova runtime.
- **T1 — teste técnico autorizado:** comportamento observado com escopo, versão, método, dados e resultado reproduzíveis.
- **V1 — verificação independente:** evidência revisada por autoridade distinta do executor/implementador, com critério e readback.
- Ausência de evidência recebe **UNKNOWN / NOT DEMONSTRATED**, nunca pontuação positiva. Evidência de uma camada não comprova outra camada.

### 5. Destinos prioritários a identificar para completar os DestinationContracts

1. **Paperclip control plane:** API, banco e objetos internos de empresa/agente/tarefa/grant/approval/connection/runtime; definir quais dados são apenas operacionais e qual endpoint é readback.
2. **AIO SoRs:** registros de decisão/aprovação, identidade lógica, agentes/capacidades, catálogo de ferramentas, registros dos 14 módulos, auditoria/ANOA. O registro físico e owner por entidade continuam a confirmar.
3. **MCP servers e ferramentas:** inventário servidor × ferramenta × recurso × operação × credencial × caminho de chamada.
4. **Runtimes/adapters:** process, HTTP/webhook, CLI e adapters customizados, com host, identidade, filesystem, rede/egress, secret scope e isolamento.
5. **Serviços externos de domínio:** APIs, bancos, CMS, email, canais, provedores financeiros, repositórios e ambientes de deploy; nenhum endpoint específico é assumido nesta matriz.
6. **Secret providers e telemetria:** provider, custodiante, região, retenção, destinos de dados e mecanismo de revogação; UNKNOWN até identificação.

### 6. Gates que podem e não podem fechar apenas documentalmente

| Gate | Fechamento documental possível | Evidência técnica ainda obrigatória | Situação atual após esta matriz |
| --- | --- | --- | --- |
| OEI-01 Independência arquitetural | Definir contratos neutros, ownership, SoRs lógicos, proibição de dependência proprietária e crosswalk dos 14 módulos | Inspecionar repositórios/código dos módulos e provar ausência de dependência direta; validar mapeamentos/adaptador | PARTIAL / NOT DEMONSTRATED |
| OEI-02 Contratos versionados | Definir envelopes, campos, estados, versionamento, compatibilidade e regras de erro | Validar schemas/serialização e compatibilidade implementada em adaptador/motor | DOCUMENTED CANDIDATE; não implementado |
| OEI-03 Adaptador substituível | Definir responsabilidades, limites, interface e mapeamento | Provar em código e execução que consumidor AIO não depende do SDK/API do motor | DOCUMENTED CANDIDATE; não implementado |
| OEI-04 Portabilidade/migração | Definir MigrationPackage, campos, omissões, checksums e reconciliação | Export/import autorizado, integridade, relações, históricos e reconciliação ponta a ponta | DOCUMENTED CANDIDATE; não testado |
| OEI-05 Continuidade/rollback | Definir plano, estados incertos, cutover, rollback e ownership | Ensaio autorizado com tarefas em andamento, falha, recuperação e rollback | DOCUMENTALMENTE ESPECIFICÁVEL; não testado |
| OEI-06 Segurança preservada | Definir matriz operação/destino, controles, owners, PEPs e critérios de aceite | Identificar PEP real por efeito; provar identidade, isolamento, menor privilégio, SoD, aprovação, segredo, revogação e auditoria | PARTIAL / NOT VERIFIED |
| OEI-07 Comparabilidade de motores | Definir rubrica comum, perfil de capacidade e evidência exigida | Aplicar mesma rubrica técnica aos candidatos em versões fixadas | DOCUMENTALMENTE ESPECIFICÁVEL; sem homologação |
| OEI-08–OEI-12 | Requisitos, critérios, cenários, ownership, evidência e decisões podem ser detalhados em documentos | Dependendo do gate: inspeção estática, teste técnico autorizado, readback de destino e/ou revisão independente | OPEN; não declarar fechamento por documentação apenas |

### 7. Resultado e bloqueios

- A matriz agora cobre 18 operações críticas e os 14 módulos sem alterar o inventário ou resolver M01 por inferência.
- Nenhum destino de negócio foi presumido. Para as operações externas, o PEP, owner, SoR físico, DestinationContract e autoridade de readback permanecem UNKNOWN até identificação e ratificação.
- O Paperclip é o motor operacional atual escolhido pelo CEO, mas suas capacidades documentadas não provam enforcement em cada destino. AIO Hub mantém autoridade institucional; adaptador permanece especificação candidata e substituível.
- A matriz permite avançar documentalmente em OEI-01/02/03/04/05/06/07, mas não fecha gates que dependem de código, configuração, teste, readback real ou revisão independente.
- AUD9-01 e AUD9-02 permanecem P0 OPEN: ausência de prova engine-specific de fencing/ownership no ponto protegido e ausência de DestinationContracts concretos por destino/operação.
- Não houve instalação, integração, coleta de credenciais, grants, configuração, execução de agente, teste dinâmico, efeito externo, migração ou deployment.

**Estados:** APPROVED — escopo documental desta etapa; DOCUMENTED — matriz aprofundada nesta página; IMPLEMENTED — somente registro documental; TESTED — não executado; VERIFIED — readback do conteúdo a confirmar após gravação; SYNCED — não realizado.

**Próxima ação documental:** preencher o inventário de destinos reais por operação, começando pelos fluxos que já aparecem na documentação AIO e Paperclip, e vincular cada linha a rota/componente/arquivo/versão/owner/SoR/PEP/readback. Onde não houver fonte concreta, manter UNKNOWN e registrar o bloqueio sem inventar uma implementação.

## ADENDO — Descoberta documental de referências de destino e route families — 2026-11-24

A descoberta documental foi registrada no [AIO Hub — Destination Contract Registry v0.1 — Initial Inventory](https://app.notion.com/p/40afd84ad777815b80efd6bbe4368eb1), ADENDO 13.

### Resultado reconciliado

- A decisão D-AUD9-02-SCOPE-001 de manter o escopo selecionado vazio foi preservada. Esta etapa autorizou somente identificar referências em documentos existentes; não selecionou destinos nem operações.
- Destinos AIO Hub selecionados: 0. DestinationContracts concretos: 0. Owners, SoRs físicos, PEPs downstream e readbacks externos confirmados: 0 nesta descoberta.
- Referências identificadas: Paperclip (motor interno escolhido), GitHub (source/version control), Base44 (protótipo), Vercel (hosting/deployment control plane), Notion (repositório documental), Box/Dropbox (arquivos/arquivo), além de exemplos genéricos MCP (Postgres, vector index e GitHub issues). Nenhuma dessas referências foi promovida automaticamente a destino.
- Paperclip v2026.1117.0 teve o arquivo server/src/app.ts fixado e consultado. Foram mapeadas as route families companyRoutes, agentRoutes, issueRoutes, approvalRoutes, secretRoutes, routineRoutes, costRoutes, activityRoutes, environmentRoutes, executionWorkspaceRoutes, emailRoutes, chatChannelRoutes, toolAccessRoutes e mcpGatewayProtocolRoutes sob /api.
- As rotas internas do Paperclip não comprovam PEP no destino downstream. A API Issues/Agents encontrada em documentação v2026.1106.0 foi identificada como versão documental anterior à baseline de código v2026.1117.0; essa diferença foi preservada.
- O inventário por OP-01..OP-18 separa componente Paperclip, destino real, owner, SoR, PEP, feedback/readback e conclusão. Onde não há evidência, UNKNOWN.
- AIO adapter permanece especificação documental, não implementação. Paperclip mantém SoR de seus objetos operacionais, não autoridade institucional nem SoR global de negócio.

### Limites

Nenhum acesso live, credencial, grant, configuração, integração, dispatch, teste, migração, publicação, deployment ou efeito externo foi executado. Não se alterou a decisão de escopo zero nem os gates condicionais já registrados.

**Estados:** APPROVED — descoberta documental read-only; DOCUMENTED — adendo no Destination Registry e este resumo; IMPLEMENTED — somente atualização documental; TESTED — não executado; VERIFIED — readback pendente; SYNCED — não realizado.

## Readback — descoberta documental de destinos — 2026-11-24

Fetch pós-gravação confirmou o resumo da descoberta, a preservação de zero DestinationContracts e o vínculo com o Destination Registry. **VERIFIED:** readback textual confirmado. Não é verificação técnica ou independente de componentes/destinos. **TESTED:** não executado. **SYNCED:** não realizado.

## ADENDO — Ownership / SoR por domínio vinculado às 18 operações — 2026-11-24

A matriz operacional e de nomeação foi registrada no [Destination Contract Registry v0.1](https://app.notion.com/p/40afd84ad777815b80efd6bbe4368eb1), ADENDO 15. O resultado preserva:

- autoridade CEO/Office/Hub separada conforme CEO-01 e limites BOC-01/02;
- ownership de dados no domínio produtor; M02 indexa referências; M10 análise derivada; M12 experiência; M08 metadados/contratos; M06 requisitos de segurança;
- ERDP-CD-02 Alternativa A aprovada como framework, mas sem nomeação/aceite de titulares;
- SOR-01..17 como disposições documentais aprovadas, sem SoRs/instâncias concretas, providers, owners ou custodians automaticamente ratificados;
- destino externo, PEP, método de readback e instância permanecem UNKNOWN por operação onde a evidência não existe.

**Contagem:** 18/18 operações reconciliadas documentalmente; 0 nomeações novas; 0 SoRs concretos externos ratificados; 0 DestinationContracts; 0 testes. AUD9-02 continua OPEN/P0 e a decisão de escopo zero permanece vigente.

## Readback — ownership/SoR por operação — 2026-11-24

Fetch confirmou o resumo, 18/18 operações reconciliadas documentalmente, zero nomeações, zero SoRs externos ratificados, zero DestinationContracts e AUD9-02 OPEN/P0. **VERIFIED:** readback textual confirmado; nenhuma validação técnica realizada.

## ADENDO — Extensão do OEI Contract Pack v0.3 — seleção multi-engine e perfis de provedor — 2026-11-23

**Estado:** CANDIDATO DOCUMENTAL v0.3; extensão append-only do OEI Contract Pack v0.2. Não é schema técnico ratificado, interface implementada, integração ou autorização operacional.

### 1. Princípio

Os contratos AIO devem aceitar mais de um provedor operacional e distinguir motor de orquestração de ambiente de desenvolvimento/execução. A seleção do provedor é atributo do contexto autorizado da Run/WorkRequest, não dependência global dos módulos.

### 2. Entidades lógicas adicionais

| Entidade | Finalidade | Autoridade |
| --- | --- | --- |
| AIO.EngineProviderProfile | Descrever produto/provedor, papel (orchestrator, ADE, execution-host), versão, capabilities, restrições e estado de avaliação | Catálogo AIO/M08 |
| AIO.EngineSelection | Registrar seleção por projeto/workflow/Run, justificativa, alternativa, validade e autoridade | AIO/owner do domínio conforme mandato |
| AIO.EngineBinding | Mapear IDs lógicos AIO a IDs externos e versão de adapter/provider | Adaptador sob controle AIO |
| AIO.EngineStateSnapshot | Capturar estado externo observado, timestamp, origem, correlação e confiança | Adaptador; não substitui SoR de domínio |
| AIO.EngineHandoff | Registrar transferência explícita de execução entre motor e ADE, com estado, owner, checkpoint e evidência | AIO; um único dispatcher por Run |
| AIO.EngineEvidenceRef | Referenciar logs, diffs, outputs, custos e evidências sem transferir o SoR | AIO/EIP e domínio owner |

### 3. Campos mínimos propostos para EngineSelection

selection\_id, contract\_version, work\_request\_id, run\_id, provider\_id, provider\_version, provider\_role, adapter\_id, adapter\_version, capability\_profile, authority\_mode, state\_owner, external\_id\_mapping\_ref, authorization\_ref, policy\_ref, approval\_ref, scope\_ref, valid\_from, expires\_at, fallback\_provider\_id, handoff\_ref, correlation\_id, idempotency\_key, fencing\_token, evidence\_refs.

Campos são envelope lógico; não constituem JSON Schema, API ou implementação.

### 4. Invariantes obrigatórias

1. Uma única autoridade operacional de scheduling/dispatch por Run.
2. Nenhum módulo AIO importa SDK/API/schema/ID proprietário de Paperclip ou Orca.
3. AIO mantém autoridade institucional; cada módulo mantém seu SoR de domínio.
4. Um ADE/IDE pode ser host de execução subordinado sem se tornar autoridade de aprovação ou SoR global.
5. Estado externo é observado/projetado; estado de negócio permanece no domínio AIO.
6. Troca de motor exige checkpoint, reconciliação, idempotência, fencing, exportação e readback; não assumir portabilidade automática.
7. Fallback só ocorre após determinar se houve efeito anterior; OUTCOME\_UNKNOWN bloqueia retry/dispatch concorrente.
8. Seleção de motor não concede credenciais, grants, permissões ou autorização de efeitos.
9. Workflows podem escolher provedores distintos; a escolha e sua validade precisam ser explícitas e auditáveis.
10. Falha do adapter, indisponibilidade ou timeout não autorizam dispatch paralelo em outro motor sem reconciliação.

### 5. Perfis iniciais de avaliação (não homologados)

- paperclip-control-plane: Paperclip como motor de orquestração operacional; estado operacional de tarefas/runs no Paperclip, com projeção/reconciliação AIO.
- orca-ade-workbench: Orca como ambiente IDE/ADE e host de agentes/worktrees; autoridade de orquestração externa precisa ser definida por Run.
- orca-experimental-orchestrator: camada Runs/Tasks/Dispatches/workers/decision gates de Orca; marcada EXPERIMENTAL e não elegível a produção/homologação até revisão de estabilidade, interfaces e controles.
- paperclip-plus-orca-workbench: hipótese de complementaridade em que Paperclip controla lifecycle/dispatch e Orca oferece worktrees/terminais/sessões; NÃO INTEGRADO, NÃO TESTADO, depende de prova de interface e ownership sem duplicidade.
- aio-native-orchestrator: apenas perfil futuro de compatibilidade, não implica construir motor próprio nem decisão de fazê-lo.

### 6. Requisitos de segurança específicos de Orca

A documentação oficial consultada descreve flags de bypass de permissões em novos lançamentos de alguns agentes e modos configuráveis Manual/Yolo. O perfil AIO deve exigir Manual e comprovar que nenhum argumento/flag efetiva bypass de aprovação ou sandbox. Plugins, MCP, bot connectors, browser, terminal, filesystem, remote hosts, pairing tokens, telemetry e AI-provider data flows precisam de revisão por versão. Remote Orca Servers estão em Beta segundo a documentação consultada. Nada disso foi configurado ou testado.

### 7. Compatibilidade e status

Paperclip e Orca não são equivalentes por categoria. Paperclip é apresentado como control plane de organização/orquestração; Orca é ADE/IDE com recursos de orquestração multiagente experimentais. AIOX permanece framework de engenharia distinto. O AIO Hub continua autoridade institucional.

**Estado do pacote:** v0.3 CANDIDATO DOCUMENTAL; não ratificado; não implementado; não testado. AUD9-01/AUD9-02 e gates OEI permanecem nos estados registrados; este adendo não os fecha.

**Readback — extensão OEI Contract Pack v0.3:** fetch pós-gravação confirmou entidades lógicas, campos propostos, invariantes, perfis Paperclip/Orca e controles específicos de segurança. **VERIFIED:** presença e conteúdo textual confirmados; schemas não ratificados, não implementados e não testados.

## ADENDO — UTI como princípio superior e OEI como especialização — 2026-11-23

**Decisão do CEO:** Universal Technology Independence (UTI) APPROVED como princípio transversal. UTI amplia Universal Tool Freedom e governa a substituibilidade de todos os componentes tecnológicos externos do AIO Digital Office. OEI permanece especialização para motores de orquestração, sem ser substituído.

### Requisitos universais a refletir nos contratos

- Provider-neutral contracts e IDs lógicos AIO para todas as categorias de tecnologia relevantes.
- Capability/provider profiles distinguem framework de engenharia, control plane/orchestrator, IDE/ADE, execution runtime, modelo/provedor de IA, storage/data provider e infraestrutura.
- EngineBinding/ToolBinding mapeiam IDs externos e versões sem expor IDs proprietários aos módulos AIO.
- SoR, owner, custódia, exportação, retenção e autoridade de readback devem ser declarados por entidade e domínio.
- PortabilityPackage deve registrar conteúdo exportado, schemas/versões, mappings, relações, histórico disponível, omissões, checksums quando aplicáveis, limitações e procedimento de importação/reconciliação.
- ExitPlan deve identificar dependências, pré-condições, cutover, coexistência permitida, rollback, revogação e critério de desativação.
- Substituição preserva security invariants: identidade, isolamento, menor privilégio, SoD, aprovação por efeito, segredos, revogação, auditoria e evidência.
- Uma substituição não pode transferir autoridade institucional nem mudar SoR de domínio por efeito colateral.
- A abstração é proporcional à criticidade; não exigir adaptador universal para toda ferramenta nem duplicação de fornecedores sem justificativa.

### Escopo além de orquestração

UTI aplica-se a AIOX/frameworks de engenharia, Paperclip/control planes, Orca/IDEs-ADEs, runtimes, agentes, modelos, bancos, armazenamento, infraestrutura, conectores e observabilidade. Os contratos OEI existentes continuam válidos para Run, EngineSelection, EngineBinding, EngineStateSnapshot, EngineHandoff e EngineEvidenceRef; devem ser entendidos como especialização do UTI.

### Estado

UTI APPROVED; extensão DOCUMENTED CANDIDATE; contratos/schema não ratificados, não implementados e não testados. Este adendo não fecha gates técnicos, não homologa fornecedores e não autoriza integração ou migração.

## Adendo de reconciliação — AIO Hub / Hub Platform / M01 e estado do OEI — 2026-11-23

Esta fonte contém contratos lógicos históricos e o OEI Contract Pack v0.2, candidato documental. Sua leitura vigente deve considerar a distinção:

- **AIO Hub:** capacidade transversal institucional de inteligência organizacional, comando, controle e coordenação; não é motor de execução.
- **Hub Platform:** domínio técnico compartilhado; **Hub Platform Runtime** é fronteira lógica técnica de contexto, policy/enforcement, execução e traces, ainda sem instância/SoRs comprovados.
- **AIO Compatibility & Adapter Layer:** capacidade técnica de compatibilidade/adaptação sob governança AIO; não é novo módulo nem autoridade institucional concorrente.
- **Orchestration Engine:** motor operacional especializado e substituível; executa somente capacidades delegadas, com uma única autoridade de scheduling/dispatch por Run.
- **M01:** mandato funcional ratificado em 2026-11-23 como Catálogo Funcional e Coordenação de Módulos. A menção anterior “M01 em reconciliação” deve ser entendida como status histórico do mandato; o mandato funcional está APPROVED, mas owner, registry/SoR físico, contratos finais, nomeação DO-M01 e BOC técnico/Security permanecem pendentes. O rótulo histórico oficial M01 é preservado até decisão separada de nomenclatura.

O Hub Platform Runtime não é AIO Hub, M01, Adapter Layer ou motor operacional específico. O Hub Console administra a plataforma técnica; Portal apresenta/navega. Os contratos e estados deste documento permanecem lógicos/draft até ratificação.

**Estado do OEI:** princípio UTI/OEI e direção de substituibilidade aprovados no escopo documental; OEI Contract Pack v0.2 é candidato para ratificação, não schema técnico ratificado; gates OEI e testes permanecem conforme seus registros.

**Fontes:** [ARQ-001 — Arquitetura Consolidada do AIO Digital Office — v1.0](https://app.notion.com/p/408fd84ad77781cf8a33ed861dddfe98); [AIO-W0-P01-AUTHORITY-SOR-REQUEST-PACK-001 — Authority Designation & SoR Evidence Requests v0.1](https://app.notion.com/p/412fd84ad7778109b3b8c7c5b9bdf126); [AIO-IF-RECON-001 — Global Interface Contract Reconciliation — v0.1 Draft](https://app.notion.com/p/410fd84ad777817da401e2059021e793).

**Estados:** DOCUMENTED — adendo de reconciliação; VERIFIED — readback pendente; IMPLEMENTED — somente documentação; TESTED — não executado; SYNCED — não realizado.

## ADENDO — Perfil lógico Herdr e contratos de coexistência — 2026-11-24

**Decisão:** CEO-HERDR-SELECT-DEC-001 — Herdr selecionado arquiteturalmente para compor a capacidade AIO de gerenciamento de sessões e terminais de agentes.

### Perfil lógico no catálogo de engines

Adicionar o perfil documental `herdr-agent-session-runtime` à família de EngineProviderProfile:

- **Tipo:** agent-session-runtime / terminal-session-manager.
- **Capabilities:** terminal/workspace session management; process supervision; detach/reattach; session-state observation; agent CLI session support; session automation.
- **Consumidores previstos:** ferramentas e agentes de engenharia, inclusive o ecossistema de desenvolvimento que utiliza Orca ADE, sujeitos à prova de compatibilidade.
- **Autoridade de estado:** Herdr pode expor estado de suas sessões/processos; não é SoR global de Agent, Task, Workflow ou Run AIO. A autoridade de cada dado deve ser definida por domínio e contrato.
- **Handoff:** EngineHandoff pode referenciar sessão Herdr, processo, workspace, checkpoint e evidência, sem transferir autoridade de dispatch ou SoR de domínio.
- **Evidência:** EngineStateSnapshot e EngineEvidenceRef podem referenciar estado observado, logs, outputs e resultados; não substituem Audit Ledger nem ANOA.
- **Seleção:** EngineSelection registra Herdr por projeto/workflow/Run e escopo de capacidade; a seleção da ferramenta não cria destino externo nem autoriza integração.

### Relação com os perfis existentes

| Perfil | Papel | Relação |
| --- | --- | --- |
| paperclip-control-plane | Control plane operacional | Despacha a Run quando designado; não delegar dispatch concorrente ao Herdr |
| orca-ade-workbench | IDE/ADE e ambiente de execução | Pode coexistir com Herdr; integração direta pendente de prova |
| orca-experimental-orchestrator | Orquestração experimental | Só pode ser autoridade única de dispatch se expressamente selecionado para a Run |
| **herdr-agent-session-runtime** | **Gerenciamento de sessões e terminais** | **Componente selecionado; sem autoridade de scheduler/dispatcher** |

### Invariantes de contrato

1. Um dispatcher efetivo por Run.
2. Nenhum módulo AIO importa SDK/API/schema/ID proprietário Herdr ou Orca diretamente; eventual acesso ocorre por adaptador/contrato AIO aprovado.
3. AIO mantém autoridade institucional e cada domínio conserva seu SoR.
4. Herdr session ID/process ID/workspace ID são referências técnicas externas, não agent\_id, task\_id, run\_id ou identidade AIO.
5. Compatibilidade, autenticação, isolamento, segurança, readback, recuperação e exportação devem ser demonstrados antes de homologação.

**Estado:** perfil e fronteiras DOCUMENTADOS; nenhum schema/API/adapter foi ratificado ou implementado; Herdr–Orca NÃO TESTADO; nenhum runtime, grant, destino ou integração criado.

## ADENDO — Matriz de contratos e handoffs para Orca + Herdr — 2026-11-24

### Objetos lógicos a preservar (sem ratificar schemas)

| Contrato/objeto | Produtor lógico | Consumidor lógico | Conteúdo mínimo a documentar | Restrição |
| --- | --- | --- | --- | --- |
| EngineSelection | AIO Run/coordenação | Adaptadores de ferramentas | provider, capability, scope, versão, authority mode | Seleção não concede grant nem instala ferramenta |
| EngineBinding | Adaptador aprovado | Run/execução | Run ID, provider ref, workspace/session ref, binding status | IDs externos são referências, não SoR AIO |
| EngineStateSnapshot | Adaptador/provedor | AIO/ANOA autorizado | timestamp, provider, session/process state, freshness, source | Estado observado não prova aceite |
| EngineHandoff | Dispatcher/execução | Próximo executor/etapa | origem/destino, sessão/workspace refs, checkpoint, artefatos, approval binding | Handoff não transfere dispatch authority |
| EngineEvidenceRef | Provedor/adaptador | Audit/QA/ANOA | URI ou locator, digest quando disponível, provenance, sensitivity, retention | Não substitui Audit Ledger nem SoR AIO |
| RunDispatchAuthority | Registro da Run | Todos os participantes | dispatcher único, escopo, início/fim, fencing token/epoch | Uma autoridade efetiva por Run |

### Contratos específicos de coexistência

- Orca fornece referências de ADE/worktree/workspace e ambiente de execução; Herdr fornece referências de terminal/session/process e estado de sessão.
- AIO mantém mapeamento explícito entre Run, Agent, Task, Worktree, Herdr Session e Process. Não colapsar IDs distintos.
- Se a integração direta não existir, o handoff será manual e documentado; não simular API, plugin, MCP ou controle bidirecional.
- Comandos enviados a sessão Herdr devem herdar scope, identity, approvals e policy do contexto AIO/dispatcher; Herdr não cria autoridade.
- Cada operação mutável precisa de idempotency key/correlation ID, actor, approval reference quando exigida, timestamp, resultado e readback.
- Read-only status polling não pode ser confundido com autorização de execução.
- Estado ausente, expirado ou divergente deve ser UNKNOWN/STALE e fail-closed para ações de risco; não presumir healthy/idle/done.
- Um reattach não pode criar segundo worker ativo nem duplicar side effects; definir fencing/ownership e recovery semantics.
- Segredos e tokens não devem aparecer em histórico de terminal, logs ou snapshots sem proteção e redaction.

### Mapa de responsabilidade de interfaces

| Interface | AIO Hub/M08 | Paperclip | Orca | Herdr | NOA/ANOA |
| --- | --- | --- | --- | --- | --- |
| Seleção e policy | Governa e registra | Consome | Consome | Consome | Avalia evidência |
| Dispatch da Run | Define limites; não executa | Único dispatcher quando designado | Alternativa exclusiva se designado | Nunca | Observa |
| ADE/worktree | Registra contrato | Solicita/acompanha via adapter futuro | Provider | Pode referenciar, não é SoR | Evidência |
| Terminal/session/process | Registra contrato e IDs cross-ref | Solicita via fluxo autorizado | Pode fornecer ou consumir terminal conforme compatibilidade provada | Provider do estado de sessão | Observa snapshots autorizados |
| Agent identity/capabilities | Política institucional | Consome identidade delegada | Consome identidade delegada | Não emite | NOA governa |
| Assurance/audit | Governa SoR/evidence | Fornece evidência | Fornece evidência | Fornece evidência de sessão | ANOA/M11 avalia |

**Estado:** matriz de contratos DOCUMENTAL / NON-NORMATIVE; nenhum schema, API, adapter, permission, identity, grant ou endpoint ratificado ou implementado.

## CORREÇÃO DE PRECEDÊNCIA — FRONTEIRAS AIO HUB / PAPERCLIP / AIOX / ORCA / HERDR — 2026-11-24

**Origem:** esclarecimento e concordância explícita do CEO nesta conversa. Esta correção consolida a separação de responsabilidades e complementa os registros históricos, sem apagar decisões anteriores.

### 1. Arquitetura institucional e operacional

- **AIO Digital Office / AIO Hub:** autoridade institucional e camada de governança, inteligência organizacional, comando e coordenação. Define prioridades, escopos, políticas, limites, critérios e encaminhamentos. O AIO Hub não é o scheduler nem o dispatcher operacional da Run.
- **Paperclip:** control plane operacional selecionado. Quando designado para uma Run, é a autoridade exclusiva de scheduling/dispatch, distribuição e acompanhamento operacional daquela Run, dentro dos contratos e limites AIO. Não recebe autoridade institucional, não é SoR de decisões/aprovações AIO e não substitui o Hub.
- **AIOX (SynkraAI):** framework/método e motor de engenharia selecionado. Seu valor estratégico inclui reaproveitar agentes técnicos especializados, papéis, squads, templates e workflows de engenharia já estruturados, permitindo compor equipes técnicas para novos produtos sem reconstruir toda a especialização do zero. Pode planejar, decompor e coordenar subworkflows técnicos estritamente delegados.
- **Orca ADE:** ambiente de desenvolvimento e execução de engenharia, com workspaces/worktrees e recursos para trabalho de agentes e equipes. É o ambiente no qual o trabalho técnico pode ser desenvolvido e executado; não precisa recriar do zero a biblioteca de especializações e squads já fornecida/adaptada pelo AIOX.
- **Herdr:** gerenciamento especializado de sessões, terminais e processos de agentes. Complementa o ambiente de engenharia; não cria squads, não é framework de engenharia e não despacha Runs.
- **ANOA:** observabilidade, avaliação e assurance independentes; recebe evidências conforme contratos e integrações autorizados, sem presumir ingestão automática.

### 2. Composição funcional recomendada

Para a construção de um novo produto, o fluxo conceitual é:

1. AIO Hub recebe a demanda, preserva autoridade institucional, escopo, prioridade, política e limites.
2. Paperclip, quando designado, cria/coordena a Run e exerce a autoridade exclusiva de scheduling/dispatch.
3. AIOX estrutura o trabalho de engenharia: propõe arquitetura técnica, decompõe tarefas, seleciona/adapta agentes especializados, compõe squads e conduz subworkflows de engenharia dentro do mandato delegado.
4. Orca fornece o ambiente ADE/worktree e os recursos de desenvolvimento/execução nos quais os agentes executam o trabalho.
5. Herdr pode gerenciar sessões de terminal/processos dos agentes, se necessário e se compatibilidade/handoff forem comprovados; na ausência de integração comprovada, a coexistência é manual e documentada.
6. ANOA e QA AIO avaliam evidências, qualidade, riscos e critérios de aceite independentemente dos estados internos das ferramentas.

AIOX não é mero acessório do Orca: fornece estrutura e especialização de engenharia reutilizáveis. Orca não precisa substituir o AIOX para fornecer um ambiente de desenvolvimento rico. Os dois são complementares e têm responsabilidades distintas.

### 3. Regra anti-sobreposição e autoridade única

- AIO Hub mantém autoridade institucional; não disputa dispatch operacional com Paperclip.
- Paperclip é o dispatcher exclusivo quando designado para a Run.
- AIOX pode coordenar agentes, squads e subworkflows técnicos somente dentro do escopo delegado; não pode assumir scheduling/dispatch global, criar Runs corporativas por autoridade própria ou competir com Paperclip.
- Orca pode oferecer recursos próprios de coordenação/orquestração, mas tais recursos não se tornam autoridade efetiva enquanto Paperclip estiver designado para a mesma Run. Orca só poderá exercer dispatch se for expressamente escolhido como autoridade exclusiva de uma Run distinta/escopo definido, sem concorrência.
- Herdr gerencia sessões/processos; CLI, API, automação, detach/reattach ou status não lhe conferem autoridade de dispatch.
- Um único scheduler/dispatcher efetivo por Run, registrado antes do início. Nenhum fallback automático ou takeover implícito.

### 4. Portabilidade, segurança e limites

- Agentes, squads, templates e workflows AIOX devem ser tratados como ativos de engenharia reutilizáveis, mas mapeados para o Agent Registry, IDs, escopos, capabilities, políticas e evidências canônicos AIO.
- Não presumir que todo agente, squad ou recurso avançado do AIOX esteja incluído no core/licença/versão escolhida ou seja gratuito. Release, commit, licença, fronteira core/Pro e dependências devem ser fixados e avaliados antes da adoção técnica/comercial.
- Orca workspace/worktree IDs e Herdr session/process IDs são referências externas, não IDs canônicos AIO.
- Nenhuma ferramenta concede a si própria permissões, aprovações, identidade, autoridade de domínio ou autorização de efeitos externos.
- Requisitos, decisões, contratos, evidências, histórico e critérios de aceite permanecem portáveis e sob fontes canônicas AIO/repositórios dos produtos.
- Integrações AIOX–Paperclip, AIOX–Orca, Orca–Herdr e Paperclip–Orca não são declaradas automáticas ou tecnicamente verificadas por esta correção.

### 5. Precedência e estado

Esta correção prevalece sobre trechos históricos que atribuam ao AIO Hub o dispatch operacional da Run ou que reduzam AIOX a framework sem reconhecer sua função de estruturação/reuso de agentes, squads e workflows de engenharia. Os textos históricos permanecem preservados como histórico; não são apagados nem silenciosamente reescritos.

**Estados:** direção e seleção estratégica AIOX/Paperclip/Orca/Herdr conforme decisões executivas existentes; correção de fronteiras DOCUMENTADA por este adendo; IMPLEMENTED somente no sentido documental após gravação; TESTED — não executado; VERIFIED — depende de readback; SYNCED — não declarado. Nenhuma instalação, configuração, integração, grant, teste técnico, contratação, gasto ou deployment é autorizado por este registro.

## Adendo — Contrato lógico de Capability Matching, Team Proposal e Assignment v0.1

**Data:** 2026-11-24
**Estado:** contrato documental candidato; não implementado, não conectado e não testado.

### 1. Demand Intake → DPF

Entrada mínima: demand\_id, origem, client\_id quando aplicável, product\_id/project\_id, objetivo, classificação, contexto, restrições, dados/sensibilidade, prazo, owner, source\_refs e approval\_state.

Saída: demanda registrada, lacunas de contexto, classificação provisória, requisitos aplicáveis e próximo gate DPF. A ausência de dados deve ser explicitada; o mecanismo não inventa contexto nem assume aceitação comercial.

### 2. DPF → Capability Registry / Team Composer

Entrada: Product Profile, checklist adaptativo, fase do lifecycle, requisitos aplicáveis, critérios de aceite, riscos e dependências.

Saída: lista versionada de capabilities necessárias, prioridade, entradas/saídas, evidências exigidas, owner e critérios de conclusão.

### 3. Team Composer ↔ Agent/Squad Registry

Consulta somente leitura por capability, status, versão, escopo, licença, dependências, permissões, custo, evidência e compatibilidade.

Retorno: matches com justificativa, grau de cobertura e limitações; assets não verificados são rotulados como candidatos, nunca como disponíveis/compatíveis confirmados.

### 4. Team Composer → Approval Center / AIO Hub

Proposta contém team\_proposal\_id, demand\_id, composição, alternativas, gaps, riscos, custo, ambiente candidato, dispatcher previsto, escopo permitido/negado e critérios de aceite.

Resultado de aprovação: PENDING, APPROVED\_WITH\_LIMITS, REJECTED, EXPIRED ou REVOKED. A aprovação não dispara execução automaticamente.

### 5. AIO Hub → Assignment / Run

Somente com approval\_ref válida e escopo autorizado: pacote de atribuição contém assignment\_id, run\_id, dispatcher\_id único, room/environment\_ref, owner, assets e versões, inputs, outputs, permissões, dados permitidos, dependências, critérios de aceite, prazo e evidence\_refs.

O mecanismo deve bloquear atribuição se identidade, licença, permissões, custo, compatibilidade, segregação ou dispatcher único não estiverem resolvidos conforme a política aplicável.

### 6. Assignment → Execution Trace / ANOA

Eventos lógicos: DEMAND\_RECEIVED, DEMAND\_CLASSIFIED, CAPABILITIES\_DERIVED, ASSETS\_MATCHED, TEAM\_PROPOSED, GAP\_IDENTIFIED, GOVERNANCE\_CHECKED, APPROVAL\_REQUESTED, APPROVAL\_GRANTED/REJECTED/EXPIRED/REVOKED, ASSIGNMENT\_CREATED, RUN\_STARTED, RUN\_COMPLETED/PARTIAL/FAILED/BLOCKED e EVIDENCE\_RECORDED.

Cada evento deve carregar correlation\_id, demand\_id, proposal\_id, assignment\_id, run\_id quando houver, actor, timestamp, versão da política, escopo, resultado e evidências.

### 7. Regras de segurança e isolamento

- Menor privilégio e minimização de contexto/dados.
- Segregação por cliente, produto, projeto e contrato.
- Não reutilizar dados ou ativos específicos de cliente em outro contexto sem direito e autorização.
- Não compartilhar segredos, credenciais ou dados sensíveis em propostas de equipe.
- Não permitir que Team Composer conceda grants, altere escopos ou aprove a própria proposta.
- Um único dispatcher efetivo por Run; Team Composer não é scheduler/dispatcher.
- Falhas ou evidências ausentes resultam em BLOCKED/NOT\_VERIFIED, não em sucesso presumido.

**Limite:** este contrato descreve interfaces e controles lógicos para evolução futura. Não configura integração AIO Hub, Paperclip, AIOX, Orca, Herdr, NOA ou ANOA.

## Decisão do CEO — Protocolo de Comunicação Interplataforma de Agentes — 2026-11-28

**Status da decisão:** APPROVED — o CEO aprovou a adoção do princípio de comunicação padronizada entre ChatGPT, OpenBot e futuras plataformas/agentes, para substituir progressivamente o transporte manual de prompts e resultados por um mecanismo profissional, estruturado e rastreável.

**Escopo aprovado nesta decisão:**

- Adotar um protocolo institucional neutro de mensagens/tarefas, independente do fornecedor e da plataforma.
- Padronizar identificação, origem, destino, contexto, objetivo, escopo solicitado, restrições, referências de autorização, prioridade, correlação, status, resultado, erros, evidências e readback.
- Separar claramente protocolo, transporte, adaptadores/conectores, acionamento/dispatch e governança.
- Evoluir por etapas, uma de cada vez, reutilizando os contratos AIO já documentados nesta página e evitando criar um protocolo concorrente ou duplicar contratos.
- Considerar MCP/API e um gateway/adaptador como arquitetura-alvo preferencial a ser investigada; manter um relay documental como alternativa de transição ou contingência, não como arquitetura final presumida.
- Manter Notion como governança/rastreabilidade e os repositórios de arquivos conforme a política vigente; não confundir repositório documental com mecanismo de transporte ou acionamento.

**Direção técnica recomendada para avaliação (não é implementação aprovada):**

1. Reconciliar os contratos lógicos AIO existentes, incluindo AIO.WorkRequest, AIO.AgentAssignment, AIO.ExecutionCommand, AIO.WorkState, AIO.ApprovalReference, AIO.ExecutionEvent, AIO.ResultEvidence e AIO.FailureAndUnknown.
2. Fazer descoberta técnica read-only das interfaces realmente disponíveis no OpenBot 0.80.0 e dos mecanismos de conexão MCP/API disponíveis no ChatGPT/ambiente do usuário.
3. Comparar opções de transporte e adaptadores, incluindo MCP, API e bridge local, com avaliação de autenticação, exposição de rede, identidade, autorização, isolamento, idempotência, readback, auditoria, disponibilidade, custo e reversibilidade.
4. Selecionar uma primeira integração de baixo risco e escopo restrito, preferencialmente sem execução de ações locais; validar leitura/consulta e retorno antes de qualquer capacidade de dispatch.
5. Somente após evidência e decisão específica do CEO, avançar para escrita de tarefas, acionamento de agentes e operações com efeitos.

**Princípios de arquitetura:**

- AIO mantém autoridade institucional, contratos, políticas, aprovações e rastreabilidade.
- A camada de compatibilidade/adaptadores traduz contratos neutros para interfaces específicas de cada plataforma.
- OpenBot/AG-ORCH permanece responsável pela coordenação operacional da frota OpenBot; o gateway não substitui o orquestrador.
- Nenhuma plataforma externa, motor operacional ou conector adquire autoridade para ampliar escopo, conceder permissões ou aprovar ações.
- Falha, timeout ou ausência de resposta não provam ausência de efeito; resultados desconhecidos exigem reconciliação antes de retry.
- Nenhum segredo deve ser armazenado em prompts, documentos de tarefa ou registros de protocolo.

**Limites explícitos:**

- APPROVED nesta data significa aprovação do princípio/protocolo e da direção de investigação arquitetural.
- Não significa API/MCP conectado, gateway construído, bridge instalado, serviço exposto, credenciais emitidas, rede alterada, agente acionado automaticamente, integração externa configurada ou operação sincronizada.
- Não autoriza instalação, alteração de configuração do OpenBot/Windows, abertura de portas, túnel/rede pública, exposição de endpoint, criação/uso de credenciais, integração externa, serviço pago, deploy ou execução em produção.
- A configuração atual do OpenBot permanece inalterada; Docker/WSL permanecem desligados conforme decisão anterior.
- Implementação, testes técnicos, homologação e sincronização permanecem NÃO REALIZADOS até evidência própria e autorização aplicável.

**Próxima ação autorizada:** preparar a avaliação documental/read-only de viabilidade e comparação das opções, reconciliando primeiro os contratos existentes e identificando as interfaces efetivamente disponíveis. Não configurar nem ativar integrações nesta etapa.

**Responsável:** assistência técnica/arquitetura, com AG-ORCH como fonte de descoberta local quando necessário. **Autoridade final:** CEO.

**Critério de conclusão da próxima etapa:** relatório comparativo baseado em evidências, recomendação única, arquitetura por fases, riscos/controles, custos (incluindo confirmação de opção gratuita), dependências e menor primeiro teste seguro; nenhuma alteração no ambiente.

**Estados:** APPROVED — princípio/protocolo e direção de investigação; DOCUMENTED — este adendo; IMPLEMENTED — não; TESTED — não; VERIFIED — não; SYNCED — não.

## Diretriz do CEO — prioridade estratégica e responsabilidade pela automação da comunicação — 2026-11-28

**Status:** APPROVED — esclarecimento explícito do CEO. DOCUMENTED após gravação; readback a confirmar.

### Decisão e importância

A criação de uma capacidade de comunicação padronizada e progressivamente automatizada entre ChatGPT, OpenBot e futuras plataformas/agentes permanece uma necessidade estratégica importante do AIO Digital Office. A iniciativa está ADIADA quanto à execução técnica imediata, mas NÃO CANCELADA e não deve ser perdida nas retomadas, revisões arquiteturais ou priorizações futuras.

### Método operacional vigente

Até nova decisão do CEO, permanece oficial o fluxo manual por copiar e colar entre plataformas. Não iniciar descoberta técnica, instalação, configuração, integração, gateway, bridge, emissão de credenciais ou qualquer implementação por iniciativa desta diretriz. As decisões e limites anteriores do AIO-ACP permanecem válidos.

### Diretriz obrigatória para a futura solução

Quando a iniciativa for retomada, a equipe técnica/arquitetura de agentes deverá encontrar e conduzir a solução que automatize o máximo possível do ciclo de comunicação, transferência de tarefas, despacho autorizado, retorno de resultados, correlação, registro e reconciliação, respeitando os contratos AIO, a segurança, a rastreabilidade, os custos e a reversibilidade.

O CEO não deverá receber tarefas nem responsabilidades técnicas de programação, configuração, integração, infraestrutura, operação de gateway/bridge, diagnóstico ou manutenção. A equipe deverá assumir a investigação, desenho, preparação, implementação autorizada, testes, documentação e manutenção técnica. Ao CEO cabem decisões executivas e aprovações que realmente dependam de sua autoridade, apresentadas de forma objetiva, com recomendação única, impacto, riscos, custos e alternativas relevantes — sem transferir trabalho técnico ou exigir que escolha detalhes de implementação.

A equipe deve resolver autonomamente tudo o que estiver dentro de sua capacidade e autorização. Se houver bloqueio que dependa de aprovação, acesso ou decisão reservada ao CEO, apresentar somente o bloqueio concreto, a evidência, a recomendação e a menor decisão necessária. Não presumir aprovação nem ampliar escopo.

### Condições de retomada

A retomada deve ocorrer quando houver benefício operacional claro e capacidade da equipe para conduzir o trabalho sem sobrecarregar o CEO. Deve ser faseada, priorizar opções gratuitas e simples quando adequadas, e preservar o método manual como contingência até que a alternativa automatizada tenha sido testada, verificada e aceita. A automação não será considerada concluída apenas por estar desenhada ou implementada; exigir testes, readback, segurança e evidências proporcionais.

### Estados e limites

- Importância estratégica: APPROVED.
- Diretriz de responsabilidade técnica da equipe e baixa carga técnica para o CEO: APPROVED.
- Operação atual por copiar e colar: MÉTODO VIGENTE.
- Automação futura: ADIADA; NÃO IMPLEMENTADA; NÃO TESTADA; NÃO VERIFICADA; NÃO SINCRONIZADA.
- Esta decisão não autoriza execução técnica imediata, gastos, serviços pagos, integrações externas, alterações de ambiente, deploy ou produção.

**Origem:** decisão e esclarecimento explícitos do CEO nesta conversa, em 2026-11-28. Esta diretriz complementa, sem substituir, o adendo anterior de aprovação do AIO-ACP.

## UAA — Precedência da decisão sobre comunicação interplataforma — 2026-11-29

**Origem:** reconciliação das duas decisões do CEO registradas nesta página em 2026-11-28: (1) aprovação do princípio de protocolo padronizado e direção de investigação; (2) diretriz posterior de prioridade estratégica, adiamento da execução técnica e manutenção do fluxo manual.

### Disposição de precedência

A decisão posterior esclarece e restringe a próxima ação anteriormente descrita como avaliação documental/read-only. Portanto:

- **APPROVED:** princípio institucional de comunicação padronizada, neutralidade de fornecedor, contratos AIO reutilizados, correlação, evidência e rastreabilidade.
- **ADIADA / NÃO INICIAR AGORA:** descoberta técnica, comparação de transporte, avaliação de interfaces OpenBot/ChatGPT, desenho de gateway/bridge para implementação ou qualquer outra atividade técnica preparatória da iniciativa.
- **MÉTODO VIGENTE:** transferência manual por copiar e colar entre plataformas, até nova decisão expressa do CEO.
- **RESPONSABILIDADE FUTURA:** equipe técnica/arquitetura deverá conduzir a investigação e solução quando a iniciativa for retomada; não transferir ao CEO tarefas de programação, configuração, infraestrutura, diagnóstico ou manutenção.
- **NÃO AUTORIZADO por estas decisões:** instalação, configuração, credenciais, alteração de rede/portas, endpoint público, integração, dispatch automático, serviço pago, deploy ou produção.

### Efeito sobre textos anteriores desta página

A frase anterior “Próxima ação autorizada: preparar a avaliação documental/read-only de viabilidade e comparação das opções” fica **SUSPENSA pela diretriz posterior do CEO**, até retomada expressa. A aprovação do princípio permanece válida; o adiamento não cancela a iniciativa nem autoriza execução técnica.

### Critério de retomada

Retomar somente mediante nova instrução/decisão do CEO. Nessa ocasião, recuperar os contratos AIO existentes e executar o Gate Interno Universal de Prontidão antes de qualquer handoff técnico. O fluxo manual permanece contingência até alternativa testada, verificada e aceita.

**Estados:** APPROVED — princípio e diretriz de responsabilidade futura; DOCUMENTED — precedência registrada; IMPLEMENTED — somente adendo documental; TESTED — não realizado; VERIFIED — readback pendente; SYNCED — não declarado.

**Fonte:** decisões do CEO registradas nos dois adendos de 2026-11-28 nesta mesma página; Agent Operating Guide v0.0.6.

---

## Snapshot integrity note

This is a dated export of the retrieved Notion page. It preserves the source's own decision and maturity statements and does not imply implementation, testing, independent verification or complete synchronization.

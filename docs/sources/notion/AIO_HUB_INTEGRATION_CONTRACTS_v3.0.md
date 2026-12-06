# AIO_HUB_INTEGRATION_CONTRACTS_v3.0

**Identificador:** AIO-HUB-INTEGRATION-CONTRACTS-003
**Versão:** 3.0 | **Estado:** contratos lógicos; DestinationContracts concretos pendentes

## Regras comuns

Cada integração define owner, sistema, ambiente, destino, operações, identidade, escopo, permissões, dados, erros, idempotência, readback, limites, logs, retenção, versão e critérios de aceite. CONNECTED/VERIFIED só após chamada real, resultado e readback datados.

## Contratos internos

- CEO ↔ Orquestrador: request, contexto, limites e resultado esperado; Orquestrador retorna plano, tarefas, gates, evidências e limitações.
- Orquestrador ↔ agentes/diretorias: handoff com task_id, capability, owner, input_refs, ações permitidas/negadas, approval_ref, risco, aceite e prazo; retorno com status, outputs, erros, evidências e readback.
- Jarvis ↔ Orquestrador: Jarvis prepara e clarifica; Orquestrador classifica, planeja e coordena.
- Workflow ↔ Approval Center: aprovação retorna PENDING, APPROVED_WITH_LIMITS, REJECTED, EXPIRED ou REVOKED; decisão não dispara execução automaticamente.
- IO Coach ↔ departamentos: dados de uso/custos/qualidade com fonte, período, método e incerteza.
## Execution Trace

Eventos mínimos: REQUEST_RECEIVED, CONTEXT_RETRIEVED, PLAN_CREATED, PERMISSION_CHECKED, APPROVAL_REQUESTED/GRANTED/REJECTED/EXPIRED/REVOKED, TASK_ASSIGNED, ACTION_STARTED/SUCCEEDED/FAILED/PARTIAL, READBACK_COMPLETED, BLOCKED, ESCALATED e TASK_CLOSED. Cada evento é correlacionado por event_id, trace_id, task_id, project_id, actor, timestamp, ação, escopo, decisão de permissão, policy_version, referências, estado e erro.

## DestinationContract

Um contrato por par destination_id + operation_type deve definir:

1. Autoridade oficial de leitura e readback.
1. Idempotency key, escopo e retenção.
1. Consistência, janela de visibilidade e cutoff.
1. Paginação, filtros, tombstones, retenção e cobertura histórica.
1. Semântica de positivo, ausência confirmada, parcialidade e conflito.
1. Validade temporal da evidência.
1. Read-before-retry.
1. Compensação, owner e aprovação.
1. Limites de retry e bloqueios.
CONFIRMED_NO_EFFECT exige prova contratual completa. Timeout, HTTP error, worker indisponível ou lease expirado não provam ausência de efeito.

## Estados e bloqueios

NOT_CONFIGURED → SPECIFIED → AWAITING_CREDENTIALS → CONNECTED → TESTED → VERIFIED; falhas: ERROR, BLOCKED, EXPIRED, DISABLED. Não armazenar credenciais no AIO Hub.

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
1. **AIO Compatibility & Adapter Layer — fronteira técnica sob governança AIO:** recebe contratos canônicos, valida versão/contexto, aplica os controles delegados à fronteira, traduz os contratos para o motor escolhido, normaliza estados/eventos/erros, preserva correlação e produz referências de evidência. É uma capacidade técnica transversal, não um novo módulo nem uma autoridade institucional concorrente. O catálogo de ferramentas e conectores relaciona-se ao M08; a autoridade e os limites permanecem no AIO.
1. **Orchestration Engine — motor operacional:** executa somente capacidades delegadas, como fila, decomposição operacional, atribuição, dependências, scheduling, handoffs, lifecycle de execução e acompanhamento de runs. Não decide estratégia, não cria aprovações, não concede grants AIO e não se torna SoR global.
**Regra de dependência:** M02–M14 e qualquer responsabilidade AIO consomem contratos neutros. Nenhum módulo importa SDK, API, schema, ID ou estado proprietário do Paperclip. Somente o adaptador específico pode conhecer a interface proprietária do motor.

### 2. Contratos canônicos AIO — envelope lógico v0.2

Os contratos abaixo são independentes do fornecedor. Os campos são uma definição lógica para documentação; não são ainda schemas JSON, endpoints ou APIs executáveis.

### 3. Identificadores, estados e compatibilidade

- IDs canônicos são opacos e geridos no namespace AIO; IDs de Paperclip ou de qualquer motor ficam em campos de referência externa com mapeamento reversível.
- Nenhum identificador do fornecedor pode ser a única chave de um registro AIO.
- Vocabulário normalizado de execução: REQUESTED, AUTHORIZATION_PENDING, AUTHORIZED, QUEUED, RUNNING, BLOCKED, AWAITING_APPROVAL, SUCCEEDED, FAILED, PARTIAL, CANCELLED, OUTCOME_UNKNOWN e RECONCILIATION_REQUIRED.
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
- preservar correlation_id, trace_id, idempotency_key e fencing_token;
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

**Regra de propriedade:** produzir ou transportar um dado não transfere sua propriedade. Projeções, caches e espelhos devem identificar fonte, owner, observed_at, versão, validade, referência original e método de reconciliação.

### 6. Cinco proteções OEI convertidas em critérios verificáveis

### 7. OEI-06 — critérios mínimos de segurança

A segurança deve ser aplicada fora do modelo e revalidada no ponto de efeito protegido. O motor não pode ser seu próprio aprovador nem fonte final de autorização AIO.

1. **Identidade:** identidade humana, agente, serviço, worker e conector são distintas, autenticadas e individualizáveis; issuer/audience, validade e revogação são verificáveis; agente não herda automaticamente privilégios humanos.
1. **Menor privilégio e autorização:** deny-by-default; grants limitados por ator, ação, recurso, projeto, tenant e tempo; PDP decide e PEP aplica; nenhuma chamada protegida depende apenas de papel, prompt ou contexto declarado.
1. **Isolamento:** tenant/workspace/projeto são vinculados a contexto validado; contexto ausente, ambíguo ou incompatível bloqueia; isolamento precisa cobrir API, adapter, runtime, dados, arquivos, logs e conectores.
1. **Aprovação e SoD:** aprovação humana é explícita e vinculada à ação, objeto, finalidade, payload/versão, limites, aprovador e validade; solicitante/executor não aprova a própria ação quando SoD é exigida; aprovação não dispara execução automaticamente.
1. **Segredos:** referências e broker de credenciais; menor exposição, duração limitada, rotação e revogação; não registrar segredos em logs, traces ou artefatos; a plataforma não pode prometer proteção após injeção no processo sem isolamento comprovado.
1. **Revogação e fail-closed:** revogação invalida grants derivados e bloqueia novas ações em adapter, motor e destino; falha de identidade, policy, aprovação, fencing ou readback resulta em bloqueio; Kill Switch deve atuar independentemente do agente interrompido.
1. **Auditoria e evidência:** eventos correlacionados registram ator, ação, objeto, tenant, decisão, policy_version, approval_ref, timestamps, resultado, erro e readback; trilha protegida contra alteração silenciosa e exportável.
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
1. AIO Hub permanece capacidade institucional transversal; não se transforma em scheduler, queue, worker manager ou segundo workflow engine.
1. AIO mantém contratos canônicos, IDs lógicos, política/autoridade, aprovação, escopo, identidade de confiança, ownership dos dados, evidência institucional e decisão de aceitação.
1. A Compatibility & Adapter Layer traduz os contratos e aplica/revalida os controles AIO que lhe couberem; M08 cataloga ferramentas/adapters, sem adquirir autoridade institucional.
1. AIO-PEP/Execution Gateway e mecanismos de fencing/idempotência/readback só devem ser mantidos como controles mínimos na fronteira de efeito protegido quando Paperclip e o destino não demonstrarem garantia equivalente. Não reconstruir scheduler, fila ou orquestrador paralelo.
1. Se não houver fencing efetivo no destino, idempotência suficiente e readback autoritativo, o efeito externo permanece manual ou bloqueado. Um check local no adaptador não elimina a corrida entre validação e aceitação remota.
**Reenquadramento do legado:** os drafts coordination-and-dispatch.md, ADR-001-coordination-reservation-fencing.md, DIGITAL-ENGINEERING-01 e AUD9-01-completion-evidence-matrix.md devem ser reavaliados para separar:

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

**Conclusão da matriz A:** ownership lógico está proposto para as classes acima; a maioria dos SoRs físicos, custodians e titulares individuais permanece UNKNOWN / NOT APPOINTED. Não escolher Paperclip, Notion, GitHub, Base44 ou outro fornecedor como SoR global por conveniência. A fonte física deve ser ratificada por domínio, atributo e operação com evidência da instância real.

### B. Matriz de permissões, autoridade e efeitos — OEI-06

**Regra de segurança:** o adaptador é uma fronteira de validação e tradução, não substitui o PEP do destino. Uma verificação apenas no adaptador não prova enforcement quando existem APIs diretas, outros adapters, configuração manual, MCP externo, credenciais locais ou caminhos fora do gateway. Para cada efeito, a autorização precisa ser verificada no ponto que efetivamente altera o recurso.

### C. Cinco proteções OEI convertidas em critérios verificáveis

### D. Dependências de evidência e decisões não inferidas

1. OEI-01 continua NÃO DEMONSTRADO até obter inventário de código/repositórios dos módulos M01–M14 e provar que consumidores AIO não importam SDK/API/schema/IDs/estados Paperclip. A documentação neutra não prova independência implementada.
1. OEI-06 permanece PARCIAL / NÃO VERIFICADO. A matriz define critérios, mas não demonstra configuração real de IAM, PEP, tenant isolation, approvals, secrets, SoD, revocation ou audit.
1. SoRs físicos, System Owners, Records Custodians, Technical Operators e Independent Reviewers permanecem UNKNOWN / NOT APPOINTED quando não há fonte e mandato identificados.
1. Paperclip permanece motor operacional atual APROVADO como escolha arquitetural; sua homologação técnica e ativação continuam condicionadas ao fechamento dos gates. Não confundir seleção com prova de segurança.
1. Nenhum dos 14 módulos pode ser transformado em hierarquia, workspace, departamento ou objeto proprietário Paperclip. M01 e a composição nominal dos 14 seguem reconciliação documental separada; esta matriz não resolve M01.
1. Nenhuma instalação, integração, credencial, grant, teste dinâmico, exportação, migração, deployment ou efeito externo foi executado por este adendo.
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
1. **Componente do motor:** recurso Paperclip efetivamente envolvido (API/rota, tarefa, grant, execution policy, gateway, adapter/runtime, secret provider, evento), versão e semântica documentada.
1. **Fronteira adaptadora:** contrato AIO versionado, mapeamento de IDs/estados, validação de contexto/escopo, idempotência, correlação e fencing quando aplicável. Hoje é desenho lógico candidato; implementação UNKNOWN.
1. **Destino e enforcement:** sistema que recebe a ação, recurso/rota/objeto e PEP que efetivamente aceita ou rejeita o efeito. O controle no Paperclip ou no adaptador não substitui enforcement no destino.
1. **Feedback autoritativo:** receipt/evento do destino, consulta de readback com cobertura/frescor definidos, correlação com a intenção e reconciliação de resultado.
1. **Prova preservável:** fonte, versão/commit, arquivo/rota/componente, referência/linha quando disponível, data, cobertura, limitações e nível de verificação (documental, código estático, teste autorizado).
### 2. Matriz operação × destino

### 3. Cobertura dos 14 módulos — sem alterar o inventário

### 4. Regra de classificação da evidência

- **D0 — requisito documentado:** controle, contrato ou critério descrito; não prova implementação.
- **D1 — fonte documental versionada:** componente/semântica identificado em documentação fixada por release; não prova configuração efetiva.
- **S1 — código estático inspecionado:** rota/componente/PEP identificado em commit fixado; não prova runtime.
- **T1 — teste técnico autorizado:** comportamento observado com escopo, versão, método, dados e resultado reproduzíveis.
- **V1 — verificação independente:** evidência revisada por autoridade distinta do executor/implementador, com critério e readback.
- Ausência de evidência recebe **UNKNOWN / NOT DEMONSTRATED**, nunca pontuação positiva. Evidência de uma camada não comprova outra camada.
### 5. Destinos prioritários a identificar para completar os DestinationContracts

1. **Paperclip control plane:** API, banco e objetos internos de empresa/agente/tarefa/grant/approval/connection/runtime; definir quais dados são apenas operacionais e qual endpoint é readback.
1. **AIO SoRs:** registros de decisão/aprovação, identidade lógica, agentes/capacidades, catálogo de ferramentas, registros dos 14 módulos, auditoria/ANOA. O registro físico e owner por entidade continuam a confirmar.
1. **MCP servers e ferramentas:** inventário servidor × ferramenta × recurso × operação × credencial × caminho de chamada.
1. **Runtimes/adapters:** process, HTTP/webhook, CLI e adapters customizados, com host, identidade, filesystem, rede/egress, secret scope e isolamento.
1. **Serviços externos de domínio:** APIs, bancos, CMS, email, canais, provedores financeiros, repositórios e ambientes de deploy; nenhum endpoint específico é assumido nesta matriz.
1. **Secret providers e telemetria:** provider, custodiante, região, retenção, destinos de dados e mecanismo de revogação; UNKNOWN até identificação.
### 6. Gates que podem e não podem fechar apenas documentalmente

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

A descoberta documental foi registrada no AIO Hub — Destination Contract Registry v0.1 — Initial Inventory, ADENDO 13.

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

A matriz operacional e de nomeação foi registrada no Destination Contract Registry v0.1, ADENDO 15. O resultado preserva:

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

### 3. Campos mínimos propostos para EngineSelection

selection_id, contract_version, work_request_id, run_id, provider_id, provider_version, provider_role, adapter_id, adapter_version, capability_profile, authority_mode, state_owner, external_id_mapping_ref, authorization_ref, policy_ref, approval_ref, scope_ref, valid_from, expires_at, fallback_provider_id, handoff_ref, correlation_id, idempotency_key, fencing_token, evidence_refs.

Campos são envelope lógico; não constituem JSON Schema, API ou implementação.

### 4. Invariantes obrigatórias

1. Uma única autoridade operacional de scheduling/dispatch por Run.
1. Nenhum módulo AIO importa SDK/API/schema/ID proprietário de Paperclip ou Orca.
1. AIO mantém autoridade institucional; cada módulo mantém seu SoR de domínio.
1. Um ADE/IDE pode ser host de execução subordinado sem se tornar autoridade de aprovação ou SoR global.
1. Estado externo é observado/projetado; estado de negócio permanece no domínio AIO.
1. Troca de motor exige checkpoint, reconciliação, idempotência, fencing, exportação e readback; não assumir portabilidade automática.
1. Fallback só ocorre após determinar se houve efeito anterior; OUTCOME_UNKNOWN bloqueia retry/dispatch concorrente.
1. Seleção de motor não concede credenciais, grants, permissões ou autorização de efeitos.
1. Workflows podem escolher provedores distintos; a escolha e sua validade precisam ser explícitas e auditáveis.
1. Falha do adapter, indisponibilidade ou timeout não autorizam dispatch paralelo em outro motor sem reconciliação.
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

**Fontes:** ARQ-001 — Arquitetura Consolidada do AIO Digital Office — v1.0; Untitled; AIO-IF-RECON-001 — Global Interface Contract Reconciliation — v0.1 Draft.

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

### Invariantes de contrato

1. Um dispatcher efetivo por Run.
1. Nenhum módulo AIO importa SDK/API/schema/ID proprietário Herdr ou Orca diretamente; eventual acesso ocorre por adaptador/contrato AIO aprovado.
1. AIO mantém autoridade institucional e cada domínio conserva seu SoR.
1. Herdr session ID/process ID/workspace ID são referências técnicas externas, não agent_id, task_id, run_id ou identidade AIO.
1. Compatibilidade, autenticação, isolamento, segurança, readback, recuperação e exportação devem ser demonstrados antes de homologação.
**Estado:** perfil e fronteiras DOCUMENTADOS; nenhum schema/API/adapter foi ratificado ou implementado; Herdr–Orca NÃO TESTADO; nenhum runtime, grant, destino ou integração criado.

## ADENDO — Matriz de contratos e handoffs para Orca + Herdr — 2026-11-24

### Objetos lógicos a preservar (sem ratificar schemas)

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
1. Paperclip, quando designado, cria/coordena a Run e exerce a autoridade exclusiva de scheduling/dispatch.
1. AIOX estrutura o trabalho de engenharia: propõe arquitetura técnica, decompõe tarefas, seleciona/adapta agentes especializados, compõe squads e conduz subworkflows de engenharia dentro do mandato delegado.
1. Orca fornece o ambiente ADE/worktree e os recursos de desenvolvimento/execução nos quais os agentes executam o trabalho.
1. Herdr pode gerenciar sessões de terminal/processos dos agentes, se necessário e se compatibilidade/handoff forem comprovados; na ausência de integração comprovada, a coexistência é manual e documentada.
1. ANOA e QA AIO avaliam evidências, qualidade, riscos e critérios de aceite independentemente dos estados internos das ferramentas.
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

Entrada mínima: demand_id, origem, client_id quando aplicável, product_id/project_id, objetivo, classificação, contexto, restrições, dados/sensibilidade, prazo, owner, source_refs e approval_state.

Saída: demanda registrada, lacunas de contexto, classificação provisória, requisitos aplicáveis e próximo gate DPF. A ausência de dados deve ser explicitada; o mecanismo não inventa contexto nem assume aceitação comercial.

### 2. DPF → Capability Registry / Team Composer

Entrada: Product Profile, checklist adaptativo, fase do lifecycle, requisitos aplicáveis, critérios de aceite, riscos e dependências.

Saída: lista versionada de capabilities necessárias, prioridade, entradas/saídas, evidências exigidas, owner e critérios de conclusão.

### 3. Team Composer ↔ Agent/Squad Registry

Consulta somente leitura por capability, status, versão, escopo, licença, dependências, permissões, custo, evidência e compatibilidade.

Retorno: matches com justificativa, grau de cobertura e limitações; assets não verificados são rotulados como candidatos, nunca como disponíveis/compatíveis confirmados.

### 4. Team Composer → Approval Center / AIO Hub

Proposta contém team_proposal_id, demand_id, composição, alternativas, gaps, riscos, custo, ambiente candidato, dispatcher previsto, escopo permitido/negado e critérios de aceite.

Resultado de aprovação: PENDING, APPROVED_WITH_LIMITS, REJECTED, EXPIRED ou REVOKED. A aprovação não dispara execução automaticamente.

### 5. AIO Hub → Assignment / Run

Somente com approval_ref válida e escopo autorizado: pacote de atribuição contém assignment_id, run_id, dispatcher_id único, room/environment_ref, owner, assets e versões, inputs, outputs, permissões, dados permitidos, dependências, critérios de aceite, prazo e evidence_refs.

O mecanismo deve bloquear atribuição se identidade, licença, permissões, custo, compatibilidade, segregação ou dispatcher único não estiverem resolvidos conforme a política aplicável.

### 6. Assignment → Execution Trace / ANOA

Eventos lógicos: DEMAND_RECEIVED, DEMAND_CLASSIFIED, CAPABILITIES_DERIVED, ASSETS_MATCHED, TEAM_PROPOSED, GAP_IDENTIFIED, GOVERNANCE_CHECKED, APPROVAL_REQUESTED, APPROVAL_GRANTED/REJECTED/EXPIRED/REVOKED, ASSIGNMENT_CREATED, RUN_STARTED, RUN_COMPLETED/PARTIAL/FAILED/BLOCKED e EVIDENCE_RECORDED.

Cada evento deve carregar correlation_id, demand_id, proposal_id, assignment_id, run_id quando houver, actor, timestamp, versão da política, escopo, resultado e evidências.

### 7. Regras de segurança e isolamento

- Menor privilégio e minimização de contexto/dados.
- Segregação por cliente, produto, projeto e contrato.
- Não reutilizar dados ou ativos específicos de cliente em outro contexto sem direito e autorização.
- Não compartilhar segredos, credenciais ou dados sensíveis em propostas de equipe.
- Não permitir que Team Composer conceda grants, altere escopos ou aprove a própria proposta.
- Um único dispatcher efetivo por Run; Team Composer não é scheduler/dispatcher.
- Falhas ou evidências ausentes resultam em BLOCKED/NOT_VERIFIED, não em sucesso presumido.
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
1. Fazer descoberta técnica read-only das interfaces realmente disponíveis no OpenBot 0.80.0 e dos mecanismos de conexão MCP/API disponíveis no ChatGPT/ambiente do usuário.
1. Comparar opções de transporte e adaptadores, incluindo MCP, API e bridge local, com avaliação de autenticação, exposição de rede, identidade, autorização, isolamento, idempotência, readback, auditoria, disponibilidade, custo e reversibilidade.
1. Selecionar uma primeira integração de baixo risco e escopo restrito, preferencialmente sem execução de ações locais; validar leitura/consulta e retorno antes de qualquer capacidade de dispatch.
1. Somente após evidência e decisão específica do CEO, avançar para escrita de tarefas, acionamento de agentes e operações com efeitos.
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


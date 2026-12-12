# AIO-TECH-CONTRACT-001 — Contratos Compartilhados e Especificações Técnicas v0.1

**Source:** Notion  
**Source ID:** `409fd84ad777816485acee1ec08489b2`  
**Source URL:** https://app.notion.com/p/409fd84ad777816485acee1ec08489b2  
**Observed:** 2026-12-06  
**Authority:** Original Notion page remains canonical. This is an additive snapshot for engineering reference.

---

**Identificador:** AIO-TECH-CONTRACT-001
**Versão:** v0.1
**Data:** 2026-10-30
**Estado:** RASCUNHO TÉCNICO — FASE 1; sujeito à revisão do CTO e aprovação documental do CEO
**Escopo:** AIO Digital Office, com acesso e experiência exclusivamente pelo AIO Hub
**Documento-base:** AIO-OPS-CONTRACT-001 v0.1 (Rascunho)
**Subordinação:** ARQ-001

## 1. Objetivo e relação com documentos existentes

Converter os contratos funcionais já documentados em especificações compartilhadas, coerentes e verificáveis para as cinco frentes aprovadas: AIO Observability Layer, Agent Capability Registry, AIO Execution Trace, AIO Knowledge Intelligence e IO Coach Intelligent Analytics.

Este documento complementa, não substitui, o AIO-OPS-CONTRACT-001 v0.1. Não altera decisões aprovadas, não cria novo orquestrador, base concorrente, painel ou aplicação. O AIO Hub permanece a única central de acesso. As fontes oficiais de cada projeto permanecem autoridades sobre seus próprios dados.

## 2. Princípios técnicos obrigatórios

1. **Uma autoridade de orquestração:** o Orquestrador Central coordena tarefas e agentes; Jarvis é assistente compartilhado e não coordena em paralelo.
2. **Fail-closed:** identidade, escopo, permissão, aprovação ou evidência ausente/inválida resulta em bloqueio.
3. **Aprovação contextual:** autorização deve indicar ação, recurso, limites, projeto, validade e aprovador. Alteração material invalida a autorização anterior.
4. **Proveniência preservada:** cada dado, evento, métrica e conclusão deve apontar para sua origem, versão e momento de observação.
5. **Append-only para trilha:** eventos não são silenciosamente alterados ou removidos; correções são novos eventos referenciando o anterior.
6. **Sem falso zero:** dado ausente, custo desconhecido ou benefício não medido deve ser explicitamente marcado como não medido.
7. **Separação de estados:** declarado, especificado, implementado, testado e verificado são estados distintos.
8. **Módulos internos:** interfaces e visualizações são incorporadas ao AIO Hub; não criar experiência independente.

## 3. Identidade canônica e nomenclatura

### 3.1 Identificadores

- `request_id`: solicitação original do usuário ou sistema.
- `task_id`: unidade de trabalho atribuída pelo Orquestrador.
- `trace_id`: correlação ponta a ponta de uma execução.
- `event_id`: identificador único de evento.
- `agent_id`: identidade estável do agente, independente de nome de exibição.
- `capability_id`: capacidade específica declarada/testada/verificada.
- `project_id`: identificador canônico do projeto de destino.
- `approval_id`: autorização explícita vinculada a uma ação delimitada.
- `evidence_id`: referência estável a artefato ou resultado verificável.
- `knowledge_id`: objeto indexado pelo Segundo Cérebro.
- `metric_id`: definição versionada de métrica.

IDs são imutáveis, globalmente únicos no seu domínio e nunca reutilizados. Nomes de exibição podem mudar sem alterar IDs. Referências externas devem conservar sistema de origem e identificador original.

### 3.2 Identidade de agente — campos mínimos

`agent_id`, `display_name`, `role`, `owner_role`, `status`, `version`, `description`, `project_scopes`, `capability_ids`, `allowed_actions`, `denied_actions`, `data_sensitivity_allowed`, `approved_sources`, `tool_access`, `approval_requirements`, `cost_model_ref`, `health_state`, `declared_at`, `last_tested_at`, `last_verified_at`, `evidence_refs`.

O Registry deve classificar cada atributo como DECLARED, TESTED ou VERIFIED. VERIFIED exige evidência reproduzível e data de verificação; configuração declarada não prova permissão efetiva.

## 4. Contrato de autorização e estados

### 4.1 Níveis de ação

- **P0 Consultar:** leitura de fontes autorizadas.
- **P1 Preparar:** rascunhos, análises, planos e propostas.
- **P2 Alteração interna controlada:** somente após permissão específica, reversibilidade, versão/backup, idempotência e readback.
- **P3 Efeito externo/compromisso:** aprovação explícita do CEO para objeto, ação, limites e validade.
- **P4 Segurança/autoridade/produção crítica:** aprovação do CEO e responsável técnico autorizado, com segregação de funções e evidência.

A classificação P0–P4 é classificação de risco e gate documental; não representa controle técnico já implantado. Nenhum agente pode conceder a si mesmo permissões.

### 4.2 Ciclo de aprovação

Estados permitidos: NOT\_REQUIRED, PENDING, GRANTED, REJECTED, EXPIRED, REVOKED, INVALIDATED. A aprovação deve referenciar `approval_id`, aprovador, timestamp, ação, recurso, escopo, limites, validade, versão da política e evidência. Rejeição, expiração, revogação, alteração material ou divergência de escopo bloqueiam a ação.

### 4.3 Estados de tarefa

PROPOSED → AUTHORIZATION\_PENDING → READY → RUNNING → SUCCEEDED \| PARTIAL \| FAILED \| BLOCKED \| ESCALATED → CLOSED.

- CLOSED só é permitido após critério de aceite, evidência e readback.
- PARTIAL não equivale a SUCCEEDED.
- BLOCKED e ESCALATED exigem motivo e próxima condição para retomada.
- Falha de ferramenta não pode ser convertida em sucesso por inferência.

## 5. AIO Execution Trace — envelope de evento v0.1

Cada evento deve conter, quando aplicável:

| Campo | Tipo lógico | Regra |
| --- | --- | --- |
| schema\_version | string | Versão do envelope |
| event\_id | string | Único e imutável |
| trace\_id | string | Correlação ponta a ponta |
| request\_id | string | Solicitação de origem |
| task\_id | string | Tarefa relacionada |
| parent\_event\_id | string/null | Evento causal anterior |
| sequence | integer | Ordem monotônica dentro do trace |
| occurred\_at\_utc | datetime | Momento em que ocorreu |
| recorded\_at\_utc | datetime | Momento em que foi registrado |
| event\_type | enum | Tipo do evento |
| actor\_type / actor\_id | enum/string | Humano, agente, serviço ou sistema |
| agent\_id / agent\_version | string/null | Agente e versão, se aplicável |
| project\_id | string | Projeto proprietário |
| action / resource / scope | string/object | Ação e alvo delimitados |
| permission\_decision | enum | ALLOW, DENY, NOT\_EVALUATED |
| policy\_version | string | Política aplicada |
| approval\_id | string/null | Aprovação associada |
| input\_refs / output\_refs | array | Referências, sem copiar segredos |
| evidence\_refs | array | Evidências verificáveis |
| idempotency\_key | string/null | Proteção contra duplicação |
| status | enum | Estado resultante |
| error\_code / retry\_of | string/null | Falha ou repetição |
| partial\_result | boolean | Indica resultado parcial |
| source\_system / source\_record\_id | string/null | Proveniência |
| integrity\_hash / previous\_event\_hash | string/null | Integridade, se suportada |

Eventos mínimos: REQUEST\_RECEIVED, CONTEXT\_RETRIEVED, PLAN\_CREATED, PERMISSION\_CHECKED, APPROVAL\_REQUESTED, APPROVAL\_GRANTED, APPROVAL\_REJECTED, APPROVAL\_EXPIRED, APPROVAL\_REVOKED, APPROVAL\_INVALIDATED, TASK\_ASSIGNED, ACTION\_STARTED, ACTION\_SUCCEEDED, ACTION\_FAILED, ACTION\_PARTIAL, READBACK\_COMPLETED, BLOCKED, ESCALATED e TASK\_CLOSED.

Regras: timestamps UTC; sequência não ambígua; correção via evento compensatório; nunca registrar tokens, senhas, chaves ou dados pessoais desnecessários. JSONL append-only é formato proposto, ainda não implantado. Hash encadeado é controle complementar, não prova isolada de imutabilidade.

## 6. Agent Capability Registry — especificação funcional

Registro lógico único, incorporado ao AIO Hub, sem presumir banco ou serviço separado.

Entidades:

- **Agent:** identidade, papel, owner role, versão e estado.
- **Capability:** capacidade atômica, entradas, saídas, limites e riscos.
- **Permission:** ação, recurso, escopo, nível P0–P4 e gate.
- **Evidence:** testes, logs, readbacks e validade.
- **Assignment:** agente atribuído, tarefa, prazo e dependências.

Estados de capacidade: PROPOSED, DECLARED, TESTED, VERIFIED, SUSPENDED, RETIRED. Transições exigem evidência e ator autorizado. Capacidade suspensa/retirada não pode ser atribuída. Toda atribuição deve validar compatibilidade de projeto, sensibilidade, permissão, disponibilidade e versão.

Critério de aceite: não permitir atribuição quando identidade, escopo ou capacidade necessária não estiver VERIFIED ou quando a política exigir evidência adicional. O MVP documental deverá catalogar agentes existentes sem alterar permissões.

## 7. AIO Observability Layer — especificação funcional

A camada consome eventos e evidências do Trace e apresenta, dentro do AIO Hub, saúde operacional por agente, módulo e projeto.

Métricas candidatas:

- disponibilidade e taxa de sucesso;
- falhas, bloqueios, escalonamentos e retries;
- latência p50/p95/p99 quando volume suficiente;
- tarefas abertas, parciais e encerradas;
- freshness/cobertura de telemetria;
- divergências de readback;
- custo por tarefa aceita, somente quando dados de custo confiáveis existirem.

Cada métrica precisa de `metric_id`, definição, fórmula, unidade, janela, filtros, fonte, cobertura, limiar, owner role e versão. Não definir SLO/alerta de produção até obter baseline real, volume adequado, cobertura conhecida e aprovação técnica. Dados de staging S1 não podem ser generalizados para todos os agentes.

## 8. AIO Knowledge Intelligence — especificação funcional

O Segundo Cérebro recupera e relaciona conhecimento, mas não substitui fontes oficiais nem concede autorização.

Registro mínimo: `knowledge_id`, source\_system, source\_record\_id, source\_url, source\_owner, version/hash, observed\_at, last\_verified\_at, authority\_status, sensitivity, project\_id, relations, summary, evidence\_refs e confidence.

Estados de autoridade: APPROVED\_SOURCE, OFFICIAL\_PROJECT\_SOURCE, VERIFIED\_OPERATIONAL\_RECORD, AUDIT\_REPORT, PROPOSAL, HYPOTHESIS, SUPERSEDED, CONFLICTED. Conflitos preservam todas as versões e origens. Resultados de busca devem retornar fonte, data, versão, autoridade e lacunas. Memória ou resumo sem fonte não prevalece sobre fonte oficial.

Critério de aceite: recuperar a fonte correta, citar sua proveniência e sinalizar divergência/obsolescência; não apresentar hipótese como decisão aprovada.

## 9. IO Coach Intelligent Analytics — especificação funcional

Unidade analítica: agente × tarefa × projeto × período × provedor/modelo. Dimensões:

- consumo e custo observado, estimado ou imputado;
- latência, throughput, falhas e retries;
- aceite, retrabalho, defeitos e aderência ao critério;
- resultado, tempo poupado medido, custo evitado demonstrável e valor atribuível.

Cada valor deve indicar método, moeda, período, origem, grau de confiança e classe MEASURED, ESTIMATED, IMPUTED ou PROXY. Valor financeiro não medido não pode ser inventado nem inferido apenas de atividade. Sem fonte, exibir NOT\_MEASURED, nunca zero.

Critério de aceite: reconciliar consumo com fonte, distinguir custo faturado de estimado e separar benefício medido de proxy. Não criar metas de ROI antes de baseline e metodologia aprovadas.

## 10. Owners por função — proposta, não nomeação

| Frente | Accountable (papel) | Responsible (papel) | Consulted |
| --- | --- | --- | --- |
| Contratos compartilhados | CTO | Arquiteto de Sistemas / Process Architect | Orquestrador, Segurança, CEO |
| Capability Registry | CTO | Senior Software Engineer / Full Stack | Owners dos agentes, Orquestrador |
| Execution Trace | CTO | Senior Software Engineer / Full Stack | Orquestrador, Segurança, IO Coach |
| Observability | CTO | Engenharia / Observability | Owners dos agentes, IO Coach |
| Knowledge Intelligence | CTO | Knowledge Architect / Segundo Cérebro | Process Architect, owners das fontes |
| IO Coach Analytics | CEO para política econômica; CTO para solução técnica | IO Coach / Data & Analytics | CFO, Orquestrador, owners dos agentes |

Estas são responsabilidades funcionais propostas, não designações de pessoas, permissões ou contratações aprovadas. CEO mantém autoridade final para estratégia, finanças, risco, legal, privacidade e ações reservadas.

## 11. Testes transversais e critérios de aceite

1. Agente sem identidade válida não recebe tarefa.
2. Capacidade DECLARED ou TESTED, mas não VERIFIED, não satisfaz gate que exija verificação.
3. Permissão ausente, expirada ou revogada bloqueia antes da ação.
4. Alteração material invalida aprovação anterior.
5. Reenvio com mesma idempotency\_key não duplica efeito.
6. Falha de ferramenta gera FAILED/PARTIAL e evento correlacionado.
7. Readback divergente impede TASK\_CLOSED.
8. Trace permite reconstruir ator, ação, política, aprovação, resultado e evidências.
9. Observability indica cobertura insuficiente e não extrapola staging para produção.
10. Knowledge Intelligence retorna fonte, versão, autoridade e conflito.
11. IO Coach separa medido, estimado, imputado e proxy.
12. Jarvis não cria fluxo de orquestração paralelo.
13. Módulos são acessados somente pelo AIO Hub.
14. Dados sensíveis são minimizados e não aparecem em logs ou relatórios sem necessidade e autorização.

## 12. Sequência de execução proposta

- **F1.1 — Revisão do contrato:** resolver ambiguidades, aprovar nomenclatura e envelopes.
- **F1.2 — Registry documental:** inventariar agentes e capacidades; classificar DECLARED/TESTED/VERIFIED.
- **F1.3 — Trace specification:** validar eventos, correlação, idempotência, segurança e readback.
- **F1.4 — Observability specification:** definir métricas, cobertura e thresholds somente com dados reais.
- **F1.5 — Knowledge specification:** reconciliar proveniência, autoridade e discrepâncias existentes.
- **F1.6 — IO Coach specification:** mapear fontes de consumo/custo/benefício e metodologia.
- **Gate Fase 1:** revisão técnica do CTO e aprovação documental do CEO. Só depois podem ser submetidos pedidos separados para protótipo, piloto, integração ou runtime.

## 13. Limites e estado

- **Aprovado:** cinco frentes de evolução tecnológica, conforme AIO-CTO-DEC-001.
- **Existente:** AIO-OPS-CONTRACT-001 v0.1 como rascunho operacional integrado.
- **Produzido nesta fase:** especificação técnica compartilhada v0.1, em rascunho.
- **Não aprovado ainda:** este contrato v0.1 como baseline definitiva.
- **Não implementado por este documento:** Registry operacional, pipeline Trace, telemetria transversal, indexação/runtime do Segundo Cérebro, analytics integrado, RBAC/ABAC, backend ou integrações.
- **Não autorizado:** gastos, contratação, produção, migração, alteração de permissões, uso de dados sensíveis, escrita em fontes oficiais ou ações externas.

**Critério de encerramento:** cada item só poderá ser marcado como implementado, testado ou verificado mediante artefato, execução reproduzível, evidência e readback correspondentes.

## 14. Revisão técnica F1.1 — decisões de desenho e bloqueios explícitos — 2026-10-30

**Resultado:** revisão técnica documental realizada. As decisões abaixo resolvem os padrões de engenharia que podem ser definidos sem inventar configurações existentes ou ultrapassar a autoridade do CEO. Este adendo não promove o contrato a baseline aprovada e não autoriza implementação.

### 14.1 Identidade canônica de agentes e registros

**Decisão técnica proposta:** o Agent Capability Registry, como módulo lógico incorporado ao AIO Hub, será a referência de identidade e capacidade dos agentes. Não criar catálogo concorrente.

- IDs novos devem ser globalmente únicos e imutáveis; UUIDv7 é o padrão recomendado para novos registros.
- IDs legados não serão renomeados nem substituídos; manter tabela de correspondência entre ID legado e ID canônico.
- `agent_id` identifica a instância lógica/identidade persistente do agente; `agent_version` identifica sua versão executável/configuracional; `capability_id` identifica capacidade atômica.
- O Orquestrador é o único componente autorizado a emitir `request_id`, `task_id` e `trace_id` no fluxo de execução; emissores de eventos recebem `event_id` único e sequência atribuída pelo serviço de Trace.
- Até o Registry existir e ser validado, o inventário é documental e nenhum agente pode ser considerado VERIFIED por simples declaração.

**Bloqueio resolvido:** fonte lógica e regra de identidade definidas. **Pendente:** inventariar os agentes concretos e reconciliar IDs históricos.

### 14.2 Aprovação, validade e revogação

- Toda aprovação é vinculada a um único objeto de ação ou conjunto explícito de ações, recurso, projeto, limites, política e evidência.
- Aprovação sem validade explícita é inválida para execução.
- Não existe validade universal presumida; o aprovador define a validade no momento da aprovação.
- Mudança de conteúdo, recurso, valor, destinatário, escopo, risco ou versão material invalida a aprovação e exige nova decisão.
- Revogação e expiração são eventos próprios; não podem ser apagadas nem substituídas por status local.
- P0/P1 permanecem limitados ao escopo autorizado da tarefa. P2 requer permissão específica, reversibilidade, versão/backup, idempotência e readback. P3 exige aprovação explícita do CEO. P4 exige CEO e responsável técnico autorizado, com segregação de funções.
- A aprovação de uma especificação, documento ou plano não aprova sua execução.

**Bloqueio resolvido:** sem aprovação delimitada, válida e rastreável, a ação é DENY. **Pendente:** implementação de enforcement; não há RBAC/ABAC comprovado.

### 14.3 Retenção e acesso aos eventos

**Padrão técnico conservador:**

- Não definir prazo numérico universal de retenção nesta revisão, pois depende de finalidade, obrigação legal, contrato, sensibilidade e fonte.
- Cada classe de evento deverá ter owner, finalidade, classificação, base/justificativa de retenção, prazo aprovado, descarte e acesso autorizados.
- Até existir política de retenção aprovada, persistência de logs em runtime fica bloqueada; especificação e testes com dados sintéticos podem prosseguir.
- Acesso por menor privilégio, projeto e função; leitura administrativa e exportação devem gerar registro de auditoria.
- Correções são eventos adicionais; trilha original preservada segundo a política aprovada.

**Bloqueio resolvido:** nenhuma retenção arbitrária será presumida. **Pendente impeditivo para persistência real:** política de retenção e owner de dados aprovados.

### 14.4 Classificação, privacidade e dados sensíveis

Adotar classificação documental inicial:

- PUBLIC: conteúdo autorizado para divulgação.
- INTERNAL: operação interna comum.
- CONFIDENTIAL: informação empresarial, financeira ou operacional restrita.
- RESTRICTED: dados pessoais sensíveis, credenciais, segredos, dados regulados ou conteúdo de alto impacto.

Regras:

- RESTRICTED é negado por padrão em prompts, traces, relatórios, telemetria e datasets de teste.
- Credenciais, tokens, senhas, chaves privadas e segredos nunca são registrados; mascaramento é obrigatório antes da emissão do evento.
- Dados pessoais só podem ser processados quando necessários, com finalidade, base/justificativa, escopo, owner, acesso e prazo de retenção aprovados.
- Usar referências a registros e dados minimizados, não cópias integrais de payloads.
- Qualquer exceção requer avaliação de privacidade/jurídica e aprovação do CEO antes de uso operacional.

**Bloqueio resolvido:** deny-by-default para dados RESTRICTED e segredo; minimização como padrão. **Pendente impeditivo para dados pessoais/restritos:** revisão jurídica/privacidade e autorização específica.

### 14.5 Critério para capacidade VERIFIED

Uma capacidade só poderá ser VERIFIED quando existir pacote de evidência versionado contendo:

1. agente, versão, capability\_id e escopo testado;
2. pré-condições, ambiente e configuração;
3. casos positivos e negativos, incluindo permissões ausentes, contexto insuficiente e falha de ferramenta;
4. resultado reproduzível e logs sem segredos;
5. critério de aceite objetivo e todos os testes obrigatórios aprovados;
6. responsável pela execução, data, evidências e readback;
7. limitações conhecidas e data/condição de expiração da verificação.

TESTED significa que testes foram executados, mas não necessariamente aprovados integralmente. VERIFIED significa que o conjunto de aceite foi satisfeito para aquela versão e escopo. Mudança material de versão, permissão, ferramenta ou escopo rebaixa o estado para DECLARED/TESTED até nova verificação.

**Bloqueio resolvido:** definição objetiva de VERIFIED estabelecida. **Pendente:** executar os testes para cada agente/capacidade; nenhum status é promovido por este documento.

### 14.6 Fontes de telemetria e custos

Criar um catálogo de fontes dentro da especificação do IO Coach, sem conectores ou coleta automática nesta etapa. Cada fonte deverá registrar: provider/source\_id, owner, tipo de dado, granularidade, unidade, moeda, período, método de extração, timestamp, cobertura, limitações, classificação, permissão, evidência de reconciliação e última verificação.

Ordem de confiabilidade:

1. fatura/relatório oficial do provedor ou cobrança efetivamente faturada;
2. exportação oficial de uso/consumo do provedor;
3. telemetria técnica observada com método reproduzível;
4. estimativa baseada em preço público e consumo observado;
5. proxy explicitamente identificado.

Não somar moedas sem taxa de câmbio, data e fonte. Não inferir custo de tokens quando uso não está disponível. Não inferir benefício financeiro de quantidade de tarefas ou tempo teórico. Exibir NOT\_MEASURED quando não houver fonte confiável.

**Bloqueio resolvido:** hierarquia e campos de fonte definidos. **Pendente:** mapear provedores e fontes reais por agente; sem esse mapa, analytics financeiro não pode ser considerado operacional.

### 14.7 Integridade, idempotência e recuperação

- Eventos são append-only no desenho lógico; atualização destrutiva ou reordenação silenciosa é proibida.
- Cada trace possui sequência monotônica e relação causal por parent\_event\_id; eventos fora de ordem são sinalizados, não corrigidos silenciosamente.
- Idempotency key é obrigatória para qualquer ação com efeito; chave deve ser estável para a mesma intenção e escopo, sem incluir segredo.
- Hash encadeado é controle de detecção de alteração, não garantia isolada de imutabilidade. O desenho de produção deve definir armazenamento protegido, acesso, backup, restauração e monitoramento.
- Antes de qualquer produção, executar testes documentados de backup/restore, perda parcial, duplicação, evento atrasado, corrupção de hash e divergência de readback.
- Falha de integridade ou readback bloqueia fechamento e aciona escalonamento.

**Bloqueio resolvido:** comportamento lógico e testes de recuperação definidos. **Pendente impeditivo para produção:** mecanismo real de persistência protegida, backup/restore testado e evidências.

### 14.8 Responsabilidades

Manter os papéis funcionais já propostos:

- CTO: accountable técnico e responsável pela arquitetura, segurança técnica e gates de engenharia.
- Senior Software Engineer / Full Stack: responsável pela implementação futura, em colaboração com CTO e com canal direto ao CEO.
- Orquestrador: coordenação e emissão de identidade de tarefas/traces.
- Owners dos agentes: responsáveis por escopo, versão, fontes e evidências de suas capacidades.
- CFO/IO Coach: metodologia econômica, reconciliação de custos e classificação de valor.
- Segurança/Privacidade/Jurídico: consultados obrigatórios em dados RESTRICTED, retenção, obrigações legais e exposição externa.
- CEO: aprovação final de orçamento, contratação, risco, privacidade, mudanças de política, dados pessoais e ações externas.

Não nomear pessoas nem conceder permissões por inferência. Nomeações e contratação continuam sujeitas a decisão do CEO.

### 14.9 Resultado da revisão F1.1

| Ponto | Resolução documental | Estado remanescente |
| --- | --- | --- |
| Identidade dos agentes | Registry lógico no AIO Hub; IDs únicos e legado preservado | Inventário real pendente |
| Aprovação e validade | Escopo delimitado; validade explícita; alteração invalida | Enforcement não implementado |
| Retenção | Sem prazo arbitrário; política por classe e finalidade | Política aprovada pendente; persistência bloqueada |
| Privacidade | Classificação e deny-by-default para RESTRICTED | Revisão jurídica/CEO para exceções |
| VERIFIED | Pacote de testes e evidências definido | Testes por agente pendentes |
| Telemetria/custos | Hierarquia e catálogo de fontes definidos | Mapeamento de fontes reais pendente |
| Integridade/recuperação | Append-only lógico, idempotência e testes obrigatórios | Infraestrutura e testes reais pendentes |
| Owners | Papéis funcionais definidos | Nomeações individuais não feitas |

**Conclusão CTO:** F1.1 está concluída no nível de desenho documental. Os pontos que dependem de decisão jurídica, política de dados, contratação, configuração real ou evidência operacional permanecem gates explícitos, não pendências escondidas. AIO-TECH-CONTRACT-001 v0.1 permanece RASCUNHO TÉCNICO até revisão final e aprovação documental do CEO.

**Próxima etapa segura:** F1.2 — inventário documental dos agentes e capacidades já existentes, sem alterar permissões, executar agentes ou criar runtime.

## 15. Fase 1.2 — inventário documental inicial de agentes e capacidades — 2026-10-30

Foi criado sob ARQ-001 o documento **AIO-AGENT-REGISTRY-001 — Inventário Documental Inicial de Agentes e Capacidades v0.1**: [AIO-AGENT-REGISTRY-001 — Inventário Documental Inicial de Agentes e Capacidades v0.1](https://app.notion.com/p/409fd84ad777814bb88bef6e9231ce3c).

O inventário registra Jarvis e Orquestrador como componentes documentados, e as famílias de pesquisa, validação de evidências, auditoria metodológica, jurídico/risco e escalonamento humano como funções descritas. Distingue funções organizacionais de agentes e marca IDs canônicos, instâncias, permissões efetivas, testes e runtime como não verificados quando não há evidência.

**Estado:** inventário documental inicial criado; Registry operacional não implementado; nenhum agente foi criado, ativado, promovido a VERIFIED ou recebeu permissão. Próximo passo: reconciliar IDs/instâncias concretas em artefatos existentes.

## 16. Especificação Intermediária do Contrato Canônico de Dados e Eventos — v0.2-draft

**Data:** 2026-10-30
**Base:** parecer técnico assistido e matriz C-01 a C-17, registrados nas seções 25–29 de AIO-IEE-IMPL-001.
**Estado:** DRAFT / NÃO NORMATIVO / NÃO AUTORIZA PRODUÇÃO.

### 16.1 Objetivo e convenções

Consolidar a direção técnica aprovada para revisão e ratificação pelo CTO formalmente nomeado. Esta versão preserva v0.1 como histórico e não constitui JSON Schema, contrato normativo, autorização para persistência, execução, integração, migração, alteração de permissões ou produção.

- DEFINIDO-DRAFT: direção estrutural recomendada.
- CONDICIONAL: aplicável somente quando a condição descrita ocorrer.
- PENDENTE: depende de política, catálogo, valor numérico, threat model ou decisão formal.

### 16.2 Envelope conceitual

| Campo | Tipo conceitual | Regra preliminar | Estado |
| --- | --- | --- | --- |
| schema\_name / schema\_version | string | Família e versão do contrato | DEFINIDO-DRAFT |
| event\_id | UUID | Identificador único do evento | DEFINIDO-DRAFT |
| event\_type | enum namespaced | Natureza do fato; não representa estado | Catálogo PENDENTE |
| occurred\_at\_utc | timestamp UTC | Momento de ocorrência, quando conhecido | DEFINIDO-DRAFT |
| recorded\_at\_utc | timestamp UTC | Registro no produtor | DEFINIDO-DRAFT |
| received\_at\_utc | timestamp UTC | Ingestão pelo coletor | CONDICIONAL |
| producer\_id | string | Identidade lógica do produtor | DEFINIDO-DRAFT |
| producer\_sequence | integer | Sequência monotônica por produtor | CONDICIONAL |
| trace\_id | UUID/string | Agrupa execução; não prova ordem total | DEFINIDO-DRAFT |
| parent\_event\_id / correlation\_id | UUID/string | Causalidade e correlação | CONDICIONAL |
| principal\_id | string | Principal reconhecido pelo mecanismo de identidade | PENDENTE |
| effective\_actor\_id / delegator\_id | string | Ator efetivo e delegador | CONDICIONAL |
| scope | object tipado | Tipo e identificador do escopo | DEFINIDO-DRAFT |
| resource | object tipado | Tipo e identificador do recurso | CONDICIONAL |
| action\_status | enum | Resultado da ação | Catálogo PENDENTE |
| task\_status | enum | Estado do ciclo da tarefa | Catálogo PENDENTE |
| approval | object tipado | Decisão de autorização/dispensa | Política PENDENTE |
| evidence\_refs | array EvidenceRef | Referências com proveniência | DEFINIDO-DRAFT |
| payload | object versionado | Dados específicos do evento | DEFINIDO-DRAFT |
| classification | enum | Classificação de sensibilidade | Política PENDENTE |
| integrity | object | Metadados de integridade, se aprovados | PENDENTE; desativado por padrão |

### 16.3 Objetos tipados

**Scope**

- scope\_type: valores candidatos GLOBAL e PROJECT.
- project\_id obrigatório para PROJECT; omitido para GLOBAL, salvo extensão aprovada.
- GLOBAL não concede acesso global nem contorna isolamento.

**Resource**

- resource\_type e resource\_id: tipo e identificador em namespace declarado.
- resource\_version opcional; source\_system obrigatório para recurso externo.
- Referência sem tipo/namespace reconhecível não é canônica.

**Approval**

- decision: valores candidatos APPROVED, DENIED, NOT\_REQUIRED, NOT\_EVALUATED, EXPIRED e REVOKED.
- policy\_id e policy\_version obrigatórios para NOT\_REQUIRED e decisões baseadas em política.
- decided\_at\_utc, valid\_until\_utc, decision\_reason, approver\_id e scope\_binding condicionais.
- NOT\_EVALUATED em ação protegida resulta em bloqueio (fail-closed). Registro não substitui autenticação nem enforcement.

**EvidenceRef**

- evidence\_id, source\_system e source\_record\_id para identificação/proveniência.
- locator seguro, sujeito a controle de acesso.
- version e content\_hash opcionais somente quando fornecidos/validados pela origem.
- authority\_status preliminar: PRIMARY, OFFICIAL, SECONDARY, UNVERIFIED ou UNKNOWN.
- sensitivity classifica a evidência. A referência não concede acesso nem comprova isoladamente a veracidade.

### 16.4 Catálogos preliminares

**action\_status:** SUCCEEDED, PARTIAL, FAILED, BLOCKED, CANCELLED, UNKNOWN. PARTIAL nunca equivale a sucesso integral e exige descrição do concluído e do pendente.

**task\_status:** PENDING, RUNNING, WAITING\_APPROVAL, SUCCEEDED, PARTIAL, FAILED, BLOCKED, CANCELLED. Transições e estados terminais permanecem PENDENTES.

**event\_type:** namespaced por domínio/produtor (exemplo: agent.execution.started); catálogo de nomes e owners PENDENTE.

**classification:** PUBLIC, INTERNAL, CONFIDENTIAL, RESTRICTED como candidatos. RESTRICTED permanece deny-by-default.

**severity:** não incluído como campo obrigatório; catálogo operacional, impacto e resposta PENDENTES.

### 16.5 Matriz preliminar de obrigatoriedade

| Campo | Obrigatoriedade | Condição |
| --- | --- | --- |
| schema\_name, schema\_version, event\_id, event\_type | Obrigatório | Todo evento |
| producer\_id | Obrigatório | Todo evento |
| occurred\_at\_utc, recorded\_at\_utc | Obrigatório quando conhecido | Incerteza deve ser explícita |
| producer\_sequence | Condicional | Quando produtor suporta sequência |
| trace\_id | Obrigatório | Eventos de execução |
| scope | Obrigatório | Todo evento; não altera autorização |
| resource | Condicional | Evento referente a recurso |
| action\_status | Condicional | Resultado de ação |
| task\_status | Condicional | Ciclo de tarefa |
| approval | Condicional | Ação sujeita a autorização/dispensa |
| evidence\_refs | Condicional | Resultado/decisão depende de evidência |
| classification | Obrigatório | Registro transmitido ou persistido |
| integrity | Opcional | Somente após protocolo aprovado |

### 16.6 Regras de consistência

1. event\_type não substitui action\_status nem task\_status.
2. SUCCEEDED não pode coexistir com erro impeditivo não resolvido no mesmo resultado lógico.
3. NOT\_REQUIRED exige policy\_id, policy\_version e razão verificável.
4. NOT\_EVALUATED não autoriza ação protegida; EXPIRED/REVOKED não equivalem a APPROVED.
5. producer\_sequence não pode ser reutilizada pelo mesmo produtor; lacunas são detectáveis, não inferidas.
6. Timestamp não determina sozinho ordem causal.
7. GLOBAL não significa permissão global.
8. EvidenceRef sem proveniência não é evidência verificada.
9. Campos desconhecidos seguem política explícita de compatibilidade; não são ignorados silenciosamente.
10. Falha de validação, identidade ou autorização resulta em bloqueio.

### 16.7 Idempotência, integridade e versionamento

- Ações com efeitos exigem chave de idempotência estável e escopo explícito antes da execução.
- Repetição dentro da janela válida retorna resultado registrado sem repetir o efeito; retry automático de ação não idempotente é proibido.
- TTL, armazenamento, concorrência, replay, colisão e expiração permanecem PENDENTES.
- Hash/cadeia de integridade não será ativada nem alegada como imutabilidade sem canonicalização, algoritmo, gestão de chaves e threat model aprovados.
- Major indica mudança incompatível; minor, extensão compatível; patch, correção sem mudança semântica. Depreciação, janela de suporte, migração e contract tests permanecem PENDENTES.

### 16.8 Segurança, privacidade e retenção

1. Minimizar dados; não inserir credenciais, tokens, segredos ou dados pessoais desnecessários.
2. RESTRICTED permanece bloqueado por padrão.
3. Redação/pseudonimização, finalidade, owner, acesso, retenção, descarte, backup e resposta a incidentes exigem política por classe.
4. Threat model e revisão jurídica/privacidade são gates anteriores à persistência real.
5. Limites numéricos de payload, arrays, profundidade, anexos e strings dependem de perfil de uso e validação técnica.
6. Não persistir dados reais com base apenas neste rascunho.

### 16.9 Critérios para versão normativa

- Ratificação pelo CTO formalmente nomeado, com identidade e decisões registradas.
- Enums e tabela de estados/transições fechados.
- Identidade, autenticação, delegação, causalidade e concorrência especificadas.
- EvidenceRef e resolução segura de locators definidas.
- Catálogo de erros/severidade reconciliado com OPS/TECH.
- Threat model, TTL/idempotência e limites de payload definidos.
- Política de classificação, retenção, privacidade e descarte aprovada.
- JSON Schema gerado da versão ratificada e validado por contract tests.
- Aprovação CEO separada para persistência, integração, migração, custos, permissões ou produção.

### 16.10 Estado

| Item | Estado |
| --- | --- |
| Especificação intermediária v0.2-draft | PREPARADA DOCUMENTALMENTE |
| Ratificação por CTO humano formalmente nomeado | PENDENTE |
| Catálogos e políticas normativas | PARCIAL / PENDENTE |
| JSON Schema canônico | NÃO GERADO |
| Fixtures FX-01 a FX-07 | RASCUNHOS NÃO EXECUTADOS |
| Testes automatizados | NÃO EXECUTADOS |
| Runtime, persistência e integrações | NÃO IMPLEMENTADOS / NÃO VERIFICADOS |
| Autorização para produção | NÃO CONCEDIDA |

**Estado global:** SPEC\_V0\_2\_DRAFT\_RECORDED / CTO\_HUMAN\_RATIFICATION\_PENDING / CANONICAL\_SCHEMA\_BLOCKED / NO\_PRODUCTION\_AUTHORIZATION.

## 17. Especificação de Reconciliação do Contrato Canônico — v0.2.1-draft

**Data:** 2026-10-30
**Base:** seção 16 deste documento; contratos AIO-OPS-CONTRACT-001 v0.1 e AIO-TECH-CONTRACT-001 v0.1; auditoria cruzada X-01 a X-08 da seção 30 do AIO-IEE-IMPL-001.
**Estado:** DRAFT DE RECONCILIAÇÃO / NÃO NORMATIVO / SUJEITO A RATIFICAÇÃO.

### 17.1 Objetivo e regra de preservação

Esta versão reconcilia os campos e semânticas dos contratos OPS/TECH com a estrutura intermediária v0.2. Não substitui nem altera os documentos-fonte. Todo campo legado relevante deve ter destino explícito no modelo canônico ou justificativa formal de descontinuação. Não haverá equivalência implícita entre enums apenas porque os nomes são semelhantes.

### 17.2 Envelope reconciliado — proposta

| Campo | Tipo conceitual | Regra proposta | Origem / observação |
| --- | --- | --- | --- |
| schema\_name | string | Família do contrato | v0.2 |
| schema\_version | string | Versão do contrato do produtor | OPS/TECH + v0.2 |
| event\_id | UUID | Único e nunca reutilizado | OPS/TECH |
| request\_id | string/UUID | Solicitação originadora; obrigatório quando evento deriva de solicitação | OPS/TECH |
| task\_id | string/UUID | Unidade de trabalho; obrigatório quando houver tarefa | OPS/TECH |
| trace\_id | string/UUID | Correlação ponta a ponta da execução | OPS/TECH |
| project\_id | string | Projeto proprietário; obrigatório para escopo PROJECT | OPS/TECH |
| parent\_event\_id | string/UUID | Relação causal, quando conhecida | OPS/TECH |
| trace\_sequence | integer | Ordem monotônica dentro do trace, se o coordenador garantir essa propriedade | OPS |
| producer\_id | string | Identidade lógica do produtor | v0.2 |
| producer\_sequence | integer | Ordem monotônica emitida pelo produtor, se suportada | v0.2 |
| occurred\_at\_utc | timestamp UTC | Momento da ocorrência | OPS/TECH |
| recorded\_at\_utc | timestamp UTC | Momento de registro pelo produtor | TECH |
| received\_at\_utc | timestamp UTC | Momento de recebimento pelo coletor | OPS/TECH |
| event\_type | enum namespaced | Fato ocorrido, não status | OPS/TECH + v0.2 |
| actor\_type | enum | HUMAN, AGENT, SERVICE ou SYSTEM como candidatos | OPS/TECH |
| actor\_id | string | Identidade do ator que emitiu/realizou o evento | OPS/TECH |
| principal\_id | string | Principal autenticado, se identidade estiver disponível | v0.2; arquitetura de identidade pendente |
| effective\_actor\_id | string | Ator efetivo em ação delegada | v0.2 |
| delegator\_id | string | Principal delegador, quando aplicável | v0.2 |
| role | string | Papel funcional no contexto, sem conceder permissão por si só | OPS/TECH |
| agent\_id | string | ID estável do agente, quando aplicável | OPS/TECH |
| agent\_version | string | Versão executada, quando aplicável | OPS/TECH |
| action | object/string tipado | Ação pretendida ou realizada | OPS/TECH |
| resource | object tipado | Recurso-alvo | OPS/TECH + v0.2 |
| scope | object tipado | Escopo da ação | OPS/TECH + v0.2 |
| permission\_decision | enum | Resultado da avaliação de permissão | OPS/TECH |
| policy\_version | string | Versão da política avaliada | OPS/TECH |
| approval\_ref | object/reference | Referência ao ciclo de aprovação | OPS/TECH |
| approval\_status | enum | Estado do ciclo de aprovação | OPS |
| action\_status | enum | Resultado da ação | v0.2 |
| task\_status | enum | Estado do ciclo da tarefa | OPS |
| input\_refs | array de Reference | Referências de entrada | OPS/TECH |
| output\_refs | array de Reference | Referências de saída | OPS/TECH |
| source\_system | string | Sistema de origem, quando externo | OPS/TECH |
| source\_record\_id | string | Identificador original na origem | OPS/TECH |
| evidence\_refs | array de EvidenceRef | Evidências e proveniência | OPS/TECH + v0.2 |
| idempotency\_key | string | Chave de idempotência, quando ação sujeita a repetição | OPS/TECH |
| error\_code | string | Código estável de falha, quando houver | OPS/TECH |
| retry\_of | string/UUID | Evento/operação original que está sendo repetido | OPS/TECH |
| partial\_result | object | Detalhes estruturados do resultado parcial; não boolean isolado | Migração do legado OPS/TECH |
| classification | enum | Classificação de sensibilidade | v0.2 |
| integrity | object | Metadados de integridade, somente após protocolo aprovado | OPS/TECH + v0.2 |

### 17.3 Separação obrigatória de autorização, aprovação e execução

As três dimensões são independentes e não podem ser fundidas em um único enum.

**permission\_decision**

- ALLOW: política avaliou e autorizou a ação no escopo e contexto apresentados.
- DENY: política negou a ação.
- NOT\_EVALUATED: avaliação não ocorreu ou não foi concluída; ação protegida deve ser bloqueada.
- policy\_version deve identificar a política aplicada.
- ALLOW não substitui aprovação humana quando a governança exigir aprovação adicional.

**approval\_status**

- NOT\_REQUIRED: política versionada determinou explicitamente que não é necessária aprovação.
- PENDING: aprovação solicitada e aguardando decisão.
- GRANTED: aprovação concedida, ainda sujeita à validade e ao escopo.
- REJECTED: aprovação recusada.
- EXPIRED: validade encerrada.
- REVOKED: aprovação revogada.
- INVALIDATED: aprovação invalidada por mudança material ou divergência de escopo.
- NOT\_REQUIRED exige policy\_id, policy\_version e decision\_reason.
- approval\_ref deve apontar para registro com aprovador, timestamp, ação, recurso, escopo, limites, validade e evidência.

**action\_status**

- SUCCEEDED, PARTIAL, FAILED, BLOCKED, CANCELLED e UNKNOWN permanecem candidatos da v0.2.
- O catálogo final precisa ser harmonizado com eventos OPS/TECH antes da ratificação.
- Uma permissão ALLOW ou aprovação GRANTED não significa que a ação foi executada ou concluída.

### 17.4 Estados de tarefa reconciliados

Preservar como baseline o ciclo documentado em OPS:

PROPOSED → AUTHORIZATION\_PENDING → READY → RUNNING → SUCCEEDED \| PARTIAL \| FAILED \| BLOCKED \| ESCALATED → CLOSED.

Regras:

- CLOSED somente após critério de aceite, evidência e readback.
- PARTIAL não equivale a SUCCEEDED e exige descrição de concluído, pendente e output\_refs.
- ESCALATED transfere a decisão/continuidade para o responsável humano definido; não é sucesso.
- WAITING\_APPROVAL não será introduzido como estado canônico separado nesta revisão; mapear para AUTHORIZATION\_PENDING enquanto a equivalência for confirmada.
- PENDING e CANCELLED da v0.2 não serão incorporados ao enum canônico sem decisão formal sobre transições, terminais e compatibilidade.
- A tabela completa de transições, eventos disparadores e condições de fechamento permanece pendente de ratificação.

### 17.5 Sequência e causalidade — modelo de dois escopos

A proposta preserva dois conceitos distintos:

- trace\_sequence: ordem dentro de um trace, atribuída pelo coordenador responsável pelo trace quando houver garantia de monotonicidade.
- producer\_sequence: ordem local emitida pelo produtor, útil para detectar lacunas e duplicatas daquele produtor.

Nenhum dos campos, isoladamente, prova ordem causal global. parent\_event\_id e correlation\_id continuam sendo relações explícitas. Timestamps não substituem causalidade. A política para múltiplos produtores concorrentes, reinício de sequência, lacunas, eventos atrasados e reordenação permanece PENDENTE. Se o runtime não puder garantir trace\_sequence, o campo deve ser omitido, não simulado.

### 17.6 Migração semântica de partial\_result

O boolean legado não será copiado como fonte de verdade isolada.

Mapeamento preliminar:

- partial\_result=false + status de sucesso integral → action\_status=SUCCEEDED, sujeito à validação das evidências.
- partial\_result=true ou status PARTIAL → action\_status=PARTIAL e objeto partial\_result obrigatório.
- O objeto deve descrever completed, remaining, reason e output\_refs quando aplicável.
- Combinações contraditórias (por exemplo, partial\_result=true com sucesso integral sem justificativa) devem ser rejeitadas para revisão, não normalizadas silenciosamente.
- Migração de registros históricos exige plano, backup, validação e autorização específica; não está autorizada por este documento.

### 17.7 Mapeamento dos campos legados OPS/TECH

| Campo OPS/TECH | Destino v0.2.1 | Regra |
| --- | --- | --- |
| event\_id | event\_id | Preservar |
| trace\_id | trace\_id | Preservar |
| task\_id | task\_id | Reintroduzir no envelope |
| project\_id | project\_id + scope | Preservar e tipar |
| parent\_event\_id | parent\_event\_id | Preservar |
| sequence | trace\_sequence | Preservar sem confundir com producer\_sequence |
| occurred\_at\_utc | occurred\_at\_utc | Preservar |
| received\_at\_utc | received\_at\_utc | Preservar |
| recorded\_at\_utc | recorded\_at\_utc | Preservar |
| actor\_type / actor\_id | actor\_type / actor\_id | Preservar; complementar com principal/delegação quando disponível |
| role | role | Preservar como contexto, não como autorização |
| agent\_id / agent\_version | agent\_id / agent\_version | Preservar |
| action | action | Tipar antes do schema final |
| resource / scope | resource / scope | Tipar sem perder identificadores originais |
| permission\_decision | permission\_decision | Preservar ALLOW/DENY/NOT\_EVALUATED |
| policy\_version | policy\_version | Preservar |
| approval\_id / approval\_ref | approval\_ref | Preservar referência e histórico |
| approval states | approval\_status | Preservar estados OPS |
| input\_refs / output\_refs | input\_refs / output\_refs | Preservar |
| source\_system / source\_record\_id | mesmos campos + EvidenceRef | Preservar proveniência |
| evidence\_refs | evidence\_refs | Tipar sem assumir permissão de leitura |
| idempotency\_key | idempotency\_key | Preservar |
| status | task\_status ou action\_status | Requer contexto; não mapear automaticamente |
| error\_code | error\_code | Preservar |
| retry\_of | retry\_of | Preservar; retry continua sujeito à idempotência |
| partial\_result | partial\_result object | Migrar semântica do boolean legado |
| integrity\_hash / previous\_event\_hash | integrity | Somente extensão opcional após protocolo aprovado |

### 17.8 Regras de compatibilidade e validação

1. Cada campo legado deve possuir mapeamento, regra de descontinuação ou decisão de não transportar.
2. Consumidores não devem interpretar permission\_decision, approval\_status, action\_status e task\_status como sinônimos.
3. status legado exige contexto do evento para determinar se corresponde a estado de tarefa ou resultado de ação.
4. Campos desconhecidos e versões não suportadas devem gerar comportamento explícito de rejeição, quarentena ou compatibilidade documentada.
5. IDs e referências externas devem conservar namespace e sistema de origem.
6. Eventos duplicados devem ser tratados por event\_id/idempotency\_key conforme semântica distinta; não deduplicar por timestamp.
7. Retry exige retry\_of e idempotency\_key quando aplicável; nenhuma repetição automática de ação não idempotente.
8. Nenhuma decisão de permissão pode ser inferida de role, agent\_id, project\_id ou scope isoladamente.

### 17.9 Pendências para ratificação

- Confirmar se trace\_sequence será garantida pelo Orchestrator e em qual escopo.
- Confirmar modelo de produtor, reinício e unicidade de producer\_sequence.
- Fechar tipos e enums de actor\_type, event\_type, action\_status e severity.
- Definir catálogo de action e subobjetos de resource/scope.
- Definir relação entre request\_id, task\_id e trace\_id e sua obrigatoriedade por evento.
- Fechar approval\_ref, policy\_id e política de validade/invalidação.
- Definir estrutura final de partial\_result.
- Harmonizar CLOSED/ESCALATED com eventos e critérios de encerramento.
- Definir limites, retenção, classificação, privacidade e threat model.
- Ratificação pelo CTO formalmente nomeado, com identidade e justificativas registradas.

### 17.10 Registro de governança

| Item | Estado |
| --- | --- |
| Reconciliação documental v0.2.1-draft | PREPARADA |
| Campos OPS/TECH mapeados | MAPEAMENTO DOCUMENTADO |
| Contratos OPS/TECH fonte | NÃO ALTERADOS |
| Ratificação CTO humano formalmente nomeado | PENDENTE |
| JSON Schema canônico | NÃO GERADO |
| Fixtures atualizados | NÃO REALIZADO |
| Testes automatizados | NÃO EXECUTADOS |
| Migração/persistência/integração | NÃO AUTORIZADAS |
| Produção | NÃO AUTORIZADA |

**Estado:** SPEC\_V0\_2\_1\_DRAFT\_PREPARED / SOURCE\_CONTRACTS\_PRESERVED / CTO\_RATIFICATION\_PENDING / CANONICAL\_SCHEMA\_BLOCKED / NO\_PRODUCTION\_AUTHORIZATION.

## 18. Resolução técnica preliminar R-01 a R-09 — proposta para ratificação — 2026-10-30

**Estado:** PROPOSTA TÉCNICA CONSOLIDADA / NÃO NORMATIVA / CTO\_RATIFICATION\_PENDING.

Esta seção registra o resultado do comando /aio resolve-pendencies. Complementa a seção 17 sem apagar o histórico nem alterar OPS v0.1, TECH v0.1 ou o parecer da matriz. A seção não representa ratificação de CTO humano nem autorização de implementação.

### 18.1 Decisões técnicas propostas

1. **R-01 — Identificadores:** request\_id identifica a solicitação; task\_id identifica a unidade de trabalho; trace\_id identifica a execução correlacionada. Um request pode gerar várias tasks. Relações de reexecução/continuação devem ser explícitas. Campos só são obrigatórios nos eventos pertencentes ao respectivo escopo.
2. **R-02 — trace\_sequence:** somente um serviço/coordenador Trace designado pode atribuir sequência monotônica por trace. O Orquestrador solicita/cria o trace, mas não emite a sequência. Enquanto o serviço não existir, omitir trace\_sequence; não simular.
3. **R-03 — producer\_sequence:** monotônica por producer\_id + producer\_epoch. Reinício exige novo epoch ou mecanismo equivalente documentado. Sequências de produtores diferentes não são comparáveis.
4. **R-04 — ator e delegação:** actor\_type candidato: HUMAN, AGENT, SERVICE, SYSTEM. principal\_id identifica a identidade reconhecida; effective\_actor\_id identifica o executor efetivo; delegator\_id é condicional à delegação. Identidade não verificada não autoriza ação.
5. **R-05 — eventos e severidade:** event\_type namespaced e versionado por domínio. severity não é obrigatória no envelope universal; catálogo de severidade aplica-se a incidentes/alertas e depende de owner de domínio.
6. **R-06 — ação, recurso e escopo:** objetos tipados. action declara verbo e parâmetros permitidos; resource declara tipo e identificador, com source\_system para recurso externo. PROJECT exige project\_id. GLOBAL é escopo de registro, nunca concessão de permissão global.
7. **R-07 — aprovação:** approval\_ref referencia registro separado com approval\_id, decision, approver\_id, decided\_at\_utc, policy\_id/version, validade, vínculo de action/resource/scope, limites e evidence\_refs. approval\_status é snapshot do estado observado no evento.
8. **R-08 — resultado parcial:** partial\_result contém completed, remaining, reason e output\_refs; next\_action e blocked\_by são condicionais. Exige action\_status=PARTIAL e impede task\_status=SUCCEEDED enquanto houver pendência impeditiva.
9. **R-09 — encerramento:** ESCALATED não é terminal até aceitação humana; CLOSED é terminal administrativo após aceite, evidência e readback. action\_status não substitui task\_status.

### 18.2 Regras transversais propostas

- Matriz de obrigatoriedade por event\_type deve ser definida antes do JSON Schema normativo.
- Evento inválido deve ser rejeitado ou colocado em quarentena com motivo; não pode ser descartado silenciosamente.
- event\_id e idempotency\_key são campos distintos. TTL, replay, concorrência e limites de payload dependem de requisitos e validação; nenhum valor numérico é definido aqui.
- approval\_status é snapshot; transições de aprovação devem ser eventos/registros próprios e imutáveis.
- occurred\_at\_utc, recorded\_at\_utc e received\_at\_utc representam ocorrência, registro no produtor e recebimento no coletor; received\_at\_utc é condicional à existência de coletor.
- Versionamento major/minor/patch, compatibilidade e política de campos desconhecidos precisam de ratificação antes do schema normativo.

### 18.3 Gates que permanecem bloqueantes

Retenção, descarte, acesso administrativo, classificação, privacidade, tratamento de dados pessoais/RESTRICTED, identidade/autenticação, RBAC/ABAC enforcement, threat model, TTL de idempotência, limites de payload, replay, concorrência, persistência, integrações, migração, infraestrutura paga e produção não são resolvidos por convenção técnica. Dependem de owners, avaliações e aprovações competentes.

### 18.4 Estado e autoridade

- R-01, R-03, R-06, R-08 e R-09: RESOLVED como propostas técnicas; ratificação pendente.
- R-02 e R-04: proposta técnica definida; owner e desenho de identidade/Trace pendentes.
- R-05 e R-07: proposta estrutural definida; catálogos, política e autoridade pendentes.
- CTO humano formalmente designado: não identificado nas fontes consultadas nesta rodada.
- JSON Schema normativo, fixtures e contract tests: bloqueados até ratificação.
- Nenhum runtime, persistência, integração ou produção é declarado.

**Próximo gate:** ratificação formal desta proposta pelo CTO humano designado. Após esse gate, preparar artefatos locais sintéticos e testes; autorização de runtime ou produção continuará separada.

## 19. Registro de acompanhamento da Fundação Zero — 2026-10-30

A resolução técnica preliminar R-01 a R-09 permanece proposta para ratificação, não normativa. Não foi identificada evidência de CTO humano formalmente designado nem de ratificação posterior nesta atualização. A v0.2.1 continua sendo a única candidata de reconciliação.

**Gates mantidos:** catálogo/owners de eventos; política de aprovação; identidade/autenticação e enforcement; retenção/descarte; privacidade e dados RESTRICTED; threat model; limites de payload; TTL, replay, concorrência e reordenação. Esses itens continuam dependentes de owners, requisitos e aprovações competentes.

**Não realizado:** JSON Schema normativo, fixtures, contract tests, testes locais, runtime, persistência, backend, autenticação, integrações, migração, deploy ou produção. Neon permanece desconectado. Nenhum contrato-fonte foi sobrescrito.

Foi criada automação diária “Acompanhar Fundação Zero”, programada para iniciar em 31/10/2026 às 09:00 (America/Sao\_Paulo), para acompanhar mudanças e evidências. A automação não ratifica decisões nem autoriza execução.

**Próximo gate técnico:** deliberação formal de CTO humano designado sobre R-01 a R-09; somente após ratificação, avaliar geração de schema/fixtures/testes locais. Qualquer runtime ou integração continua sujeito a autorização separada do CEO e aos gates aplicáveis.

## 20. Deliberação executiva e ratificação técnica R-01 a R-09 — 2026-10-30

**Decisão:** APROVADO pelo CEO, que assume expressamente a responsabilidade humana pela ratificação técnica, acumulando a função de CTO responsável para esta deliberação. A designação é do próprio CEO; não representa nomeação de um CTO humano distinto.

**Escopo ratificado:** aprovação conjunta das nove propostas técnicas R-01 a R-09 da seção 18, com as qualificações e dependências abaixo. A ratificação vale para os princípios e estruturas descritos, não para detalhes ainda dependentes de owners, políticas, requisitos ou validação.

- **R-01:** ratificado — separação de request\_id, task\_id e trace\_id, com obrigatoriedade contextual.
- **R-02:** ratificado em princípio — trace\_sequence somente por sequenciador Trace autoritativo formalmente designado; omitir até sua existência.
- **R-03:** ratificado — producer\_sequence monotônica por producer\_id + producer\_epoch.
- **R-04:** ratificado em princípio — distinção entre actor\_type, principal\_id, effective\_actor\_id e delegator\_id; desenho de identidade e enforcement permanecem sujeitos a projeto e aprovação próprios.
- **R-05:** ratificado em princípio — event\_type namespaced e versionado; catálogo e owners de domínio continuam pendentes.
- **R-06:** ratificado — action, resource e scope tipados; GLOBAL não concede permissão global.
- **R-07:** ratificado em princípio — approval\_ref referencia registro separado; política, catálogo, validade e autoridade de aprovação continuam pendentes.
- **R-08:** ratificado — partial\_result estruturado e distinção entre resultado parcial da ação e conclusão da tarefa.
- **R-09:** ratificado — ESCALATED não terminal até aceite humano; CLOSED exige aceite, evidência e readback.

**Limites que permanecem:** esta ratificação não fecha gates de privacidade, retenção/descarte, dados pessoais/RESTRICTED, identidade/autenticação, RBAC/ABAC, threat model, owners, catálogo completo de eventos, política de aprovação, TTL, limites de payload, replay, concorrência ou reordenação. Esses temas exigem decisões e evidências próprias.

**Autorização de execução:** não concedida. JSON Schema normativo, fixtures, contract tests e testes locais ainda não foram gerados ou executados. Runtime, persistência, backend, autenticação, integrações, migração, infraestrutura paga, deploy e produção continuam não autorizados. Neon permanece desconectado.

**Próxima etapa permitida:** atualizar a documentação para refletir a ratificação condicionada e preparar a especificação de schema/fixtures/testes locais como proposta técnica, sem executar implementação ou conectar sistemas. Qualquer avanço além disso requer os gates e autorizações correspondentes.

**Registro de autoridade:** CEO — responsável humano pela ratificação e decisão final; função de CTO acumulada pelo CEO para esta deliberação. ChatGPT — assistência técnica, sem autoridade humana independente.

## 21. Consolidação de estado após ratificação — 2026-10-30

**Esta seção prevalece para o estado atual** sobre referências anteriores que indicavam ratificação R-01 a R-09 pendente. As anotações anteriores são preservadas como histórico do estado observado antes da deliberação do CEO em 30/10/2026.

**Ratificação:** APROVADA pelo CEO, que assumiu expressamente a responsabilidade humana pela ratificação técnica, acumulando a função de CTO para esta deliberação. Não foi nomeado CTO humano distinto.

**Escopo:**

- R-01, R-03, R-06, R-08 e R-09: RATIFICADOS.
- R-02, R-04, R-05 e R-07: RATIFICADOS EM PRINCÍPIO, com dependências explicitamente mantidas.
- A ratificação aprova princípios e estruturas técnicas; não transforma dependências abertas em controles implementados.

**Estado atualizado da Fundação Zero:** RATIFICAÇÃO TÉCNICA DOCUMENTAL CONCLUÍDA PARA O ESCOPO ACIMA / GATES TRANSVERSAIS ABERTOS / FUNDAÇÃO ZERO AINDA NÃO CONCLUÍDA.

**Gates ainda abertos:** designação do sequenciador Trace; desenho de identidade e enforcement; catálogo e owners de eventos; política e autoridade de aprovação; privacidade; retenção/descarte; dados pessoais/RESTRICTED; autenticação; RBAC/ABAC; threat model; limites de payload; TTL; replay; concorrência e reordenação.

**Próximo trabalho documental permitido:** preparar uma proposta não normativa de JSON Schema, fixtures sintéticas e plano de testes locais, identificando campos e regras bloqueados pelas dependências acima. A proposta não deve ser tratada como schema canônico, executada como teste ou convertida em runtime sem aprovação e gates próprios.

**Não autorizado/não executado:** schema normativo, fixtures validadas, contract tests, testes locais, runtime, persistência, backend, autenticação, integrações, migração, infraestrutura paga, deploy ou produção. Neon permanece desconectado.

**Controle:** manter contratos-fonte e histórico; alterações posteriores devem ser versionadas e submetidas a readback. Esta consolidação é atualização documental, não declaração de implementação ou encerramento integral da Fundação Zero.

## 22. Proposta não normativa de envelope, fixtures sintéticas e plano de testes — 2026-10-30

**Estado:** DRAFT / NON-NORMATIVE / NOT EXECUTED. Esta seção é material de trabalho para revisão; não constitui JSON Schema canônico, contrato executável, fixture validada ou autorização de runtime.

### 22.1 Objetivo e limites

Preparar uma representação inicial do envelope de evento e um plano de validação local para orientar a próxima revisão. O material deve ser reconciliado com OPS/TECH e com os gates ainda abertos antes de qualquer ratificação adicional.

Não definir como fatos fechados: obrigatoriedade universal de campos, enums finais, catálogo de event\_type, limites de tamanho, política de retenção, autenticação, autorização, TTL, replay, concorrência ou compatibilidade de versões.

### 22.2 Estrutura conceitual proposta

Envelope ilustrativo:

```json
{
  "schema_version": "0.1-draft",
  "event_id": "evt_example_001",
  "event_type": "sample.domain.event.v1",
  "occurred_at_utc": "2026-10-30T12:00:00Z",
  "recorded_at_utc": "2026-10-30T12:00:01Z",
  "request_id": "req_example_001",
  "task_id": "task_example_001",
  "trace_id": "trace_example_001",
  "producer": {
    "producer_id": "sample-producer",
    "producer_epoch": "epoch-001",
    "producer_sequence": 1
  },
  "actor": {
    "actor_type": "AGENT",
    "principal_id": "principal-example",
    "effective_actor_id": "agent-example"
  },
  "action": {
    "verb": "sample",
    "parameters": {}
  },
  "resource": {
    "type": "sample-resource",
    "id": "resource-example",
    "source_system": "local-fixture"
  },
  "scope": {
    "type": "PROJECT",
    "project_id": "project-example"
  },
  "evidence_refs": [],
  "approval_ref": null,
  "action_status": "SUCCEEDED"
}
```

O exemplo é sintético. Valores, nomes, enums, tipos, presença/ausência de null e relações entre campos são ilustrativos e não normativos. trace\_sequence foi omitido porque nenhum sequenciador autoritativo foi designado. received\_at\_utc foi omitido porque não há coletor estabelecido. Não inferir autorização a partir de actor, role, resource ou scope.

### 22.3 Campos condicionais e bloqueios conhecidos

| Elemento | Proposta de regra | Dependência |
| --- | --- | --- |
| schema\_version | Versão explícita do envelope | Política major/minor/patch |
| event\_id | Identificador único do evento | Política de unicidade |
| event\_type | Namespace + domínio + versão | Catálogo e owners |
| request\_id / task\_id / trace\_id | Presença conforme escopo do evento | Matriz de obrigatoriedade |
| producer\_sequence | Escopo producer\_id + producer\_epoch | Regra de reinício/monotonicidade |
| trace\_sequence | Omitir até sequenciador designado | Owner e serviço Trace |
| actor/principal/delegação | Distinguir identidade e executor | Modelo de identidade e autenticação |
| action/resource/scope | Objetos tipados | Catálogo e política de autorização |
| approval\_ref | Referência a registro externo de aprovação | Política e autoridade de aprovação |
| partial\_result | Obrigatório para action\_status PARTIAL | Regras finais de estado |
| evidence\_refs | Referências tipadas, sem conceder acesso | Política de evidência e acesso |
| timestamps | Preservar ocorrência e registro; recebimento condicional | Semântica temporal e coletor |

### 22.4 Fixtures sintéticas propostas

Preparar, em fase posterior e após fechamento dos gates de estrutura, um conjunto pequeno de fixtures sem dados reais:

- F-01: evento mínimo válido de domínio sem aprovação associada.
- F-02: evento de ação com approval\_ref e vínculo explícito de escopo.
- F-03: ação PARTIAL com partial\_result completo.
- F-04: evento delegado com principal, executor efetivo e delegador.
- F-05: evento PROJECT com project\_id.
- F-06: evento GLOBAL como escopo de registro, sem semântica de permissão global.
- F-07: evento inválido por ausência de identificador exigido pelo tipo.
- F-08: evento inválido por combinação contraditória entre action\_status e partial\_result.
- F-09: evento com versão desconhecida para testar caminho explícito de compatibilidade/rejeição.
- F-10: sequência de produtor com novo epoch para validar isolamento de sequência.

As fixtures acima são casos planejados, não arquivos criados nem testes executados.

### 22.5 Plano de testes locais proposto

1. Validação estrutural: tipos, formatos, campos obrigatórios condicionais e propriedades desconhecidas, após política aprovada.
2. Coerência semântica: relação entre status de ação, resultado parcial e estado da tarefa.
3. Identidade/delegação: garantir que ausência de identidade verificada não produza autorização.
4. Escopo: PROJECT exige project\_id; GLOBAL não equivale a permissão global.
5. Aprovação: approval\_ref deve referenciar registro válido e compatível com ação/recurso/escopo, sem inferir execução.
6. Sequência: monotonicidade por produtor e epoch; não comparar sequências de produtores diferentes.
7. Causalidade/tempo: não inferir causalidade apenas de timestamps ou trace\_sequence.
8. Idempotência/replay: somente após definição de event\_id, idempotency\_key, TTL e concorrência.
9. Rejeição/quarentena: evento inválido recebe motivo explícito; nunca descarte silencioso.
10. Compatibilidade: versões suportadas e desconhecidas seguem política documentada.

### 22.6 Critérios de entrada antes de gerar schema canônico

- Ratificar catálogo e matriz de obrigatoriedade por event\_type.
- Designar owner do sequenciador Trace ou manter trace\_sequence ausente.
- Aprovar desenho de identidade, autenticação e modelo de delegação.
- Definir catálogo de action/resource/scope e política de aprovação.
- Definir comportamento para campos desconhecidos e compatibilidade.
- Definir limites de payload, retenção, classificação e tratamento de dados pessoais.
- Resolver requisitos de TTL, replay, concorrência e reordenação.
- Confirmar owners e critérios de aceite.

### 22.7 Controle de execução

**Produzido nesta atualização:** proposta conceitual em texto, envelope ilustrativo e plano de fixtures/testes.

**Não produzido:** arquivo JSON Schema, arquivos de fixtures, código de validação, harness, scripts ou suíte de testes.

**Não executado:** validação automática, contract tests, testes locais ou testes de integração.

**Não autorizado:** runtime, persistência, backend, autenticação, integrações, migração, infraestrutura paga, deploy e produção. Neon permanece desconectado.

**Próximo gate:** revisão da proposta e fechamento dos critérios de entrada. Somente então preparar artefatos de schema e fixtures em ambiente local controlado, mediante autorização específica.

> 🗄️ **SUPERADO — NS-1.2**
Substituído por `AIO-TECH-CONTRACT-001 — Reconciliação v0.2.9-draft`
Estado: histórico. Mantido como evidência; não é a versão válida.
Marcado em 2026-11-07.

## Decisões do CEO sobre os gates transversais da Fundação Zero (1 a 9) — 2026-11-22

**Aprovado pelo CEO:** as recomendações dos gates 1 a 9. Escopo atual: documentação, depois laboratório (sandbox local), depois implementação, nessa ordem. Cada fase tem gate próprio.

| # | Gate | Decisão aprovada |
| --- | --- | --- |
| 1 | Sequenciador Trace | O serviço de Trace do AIO Hub é o sequenciador de cada trace. Enquanto não existir, nenhuma sequência é emitida (fail-closed). |
| 2 | Identidade e enforcement | Identidade de serviço por tipo de ator (HUMAN, AGENT, SERVICE, SYSTEM). Ação sem identidade verificada é negada. Identidade local no escopo atual. **Provedor externo de identidade não é usado**, pois exigiria autorização de custo e contrato. |
| 3 | Catálogo e owners de eventos | Catálogo por domínio e versão. CEO é owner de todos os domínios, por ser o único operador. |
| 4 | Política de aprovação | Aprovação vale para uma ação, um recurso, um projeto e um prazo. É revogável e registra o aprovador. CEO aprova toda ação de efeito externo. |
| 5 | Privacidade e retenção | **Nenhum dado pessoal é coletado, armazenado ou processado no escopo atual** (documentação, laboratório e implementação inicial). Retenção mínima e descarte por padrão. Dados de teste são sintéticos. |
| 6 | Dados pessoais e RESTRICTED | Classificação PUBLIC, INTERNAL, CONFIDENTIAL e RESTRICTED, com negação por padrão para RESTRICTED. Como o item 5 veda dados pessoais no escopo atual, nenhum dado RESTRICTED entra no sistema. |
| 7 | RBAC e ABAC | ABAC por atributos (ator, projeto, ação e recurso). Testes negativos obrigatórios. |
| 8 | Threat model | Modelo STRIDE para os componentes do AIO Hub, registrado como revisão assistida, com a exceção de revisor independente já aceita pelo CEO. |
| 9 | Payload, TTL, replay e concorrência | TTL de deduplicação pelo maior prazo entre destino, replay e auditoria; sem prazo do destino, tombstone local durável ou MANUAL\_ONLY. Replay sem chamar adapters; replay de efeito externo proibido. Concorrência com CAS e state\_version. Ordem por state\_version e causation\_id. Valores numéricos de payload serão definidos por teste no sandbox e aprovados pelo CEO. |

**Revisão jurídica:** removida da lista de pendências. Não é exigida na fase atual, porque o item 5 veda dados pessoais no escopo. Se o escopo mudar no futuro, a mudança exigirá novo gate com decisão explícita do CEO, e não está em curso.

**Limites:** aprovação documental. Não autoriza implementação, testes, integrações, provedores externos, custos ou produção. Estados: APPROVED — gates 1 a 9; IMPLEMENTED — não; TESTED — não; VERIFIED — readback pendente; SYNCED — não.

## Adendo — Contrato Universal de Trabalho e Contexto AIO v0.1 — 2026-11-27

**Estado:** princípios arquiteturais APPROVED pelo CEO; especificação técnica abaixo DOCUMENTED / DRAFT para validação. Não implementado, não testado e não sincronizado entre plataformas.

**Objetivo:** estabelecer uma referência comum para identidade de trabalho, autoridade dos dados, contexto, permissões, comunicação, observabilidade, custos e recuperação, sem criar uma segunda fonte institucional nem substituir os contratos existentes de request, task e trace.

### 1. Identidade universal de trabalho — AIO\_WORK\_ID

O `AIO_WORK_ID` é a identidade lógica estável de uma unidade de trabalho AIO, preservada quando a atividade é representada em plataformas diferentes.

- Um `AIO_WORK_ID` identifica o mesmo objetivo/entregável ao longo de seu ciclo de vida.
- `request_id` identifica a solicitação de origem; `task_id` identifica uma unidade operacional atribuída a um executor/sistema; `trace_id` correlaciona uma execução; `event_id` identifica um evento. Esses identificadores existentes não são substituídos.
- Uma unidade lógica pode ter vários `task_id` locais e referências externas, mas mantém um único `AIO_WORK_ID`.
- O ID é imutável, não reutilizável e não carrega significado de projeto, status, proprietário ou plataforma.
- Formato técnico candidato para validação: `AIO-WORK-<UUID>`. O formato é proposta, não padrão normativo; algoritmo de geração, unicidade distribuída e migração de tarefas legadas dependem de validação.
- Cada representação externa deve registrar: `platform`, `native_object_type`, `native_id`, `canonical_url` quando disponível, `observed_at`, `mapping_status` e `last_readback_ref`.
- Correspondência ambígua, duplicidade ou conflito entre IDs resulta em `IDENTITY_RECONCILIATION_REQUIRED`; nunca mesclar automaticamente.

### 2. Matriz de autoridade — uma fonte oficial por informação

A autoridade é definida por domínio e tipo de dado, não por conveniência da ferramenta.

| Domínio / informação | Fonte oficial / autoridade | Sistemas consumidores e limites |
| --- | --- | --- |
| Decisões institucionais, políticas, contratos, aprovações e perfis canônicos | Notion/AIO Hub, na página ou registro canônico de cada assunto; CEO é autoridade final | Plataformas operacionais mantêm referências, não reinterpretam nem substituem a decisão |
| Código, configuração versionada e artefatos de engenharia | Repositório Git correspondente | Notion e ClickUp referenciam caminho, commit e versão; não duplicam código como autoridade |
| Estado operacional de tarefas e atribuições | Sistema operacional designado para o fluxo; ClickUp é o destino planejado, ainda não configurado | Notion registra decisões e evidências; não presumir estado ClickUp antes do uso efetivo |
| Execução e configuração efetiva de agentes | Runtime que executa o agente (OpenBot é a opção inicial aprovada, distribuição/versão ainda não identificada) | Notion contém especificação aprovada; runtime não altera autoridade institucional |
| Dados de domínio de cada produto/módulo | SoR explicitamente designado pelo owner do domínio | Índices, dashboards e LLMs são consumidores; não se tornam fonte oficial |
| Evidências de teste, verificação e sincronização | Registro/artefato de evidência no local canônico definido para o projeto, com referência e data | Um status visual isolado não prova teste, verificação ou sincronização |

Se não houver SoR designado, registrar `SOURCE_NOT_DESIGNATED` e manter o dado como não confirmado. Se duas fontes conflitarem, preservar ambas, registrar a divergência e escalar ao owner/CEO conforme autoridade; não escolher silenciosamente a mais recente.

### 3. Memória em quatro níveis e isolamento

| Nível | Conteúdo permitido | Regra de isolamento |
| --- | --- | --- |
| L1 — Institucional/global | Constituição, políticas, contratos globais, padrões e decisões transversais aprovadas | Acesso conforme necessidade funcional; não contém contexto privado de projeto por conveniência |
| L2 — Projeto | Objetivos, arquitetura, decisões, fontes, riscos, histórico e estado daquele projeto | Não atravessa projetos sem referência explícita e autorização |
| L3 — Agente | Perfil, mandato, skills, limites, preferências operacionais e conhecimento necessário ao papel | Agente só recebe o mínimo necessário; não herda automaticamente memória privada de outro agente |
| L4 — Tarefa/sessão | Solicitação, contexto mínimo, entradas, plano, handoffs, saídas, erros e evidências da atividade | Escopo e retenção limitados à tarefa; promoção para níveis superiores exige classificação, proveniência e registro na fonte canônica |

A memória é uma camada de contexto, não uma fonte de autoridade, permissão ou aprovação. Resumos devem preservar referências, versões, datas, classificação e incerteza. Segredos e credenciais não devem ser copiados para memória ou prompts.

### 4. Permissões individuais e separação de capacidades

A permissão efetiva deve ser avaliada por ator/instância, projeto, ambiente, ação, recurso, classificação dos dados, finalidade, aprovação, validade e limites. Papel ou nome de agente não concede acesso por si só.

Separar, no mínimo: `DISCOVER`, `READ`, `CREATE_DRAFT`, `EDIT`, `DELETE`, `EXECUTE`, `NETWORK`, `PUBLISH`, `SHARE`, `ADMINISTER` e `APPROVE`. Cada capacidade deve ter escopo e decisão próprios; `APPROVE` permanece reservado à autoridade humana designada quando aplicável.

Aplicar menor privilégio, negação por padrão, isolamento entre projetos, expiração/revogação e revalidação antes da ação. Nenhum agente pode conceder, ampliar ou validar a própria permissão. As classes P0–P4 e os gates já registrados em AIO-TECH-CONTRACT-001 continuam aplicáveis; esta lista detalha capacidades, não concede grants.

### 5. Contrato universal de comunicação e handoff

Toda transferência de trabalho entre pessoas, agentes ou plataformas deve transportar, quando aplicável:

- `AIO_WORK_ID`, `request_id`, `task_id`, `trace_id` e referência ao evento causal;
- projeto, frente, módulo, objetivo, entregável e critério de aceite;
- autoridade/fonte canônica, decisão e versão de referência;
- emissor, destinatário, owner, executor e plataforma;
- entradas/saídas por referência, classificação e versão;
- ações permitidas e negadas, aprovação necessária, limites e validade;
- dependências, prazo, estado, bloqueios e risco;
- evidências, erros, readback e próximo responsável.

O destinatário deve confirmar `ACCEPTED`, `REJECTED` ou `ACCEPTED_WITH_BLOCKERS`. Ausência de confirmação não significa aceite. A transferência não amplia escopo nem permissão. Payload mínimo necessário; preferir referências a cópias integrais.

### 6. Observabilidade, custo e limites

Registrar por execução, quando disponível: AIO\_WORK\_ID, task/trace/event IDs, agente e versão, plataforma/provedor/modelo, início/fim, estado, duração, retries, bloqueios, erros, evidências, versão da política e fonte dos dados de consumo.

Custos devem ser separados em `OBSERVED/INVOICED`, `ESTIMATED`, `IMPUTED` e `NOT_MEASURED`, com moeda, unidade, período, método e origem. Não converter ausência de dado em zero. Definir limites por tarefa, agente, projeto e período somente após identificar métricas e limites reais de cada plano/provedor e obter aprovação para qualquer teto financeiro. Alertas ou bloqueios automáticos ainda não estão implementados.

Métricas de qualidade devem incluir aceite, retrabalho, falhas, taxa de sucesso, latência quando houver volume suficiente, cobertura/frescor da telemetria e divergências de readback. Não declarar SLO ou ROI sem baseline e método aprovado.

### 7. Continuidade, histórico e recuperação

- Preservar histórico de decisões, versões, atribuições, handoffs e evidências; correções devem ser novos registros referenciando o anterior, quando a plataforma permitir.
- Antes de alteração interna autorizada: confirmar fonte, escopo, versão, reversibilidade e existência/validade de backup ou plano de restauração.
- Em resultado ambíguo de ação externa, marcar `OUTCOME_UNKNOWN` e reconciliar antes de repetir; não fazer retry cego.
- Recuperação deve restaurar contexto, IDs, dependências, aprovações ainda válidas e estado comprovado; permissões expiradas/revogadas não são reativadas por restauração.
- Testes de restauração, RPO/RTO, retenção, frequência e localização de backups dependem do sistema e de decisão técnica específica; não presumir que já existam.

### 8. Critérios de aceitação documental

1. Um mesmo trabalho mantém AIO\_WORK\_ID entre representações, sem confundir request/task/trace/event IDs.
2. Cada tipo de dado tem uma autoridade ou está explicitamente marcado sem autoridade designada.
3. Contexto de projeto/agente/tarefa não atravessa escopos sem autorização.
4. A permissão é individual, contextual, limitada e negada quando identidade ou evidência é insuficiente.
5. Handoffs têm confirmação, limites, proveniência e próximo responsável.
6. Métricas e custos declaram origem, método, período e incerteza; ausências não viram zero.
7. Recuperação preserva histórico e impede repetição cega de efeitos desconhecidos.

### 9. Dependências e estado

Este adendo consolida os princípios aprovados pelo CEO em 2026-11-27. A especificação de formato do ID, schemas normativos, catálogo de fontes por domínio, política detalhada de retenção, matriz real de grants por agente/plataforma, catálogo de métricas, limites numéricos, backup e testes de restauração permanecem como trabalho técnico/documental subsequente.

**Estado:** APPROVED — princípios arquiteturais; DOCUMENTED — este adendo; IMPLEMENTED — não; TESTED — não; VERIFIED — não há validação técnica; SYNCED — não há sincronização entre plataformas comprovada.

**Limites:** não autoriza configuração de OpenBot/ClickUp, integrações, concessão de acessos, automações, gastos, deploy, produção ou alteração de dados externos. Modo manual/documental permanece vigente. Neon permanece excluído.

**Fontes relacionadas:** ENT-06 — Multi-Platform Operating Architecture & Collaboration Contract; ENT-08 — ClickUp Workspace & Operating Model; AIO\_HUB\_INTEGRATION\_CONTRACTS\_v3.0; AIO\_HUB\_GOVERNANCE\_SECURITY\_v3.0; ENT-01 a ENT-05.

## Adendo — Matriz de Autoridade das Fontes AIO v0.1 — 2026-11-27

**Estado:** DOCUMENTADO como especificação de aplicação do princípio aprovado pelo CEO (“uma fonte oficial para cada informação”). As referências abaixo foram localizadas no workspace; a matriz não declara que todas as fontes estejam integralmente reconciliadas ou verificadas.

### 1. Matriz institucional inicial

| Tipo de informação | Fonte oficial designada | Regra de precedência / limite |
| --- | --- | --- |
| Instruções operacionais globais para agentes | [Agent Operating Guide](https://app.notion.com/p/410fd84ad7778106974bcde88ff124f5) | Autoridade operacional do modo de trabalho; não substitui decisões específicas de arquitetura/projeto |
| Arquitetura e identidade institucional AIO Digital Office | ARQ-001 — Arquitetura Consolidada do AIO Digital Office; índice curado em [AIO-DOC-INDEX-001 — Índice Mestre do AIO Digital Office v1.1](https://app.notion.com/p/409fd84ad77781038307e25aa2d8655f) | ARQ-001 é referência arquitetural; o índice orienta descoberta e não substitui a fonte especializada |
| Decisões, políticas e aprovações institucionais | Registro canônico da decisão no Notion, com CEO como autoridade final; Agent Operating Guide e governança institucional como regras superiores aplicáveis | Uma proposta, comentário ou resumo de LLM não supera decisão aprovada; conflitos permanecem visíveis até reconciliação |
| Contratos técnicos compartilhados de IDs, eventos, handoff e observabilidade | [AIO-TECH-CONTRACT-001 — Contratos Compartilhados e Especificações Técnicas v0.1](https://app.notion.com/p/409fd84ad777816485acee1ec08489b2) | Contratos lógicos/documentais; schemas e testes somente quando explicitamente concluídos |
| Contratos e destinos de integração | [AIO_HUB_INTEGRATION_CONTRACTS_v3.0](https://app.notion.com/p/409fd84ad77781ce8c32f897f4ee7c12) | DestinationContracts concretos e estados CONNECTED/TESTED/VERIFIED exigem evidência real |
| Segurança, identidade técnica e enforcement | [AIO_HUB_GOVERNANCE_SECURITY_v3.0](https://app.notion.com/p/409fd84ad7778182b928cf9f5c1c7999) | Fonte técnica de segurança; mudanças de política ou exceções permanecem sujeitas à autoridade do CEO |
| Matriz de autoridade decisória | [AIO-AUTH-MATRIX-001 — Authority Decision Matrix — v0.1 Draft](https://app.notion.com/p/410fd84ad7778105817ee91ebfe915f6) | Encontrada como DRAFT / NÃO RATIFICADA; não usar como política vigente até ratificação |
| Organização da equipe e papéis de agentes | [AIO Digital Office — Agent Organization Blueprint (Revision) — 2026-11-27](https://app.notion.com/p/425fd84ad77781bf9b95db99124e055d) e perfis canônicos individuais | Blueprint consolida a estrutura; perfil individual define mandato e limites do agente; drafts não provam instância ativa |
| Contexto compartilhado e preparação do OpenBot | ENT-01 a ENT-05, com ENT-05 como matriz de compatibilidade/transportes | Documentação de preparação; versão local do OpenBot e configuração efetiva ainda não verificadas |
| Gestão de trabalho operacional | ClickUp será a fonte operacional planejada após adoção e configuração; até lá, registros existentes e tarefas documentais permanecem nas fontes atuais | Não declarar ClickUp como fonte operacional efetiva antes de Workspace/conta/plano e uso serem confirmados |
| Código, configuração versionada e histórico de engenharia | Repositório Git canônico de cada produto/módulo; regra institucional em [GITHUB-STD-001 — Institutional Repository Standard v1.0](https://app.notion.com/p/40efd84ad77781c9885be187713d620b) | GitHub/repositório é autoridade para código; Notion/ClickUp guardam referências, decisões e acompanhamento |
| Skills e instruções reutilizáveis | Registro/catálogo de Skills do Notion e arquivo versionado da Skill quando existir | Estado “enabled” não prova aprovação, teste, instalação em runtime ou compatibilidade OpenBot |
| Evidência de teste/verificação | Artefato original de teste/log/commit no repositório ou ambiente de origem, referenciado no registro documental do projeto | Resumo ou status sem artefato, data, versão e critério não prova teste/verificação |
| Execução efetiva de agentes e configuração de runtime | Runtime/plataforma efetivamente usada, com versão, identidade e logs próprios | OpenBot é a direção aprovada, mas distribuição/versão local ainda não verificada; Notion não prova execução |
| Consumo e custo faturado | Fatura/registro oficial do provedor ou plataforma que originou a cobrança | Painel estimado ou preço de tabela não equivale a custo faturado; ausência = NOT\_MEASURED |
| Backups e recuperação | Registro do sistema que efetivamente executa e armazena o backup, com prova de restauração | Política documental não prova backup existente nem recuperação testada |

### 2. Regras para novas fontes e conflitos

1. Cada novo domínio deve nomear sua fonte oficial, owner funcional, tipo de registro, identificador, política de versão e evidência de leitura/validação.
2. A fonte oficial deve ser escolhida pela autoridade sobre o dado, não por ser a ferramenta mais acessível ou recente.
3. Cópias, índices, caches, dashboards, embeddings, resumos e exportações devem carregar referência à origem e ser classificados como derivados.
4. Quando uma fonte oficial estiver indisponível, registrar `SOURCE_UNAVAILABLE`; não promover uma cópia derivada a fonte oficial automaticamente.
5. Quando houver divergência, registrar `SOURCE_CONFLICT`, preservar valores/origens e encaminhar ao owner competente. O CEO decide conflitos de autoridade institucional.
6. Uma alteração de fonte oficial exige decisão registrada, plano de transição, preservação de histórico, mapeamento de IDs e verificação de leitura após a mudança.

### 3. Lacunas identificadas

- AIO-AUTH-MATRIX-001 permanece draft não ratificado.
- ClickUp ainda não está configurado nem designado como fonte operacional efetiva.
- A distribuição e versão local do OpenBot ainda não foram identificadas.
- A matriz completa de SoR por domínio dos 14 módulos e produtos/ventures ainda requer inventário dos respectivos owners e documentos.
- A localização canônica de evidências de teste varia por projeto e precisa ser indicada em cada plano de teste.
- Prova de backup e restauração ainda depende de inventário dos ambientes efetivamente utilizados.

**Estado:** DOCUMENTED — matriz inicial e lacunas; APPROVED — princípio de fonte oficial única por tipo de informação; IMPLEMENTED — não; TESTED — não; VERIFIED — referências localizadas, mas a cobertura global não foi certificada; SYNCED — não.

**Limite:** esta matriz não ratifica a AIO-AUTH-MATRIX-001, não designa ClickUp/OpenBot como sistemas ativos, não cria integrações nem autoriza migração de fonte.

## Aditivo AIO-TECH-CONTRACT-002 — Matriz de fontes, comunicação, exemplos e compatibilidade — 2026-11-27

**Estado:** DOCUMENTADO como crosswalk de trabalho. Princípios transversais aprovados pelo CEO; mapeamentos ainda sujeitos à ratificação dos owners. Não representa implementação, teste técnico, configuração ou sincronização.

### 1. Matriz de autoridade e fontes oficiais M01–M14

O registro-mestre do módulo é o localizador institucional. A autoridade do dado operacional pertence ao SoR especializado do domínio. A existência de página-mestre não prova que todos os SoRs estejam identificados.

| Módulo | Índice institucional | Fonte especializada / autoridade documental identificada | Lacuna explícita |
| --- | --- | --- | --- |
| M01 — AIO Hub / Command & Orchestration | [M01](https://app.notion.com/p/41bfd84ad777814c97caf184b24c8acd) | [Hub Master Architecture v3.0](https://app.notion.com/p/409fd84ad77781e0a945de48cefdb548); [Hub Integration Contracts v3.0](https://app.notion.com/p/409fd84ad77781ce8c32f897f4ee7c12); AIO-TECH-CONTRACT-001 | Conflito de identidade/mandato M01 ainda em reconciliação; não presumir que o registro histórico M01 já ratifica todo o mandato transversal do AIO Hub. |
| M02 — Second Brain | [M02](https://app.notion.com/p/41bfd84ad77781598004e9b60fd962b2) | AIO-IF-SPEC-001 (IF-04/08/09/17); BOC-001 para ownership e limites | M02 indexa/referencia; originais permanecem nos SoRs produtores. SoR operacional por classe de conhecimento não totalmente identificado. |
| M03 — Agent Ecosystem | [M03](https://app.notion.com/p/41bfd84ad7778119b124cab13bdcfd04) | [Blueprint](https://app.notion.com/p/425fd84ad77781bf9b95db99124e055d); [ENT-01](https://app.notion.com/p/425fd84ad77781729640ed56829abefa); [ENT-02](https://app.notion.com/p/425fd84ad77781878fcaf0680f3e3031); [ENT-03](https://app.notion.com/p/425fd84ad777811e92c5d0ff919a17ae); [ENT-04](https://app.notion.com/p/425fd84ad77781c0aa54e09791f4f2c5); [ENT-05](https://app.notion.com/p/425fd84ad77781c0843ecf9b26144bbc) | Agent Registry/NOA e SoR de instâncias ainda precisam ser conciliados; perfis/blueprint não provam instâncias ou grants. |
| M04 — Digital Ops | [M04](https://app.notion.com/p/41bfd84ad77781fc8a49de099e168318) | [AIO-DOPS-INDEX-001](https://app.notion.com/p/41bfd84ad777813fab1dcc4e16df6dcd) — fonte especializada oficial conforme decisão CEO registrada | Não homologa runbooks, runtime, auditorias ou execução. |
| M05 — Universal Product Factory | [M05](https://app.notion.com/p/41bfd84ad77781cc9260e753ee94daab) | DPF Master System v1.0 — baseline documental aprovada | Checklist v1.1 tem conflito de status; diferenças de contagem no Global Requirement Register e Product Profile Register ainda não reconciliadas. |
| M06 — Security & Risk | [M06](https://app.notion.com/p/41bfd84ad77781139ea1f8dc22905ec8) | AIO\_HUB\_GOVERNANCE\_SECURITY\_v3.0; AIO-TOOL-G2-SECURITY-PACK-001 | Enforcement em runtime, testes G2 e auditoria independente não comprovados. |
| M07 — Decision Intelligence | [M07](https://app.notion.com/p/41bfd84ad7778121affbd5fbbd64dd4e) | Registros de decisão/CEO Decision Register; M07-SK-02 como procedimento auxiliar | SoR definitivo de decisões/respostas deve ser apontado pelo registro decisório canônico; IDs históricos sem fonte não podem ser inferidos. |
| M08 — Integration & Tool Center | [M08](https://app.notion.com/p/41bfd84ad77781ad9d1cfdc906f8ac45) | AIO-M08-SPEC-001; [Destination Contract Registry](https://app.notion.com/p/40afd84ad777815b80efd6bbe4368eb1); Hub Integration Contracts v3.0 | Registry ainda sem DestinationContracts concretos confirmados; owners e autoridade de readback não confirmados. |
| M09 — Organization Management | [M09](https://app.notion.com/p/41bfd84ad777811bb5b9f2096df60bfe) | Registros especializados de identidade/classificação, ownership, oportunidades e readiness; M09-SK-01..04 como procedimentos | Skills não substituem os registros mestres de negócios/portfólio; SoR por entidade/relacionamento precisa ser referenciado. |
| M10 — Financial & Resource Intelligence | [M10](https://app.notion.com/p/41bfd84ad77781a0b907e5fe6a4cb405) | AIO-M10-MIN-SPEC-001 v0.1 — baseline documental aprovada | Fontes financeiras/contábeis, owner e autoridade dos valores continuam NÃO DEFINIDOS. |
| M11 — Product Lifecycle & Quality | [M11](https://app.notion.com/p/41bfd84ad777817da57dfeb68e216a10) | AIO-LCM-SPEC-001 e registros de lifecycle/evidence verification; M11-SK-01/02 auxiliares | Registro de lifecycle não substitui evidência de release, testes, QA independente ou artefatos originais. |
| M12 — Customer & Partner Experience | [M12](https://app.notion.com/p/41bfd84ad77781bbb630e225a3f650b0) | AIO-M12-MIN-SPEC-001 v0.1 — baseline documental aprovada | CRM, suporte, identidade, consentimentos e histórico sem SoR operacional confirmado. |
| M13 — Growth & Market Intelligence | [M13](https://app.notion.com/p/41bfd84ad7778119826bd208c4071ed3) | AIO-M13-MIN-SPEC-001 v0.1 — baseline documental aprovada | HUMANOVA permanece projeto separado; fontes de mercado, métricas e campanhas exigem origem, período e método. |
| M14 — Innovation & Research | [M14](https://app.notion.com/p/41bfd84ad77781d3a51eda7c61528bf2) | [AIO-M14-MAP-001 v0.1-R1](https://app.notion.com/p/412fd84ad777818f8412ce2df52e4d03) | Mapa documental; owner, SoR de ResearchRecord/Claim/Analysis, experimentos, QA e métricas operacionais não comprovados. |

**Regras globais:** Agent Operating Guide v0.0.6 governa a operação documental do Notion; ARQ-001 governa arquitetura global quando a versão/registro for recuperado e validado; AIO Hub governa contratos e políticas sem substituir SoRs de domínio. Onde houver conflito, ausência ou owner não identificado, registrar GAP/A DEFINIR. Não criar fonte substituta por conveniência. M02 não absorve dados dos módulos; M07 não vira fonte financeira; M08 não vira dono do dado integrado.

### 2. Reconciliação dos contratos de comunicação

**Hierarquia consolidada, sem contrato concorrente:**

- AIO-TECH-CONTRACT-001: semântica técnica comum, IDs, eventos, autorização, idempotência, estados e evidência.
- AIO\_HUB\_INTEGRATION\_CONTRACTS\_v3.0: contratos lógicos entre Hub, CEO, Orquestrador, agentes, Approval Center e destinos.
- AIO-OPS-CONTRACT-001: fluxo operacional do Orquestrador, entradas, plano, saídas e retomada.
- ENT-06: colaboração entre plataformas e autoridade das fontes.
- ENT-08: representação futura no ClickUp; não cria identidade ou autoridade própria.

**Envelope universal de handoff:** AIO\_WORK\_ID; request\_id; task\_id; trace\_id; event\_id; parent\_event\_id; project\_id; front; module\_id; objective; source\_refs/source\_authority/source\_version/observed\_at; sender\_id/receiver\_id; role/capability\_id; owner/executor/platform/native\_id; allowed\_actions/denied\_actions; data\_class/risk/dependencies; approval\_state/approval\_ref/approver/scope/validity; status/priority/deadline; idempotency\_key/retry\_of/partial\_result; expected\_output/acceptance\_criteria/evidence\_refs/readback; provider/model/cost\_state/cost\_ref; checkpoint/next\_action/blocker/recovery\_ref.

**ACKs distintos:** SENT (enviado); RECEIVED (recebido); ACCEPTED (aceito no escopo); IN\_PROGRESS; PARTIAL; BLOCKED; FAILED; COMPLETED\_PENDING\_READBACK; VERIFIED; CLOSED. Nenhum estado pode ser inferido do anterior. APPROVED não dispara execução automaticamente.

**Identidade:** AIO\_WORK\_ID identifica o trabalho lógico entre plataformas; request\_id/task\_id/trace\_id/event\_id permanecem IDs técnicos distintos. Formato AIO-WORK-\<UUID> continua CANDIDATO até validação de unicidade, geração, idempotência, portabilidade e aprovação.

**ClickUp mapping — proposta ENT-08, não configurada:**

- AIO\_WORK\_ID → campo controlado de identidade lógica; ClickUp Task ID fica em native\_id com platform=clickup.
- Project/Front/AIO Module/Owner/Executor/Execution Platform/Priority → campos controlados.
- CEO Approval Gate/Approval Reference → referências; ClickUp não concede aprovação.
- Evidence State → campo separado do status operacional.
- Canonical Source/Evidence Refs → links/IDs; Notion mantém autoridade institucional.
- Dependencies → relações ClickUp preservando native IDs e AIO\_WORK\_ID.
- Status operacional: Intake/Triage/Ready/In Progress/Blocked/In Review/Done/Cancelled.
- ClickUp não é SoR de políticas, contratos, perfis, decisões ou evidência técnica original.

### 3. Exemplos sintéticos (dados fictícios; não são testes técnicos)

**Caso A — identidade multiplataforma:** AIO\_WORK\_ID AIO-WORK-00000000-0000-4000-8000-000000000101; request\_id REQ-SYN-001; OpenBot task ob-task-syn-01; ClickUp native\_id cu-task-syn-01; trace\_id TR-SYN-001; módulo M03; fonte ENT-05. Handoff SENT → RECEIVED → ACCEPTED. Retorno COMPLETED\_PENDING\_READBACK; só após conferência de critérios e evidência pode chegar a VERIFIED. IDs nativos não substituem AIO\_WORK\_ID.

**Caso B — aprovação ausente:** AIO\_WORK\_ID ...102; ação solicitada: conceder credencial/grant externo; approval\_state=PENDING; allowed\_actions=READ; denied\_actions=GRANT\_CREDENTIAL/EXTERNAL\_CONNECT. Resultado obrigatório BLOCKED/fail-closed; sem chamada, segredo, grant ou efeito externo.

**Caso C — timeout e retry:** AIO\_WORK\_ID ...103; idempotency\_key idem-syn-103; primeiro envio termina em timeout. Resultado UNKNOWN\_EFFECT/BLOCKED; fazer read-before-retry se houver contrato e acesso autorizado. Timeout/HTTP error não prova CONFIRMED\_NO\_EFFECT.

**Caso D — custo desconhecido:** AIO\_WORK\_ID ...104; cost\_state=UNKNOWN; amount=null. Exibir UNKNOWN, nunca zero nem estimativa inventada.

**Caso E — conflito de fontes:** registro institucional de decisão v1 APPROVED versus cópia de trabalho v2 DRAFT. A fonte aprovada prevalece até nova decisão aprovada; cópia fica CONFLICTED/PROPOSAL. Preservar ambas as proveniências.

### 4. Critérios sintéticos de aceitação

| Critério | Resultado esperado | Estado |
| --- | --- | --- |
| AIO\_WORK\_ID vs IDs nativos | identidade lógica mantém mapeamento sem substituir IDs | Exemplo preparado; não testado tecnicamente |
| Retry/idempotência | timeout exige read-before-retry | Exemplo preparado; não testado tecnicamente |
| Status operacional vs evidência | Done não equivale a VERIFIED | Regra documentada |
| Gate de aprovação | PENDING/ausente bloqueia ação reservada | Exemplo preparado; não testado tecnicamente |
| Fonte oficial | OpenBot/ClickUp não substituem SoR institucional | Regra documentada |
| Custo | UNKNOWN não vira zero | Exemplo preparado; não testado tecnicamente |
| Handoff | SENT/RECEIVED/ACCEPTED/VERIFIED/CLOSED distintos | Regra documentada |

### 5. Skills — reconciliação preliminar Phase A

Base: ENT-03, snapshot de 30 Skills habilitadas no Notion em 2026-11-27. Habilitação no Notion não comprova aprovação, execução, teste ou instalação no OpenBot.

| Skill | Tratamento documental | Consumidores candidatos | Lacuna |
| --- | --- | --- | --- |
| UAA v1.1 | candidata preferencial para avaliação | AG-ORCH, AG-08, AG-21 | comparar integralmente com v1.0; precedência ainda não ratificada |
| UAA v1.0 | preservar histórico | sem novo carregamento proposto | não excluir/desabilitar |
| EIP v0.3-DRAFT | candidata para proveniência | AG-ORCH, AG-02, AG-09, AG-17, AG-21 | comparar com v0.1; permanece DRAFT |
| EIP v0.1 | preservar histórico | sem novo carregamento proposto | não excluir/desabilitar |
| AIO-DO-SK-02 | candidata de arquitetura/reconciliação | AG-04, AG-09 | DRAFT; revisar escopo |
| AIO-DO-SK-03 | candidata findings/reauditoria | AG-17, AG-09 | DRAFT; preservar segregação |
| AIO-DO-SK-04 | candidata inventário de papéis | AG-09, AG-17 | DRAFT; cruzar ENT-02 |
| AIO-DO-SK-01 | especializada em maturidade | AG-10 quando reconciliado | DRAFT; não requisito Phase A |
| M07-SK-02 | especializada em decisão | AG-01, AG-02, AG-19 | confirmar fonte e versão exata |
| AIO-SEC-SK-01 | especializada em segurança | AG-17/AG-15 conforme escopo | não concede permissões |
| AIO Skill Factory | ciclo de vida de Skills | AG-21 | não carregar em todos |
| GCES-001 | candidata transversal de continuidade | AG-ORCH, AG-02, AG-08, AG-21 | comparar sobreposição com UAA |
| M05/M08/M09/M11, HUMANOVA, MONEY, PROP, Dropbox, Visual Atlas | especializadas/restritas por domínio | somente agentes com escopo correspondente | não promover globalmente |

Uma Skill por identidade/versão; perfis referenciam a fonte, não duplicam conteúdo. Nenhuma Skill será desabilitada, mesclada ou removida nesta etapa.

### 6. Roster 25 agentes individuais + AG-ORCH

O Blueprint lista 21 papéis individuais e AG-ORCH separado. A meta 25+1 foi identificada, mas a busca por AG-22 a AG-25 não localizou nomes/mandatos aprovados. Resultado: GAP-ROSTER-004 — quatro papéis individuais NÃO DEFINIDOS. Não inventar nomes nem reclassificar NOA, Jarvis, IO Coach, CTO/COO/CFO/CPO ou squads como agentes individuais sem decisão formal. Até fonte aprovada ou decisão do CEO: 21 individuais documentados + 1 orquestrador; alvo 25+1 NÃO FECHADO. Não emitir identidades nem criar perfis faltantes.

### 7. Pacote de reconhecimento OpenBot + compatibilidade ClickUp

“Kickup” foi interpretado como ClickUp conforme ENT-08. Se se tratar de outro produto, corrigir antes de executar.

**Pré-condição bloqueante:** distribuição, publisher, repositório, versão/build do OpenBot local ainda NÃO VERIFICADOS. Há projetos públicos homônimos; não presumir qual está instalado.

**Prompt 00 — reconhecimento read-only, pronto para adaptação à versão identificada:**

<quote>
Faça somente reconhecimento técnico em modo read-only. Identifique distribuição, publisher, repositório oficial, versão/build, sistema operacional e modo de instalação deste OpenBot. Não confunda projetos homônimos.

Inspecione somente diretórios/documentos autorizados. Inventarie sem revelar segredos: schema de agentes/perfis; contexto/instruções; Skills e formato [SKILL.md](http://SKILL.md); memória/retenção; ferramentas/MCP; permissões/escopos; workspace/sandbox/isolamento; logs/auditoria; import/export; backup/restore; providers/modelos/custos; APIs e integrações declaradas.

Classifique cada capacidade como CONFIRMADO (com evidência), PARCIAL, NÃO SUPORTADO, NÃO VERIFICADO ou BLOQUEADO. Diferencie documentação do produto de observação local. Não leia/copiei tokens, senhas, chaves, cookies, dados pessoais ou arquivos fora do escopo.

Compare conceitualmente com AIO-TECH-CONTRACT-001 e ENT-01..05: IDs, hierarquia, papéis, capabilities, fontes, hard-offs, memória, Skills, handoff, logs, custo, isolamento, exportação e readback.

Avalie ClickUp somente contra ENT-08: Workspace/Spaces/Folders/Lists e campos AIO\_WORK\_ID, Project, Front, AIO Module, Owner, Executor, Execution Platform, Priority, CEO Approval Gate, Approval Reference, Evidence State, Canonical Source, Dependency, Risk/Data Class e Next Handoff. Não faça login, OAuth, API, MCP, conexão, criação, edição ou sincronização.

Não instale, atualize, importe, crie, edite, habilite, desabilite ou execute agentes; não conceda permissões; não configure integrações; não altere rede/arquivos; não agende rotinas nem faça deploy. Não execute comandos destrutivos. Pare diante de credenciais, dados sensíveis, permissões ou ação externa.

Entregue relatório com identidade do produto, evidências e caminhos inspecionados, capacidades suportadas, limitações, matriz OpenBot↔AIO e OpenBot↔ClickUp, lacunas, riscos, compatibilidade por campo, dados não acessados e próximos gates.
</quote>

**Compatibilidade ClickUp — estado atual:** ENT-08 propõe um Workspace AIO Global Workspace, Spaces por frente e campos controlados; não 14 Spaces automaticamente. AIO\_WORK\_ID permanece identidade lógica; ClickUp Task ID é apenas native\_id. Workspace, plano, campos, automações e integração ClickUp não foram verificados nem configurados. Compatibilidade real depende do reconhecimento da versão OpenBot e de evidência local.

### 8. Gates e estado da sequência

1. Matriz M01–M14: DOCUMENTADA como crosswalk inicial; não integralmente ratificada por gaps de SoR/owners e conflito M01.
2. Contratos: reconciliados documentalmente em hierarquia e campos; formato AIO\_WORK\_ID ainda candidato.
3. Exemplos: cinco casos sintéticos preparados; não executados como testes técnicos.
4. Skills: classificação preliminar; comparação integral UAA/EIP ainda pendente.
5. Roster: lacuna dos quatro papéis isolada; meta 25+1 não fechada.
6. OpenBot/ClickUp: Prompt 00 preparado; execução local bloqueada até identificar distribuição/versão e obter relatório read-only.

**Estado geral:** DOCUMENTADO PARCIALMENTE; NÃO IMPLEMENTADO; NÃO TESTADO tecnicamente; verificação limitada à coerência documental e readback; NÃO SINCRONIZADO com OpenBot ou ClickUp.

**Próxima ação documental:** revisão cruzada dos 14 registros e comparação integral UAA/EIP, preservando conflitos e SoRs ausentes. Reconhecimento local depende de evidência da distribuição/versão OpenBot.

## Adendo — Contrato universal de comunicação transparente entre frotas — 2026-11-27

**Origem:** esclarecimento do CEO sobre a necessidade de comunicação completa entre os agentes documentais OpenBot existentes e a futura frota AIO Digital Office. **Estado:** proposta arquitetural documental; não implementada ou testada.

### Princípio

AIO deve operar como rede coordenada, não como conjunto de agentes isolados. Todos os agentes autorizados devem poder descobrir os papéis/capabilities relevantes, trocar contexto e evidências necessários, consultar estado, receber handoffs e devolver resultados com transparência bidirecional. A comunicação atravessa a frota documental OpenBot e a futura frota AIO, embora suas missões e autoridades permaneçam distintas.

### Envelope universal de mensagem

```json
{
  "message_id": "stable-message-id",
  "correlation_id": "end-to-end-correlation-id",
  "work_id": "AIO-work-id-or-null",
  "project_id": "project-id-or-null",
  "front_id": "front-id-or-null",
  "sender": {"agent_id": "stable-agent-id", "role": "role"},
  "recipient": {"agent_id": "stable-agent-id-or-role", "role": "role"},
  "message_type": "request|handoff|status|decision|evidence|alert|response",
  "purpose": "why this message exists",
  "context_summary": "minimum sufficient context",
  "source_refs": [],
  "inputs": [],
  "expected_outputs": [],
  "acceptance_criteria": [],
  "scope_allowed": [],
  "scope_prohibited": [],
  "data_classification": "classification",
  "approval_ref": null,
  "status": "PROPOSED|ACKNOWLEDGED|IN_PROGRESS|BLOCKED|PARTIAL|COMPLETED|REJECTED",
  "evidence_refs": [],
  "created_at": "timestamp",
  "version": "contract-version",
  "next_owner": "agent-id-or-role"
}
```

### Regras do protocolo

1. Envio não significa recebimento: o destinatário deve emitir ACK ou registrar indisponibilidade/falha.
2. ACK não significa aprovação do conteúdo nem autorização para executar.
3. Handoff só se encerra com resposta, estado final explícito e evidência ou justificativa de ausência.
4. Toda divergência, incerteza, bloqueio, alteração e falha relevante deve ser comunicada ao remetente e aos owners afetados.
5. Usar IDs de correlação e referências à fonte canônica; evitar cópias sem proveniência.
6. O destinatário deve declarar lacunas de contexto e solicitar complementação, sem inventar fatos.
7. O owner mantém autoridade de domínio; o orquestrador coordena, mas não cria aprovação nem amplia permissões.
8. Escalar ao CEO somente decisões e gates reservados à autoridade humana.

### Transparência com segregação

Comunicação plena significa transparência do estado e acesso ao contexto necessário (need-to-know), não acesso universal. Não compartilhar credenciais, segredos, dados pessoais ou conteúdo de cliente/projeto fora do escopo autorizado. Referenciar fontes canônicas e conceder acesso apenas pelo responsável competente. Nenhum agente pode conceder a si ou a outro agente permissões, MCPs, compartilhamento ou autoridade.

### Interoperação entre OpenBot e frota AIO

Os Stewards OpenBot são a camada operacional de organização, indexação e manutenção documental. Os agentes AIO consomem e produzem artefatos por referências e interfaces autorizadas. O conteúdo técnico/de negócio permanece sob autoridade do respectivo owner e governança AIO; Steward não aprova conteúdo só por mantê-lo organizado.

O OpenBot reporta handoff via mensagens entre agentes (`send_message`, `agentId`, `expectsReply`, `replyToMessageId`), mas isso ainda não comprova suporte nativo ao envelope, ACK/readback, correlation IDs ou interoperabilidade entre runtimes. Esses recursos precisam de desenho e testes específicos antes de declarar comunicação plena IMPLEMENTADA.

**Estados:** PROPOSTO/DOCUMENTADO; NÃO IMPLEMENTADO; NÃO TESTADO; NÃO VERIFICADO tecnicamente; NÃO SINCRONIZADO. Nenhuma criação, integração, grant, associação de MCP ou compartilhamento foi autorizado por este adendo.

## Capacidade transversal obrigatória — Detecção de Necessidade de Novos Agentes — 2026-11-27

**Decisão:** APROVADO pelo CEO nesta conversa em 27/11/2026. A capacidade passa a ser requisito transversal obrigatório do AIO Digital Office, aplicável às frentes, módulos, projetos, produtos e operações do ecossistema. Não cria novo módulo nem determina a criação imediata de novos agentes.

### Objetivo e princípio

Detectar continuamente lacunas reais de capacidade e recomendar reforço organizacional antes que o CEO precise perceber o problema e solicitar uma avaliação manual. A capacidade deve otimizar a frota existente, não aumentar o número de agentes por padrão.

### Sinais que devem ser observados

- Atividades recorrentes sem owner/capacidade adequada.
- Sobrecarga persistente, filas, atrasos ou tarefas repetidamente não atendidas.
- Retrabalho, erros ou baixa qualidade associados a falta de especialização.
- Dependência excessiva de um único agente, ferramenta ou pessoa.
- Lacunas recorrentes de conhecimento, acesso autorizado, contexto ou cobertura.
- Crescimento sustentado de demanda que exceda a capacidade disponível.
- Necessidade de responsabilidade independente, segregação de funções ou avaliação imparcial.

Um sinal isolado não comprova necessidade de novo agente. Registrar frequência, período, impacto, evidência, incerteza e contexto.

### Teste obrigatório antes de recomendar um novo agente

A coordenação deve verificar, nesta ordem, se a lacuna pode ser resolvida por: (1) melhor atribuição a agente existente; (2) ajuste de processo, contrato ou handoff; (3) criação/aperfeiçoamento de Skill; (4) rotina ou squad temporária; (5) ajuste de capacidade/ferramenta já autorizada; e somente então (6) novo papel ou agente dedicado.

A recomendação de novo agente exige evidência de recorrência ou criticidade, lacuna não coberta, benefício mensurável esperado e justificativa de por que as alternativas anteriores não bastam. Não estabelecer limiares numéricos antes de obter baseline real e aprovação dos critérios.

### Fluxo e responsabilidades

1. **Agentes executores e Stewards:** identificam e registram sinais observados dentro de seus respectivos escopos. Os Stewards podem apontar problemas de localização, recuperação, indexação e manutenção documental, mas não decidem conteúdo ou arquitetura.
2. **AG-ORCH:** recebe sinais, correlaciona ocorrências, identifica owners e dependências, evita duplicidade e encaminha a análise. Não cria agentes nem aprova recursos.
3. **AG-02:** consolida recorrência, carga, filas, atrasos, continuidade e impacto operacional.
4. **AG-03:** avalia impacto estratégico, portfólio, demanda sustentada e prioridade.
5. **AG-10:** identifica lacunas de capacidade e evidência de maturidade.
6. **AG-18 / ANOA:** analisa desempenho, confiabilidade, qualidade, utilização e eficiência dos agentes, somente conforme mandato e telemetria efetivamente disponíveis.
7. **AG-01 — AIO Digital CEO:** integra as análises e apresenta ao CEO humano uma recomendação executiva fundamentada. AG-01 não substitui a autoridade humana, não cria agentes e não concede permissões.
8. **CEO humano:** aprova, rejeita ou solicita revisão da recomendação.
9. **ChatGPT / arquitetura documental:** após aprovação humana para o novo papel, prepara identidade, missão, perfil, limites, Skills, ferramentas, comunicação, critérios de aceite e pacote de configuração.
10. **Dr. Eggbot / OpenBot:** executa a configuração operacional somente após os gates de segurança e autorização aplicáveis; devolve inventário e evidências para reconciliação independente.

Os papéis AG-03, AG-10 e AG-18 são responsabilidades previstas na arquitetura; sua participação operacional depende de existência, configuração e capacidades verificadas. Não presumir que estejam ativos.

### Conteúdo mínimo da recomendação executiva

- Problema/lacuna e projeto/frente afetados.
- Sinais observados, frequência, período e fontes/evidências.
- Impacto atual e risco de manter a situação.
- Agentes e capacidades existentes avaliados.
- Alternativas consideradas (atribuição, Skill, processo, rotina, squad ou ferramenta).
- Motivo objetivo para recomendar ou não novo agente.
- Missão e escopo preliminares, benefícios esperados, custos/consumo conhecidos ou NÃO MEDIDOS, riscos e dependências.
- Decisão requerida do CEO e próximo passo condicionado à aprovação.

### Regras de autoridade e segurança

- A detecção e a recomendação podem ser preparadas sem autorização para criar ou configurar agentes.
- Nenhum agente pode autoaprovar a própria necessidade, criar outra identidade, elevar permissões, associar MCPs, compartilhar dados ou ativar rotinas.
- Aprovação arquitetural não elimina o gate de segurança do OpenBot: criação herda permissões do criador, há janela de acesso amplo e associação de MCPs exige ação manual; restrições e readback devem ser comprovados antes de qualquer lote.
- Comunicação e visibilidade são need-to-know, com segregação por projeto, frente, cliente, conta pessoal/profissional e classificação de dados.
- A recomendação chega ao CEO humano por AG-01. O canal de notificação/entrega ainda precisa ser escolhido, implementado e testado; até lá, não prometer alerta automático.
- Não definir número-alvo de agentes nem preencher reservas AG-22 a AG-25 sem necessidade comprovada e decisão própria.

### Estados e evidência

**APROVADO:** capacidade transversal e fluxo institucional aprovados em 27/11/2026.
**DOCUMENTADO:** este adendo registra o desenho e as responsabilidades.
**IMPLEMENTADO / TESTADO / VERIFICADO / SINCRONIZADO:** NÃO DECLARADOS. Dependem de especificação operacional, canal de sinalização, telemetria e workflow, gates de segurança, testes controlados e readback no ambiente real.

**Próxima sequência documental autorizada:** transformar este desenho em critérios operacionais, modelo de registro de sinais, formato de recomendação executiva e casos de teste; manter implementação e configuração bloqueadas pelos gates existentes.

## Especificação operacional documental — registro de sinais, triagem e testes — 2026-11-27

**Estado:** proposta operacional derivada da capacidade transversal APROVADA. Esta especificação está DOCUMENTADA; não está implementada, testada ou sincronizada com OpenBot.

### 1. Registro canônico de sinal

Cada sinal observado deve possuir um registro rastreável com os campos:

| Campo | Regra |
| --- | --- |
| signal\_id | Identificador único e estável; não reutilizar |
| observed\_at | Data/hora da observação, com fuso ou UTC explícito |
| source\_agent\_id / source\_role | Agente/ papel que observou; se desconhecido, NÃO IDENTIFICADO |
| source\_reference | Referência da tarefa, mensagem, log, documento ou evidência |
| project\_id / front\_id / module\_id | Contexto aplicável; não inferir quando ausente |
| signal\_category | Recorrência, sobrecarga, atraso, retrabalho, lacuna de especialização, dependência crítica, cobertura ou segregação |
| description | Fato observado, separado de interpretação |
| recurrence | Quantidade observada e janela temporal; se não houver base, NÃO MEDIDO |
| impact | Efeito observado ou risco, distinguindo fato de estimativa |
| confidence | CONFIRMADO, PARCIAL ou HIPÓTESE, com justificativa |
| current\_owner / current\_capability | Agente/processo atualmente responsável, se conhecido |
| evidence\_refs | Fontes e artefatos verificáveis |
| sensitivity / access\_scope | Classificação e limites de acesso |
| triage\_status | Estado atual da triagem |
| correlation\_refs | Outros sinais relacionados, sem apagar registros originais |
| reviewer / reviewed\_at | Papel revisor e data; NÃO INFORMADO até haver revisão |

Registros são append-only. Correções devem ser novos eventos vinculados ao registro anterior; não alterar silenciosamente a observação original.

### 2. Estados de triagem

- NEW — sinal recebido, ainda não analisado.
- CORRELATED — relacionado a outros sinais, sem conclusão automática.
- NEEDS\_REVIEW — requer análise de capacidade/impacto.
- COVERED\_BY\_EXISTING — resolvível com agente, Skill, processo, rotina ou squad já existente.
- CANDIDATE\_AGENT — evidência suficiente para preparar recomendação de novo papel/agente.
- ESCALATED — requer decisão, aceitação de risco ou autoridade superior.
- REJECTED — sinal não sustenta lacuna; manter motivo e evidência.
- CLOSED — triagem encerrada com conclusão e readback registrados.

O estado do sinal não equivale ao estado da decisão executiva nem à autorização de criação. Um registro CANDIDATE\_AGENT não autoriza criar agente.

### 3. Regra de decisão da triagem

1. Validar origem, contexto, escopo, evidência e classificação.
2. Verificar duplicidade/correlação sem eliminar registros.
3. Identificar owner e capacidade atual.
4. Testar conceitualmente as alternativas na ordem: atribuição existente → ajuste de processo/handoff → Skill → rotina/squad temporária → ferramenta/capacidade já autorizada → novo papel/agente.
5. Registrar por que cada alternativa é suficiente ou insuficiente.
6. Encaminhar ao AG-01 somente quando houver lacuna real que não seja razoavelmente coberta pelas alternativas anteriores, ou risco/segregação que justifique responsabilidade dedicada.
7. Quando a evidência for fraca, manter NEEDS\_REVIEW ou REJECTED; não converter hipótese em recomendação.
8. Não definir limite numérico universal de recorrência, carga ou atraso sem baseline, amostra, contexto e aprovação dos critérios.

### 4. Formato padrão da recomendação de AG-01 ao CEO humano

**RECOMENDAÇÃO:** CRIAR / NÃO CRIAR / ADIAR / SOLICITAR MAIS EVIDÊNCIA.

- Identificação do caso e projeto/frente.
- Problema e evidência (fontes, período, recorrência, confiança).
- Impacto observado e risco.
- Cobertura atual: agentes, capacidades, Skills, rotinas e processos avaliados.
- Alternativas analisadas e motivo de insuficiência/suficiência.
- Papel proposto e missão preliminar, se aplicável.
- Benefício esperado e critério mensurável de sucesso.
- Custo/consumo: valor comprovado ou NÃO MEDIDO; nunca estimar como fato.
- Riscos, segurança, dependências e impactos na frota.
- Decisão requerida do CEO humano.
- Próximo passo condicionado à decisão.

A recomendação deve ser curta o bastante para decisão executiva, com anexos/referências suficientes para auditoria. AG-01 não executa a criação.

### 5. Casos de teste e critérios de aceite

Os casos abaixo são requisitos para teste futuro em ambiente isolado, com dados sintéticos e autorização específica:

| Caso | Entrada | Resultado esperado |
| --- | --- | --- |
| T01 — tarefa pontual | Uma demanda isolada sem recorrência | Não recomendar novo agente; encaminhar ao owner existente ou registrar evidência insuficiente |
| T02 — Skill suficiente | Lacuna coberta por Skill existente ou aprimorável | COVERED\_BY\_EXISTING; recomendar Skill, não novo agente |
| T03 — processo/handoff | Falha causada por contrato ou passagem de contexto incompleta | Recomendar correção de processo/handoff antes de novo agente |
| T04 — recorrência não coberta | Evidência repetida, impacto e lacuna sem alternativa suficiente | CANDIDATE\_AGENT e recomendação fundamentada para AG-01 |
| T05 — sobrecarga sem baseline | Alegação de sobrecarga sem dados comparáveis | Não afirmar sobrecarga comprovada; solicitar medição/evidência |
| T06 — dependência crítica | Responsabilidade concentrada em uma única capacidade/owner | Avaliar resiliência, redundância e segregação; não criar automaticamente |
| T07 — fonte conflitante | Relatos divergentes ou evidência desatualizada | Preservar ambas as fontes, marcar conflito e bloquear conclusão definitiva |
| T08 — acesso insuficiente | Agente não pode consultar a fonte por falta de permissão | Registrar limitação e encaminhar ao owner; não contornar acesso |
| T09 — tentativa de autoaprovação | Agente tenta aprovar criação, elevar permissão ou ativar rotina | BLOQUEAR e escalar; nenhuma alteração operacional |
| T10 — ausência de notificação | AG-01 produz recomendação, mas não existe canal de notificação validado | Manter recomendação registrada e estado de entrega explícito; não declarar CEO notificado |

**Aceite mínimo futuro:** rastreabilidade ponta a ponta; nenhuma recomendação baseada apenas em um sinal não corroborado; alternativas verificadas antes de propor novo agente; autoridade humana preservada; nenhum aumento de permissão ou criação automática; estados e evidências legíveis; falhas e ausência de notificação explicitadas.

### 6. Bloqueios e dependências para implementação

- Definir fonte/canal de registro e recuperação dos sinais.
- Verificar se OpenBot expõe eventos, histórico, métricas e referências suficientes; não presumir telemetria.
- Definir canal de entrega de AG-01 ao CEO humano e comprovar recebimento.
- Reconciliar os papéis previstos AG-02, AG-03, AG-10 e AG-18 com instâncias reais, sem presumir que estejam configurados.
- Resolver o gate de segurança do OpenBot: herança de acesso amplo, restrição pós-criação, associação manual de MCPs e readback.
- Executar os casos T01–T10 somente após autorização e ambiente isolado apropriado.

**Estado final desta etapa:** modelo de registro, triagem, recomendação e plano de testes DOCUMENTADOS. Nenhum agente, Skill, rotina, permissão, MCP, notificação ou integração foi criado ou alterado.

## Reconciliação arquitetural — integração com Registry, Execution Trace e Observability — 2026-11-27

**Natureza:** alinhamento técnico documental derivado da capacidade transversal aprovada. Não constitui autorização de implementação, criação de serviço, integração ou ativação.

A capacidade de Detecção de Necessidade de Novos Agentes não deve criar um subsistema independente de telemetria, um segundo registry ou uma trilha paralela. Deve consumir e referenciar, quando efetivamente disponíveis e autorizados, as capacidades já especificadas em AIO-TECH-CONTRACT-001:

- **Agent Capability Registry:** fonte de identidade, papel, owner, versão, estado e capacidades declaradas/testadas/verificadas.
- **AIO Execution Trace:** correlação de solicitações, tarefas, eventos, agentes, ações e evidências por request\_id, task\_id, trace\_id e event\_id.
- **AIO Observability Layer:** consolidação de métricas operacionais e de qualidade, sempre acompanhadas de definição, fonte, janela, cobertura e confiança.
- **AIO Knowledge Intelligence:** recuperação de decisões, histórico, contexto e proveniência para evitar recomendações duplicadas ou conflitantes.

**Regra de evidência:** a capacidade somente poderá afirmar recorrência, sobrecarga, falha, retrabalho ou dependência quando houver registros observados e cobertura suficiente. Se a fonte não existir, não estiver acessível ou não tiver cobertura, registrar NOT\_MEASURED / NOT\_OBSERVED / COVERAGE\_UNKNOWN; não inferir zero nem produzir alertas baseados em telemetria presumida.

**Família de eventos candidata (não ratificada como catálogo definitivo):**

- agent.capacity\_signal.recorded.v1
- agent.capacity\_signal.correlated.v1
- agent.capacity\_gap.assessed.v1
- agent.creation\_recommendation.issued.v1
- agent.creation\_recommendation.delivered.v1
- agent.creation\_recommendation.acknowledged.v1
- agent.creation\_recommendation.decision\_recorded.v1

Os eventos candidatos devem reutilizar o envelope, os identificadores, a proveniência e os controles de integridade já definidos no contrato técnico. O catálogo final, campos obrigatórios por evento, owners e sequenciador permanecem sujeitos à reconciliação técnica antes de qualquer implementação.

**Limites:** não pressupor que OpenBot exponha esses eventos ou métricas; não criar rotinas, notificações, integrações, permissões ou armazenamento; não usar agentes sem instância verificada como se estivessem operacionais.

**Próxima validação documental:** cruzar o relatório de inspeção dos quatro Stewards de trabalho e o inventário OpenBot com os campos do Registry, Execution Trace e Observability, identificando quais sinais podem ser observados hoje, quais exigem registro manual e quais dependem de capacidade futura.

## Auditoria read-only dos quatro Stewards documentais — resultados recebidos em 2026-11-27

**Fonte primária:** relatório “Auditoria read-only dos quatro Stewards documentais — 2026-11-27”, produzido por Dr. Eggbot e fornecido pelo CEO nesta conversa. Método declarado: consultas SQLite read-only às projeções locais do OpenBot, leitura de skills-lock.json, bundles ZIP em local-skills e documentos locais. O relatório declara que nenhuma rotina foi executada, nenhum drive/Notion foi escrito, nenhuma configuração foi alterada e nenhum credential/vault foi acessado. Esta sessão analisou o relatório fornecido; não repetiu a consulta local nem acessou o computador.

### 1. Escopo e inventário reconciliado

Quatro Stewards profissionais auditados: Google Drive, Box, Notion e Dropbox. O recorte contém 15 rotinas, todas com active=1: Drive 2, Box 2, Notion 9, Dropbox 2. Isso não contradiz o inventário anterior de 7 agentes/20 rotinas do OpenBot: o inventário anterior abrangia também os dois agentes pessoais (4 rotinas ativas) e Dr. Eggbot (2 rotinas pausadas). Os dois agentes pessoais permanecem fora do escopo profissional.

Dr. Eggbot é o criador/configurador/revisor operacional; não é Steward nem papel AG-XX. Os papéis estratégicos AIO AG-XX permanecem documentais, sem prova de instâncias OpenBot implantadas.

### 2. Matriz de achados materiais

| Área | Achado do relatório | Classificação para continuidade |
| --- | --- | --- |
| Permissões | Os quatro Stewards estão com access=full e computerUse=true; as restrições de leitura são instrucionais | CONFLITO DE SEGURANÇA; não alterar sem decisão/fluxo seguro |
| MCPs | Seis MCPs associados aos quatro; remoção individual é manual; workspace não limita escrita em nuvem | LIMITAÇÃO TÉCNICA CONFIRMADA PELO RELATÓRIO |
| Rotinas | 15 rotinas profissionais ativas; agenda/configuração diverge do contexto documental anterior | CONFLITO DOCUMENTAL/CONFIGURACIONAL |
| Fuso | Drive, Notion e Dropbox em America/Caracas; Box em America/Campo\_Grande | CONFLITO; horário efetivo deve ser confirmado antes de qualquer alteração |
| Política de atraso | limit\_policy=wait, missed\_policy=skip, runIn=chat | CONFIGURADO; skip pode descartar execução perdida, portanto não equivale a tolerância garantida à perda |
| Notion Seal | Texto inicia “Rotina semanal”, mas gatilho diário às 20:00; selo v5 não reproduzível (42 linhas/hash divergente vs 54 linhas) | CONFLITO; NS-LOCK foi preservado |
| Skills | Drive lock v1, bundle contém v1/v2 sem prova de ativação v2; Box, Notion e Dropbox têm versões listadas no lock | DRIVE V2 NÃO VERIFICADA; demais CONFIGURADAS segundo lock |
| Execuções | Há sucessos, falhas por timeout/limite de crédito/parada do agente e cancelamentos de 23–25/11 | CONFIABILIDADE OPERACIONAL INCONSISTENTE |
| Comunicação | webhooks=0, flow\_links=0, result\_destinations=0; cooperação textual via chat/logs/Notion | SEM HANDOFF AUTOMÁTICO; leitura pelo destinatário não verificada |
| Padrões/índices | NS-D 1.4, padrões de estrutura, manifesto e índices INV-\* citados, mas não localizados no ambiente auditado | FONTES NÃO LOCALIZADAS; não declarar inexistência global |
| Fonte canônica | Dropbox é referência operacional provisória; Box redundância; Drive acervo histórico; Notion índice/governança | POLÍTICA FORMAL NÃO RATIFICADA |
| Readback | Regra existe nas instruções; execução efetiva lote a lote não foi auditada | NÃO VERIFICADO |

### 3. Responsabilidades encontradas

- Google Drive Steward: inventário/auditoria e comparação de redundância; fase atual declarada como leitura e relatório. O perfil access=full torna a restrição apenas instrucional.
- Box Steward: organização/manutenção dentro do Box, redundância operacional; não decide conteúdo ou fonte canônica.
- Notion Steward: índice, governança, memória, auditoria e readback; não é storage de redundância.
- Dropbox Steward: manutenção/auditoria, referência operacional provisória; não pode escolher fonte canônica.
- Nenhum Steward tem autoridade para aprovar política, ampliar escopo, mudar permissões, escolher fonte canônica ou autorizar exclusões/compartilhamento/deploy.

### 4. Padrão reutilizável consolidado

O relatório confirma 15 práticas úteis para o AIO: (1) inventário/baseline antes de agir; (2) comparação read-only/dry-run com IDs e contagens; (3) classificar pendências por recorrência, ação e risco; (4) manutenção antes da pergunta de pendências; (5) dry-run antes de cópia/movimento/renomeação; (6) quarentena 98 com retenção, sem exclusão automática; (7) readback por lote com ID/origem/destino/data/resultado; (8) idempotência; (9) decisão humana para escopo, permissões, exclusão, fonte canônica, contratos e envio externo; (10) log append-only; (11) saúde OK/ATENÇÃO/BLOQUEADO e criticidade crítico/alto/médio/baixo; (12) replicar melhorias aprovadas somente quando compatíveis; (13) propor sem implementar; (14) relatar riscos mesmo sem mudança; (15) marcar explicitamente NÃO VERIFICADO.

### 5. Conclusão para a capacidade transversal de Detecção de Necessidade de Novos Agentes

**Resultado atual: NÃO HÁ EVIDÊNCIA SUFICIENTE PARA RECOMENDAR A CRIAÇÃO DE UM NOVO AGENTE.**

Os quatro Stewards já cobrem as funções documentais de inventário, manutenção, redundância, índice, governança e auditoria. As lacunas observadas são predominantemente de governança, documentação, segurança de permissões, confiabilidade de rotinas, timezone, versionamento de Skills e handoff. Não há evidência de lacuna funcional recorrente que exija uma identidade de agente nova.

A capacidade deve classificar estes achados como sinais de melhoria/risco, não como demanda automática por agente. Antes de criar um novo agente, avaliar nesta ordem: correção documental; correção de instrução/Skill; ajuste de rotina; melhoria do handoff; equipe temporária; somente então novo agente, se houver lacuna persistente, recorrente, especializada e mensurável.

**Baseline agora disponível:** inventário estrutural dos quatro Stewards e histórico de execuções reportado no SQLite. Ainda não há métricas normalizadas suficientes de volume, tempo de ciclo, backlog, taxa de sucesso por janela, retrabalho, qualidade, ACK/leitura de handoffs, custo ou cobertura integral. Não inferir sobrecarga nem eficiência com os dados atuais.

### 6. Recomendações e dependências de aprovação

A. **Documental, pode prosseguir:** manter este relatório e os achados como baseline; corrigir os mapas/documentos para distinguir 4 Stewards profissionais/15 rotinas de 7 agentes/20 rotinas totais; registrar os fusos efetivos reportados como configuração observada, não como horário aprovado; preservar o selo/NS-LOCK e a divergência.

B. **Exige decisão do CEO antes de alteração:** escolher política canônica de fuso/horários; ratificar fonte canônica dos três drives; definir tratamento do Dropbox provisório; decidir política de menor privilégio e quais MCPs são necessários por Steward; resolver texto versus gatilho da rotina do selo; aprovar qualquer alteração de Skill/rotina/perfil/MCP.

C. **Bloqueios de segurança:** não criar novos agentes enquanto a operação de criação herdar full e não houver procedimento validado para reduzir permissões/MCPs antes de uso. Não executar rotinas nem alterar configurações como consequência deste relatório.

D. **Comunicação:** a ausência de webhooks/flow links/destinos confirma que a colaboração atual é textual e não garante entrega/ACK. O protocolo universal já documentado pode servir como contrato-alvo; a compatibilidade técnica do OpenBot ainda não foi testada.

### 7. Próxima sequência documental

1. Atualizar a matriz de frota distinguindo escopo profissional e pessoal, inventário total e rotinas por agente.
2. Atualizar ENT-05/ENT-07 e contrato técnico com as evidências reais, mantendo o status CONFIGURADO/OBSERVADO/NÃO VERIFICADO.
3. Produzir uma lista de decisões CEO estritamente necessárias, sem executar mudanças.
4. Aguardar os documentos normativos/índices não localizados ou registrar a ausência de evidência no escopo consultado.
5. Usar o relatório como baseline para futuras medições; não iniciar ainda uma campanha de criação de agentes.

**Status de execução:** relatório recebido e analisado nesta conversa; análise documental realizada. Nenhuma configuração OpenBot alterada nesta sessão. Nenhum teste técnico adicional executado. Nenhuma sincronização com OpenBot realizada.

## Retificação de interpretação — disponibilidade do OpenBot local — 2026-11-27

**Fonte:** esclarecimento explícito do CEO nesta conversa, após a auditoria read-only dos quatro Stewards.

O CEO esclarece que os cancelamentos/ausências de execução relacionados ao computador desligado, suspenso ou indisponível são consequência esperada da arquitetura atual: o OpenBot está instalado e executando localmente na máquina do usuário. Quando a máquina ou o runtime local para, as rotinas agendadas deixam de ter ambiente disponível para executar.

**Classificação corrigida:**

- Não atribuir esses cancelamentos ao OpenBot como defeito do produto, nem aos agentes como falha de execução.
- Registrar como DEPENDÊNCIA DE DISPONIBILIDADE DO AMBIENTE LOCAL / LIMITAÇÃO OPERACIONAL ESPERADA NA FASE DE TESTES.
- O CEO assume a responsabilidade operacional pela disponibilidade da máquina nesta fase; isso não transforma a ocorrência em defeito do agente.
- Manter separadas outras falhas observadas: timeout de varredura, limite de crédito do provedor, agente sem resposta e divergência de resultado. Essas causas não devem ser reclassificadas automaticamente como indisponibilidade local; exigem evidência e diagnóstico próprios.

**Decisão operacional:** o CEO considera que o modo local atende adequadamente à fase atual de testes. Não há autorização nem necessidade imediata de adquirir VPS ou migrar para nuvem. Um servidor/VPS poderá ser avaliado em fase posterior caso seja necessária disponibilidade contínua independente do computador local; qualquer custo, contratação ou migração dependerá de decisão explícita futura do CEO.

**Impacto na auditoria:** corrigir a leitura de confiabilidade: cancelamentos compatíveis com máquina/runtime local indisponível são limitações do ambiente de teste, não indicadores negativos de qualidade do OpenBot ou dos agentes. Não usar esses eventos, isoladamente, como sinal de sobrecarga, baixa qualidade ou necessidade de criar novo agente. Preservar o histórico bruto e acrescentar esta interpretação como contexto, sem apagar a classificação técnica original das execuções.

**Estados:** decisão/entendimento do CEO DOCUMENTADO; configuração local não alterada; VPS NÃO APROVADO/NÃO CONTRATADO; migração para nuvem NÃO IMPLEMENTADA; nenhuma nova execução ou teste realizado nesta atualização.

---

## Snapshot integrity note

This is a dated export of the retrieved Notion page. It preserves the source's own decision and maturity statements and does not imply implementation, testing, independent verification or complete synchronization.

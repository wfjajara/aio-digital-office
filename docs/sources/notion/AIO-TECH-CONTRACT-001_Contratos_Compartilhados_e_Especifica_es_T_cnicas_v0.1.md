# AIO-TECH-CONTRACT-001 — Contratos Compartilhados e Especificações Técnicas v0.1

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
1. **Fail-closed:** identidade, escopo, permissão, aprovação ou evidência ausente/inválida resulta em bloqueio.
1. **Aprovação contextual:** autorização deve indicar ação, recurso, limites, projeto, validade e aprovador. Alteração material invalida a autorização anterior.
1. **Proveniência preservada:** cada dado, evento, métrica e conclusão deve apontar para sua origem, versão e momento de observação.
1. **Append-only para trilha:** eventos não são silenciosamente alterados ou removidos; correções são novos eventos referenciando o anterior.
1. **Sem falso zero:** dado ausente, custo desconhecido ou benefício não medido deve ser explicitamente marcado como não medido.
1. **Separação de estados:** declarado, especificado, implementado, testado e verificado são estados distintos.
1. **Módulos internos:** interfaces e visualizações são incorporadas ao AIO Hub; não criar experiência independente.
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

Estados permitidos: NOT_REQUIRED, PENDING, GRANTED, REJECTED, EXPIRED, REVOKED, INVALIDATED. A aprovação deve referenciar `approval_id`, aprovador, timestamp, ação, recurso, escopo, limites, validade, versão da política e evidência. Rejeição, expiração, revogação, alteração material ou divergência de escopo bloqueiam a ação.

### 4.3 Estados de tarefa

PROPOSED → AUTHORIZATION_PENDING → READY → RUNNING → SUCCEEDED | PARTIAL | FAILED | BLOCKED | ESCALATED → CLOSED.

- CLOSED só é permitido após critério de aceite, evidência e readback.
- PARTIAL não equivale a SUCCEEDED.
- BLOCKED e ESCALATED exigem motivo e próxima condição para retomada.
- Falha de ferramenta não pode ser convertida em sucesso por inferência.
## 5. AIO Execution Trace — envelope de evento v0.1

Cada evento deve conter, quando aplicável:

Eventos mínimos: REQUEST_RECEIVED, CONTEXT_RETRIEVED, PLAN_CREATED, PERMISSION_CHECKED, APPROVAL_REQUESTED, APPROVAL_GRANTED, APPROVAL_REJECTED, APPROVAL_EXPIRED, APPROVAL_REVOKED, APPROVAL_INVALIDATED, TASK_ASSIGNED, ACTION_STARTED, ACTION_SUCCEEDED, ACTION_FAILED, ACTION_PARTIAL, READBACK_COMPLETED, BLOCKED, ESCALATED e TASK_CLOSED.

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

Registro mínimo: `knowledge_id`, source_system, source_record_id, source_url, source_owner, version/hash, observed_at, last_verified_at, authority_status, sensitivity, project_id, relations, summary, evidence_refs e confidence.

Estados de autoridade: APPROVED_SOURCE, OFFICIAL_PROJECT_SOURCE, VERIFIED_OPERATIONAL_RECORD, AUDIT_REPORT, PROPOSAL, HYPOTHESIS, SUPERSEDED, CONFLICTED. Conflitos preservam todas as versões e origens. Resultados de busca devem retornar fonte, data, versão, autoridade e lacunas. Memória ou resumo sem fonte não prevalece sobre fonte oficial.

Critério de aceite: recuperar a fonte correta, citar sua proveniência e sinalizar divergência/obsolescência; não apresentar hipótese como decisão aprovada.

## 9. IO Coach Intelligent Analytics — especificação funcional

Unidade analítica: agente × tarefa × projeto × período × provedor/modelo. Dimensões:

- consumo e custo observado, estimado ou imputado;
- latência, throughput, falhas e retries;
- aceite, retrabalho, defeitos e aderência ao critério;
- resultado, tempo poupado medido, custo evitado demonstrável e valor atribuível.
Cada valor deve indicar método, moeda, período, origem, grau de confiança e classe MEASURED, ESTIMATED, IMPUTED ou PROXY. Valor financeiro não medido não pode ser inventado nem inferido apenas de atividade. Sem fonte, exibir NOT_MEASURED, nunca zero.

Critério de aceite: reconciliar consumo com fonte, distinguir custo faturado de estimado e separar benefício medido de proxy. Não criar metas de ROI antes de baseline e metodologia aprovadas.

## 10. Owners por função — proposta, não nomeação

Estas são responsabilidades funcionais propostas, não designações de pessoas, permissões ou contratações aprovadas. CEO mantém autoridade final para estratégia, finanças, risco, legal, privacidade e ações reservadas.

## 11. Testes transversais e critérios de aceite

1. Agente sem identidade válida não recebe tarefa.
1. Capacidade DECLARED ou TESTED, mas não VERIFIED, não satisfaz gate que exija verificação.
1. Permissão ausente, expirada ou revogada bloqueia antes da ação.
1. Alteração material invalida aprovação anterior.
1. Reenvio com mesma idempotency_key não duplica efeito.
1. Falha de ferramenta gera FAILED/PARTIAL e evento correlacionado.
1. Readback divergente impede TASK_CLOSED.
1. Trace permite reconstruir ator, ação, política, aprovação, resultado e evidências.
1. Observability indica cobertura insuficiente e não extrapola staging para produção.
1. Knowledge Intelligence retorna fonte, versão, autoridade e conflito.
1. IO Coach separa medido, estimado, imputado e proxy.
1. Jarvis não cria fluxo de orquestração paralelo.
1. Módulos são acessados somente pelo AIO Hub.
1. Dados sensíveis são minimizados e não aparecem em logs ou relatórios sem necessidade e autorização.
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

1. agente, versão, capability_id e escopo testado;
1. pré-condições, ambiente e configuração;
1. casos positivos e negativos, incluindo permissões ausentes, contexto insuficiente e falha de ferramenta;
1. resultado reproduzível e logs sem segredos;
1. critério de aceite objetivo e todos os testes obrigatórios aprovados;
1. responsável pela execução, data, evidências e readback;
1. limitações conhecidas e data/condição de expiração da verificação.
TESTED significa que testes foram executados, mas não necessariamente aprovados integralmente. VERIFIED significa que o conjunto de aceite foi satisfeito para aquela versão e escopo. Mudança material de versão, permissão, ferramenta ou escopo rebaixa o estado para DECLARED/TESTED até nova verificação.

**Bloqueio resolvido:** definição objetiva de VERIFIED estabelecida. **Pendente:** executar os testes para cada agente/capacidade; nenhum status é promovido por este documento.

### 14.6 Fontes de telemetria e custos

Criar um catálogo de fontes dentro da especificação do IO Coach, sem conectores ou coleta automática nesta etapa. Cada fonte deverá registrar: provider/source_id, owner, tipo de dado, granularidade, unidade, moeda, período, método de extração, timestamp, cobertura, limitações, classificação, permissão, evidência de reconciliação e última verificação.

Ordem de confiabilidade:

1. fatura/relatório oficial do provedor ou cobrança efetivamente faturada;
1. exportação oficial de uso/consumo do provedor;
1. telemetria técnica observada com método reproduzível;
1. estimativa baseada em preço público e consumo observado;
1. proxy explicitamente identificado.
Não somar moedas sem taxa de câmbio, data e fonte. Não inferir custo de tokens quando uso não está disponível. Não inferir benefício financeiro de quantidade de tarefas ou tempo teórico. Exibir NOT_MEASURED quando não houver fonte confiável.

**Bloqueio resolvido:** hierarquia e campos de fonte definidos. **Pendente:** mapear provedores e fontes reais por agente; sem esse mapa, analytics financeiro não pode ser considerado operacional.

### 14.7 Integridade, idempotência e recuperação

- Eventos são append-only no desenho lógico; atualização destrutiva ou reordenação silenciosa é proibida.
- Cada trace possui sequência monotônica e relação causal por parent_event_id; eventos fora de ordem são sinalizados, não corrigidos silenciosamente.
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

**Conclusão CTO:** F1.1 está concluída no nível de desenho documental. Os pontos que dependem de decisão jurídica, política de dados, contratação, configuração real ou evidência operacional permanecem gates explícitos, não pendências escondidas. AIO-TECH-CONTRACT-001 v0.1 permanece RASCUNHO TÉCNICO até revisão final e aprovação documental do CEO.

**Próxima etapa segura:** F1.2 — inventário documental dos agentes e capacidades já existentes, sem alterar permissões, executar agentes ou criar runtime.

## 15. Fase 1.2 — inventário documental inicial de agentes e capacidades — 2026-10-30

Foi criado sob ARQ-001 o documento **AIO-AGENT-REGISTRY-001 — Inventário Documental Inicial de Agentes e Capacidades v0.1**: Untitled.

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

### 16.3 Objetos tipados

**Scope**

- scope_type: valores candidatos GLOBAL e PROJECT.
- project_id obrigatório para PROJECT; omitido para GLOBAL, salvo extensão aprovada.
- GLOBAL não concede acesso global nem contorna isolamento.
**Resource**

- resource_type e resource_id: tipo e identificador em namespace declarado.
- resource_version opcional; source_system obrigatório para recurso externo.
- Referência sem tipo/namespace reconhecível não é canônica.
**Approval**

- decision: valores candidatos APPROVED, DENIED, NOT_REQUIRED, NOT_EVALUATED, EXPIRED e REVOKED.
- policy_id e policy_version obrigatórios para NOT_REQUIRED e decisões baseadas em política.
- decided_at_utc, valid_until_utc, decision_reason, approver_id e scope_binding condicionais.
- NOT_EVALUATED em ação protegida resulta em bloqueio (fail-closed). Registro não substitui autenticação nem enforcement.
**EvidenceRef**

- evidence_id, source_system e source_record_id para identificação/proveniência.
- locator seguro, sujeito a controle de acesso.
- version e content_hash opcionais somente quando fornecidos/validados pela origem.
- authority_status preliminar: PRIMARY, OFFICIAL, SECONDARY, UNVERIFIED ou UNKNOWN.
- sensitivity classifica a evidência. A referência não concede acesso nem comprova isoladamente a veracidade.
### 16.4 Catálogos preliminares

**action_status:** SUCCEEDED, PARTIAL, FAILED, BLOCKED, CANCELLED, UNKNOWN. PARTIAL nunca equivale a sucesso integral e exige descrição do concluído e do pendente.

**task_status:** PENDING, RUNNING, WAITING_APPROVAL, SUCCEEDED, PARTIAL, FAILED, BLOCKED, CANCELLED. Transições e estados terminais permanecem PENDENTES.

**event_type:** namespaced por domínio/produtor (exemplo: agent.execution.started); catálogo de nomes e owners PENDENTE.

**classification:** PUBLIC, INTERNAL, CONFIDENTIAL, RESTRICTED como candidatos. RESTRICTED permanece deny-by-default.

**severity:** não incluído como campo obrigatório; catálogo operacional, impacto e resposta PENDENTES.

### 16.5 Matriz preliminar de obrigatoriedade

### 16.6 Regras de consistência

1. event_type não substitui action_status nem task_status.
1. SUCCEEDED não pode coexistir com erro impeditivo não resolvido no mesmo resultado lógico.
1. NOT_REQUIRED exige policy_id, policy_version e razão verificável.
1. NOT_EVALUATED não autoriza ação protegida; EXPIRED/REVOKED não equivalem a APPROVED.
1. producer_sequence não pode ser reutilizada pelo mesmo produtor; lacunas são detectáveis, não inferidas.
1. Timestamp não determina sozinho ordem causal.
1. GLOBAL não significa permissão global.
1. EvidenceRef sem proveniência não é evidência verificada.
1. Campos desconhecidos seguem política explícita de compatibilidade; não são ignorados silenciosamente.
1. Falha de validação, identidade ou autorização resulta em bloqueio.
### 16.7 Idempotência, integridade e versionamento

- Ações com efeitos exigem chave de idempotência estável e escopo explícito antes da execução.
- Repetição dentro da janela válida retorna resultado registrado sem repetir o efeito; retry automático de ação não idempotente é proibido.
- TTL, armazenamento, concorrência, replay, colisão e expiração permanecem PENDENTES.
- Hash/cadeia de integridade não será ativada nem alegada como imutabilidade sem canonicalização, algoritmo, gestão de chaves e threat model aprovados.
- Major indica mudança incompatível; minor, extensão compatível; patch, correção sem mudança semântica. Depreciação, janela de suporte, migração e contract tests permanecem PENDENTES.
### 16.8 Segurança, privacidade e retenção

1. Minimizar dados; não inserir credenciais, tokens, segredos ou dados pessoais desnecessários.
1. RESTRICTED permanece bloqueado por padrão.
1. Redação/pseudonimização, finalidade, owner, acesso, retenção, descarte, backup e resposta a incidentes exigem política por classe.
1. Threat model e revisão jurídica/privacidade são gates anteriores à persistência real.
1. Limites numéricos de payload, arrays, profundidade, anexos e strings dependem de perfil de uso e validação técnica.
1. Não persistir dados reais com base apenas neste rascunho.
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

**Estado global:** SPEC_V0_2_DRAFT_RECORDED / CTO_HUMAN_RATIFICATION_PENDING / CANONICAL_SCHEMA_BLOCKED / NO_PRODUCTION_AUTHORIZATION.

## 17. Especificação de Reconciliação do Contrato Canônico — v0.2.1-draft

**Data:** 2026-10-30
**Base:** seção 16 deste documento; contratos AIO-OPS-CONTRACT-001 v0.1 e AIO-TECH-CONTRACT-001 v0.1; auditoria cruzada X-01 a X-08 da seção 30 do AIO-IEE-IMPL-001.
**Estado:** DRAFT DE RECONCILIAÇÃO / NÃO NORMATIVO / SUJEITO A RATIFICAÇÃO.

### 17.1 Objetivo e regra de preservação

Esta versão reconcilia os campos e semânticas dos contratos OPS/TECH com a estrutura intermediária v0.2. Não substitui nem altera os documentos-fonte. Todo campo legado relevante deve ter destino explícito no modelo canônico ou justificativa formal de descontinuação. Não haverá equivalência implícita entre enums apenas porque os nomes são semelhantes.

### 17.2 Envelope reconciliado — proposta

### 17.3 Separação obrigatória de autorização, aprovação e execução

As três dimensões são independentes e não podem ser fundidas em um único enum.

**permission_decision**

- ALLOW: política avaliou e autorizou a ação no escopo e contexto apresentados.
- DENY: política negou a ação.
- NOT_EVALUATED: avaliação não ocorreu ou não foi concluída; ação protegida deve ser bloqueada.
- policy_version deve identificar a política aplicada.
- ALLOW não substitui aprovação humana quando a governança exigir aprovação adicional.
**approval_status**

- NOT_REQUIRED: política versionada determinou explicitamente que não é necessária aprovação.
- PENDING: aprovação solicitada e aguardando decisão.
- GRANTED: aprovação concedida, ainda sujeita à validade e ao escopo.
- REJECTED: aprovação recusada.
- EXPIRED: validade encerrada.
- REVOKED: aprovação revogada.
- INVALIDATED: aprovação invalidada por mudança material ou divergência de escopo.
- NOT_REQUIRED exige policy_id, policy_version e decision_reason.
- approval_ref deve apontar para registro com aprovador, timestamp, ação, recurso, escopo, limites, validade e evidência.
**action_status**

- SUCCEEDED, PARTIAL, FAILED, BLOCKED, CANCELLED e UNKNOWN permanecem candidatos da v0.2.
- O catálogo final precisa ser harmonizado com eventos OPS/TECH antes da ratificação.
- Uma permissão ALLOW ou aprovação GRANTED não significa que a ação foi executada ou concluída.
### 17.4 Estados de tarefa reconciliados

Preservar como baseline o ciclo documentado em OPS:

PROPOSED → AUTHORIZATION_PENDING → READY → RUNNING → SUCCEEDED | PARTIAL | FAILED | BLOCKED | ESCALATED → CLOSED.

Regras:

- CLOSED somente após critério de aceite, evidência e readback.
- PARTIAL não equivale a SUCCEEDED e exige descrição de concluído, pendente e output_refs.
- ESCALATED transfere a decisão/continuidade para o responsável humano definido; não é sucesso.
- WAITING_APPROVAL não será introduzido como estado canônico separado nesta revisão; mapear para AUTHORIZATION_PENDING enquanto a equivalência for confirmada.
- PENDING e CANCELLED da v0.2 não serão incorporados ao enum canônico sem decisão formal sobre transições, terminais e compatibilidade.
- A tabela completa de transições, eventos disparadores e condições de fechamento permanece pendente de ratificação.
### 17.5 Sequência e causalidade — modelo de dois escopos

A proposta preserva dois conceitos distintos:

- trace_sequence: ordem dentro de um trace, atribuída pelo coordenador responsável pelo trace quando houver garantia de monotonicidade.
- producer_sequence: ordem local emitida pelo produtor, útil para detectar lacunas e duplicatas daquele produtor.
Nenhum dos campos, isoladamente, prova ordem causal global. parent_event_id e correlation_id continuam sendo relações explícitas. Timestamps não substituem causalidade. A política para múltiplos produtores concorrentes, reinício de sequência, lacunas, eventos atrasados e reordenação permanece PENDENTE. Se o runtime não puder garantir trace_sequence, o campo deve ser omitido, não simulado.

### 17.6 Migração semântica de partial_result

O boolean legado não será copiado como fonte de verdade isolada.

Mapeamento preliminar:

- partial_result=false + status de sucesso integral → action_status=SUCCEEDED, sujeito à validação das evidências.
- partial_result=true ou status PARTIAL → action_status=PARTIAL e objeto partial_result obrigatório.
- O objeto deve descrever completed, remaining, reason e output_refs quando aplicável.
- Combinações contraditórias (por exemplo, partial_result=true com sucesso integral sem justificativa) devem ser rejeitadas para revisão, não normalizadas silenciosamente.
- Migração de registros históricos exige plano, backup, validação e autorização específica; não está autorizada por este documento.
### 17.7 Mapeamento dos campos legados OPS/TECH

### 17.8 Regras de compatibilidade e validação

1. Cada campo legado deve possuir mapeamento, regra de descontinuação ou decisão de não transportar.
1. Consumidores não devem interpretar permission_decision, approval_status, action_status e task_status como sinônimos.
1. status legado exige contexto do evento para determinar se corresponde a estado de tarefa ou resultado de ação.
1. Campos desconhecidos e versões não suportadas devem gerar comportamento explícito de rejeição, quarentena ou compatibilidade documentada.
1. IDs e referências externas devem conservar namespace e sistema de origem.
1. Eventos duplicados devem ser tratados por event_id/idempotency_key conforme semântica distinta; não deduplicar por timestamp.
1. Retry exige retry_of e idempotency_key quando aplicável; nenhuma repetição automática de ação não idempotente.
1. Nenhuma decisão de permissão pode ser inferida de role, agent_id, project_id ou scope isoladamente.
### 17.9 Pendências para ratificação

- Confirmar se trace_sequence será garantida pelo Orchestrator e em qual escopo.
- Confirmar modelo de produtor, reinício e unicidade de producer_sequence.
- Fechar tipos e enums de actor_type, event_type, action_status e severity.
- Definir catálogo de action e subobjetos de resource/scope.
- Definir relação entre request_id, task_id e trace_id e sua obrigatoriedade por evento.
- Fechar approval_ref, policy_id e política de validade/invalidação.
- Definir estrutura final de partial_result.
- Harmonizar CLOSED/ESCALATED com eventos e critérios de encerramento.
- Definir limites, retenção, classificação, privacidade e threat model.
- Ratificação pelo CTO formalmente nomeado, com identidade e justificativas registradas.
### 17.10 Registro de governança

**Estado:** SPEC_V0_2_1_DRAFT_PREPARED / SOURCE_CONTRACTS_PRESERVED / CTO_RATIFICATION_PENDING / CANONICAL_SCHEMA_BLOCKED / NO_PRODUCTION_AUTHORIZATION.

## 18. Resolução técnica preliminar R-01 a R-09 — proposta para ratificação — 2026-10-30

**Estado:** PROPOSTA TÉCNICA CONSOLIDADA / NÃO NORMATIVA / CTO_RATIFICATION_PENDING.

Esta seção registra o resultado do comando /aio resolve-pendencies. Complementa a seção 17 sem apagar o histórico nem alterar OPS v0.1, TECH v0.1 ou o parecer da matriz. A seção não representa ratificação de CTO humano nem autorização de implementação.

### 18.1 Decisões técnicas propostas

1. **R-01 — Identificadores:** request_id identifica a solicitação; task_id identifica a unidade de trabalho; trace_id identifica a execução correlacionada. Um request pode gerar várias tasks. Relações de reexecução/continuação devem ser explícitas. Campos só são obrigatórios nos eventos pertencentes ao respectivo escopo.
1. **R-02 — trace_sequence:** somente um serviço/coordenador Trace designado pode atribuir sequência monotônica por trace. O Orquestrador solicita/cria o trace, mas não emite a sequência. Enquanto o serviço não existir, omitir trace_sequence; não simular.
1. **R-03 — producer_sequence:** monotônica por producer_id + producer_epoch. Reinício exige novo epoch ou mecanismo equivalente documentado. Sequências de produtores diferentes não são comparáveis.
1. **R-04 — ator e delegação:** actor_type candidato: HUMAN, AGENT, SERVICE, SYSTEM. principal_id identifica a identidade reconhecida; effective_actor_id identifica o executor efetivo; delegator_id é condicional à delegação. Identidade não verificada não autoriza ação.
1. **R-05 — eventos e severidade:** event_type namespaced e versionado por domínio. severity não é obrigatória no envelope universal; catálogo de severidade aplica-se a incidentes/alertas e depende de owner de domínio.
1. **R-06 — ação, recurso e escopo:** objetos tipados. action declara verbo e parâmetros permitidos; resource declara tipo e identificador, com source_system para recurso externo. PROJECT exige project_id. GLOBAL é escopo de registro, nunca concessão de permissão global.
1. **R-07 — aprovação:** approval_ref referencia registro separado com approval_id, decision, approver_id, decided_at_utc, policy_id/version, validade, vínculo de action/resource/scope, limites e evidence_refs. approval_status é snapshot do estado observado no evento.
1. **R-08 — resultado parcial:** partial_result contém completed, remaining, reason e output_refs; next_action e blocked_by são condicionais. Exige action_status=PARTIAL e impede task_status=SUCCEEDED enquanto houver pendência impeditiva.
1. **R-09 — encerramento:** ESCALATED não é terminal até aceitação humana; CLOSED é terminal administrativo após aceite, evidência e readback. action_status não substitui task_status.
### 18.2 Regras transversais propostas

- Matriz de obrigatoriedade por event_type deve ser definida antes do JSON Schema normativo.
- Evento inválido deve ser rejeitado ou colocado em quarentena com motivo; não pode ser descartado silenciosamente.
- event_id e idempotency_key são campos distintos. TTL, replay, concorrência e limites de payload dependem de requisitos e validação; nenhum valor numérico é definido aqui.
- approval_status é snapshot; transições de aprovação devem ser eventos/registros próprios e imutáveis.
- occurred_at_utc, recorded_at_utc e received_at_utc representam ocorrência, registro no produtor e recebimento no coletor; received_at_utc é condicional à existência de coletor.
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

Foi criada automação diária “Acompanhar Fundação Zero”, programada para iniciar em 31/10/2026 às 09:00 (America/Sao_Paulo), para acompanhar mudanças e evidências. A automação não ratifica decisões nem autoriza execução.

**Próximo gate técnico:** deliberação formal de CTO humano designado sobre R-01 a R-09; somente após ratificação, avaliar geração de schema/fixtures/testes locais. Qualquer runtime ou integração continua sujeito a autorização separada do CEO e aos gates aplicáveis.

## 20. Deliberação executiva e ratificação técnica R-01 a R-09 — 2026-10-30

**Decisão:** APROVADO pelo CEO, que assume expressamente a responsabilidade humana pela ratificação técnica, acumulando a função de CTO responsável para esta deliberação. A designação é do próprio CEO; não representa nomeação de um CTO humano distinto.

**Escopo ratificado:** aprovação conjunta das nove propostas técnicas R-01 a R-09 da seção 18, com as qualificações e dependências abaixo. A ratificação vale para os princípios e estruturas descritos, não para detalhes ainda dependentes de owners, políticas, requisitos ou validação.

- **R-01:** ratificado — separação de request_id, task_id e trace_id, com obrigatoriedade contextual.
- **R-02:** ratificado em princípio — trace_sequence somente por sequenciador Trace autoritativo formalmente designado; omitir até sua existência.
- **R-03:** ratificado — producer_sequence monotônica por producer_id + producer_epoch.
- **R-04:** ratificado em princípio — distinção entre actor_type, principal_id, effective_actor_id e delegator_id; desenho de identidade e enforcement permanecem sujeitos a projeto e aprovação próprios.
- **R-05:** ratificado em princípio — event_type namespaced e versionado; catálogo e owners de domínio continuam pendentes.
- **R-06:** ratificado — action, resource e scope tipados; GLOBAL não concede permissão global.
- **R-07:** ratificado em princípio — approval_ref referencia registro separado; política, catálogo, validade e autoridade de aprovação continuam pendentes.
- **R-08:** ratificado — partial_result estruturado e distinção entre resultado parcial da ação e conclusão da tarefa.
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

Não definir como fatos fechados: obrigatoriedade universal de campos, enums finais, catálogo de event_type, limites de tamanho, política de retenção, autenticação, autorização, TTL, replay, concorrência ou compatibilidade de versões.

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

O exemplo é sintético. Valores, nomes, enums, tipos, presença/ausência de null e relações entre campos são ilustrativos e não normativos. trace_sequence foi omitido porque nenhum sequenciador autoritativo foi designado. received_at_utc foi omitido porque não há coletor estabelecido. Não inferir autorização a partir de actor, role, resource ou scope.

### 22.3 Campos condicionais e bloqueios conhecidos

### 22.4 Fixtures sintéticas propostas

Preparar, em fase posterior e após fechamento dos gates de estrutura, um conjunto pequeno de fixtures sem dados reais:

- F-01: evento mínimo válido de domínio sem aprovação associada.
- F-02: evento de ação com approval_ref e vínculo explícito de escopo.
- F-03: ação PARTIAL com partial_result completo.
- F-04: evento delegado com principal, executor efetivo e delegador.
- F-05: evento PROJECT com project_id.
- F-06: evento GLOBAL como escopo de registro, sem semântica de permissão global.
- F-07: evento inválido por ausência de identificador exigido pelo tipo.
- F-08: evento inválido por combinação contraditória entre action_status e partial_result.
- F-09: evento com versão desconhecida para testar caminho explícito de compatibilidade/rejeição.
- F-10: sequência de produtor com novo epoch para validar isolamento de sequência.
As fixtures acima são casos planejados, não arquivos criados nem testes executados.

### 22.5 Plano de testes locais proposto

1. Validação estrutural: tipos, formatos, campos obrigatórios condicionais e propriedades desconhecidas, após política aprovada.
1. Coerência semântica: relação entre status de ação, resultado parcial e estado da tarefa.
1. Identidade/delegação: garantir que ausência de identidade verificada não produza autorização.
1. Escopo: PROJECT exige project_id; GLOBAL não equivale a permissão global.
1. Aprovação: approval_ref deve referenciar registro válido e compatível com ação/recurso/escopo, sem inferir execução.
1. Sequência: monotonicidade por produtor e epoch; não comparar sequências de produtores diferentes.
1. Causalidade/tempo: não inferir causalidade apenas de timestamps ou trace_sequence.
1. Idempotência/replay: somente após definição de event_id, idempotency_key, TTL e concorrência.
1. Rejeição/quarentena: evento inválido recebe motivo explícito; nunca descarte silencioso.
1. Compatibilidade: versões suportadas e desconhecidas seguem política documentada.
### 22.6 Critérios de entrada antes de gerar schema canônico

- Ratificar catálogo e matriz de obrigatoriedade por event_type.
- Designar owner do sequenciador Trace ou manter trace_sequence ausente.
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

**Revisão jurídica:** removida da lista de pendências. Não é exigida na fase atual, porque o item 5 veda dados pessoais no escopo. Se o escopo mudar no futuro, a mudança exigirá novo gate com decisão explícita do CEO, e não está em curso.

**Limites:** aprovação documental. Não autoriza implementação, testes, integrações, provedores externos, custos ou produção. Estados: APPROVED — gates 1 a 9; IMPLEMENTED — não; TESTED — não; VERIFIED — readback pendente; SYNCED — não.

## Adendo — Contrato Universal de Trabalho e Contexto AIO v0.1 — 2026-11-27

**Estado:** princípios arquiteturais APPROVED pelo CEO; especificação técnica abaixo DOCUMENTED / DRAFT para validação. Não implementado, não testado e não sincronizado entre plataformas.

**Objetivo:** estabelecer uma referência comum para identidade de trabalho, autoridade dos dados, contexto, permissões, comunicação, observabilidade, custos e recuperação, sem criar uma segunda fonte institucional nem substituir os contratos existentes de request, task e trace.

### 1. Identidade universal de trabalho — AIO_WORK_ID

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

Se não houver SoR designado, registrar `SOURCE_NOT_DESIGNATED` e manter o dado como não confirmado. Se duas fontes conflitarem, preservar ambas, registrar a divergência e escalar ao owner/CEO conforme autoridade; não escolher silenciosamente a mais recente.

### 3. Memória em quatro níveis e isolamento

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

Registrar por execução, quando disponível: AIO_WORK_ID, task/trace/event IDs, agente e versão, plataforma/provedor/modelo, início/fim, estado, duração, retries, bloqueios, erros, evidências, versão da política e fonte dos dados de consumo.

Custos devem ser separados em `OBSERVED/INVOICED`, `ESTIMATED`, `IMPUTED` e `NOT_MEASURED`, com moeda, unidade, período, método e origem. Não converter ausência de dado em zero. Definir limites por tarefa, agente, projeto e período somente após identificar métricas e limites reais de cada plano/provedor e obter aprovação para qualquer teto financeiro. Alertas ou bloqueios automáticos ainda não estão implementados.

Métricas de qualidade devem incluir aceite, retrabalho, falhas, taxa de sucesso, latência quando houver volume suficiente, cobertura/frescor da telemetria e divergências de readback. Não declarar SLO ou ROI sem baseline e método aprovado.

### 7. Continuidade, histórico e recuperação

- Preservar histórico de decisões, versões, atribuições, handoffs e evidências; correções devem ser novos registros referenciando o anterior, quando a plataforma permitir.
- Antes de alteração interna autorizada: confirmar fonte, escopo, versão, reversibilidade e existência/validade de backup ou plano de restauração.
- Em resultado ambíguo de ação externa, marcar `OUTCOME_UNKNOWN` e reconciliar antes de repetir; não fazer retry cego.
- Recuperação deve restaurar contexto, IDs, dependências, aprovações ainda válidas e estado comprovado; permissões expiradas/revogadas não são reativadas por restauração.
- Testes de restauração, RPO/RTO, retenção, frequência e localização de backups dependem do sistema e de decisão técnica específica; não presumir que já existam.
### 8. Critérios de aceitação documental

1. Um mesmo trabalho mantém AIO_WORK_ID entre representações, sem confundir request/task/trace/event IDs.
1. Cada tipo de dado tem uma autoridade ou está explicitamente marcado sem autoridade designada.
1. Contexto de projeto/agente/tarefa não atravessa escopos sem autorização.
1. A permissão é individual, contextual, limitada e negada quando identidade ou evidência é insuficiente.
1. Handoffs têm confirmação, limites, proveniência e próximo responsável.
1. Métricas e custos declaram origem, método, período e incerteza; ausências não viram zero.
1. Recuperação preserva histórico e impede repetição cega de efeitos desconhecidos.
### 9. Dependências e estado

Este adendo consolida os princípios aprovados pelo CEO em 2026-11-27. A especificação de formato do ID, schemas normativos, catálogo de fontes por domínio, política detalhada de retenção, matriz real de grants por agente/plataforma, catálogo de métricas, limites numéricos, backup e testes de restauração permanecem como trabalho técnico/documental subsequente.

**Estado:** APPROVED — princípios arquiteturais; DOCUMENTED — este adendo; IMPLEMENTED — não; TESTED — não; VERIFIED — não há validação técnica; SYNCED — não há sincronização entre plataformas comprovada.

**Limites:** não autoriza configuração de OpenBot/ClickUp, integrações, concessão de acessos, automações, gastos, deploy, produção ou alteração de dados externos. Modo manual/documental permanece vigente. Neon permanece excluído.

**Fontes relacionadas:** ENT-06 — Multi-Platform Operating Architecture & Collaboration Contract; ENT-08 — ClickUp Workspace & Operating Model; AIO_HUB_INTEGRATION_CONTRACTS_v3.0; AIO_HUB_GOVERNANCE_SECURITY_v3.0; ENT-01 a ENT-05.

## Adendo — Matriz de Autoridade das Fontes AIO v0.1 — 2026-11-27

**Estado:** DOCUMENTADO como especificação de aplicação do princípio aprovado pelo CEO (“uma fonte oficial para cada informação”). As referências abaixo foram localizadas no workspace; a matriz não declara que todas as fontes estejam integralmente reconciliadas ou verificadas.

### 1. Matriz institucional inicial

### 2. Regras para novas fontes e conflitos

1. Cada novo domínio deve nomear sua fonte oficial, owner funcional, tipo de registro, identificador, política de versão e evidência de leitura/validação.
1. A fonte oficial deve ser escolhida pela autoridade sobre o dado, não por ser a ferramenta mais acessível ou recente.
1. Cópias, índices, caches, dashboards, embeddings, resumos e exportações devem carregar referência à origem e ser classificados como derivados.
1. Quando uma fonte oficial estiver indisponível, registrar `SOURCE_UNAVAILABLE`; não promover uma cópia derivada a fonte oficial automaticamente.
1. Quando houver divergência, registrar `SOURCE_CONFLICT`, preservar valores/origens e encaminhar ao owner competente. O CEO decide conflitos de autoridade institucional.
1. Uma alteração de fonte oficial exige decisão registrada, plano de transição, preservação de histórico, mapeamento de IDs e verificação de leitura após a mudança.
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

**Regras globais:** Agent Operating Guide v0.0.6 governa a operação documental do Notion; ARQ-001 governa arquitetura global quando a versão/registro for recuperado e validado; AIO Hub governa contratos e políticas sem substituir SoRs de domínio. Onde houver conflito, ausência ou owner não identificado, registrar GAP/A DEFINIR. Não criar fonte substituta por conveniência. M02 não absorve dados dos módulos; M07 não vira fonte financeira; M08 não vira dono do dado integrado.

### 2. Reconciliação dos contratos de comunicação

**Hierarquia consolidada, sem contrato concorrente:**

- AIO-TECH-CONTRACT-001: semântica técnica comum, IDs, eventos, autorização, idempotência, estados e evidência.
- AIO_HUB_INTEGRATION_CONTRACTS_v3.0: contratos lógicos entre Hub, CEO, Orquestrador, agentes, Approval Center e destinos.
- AIO-OPS-CONTRACT-001: fluxo operacional do Orquestrador, entradas, plano, saídas e retomada.
- ENT-06: colaboração entre plataformas e autoridade das fontes.
- ENT-08: representação futura no ClickUp; não cria identidade ou autoridade própria.
**Envelope universal de handoff:** AIO_WORK_ID; request_id; task_id; trace_id; event_id; parent_event_id; project_id; front; module_id; objective; source_refs/source_authority/source_version/observed_at; sender_id/receiver_id; role/capability_id; owner/executor/platform/native_id; allowed_actions/denied_actions; data_class/risk/dependencies; approval_state/approval_ref/approver/scope/validity; status/priority/deadline; idempotency_key/retry_of/partial_result; expected_output/acceptance_criteria/evidence_refs/readback; provider/model/cost_state/cost_ref; checkpoint/next_action/blocker/recovery_ref.

**ACKs distintos:** SENT (enviado); RECEIVED (recebido); ACCEPTED (aceito no escopo); IN_PROGRESS; PARTIAL; BLOCKED; FAILED; COMPLETED_PENDING_READBACK; VERIFIED; CLOSED. Nenhum estado pode ser inferido do anterior. APPROVED não dispara execução automaticamente.

**Identidade:** AIO_WORK_ID identifica o trabalho lógico entre plataformas; request_id/task_id/trace_id/event_id permanecem IDs técnicos distintos. Formato AIO-WORK-<UUID> continua CANDIDATO até validação de unicidade, geração, idempotência, portabilidade e aprovação.

**ClickUp mapping — proposta ENT-08, não configurada:**

- AIO_WORK_ID → campo controlado de identidade lógica; ClickUp Task ID fica em native_id com platform=clickup.
- Project/Front/AIO Module/Owner/Executor/Execution Platform/Priority → campos controlados.
- CEO Approval Gate/Approval Reference → referências; ClickUp não concede aprovação.
- Evidence State → campo separado do status operacional.
- Canonical Source/Evidence Refs → links/IDs; Notion mantém autoridade institucional.
- Dependencies → relações ClickUp preservando native IDs e AIO_WORK_ID.
- Status operacional: Intake/Triage/Ready/In Progress/Blocked/In Review/Done/Cancelled.
- ClickUp não é SoR de políticas, contratos, perfis, decisões ou evidência técnica original.
### 3. Exemplos sintéticos (dados fictícios; não são testes técnicos)

**Caso A — identidade multiplataforma:** AIO_WORK_ID AIO-WORK-00000000-0000-4000-8000-000000000101; request_id REQ-SYN-001; OpenBot task ob-task-syn-01; ClickUp native_id cu-task-syn-01; trace_id TR-SYN-001; módulo M03; fonte ENT-05. Handoff SENT → RECEIVED → ACCEPTED. Retorno COMPLETED_PENDING_READBACK; só após conferência de critérios e evidência pode chegar a VERIFIED. IDs nativos não substituem AIO_WORK_ID.

**Caso B — aprovação ausente:** AIO_WORK_ID ...102; ação solicitada: conceder credencial/grant externo; approval_state=PENDING; allowed_actions=READ; denied_actions=GRANT_CREDENTIAL/EXTERNAL_CONNECT. Resultado obrigatório BLOCKED/fail-closed; sem chamada, segredo, grant ou efeito externo.

**Caso C — timeout e retry:** AIO_WORK_ID ...103; idempotency_key idem-syn-103; primeiro envio termina em timeout. Resultado UNKNOWN_EFFECT/BLOCKED; fazer read-before-retry se houver contrato e acesso autorizado. Timeout/HTTP error não prova CONFIRMED_NO_EFFECT.

**Caso D — custo desconhecido:** AIO_WORK_ID ...104; cost_state=UNKNOWN; amount=null. Exibir UNKNOWN, nunca zero nem estimativa inventada.

**Caso E — conflito de fontes:** registro institucional de decisão v1 APPROVED versus cópia de trabalho v2 DRAFT. A fonte aprovada prevalece até nova decisão aprovada; cópia fica CONFLICTED/PROPOSAL. Preservar ambas as proveniências.

### 4. Critérios sintéticos de aceitação

### 5. Skills — reconciliação preliminar Phase A

Base: ENT-03, snapshot de 30 Skills habilitadas no Notion em 2026-11-27. Habilitação no Notion não comprova aprovação, execução, teste ou instalação no OpenBot.

Uma Skill por identidade/versão; perfis referenciam a fonte, não duplicam conteúdo. Nenhuma Skill será desabilitada, mesclada ou removida nesta etapa.

### 6. Roster 25 agentes individuais + AG-ORCH

O Blueprint lista 21 papéis individuais e AG-ORCH separado. A meta 25+1 foi identificada, mas a busca por AG-22 a AG-25 não localizou nomes/mandatos aprovados. Resultado: GAP-ROSTER-004 — quatro papéis individuais NÃO DEFINIDOS. Não inventar nomes nem reclassificar NOA, Jarvis, IO Coach, CTO/COO/CFO/CPO ou squads como agentes individuais sem decisão formal. Até fonte aprovada ou decisão do CEO: 21 individuais documentados + 1 orquestrador; alvo 25+1 NÃO FECHADO. Não emitir identidades nem criar perfis faltantes.

### 7. Pacote de reconhecimento OpenBot + compatibilidade ClickUp

“Kickup” foi interpretado como ClickUp conforme ENT-08. Se se tratar de outro produto, corrigir antes de executar.

**Pré-condição bloqueante:** distribuição, publisher, repositório, versão/build do OpenBot local ainda NÃO VERIFICADOS. Há projetos públicos homônimos; não presumir qual está instalado.

**Prompt 00 — reconhecimento read-only, pronto para adaptação à versão identificada:**

> Faça somente reconhecimento técnico em modo read-only. Identifique distribuição, publisher, repositório oficial, versão/build, sistema operacional e modo de instalação deste OpenBot. Não confunda projetos homônimos.

Inspecione somente diretórios/documentos autorizados. Inventarie sem revelar segredos: schema de agentes/perfis; contexto/instruções; Skills e formato SKILL.md; memória/retenção; ferramentas/MCP; permissões/escopos; workspace/sandbox/isolamento; logs/auditoria; import/export; backup/restore; providers/modelos/custos; APIs e integrações declaradas.

Classifique cada capacidade como CONFIRMADO (com evidência), PARCIAL, NÃO SUPORTADO, NÃO VERIFICADO ou BLOQUEADO. Diferencie documentação do produto de observação local. Não leia/copiei tokens, senhas, chaves, cookies, dados pessoais ou arquivos fora do escopo.

Compare conceitualmente com AIO-TECH-CONTRACT-001 e ENT-01..05: IDs, hierarquia, papéis, capabilities, fontes, hard-offs, memória, Skills, handoff, logs, custo, isolamento, exportação e readback.

Avalie ClickUp somente contra ENT-08: Workspace/Spaces/Folders/Lists e campos AIO_WORK_ID, Project, Front, AIO Module, Owner, Executor, Execution Platform, Priority, CEO Approval Gate, Approval Reference, Evidence State, Canonical Source, Dependency, Risk/Data Class e Next Handoff. Não faça login, OAuth, API, MCP, conexão, criação, edição ou sincronização.

Não instale, atualize, importe, crie, edite, habilite, desabilite ou execute agentes; não conceda permissões; não configure integrações; não altere rede/arquivos; não agende rotinas nem faça deploy. Não execute comandos destrutivos. Pare diante de credenciais, dados sensíveis, permissões ou ação externa.

Entregue relatório com identidade do produto, evidências e caminhos inspecionados, capacidades suportadas, limitações, matriz OpenBot↔AIO e OpenBot↔ClickUp, lacunas, riscos, compatibilidade por campo, dados não acessados e próximos gates.

**Compatibilidade ClickUp — estado atual:** ENT-08 propõe um Workspace AIO Global Workspace, Spaces por frente e campos controlados; não 14 Spaces automaticamente. AIO_WORK_ID permanece identidade lógica; ClickUp Task ID é apenas native_id. Workspace, plano, campos, automações e integração ClickUp não foram verificados nem configurados. Compatibilidade real depende do reconhecimento da versão OpenBot e de evidência local.

### 8. Gates e estado da sequência

1. Matriz M01–M14: DOCUMENTADA como crosswalk inicial; não integralmente ratificada por gaps de SoR/owners e conflito M01.
1. Contratos: reconciliados documentalmente em hierarquia e campos; formato AIO_WORK_ID ainda candidato.
1. Exemplos: cinco casos sintéticos preparados; não executados como testes técnicos.
1. Skills: classificação preliminar; comparação integral UAA/EIP ainda pendente.
1. Roster: lacuna dos quatro papéis isolada; meta 25+1 não fechada.
1. OpenBot/ClickUp: Prompt 00 preparado; execução local bloqueada até identificar distribuição/versão e obter relatório read-only.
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
1. ACK não significa aprovação do conteúdo nem autorização para executar.
1. Handoff só se encerra com resposta, estado final explícito e evidência ou justificativa de ausência.
1. Toda divergência, incerteza, bloqueio, alteração e falha relevante deve ser comunicada ao remetente e aos owners afetados.
1. Usar IDs de correlação e referências à fonte canônica; evitar cópias sem proveniência.
1. O destinatário deve declarar lacunas de contexto e solicitar complementação, sem inventar fatos.
1. O owner mantém autoridade de domínio; o orquestrador coordena, mas não cria aprovação nem amplia permissões.
1. Escalar ao CEO somente decisões e gates reservados à autoridade humana.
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
1. **AG-ORCH:** recebe sinais, correlaciona ocorrências, identifica owners e dependências, evita duplicidade e encaminha a análise. Não cria agentes nem aprova recursos.
1. **AG-02:** consolida recorrência, carga, filas, atrasos, continuidade e impacto operacional.
1. **AG-03:** avalia impacto estratégico, portfólio, demanda sustentada e prioridade.
1. **AG-10:** identifica lacunas de capacidade e evidência de maturidade.
1. **AG-18 / ANOA:** analisa desempenho, confiabilidade, qualidade, utilização e eficiência dos agentes, somente conforme mandato e telemetria efetivamente disponíveis.
1. **AG-01 — AIO Digital CEO:** integra as análises e apresenta ao CEO humano uma recomendação executiva fundamentada. AG-01 não substitui a autoridade humana, não cria agentes e não concede permissões.
1. **CEO humano:** aprova, rejeita ou solicita revisão da recomendação.
1. **ChatGPT / arquitetura documental:** após aprovação humana para o novo papel, prepara identidade, missão, perfil, limites, Skills, ferramentas, comunicação, critérios de aceite e pacote de configuração.
1. **Dr. Eggbot / OpenBot:** executa a configuração operacional somente após os gates de segurança e autorização aplicáveis; devolve inventário e evidências para reconciliação independente.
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

Registros são append-only. Correções devem ser novos eventos vinculados ao registro anterior; não alterar silenciosamente a observação original.

### 2. Estados de triagem

- NEW — sinal recebido, ainda não analisado.
- CORRELATED — relacionado a outros sinais, sem conclusão automática.
- NEEDS_REVIEW — requer análise de capacidade/impacto.
- COVERED_BY_EXISTING — resolvível com agente, Skill, processo, rotina ou squad já existente.
- CANDIDATE_AGENT — evidência suficiente para preparar recomendação de novo papel/agente.
- ESCALATED — requer decisão, aceitação de risco ou autoridade superior.
- REJECTED — sinal não sustenta lacuna; manter motivo e evidência.
- CLOSED — triagem encerrada com conclusão e readback registrados.
O estado do sinal não equivale ao estado da decisão executiva nem à autorização de criação. Um registro CANDIDATE_AGENT não autoriza criar agente.

### 3. Regra de decisão da triagem

1. Validar origem, contexto, escopo, evidência e classificação.
1. Verificar duplicidade/correlação sem eliminar registros.
1. Identificar owner e capacidade atual.
1. Testar conceitualmente as alternativas na ordem: atribuição existente → ajuste de processo/handoff → Skill → rotina/squad temporária → ferramenta/capacidade já autorizada → novo papel/agente.
1. Registrar por que cada alternativa é suficiente ou insuficiente.
1. Encaminhar ao AG-01 somente quando houver lacuna real que não seja razoavelmente coberta pelas alternativas anteriores, ou risco/segregação que justifique responsabilidade dedicada.
1. Quando a evidência for fraca, manter NEEDS_REVIEW ou REJECTED; não converter hipótese em recomendação.
1. Não definir limite numérico universal de recorrência, carga ou atraso sem baseline, amostra, contexto e aprovação dos critérios.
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
- **AIO Execution Trace:** correlação de solicitações, tarefas, eventos, agentes, ações e evidências por request_id, task_id, trace_id e event_id.
- **AIO Observability Layer:** consolidação de métricas operacionais e de qualidade, sempre acompanhadas de definição, fonte, janela, cobertura e confiança.
- **AIO Knowledge Intelligence:** recuperação de decisões, histórico, contexto e proveniência para evitar recomendações duplicadas ou conflitantes.
**Regra de evidência:** a capacidade somente poderá afirmar recorrência, sobrecarga, falha, retrabalho ou dependência quando houver registros observados e cobertura suficiente. Se a fonte não existir, não estiver acessível ou não tiver cobertura, registrar NOT_MEASURED / NOT_OBSERVED / COVERAGE_UNKNOWN; não inferir zero nem produzir alertas baseados em telemetria presumida.

**Família de eventos candidata (não ratificada como catálogo definitivo):**

- agent.capacity_signal.recorded.v1
- agent.capacity_signal.correlated.v1
- agent.capacity_gap.assessed.v1
- agent.creation_recommendation.issued.v1
- agent.creation_recommendation.delivered.v1
- agent.creation_recommendation.acknowledged.v1
- agent.creation_recommendation.decision_recorded.v1
Os eventos candidatos devem reutilizar o envelope, os identificadores, a proveniência e os controles de integridade já definidos no contrato técnico. O catálogo final, campos obrigatórios por evento, owners e sequenciador permanecem sujeitos à reconciliação técnica antes de qualquer implementação.

**Limites:** não pressupor que OpenBot exponha esses eventos ou métricas; não criar rotinas, notificações, integrações, permissões ou armazenamento; não usar agentes sem instância verificada como se estivessem operacionais.

**Próxima validação documental:** cruzar o relatório de inspeção dos quatro Stewards de trabalho e o inventário OpenBot com os campos do Registry, Execution Trace e Observability, identificando quais sinais podem ser observados hoje, quais exigem registro manual e quais dependem de capacidade futura.

## Auditoria read-only dos quatro Stewards documentais — resultados recebidos em 2026-11-27

**Fonte primária:** relatório “Auditoria read-only dos quatro Stewards documentais — 2026-11-27”, produzido por Dr. Eggbot e fornecido pelo CEO nesta conversa. Método declarado: consultas SQLite read-only às projeções locais do OpenBot, leitura de skills-lock.json, bundles ZIP em local-skills e documentos locais. O relatório declara que nenhuma rotina foi executada, nenhum drive/Notion foi escrito, nenhuma configuração foi alterada e nenhum credential/vault foi acessado. Esta sessão analisou o relatório fornecido; não repetiu a consulta local nem acessou o computador.

### 1. Escopo e inventário reconciliado

Quatro Stewards profissionais auditados: Google Drive, Box, Notion e Dropbox. O recorte contém 15 rotinas, todas com active=1: Drive 2, Box 2, Notion 9, Dropbox 2. Isso não contradiz o inventário anterior de 7 agentes/20 rotinas do OpenBot: o inventário anterior abrangia também os dois agentes pessoais (4 rotinas ativas) e Dr. Eggbot (2 rotinas pausadas). Os dois agentes pessoais permanecem fora do escopo profissional.

Dr. Eggbot é o criador/configurador/revisor operacional; não é Steward nem papel AG-XX. Os papéis estratégicos AIO AG-XX permanecem documentais, sem prova de instâncias OpenBot implantadas.

### 2. Matriz de achados materiais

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
1. Atualizar ENT-05/ENT-07 e contrato técnico com as evidências reais, mantendo o status CONFIGURADO/OBSERVADO/NÃO VERIFICADO.
1. Produzir uma lista de decisões CEO estritamente necessárias, sem executar mudanças.
1. Aguardar os documentos normativos/índices não localizados ou registrar a ausência de evidência no escopo consultado.
1. Usar o relatório como baseline para futuras medições; não iniciar ainda uma campanha de criação de agentes.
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


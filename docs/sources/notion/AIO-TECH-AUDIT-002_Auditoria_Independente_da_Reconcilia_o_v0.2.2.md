# AIO-TECH-AUDIT-002 — Auditoria Independente da Reconciliação v0.2.2

**ID:** AIO-TECH-AUDIT-002
**Objeto auditado:** AIO-TECH-CONTRACT-001 — Reconciliação v0.2.2-draft
**Data:** 2026-10-30
**Estado:** AUDITORIA DOCUMENTAL INDEPENDENTE — CONCLUÍDA NESTA RODADA
**Método:** leitura cruzada do rascunho v0.2.2-draft, AIO-TECH-CONTRACT-001 v0.1, AIO-OPS-CONTRACT-001 v0.1 e AIO-IEE-P0-PACK-001 v0.1.
**Limite:** análise estática documental; sem execução de código, validador JSON Schema, runtime, integração ou teste de segurança.

## 1. Parecer executivo

**Resultado: NÃO APTO PARA RATIFICAÇÃO OU CONGELAMENTO DE SCHEMA NESTA RODADA.**

A v0.2.2-draft melhora materialmente a v0.2.1-draft: trata explicitamente F-01 a F-10, separa dimensões de autorização e propõe estruturas para payload, ApprovalRef, Reference e EvidenceRef. Contudo, a reconciliação ainda deixa lacunas de compatibilidade com o contrato P0 e com os campos legados OPS/TECH. Algumas regras propostas também não estão suficientemente fechadas para serem traduzidas sem ambiguidade para um schema normativo.

A v0.2.2-draft permanece preservada e não foi editada. Este parecer é um artefato separado de auditoria, não substitui o contrato nem ratifica decisões técnicas.

## 2. Achados

### AUD-01 — Sequência obrigatória no P0 versus sequência condicional na v0.2.2

**Severidade: BLOQUEADOR**

- O P0 define sequence como campo obrigatório para eventos de execução e monotônico dentro do trace.
- OPS também inclui sequence entre os campos mínimos.
- TECH v0.1 define sequence como inteiro e monotônico dentro do trace.
- v0.2.2 transforma trace_sequence em condicional à garantia do runtime e permite omiti-lo se essa garantia não existir.
**Risco:** o contrato novo deixa de satisfazer o requisito anterior sem uma decisão formal de alteração/retirada, e não define como eventos P0 serão ordenados quando sequence não existir.

**Correção necessária:** CTO e Orquestrador devem escolher explicitamente: (a) manter sequence/trace_sequence obrigatório e definir autoridade de atribuição e garantia; ou (b) aprovar mudança formal do requisito P0, definir alternativa de ordenação e atualizar matriz de compatibilidade e testes. Não declarar monotonicidade sem evidência de runtime.

### AUD-02 — project_id condicional versus obrigatório no contrato P0

**Severidade: BLOQUEADOR**

- P0 lista project_id como obrigatório para eventos de execução.
- OPS também o inclui nos campos mínimos.
- TECH v0.1 lista project_id como campo do envelope.
- v0.2.2 exige project_id somente quando scope_type=PROJECT e prevê ausência para GLOBAL.
**Risco:** evento GLOBAL válido segundo v0.2.2 pode ser inválido para consumidores P0/OPS/TECH. Não há regra de versionamento ou transição para consumidores legados.

**Correção necessária:** ratificar se GLOBAL pode existir no envelope compartilhado; se sim, formalizar mudança do requisito de project_id, definir representação de escopo global compatível com isolamento e especificar versão/compatibilidade do consumidor. Até então, não considerar esse ponto fechado.

### AUD-03 — Migração dos campos legados action/resource/scope e status

**Severidade: BLOQUEADOR**

- OPS/P0 usam action, resource e scope com formas string/objeto e exemplos como local_only.
- v0.2.2 exige objetos tipados para action/resource/scope e introduz scope_type.
- P0 e fixtures usam status genérico com valores como verified e blocked.
- v0.2.2 separa action_status e task_status, mas não fecha um mapeamento completo de cada valor legado de status e evento para as duas dimensões.
**Risco:** consumidores e produtores podem interpretar o mesmo registro de maneira diferente; não há migração determinística nem garantia de que status=verified não seja interpretado como estado de tarefa/ação.

**Correção necessária:** criar tabela exaustiva de mapeamento legado→novo, com exemplos válidos/inválidos, regras de rejeição/quarentena e versão de compatibilidade. Definir claramente que “verified” é estado de verificação/evidência, não necessariamente action_status ou task_status.

### AUD-04 — Idempotência sem escopo e semântica operacional completos

**Severidade: ALTO**

- P0 exige que repetição da mesma idempotency_key não produza segundo efeito e que a chave seja validada no ponto de escrita.
- v0.2.2 declara a chave condicional para operações com risco de repetição, mas não define escopo de unicidade, retenção, vinculação a ator/ação/recurso/payload, concorrência, resposta a chave reutilizada com payload diferente ou comportamento após timeout.
**Risco:** deduplicação insuficiente ou bloqueio indevido de operações legítimas; efeitos duplicados sob concorrência ou retries tardios.

**Correção necessária:** definir namespace e chave composta, janela de retenção, persistência/atomicidade, resultado de replay, conflito quando mesma chave vier com conteúdo/escopo divergente, e política de timeout/retry. Incluir casos de teste concorrentes e de replay.

### AUD-05 — Duplicidade e precedência de classificação do payload

**Severidade: ALTO**

- O envelope v0.2.2 possui classification.
- payload também possui payload.classification.
- Reference/EvidenceRef têm classification própria.
- Não há regra explícita de precedência, herança, restrição ou conflito entre essas classificações.
- payload.data e payload.reference_only não têm regra de exclusividade nem especificação de quando usar conteúdo embutido versus referência externa.
**Risco:** classificação divergente pode permitir exposição indevida; dados podem ser duplicados entre envelope e referência; consumidores podem tratar reference_only=true com data presente de formas diferentes.

**Correção necessária:** definir regra de classificação efetiva (por exemplo, o nível mais restritivo prevalece), política de herança e comportamento em divergência; definir invariantes entre data/reference_only/locators e limites máximos antes do schema.

### AUD-06 — ApprovalRef não fecha a ligação entre decisão, autoridade e evento

**Severidade: ALTO**

- v0.2.2 propõe approval_ref e approval_status, e inclui approval_status também dentro do objeto ApprovalRef.
- approval_ref é descrito como opcional/condicional, mas a obrigatoriedade do status depende de política/ciclo de aprovação.
- Não está fechado se múltiplas aprovações podem compor uma única ação, como são combinadas (AND/OR), como revogações são propagadas, ou como approver_ref é validado contra a autoridade vigente.
- O mapeamento de approval_id legado para ApprovalRef não especifica readback/validação do registro de origem.
**Risco:** evento pode conter status e referência inconsistentes, aprovação duplicada/ambígua ou referência a aprovador não autorizado.

**Correção necessária:** decidir cardinalidade e modelo de composição; definir fonte autoritativa do approval record, validação de identidade/papel, propagação de revogação, regra temporal e consistência entre approval_status do envelope e ApprovalRef.

### AUD-07 — Máquina de estados permite fechamento ambíguo

**Severidade: ALTO**

- OPS e TECH exigem CLOSED somente após critério de aceite, evidência e readback.
- v0.2.2 permite uma linha de transição administrativa para CLOSED a partir de SUCCEEDED/PARTIAL/FAILED/BLOCKED, mas não define se PARTIAL, FAILED ou BLOCKED satisfazem critério de aceite.
- BLOCKED não pode ser fechado como sucesso, mas a proposta admite fechamento administrativo sem especificar estado terminal/resultado de encerramento.
- Não há regras completas para CANCELLED, UNKNOWN, timeout, reabertura e retomada.
**Risco:** tarefas incompletas ou bloqueadas podem parecer concluídas; relatórios podem misturar conclusão operacional com encerramento administrativo.

**Correção necessária:** separar conclusão de execução de fechamento administrativo; definir close_reason, acceptance_status, terminal outcome, retomada/reabertura e condições específicas por estado. Preservar a regra de que PARTIAL/FAILED/BLOCKED não viram SUCCEEDED por fechamento.

### AUD-08 — Catálogo de event_type e enumeração incompatível/incompleta

**Severidade: ALTO**

- OPS e P0 possuem catálogos parcialmente diferentes: P0 inclui CAPABILITY_CHECKED; OPS inclui APPROVAL_EXPIRED e APPROVAL_REVOKED.
- v0.2.2 propõe event_type namespaced enum/string, sem namespace obrigatório, catálogo versionado, regra de depreciação ou tratamento de eventos desconhecidos.
- Valores históricos e exemplos usam diferentes convenções de maiúsculas/minúsculas.
**Risco:** eventos semanticamente iguais podem ser classificados de forma distinta; consumidores podem aceitar ou rejeitar eventos sem regra de compatibilidade.

**Correção necessária:** publicar catálogo versionado com namespace, casing canônico, definição, produtor autorizado, payload mínimo, transições associadas, compatibilidade e política para eventos desconhecidos.

### AUD-09 — Reference/EvidenceRef sem resolução e verificação operacional suficientes

**Severidade: MÉDIO/ALTO**

- v0.2.2 diferencia Reference, EvidenceRef e ApprovalRef, mas locator é genérico e access_policy_ref não aponta para um contrato de resolução verificável.
- Não define estados de referência inacessível, removida, expirada, alterada ou sem permissão.
- authority_status e freshness são citados, mas sem catálogo fechado e sem semântica de validade por tipo de evidência.
**Risco:** referência sintaticamente presente pode ser tratada como evidência disponível/atual, mesmo sem leitura autorizada ou readback.

**Correção necessária:** definir resolução tipada por ref_type, estados de disponibilidade e acesso, verificação de versão/hash, freshness por tipo, e distinção entre referência registrada, acessível, lida e validada.

### AUD-10 — Compatibilidade de casing, tipos e versões não especificada

**Severidade: MÉDIO**

- P0 usa exemplos com permission_decision em minúsculas (allow/deny), status em minúsculas e actor_type em minúsculas.
- OPS/TECH usam nomes de eventos em maiúsculas e campos conceituais mais genéricos.
- v0.2.2 usa enums em maiúsculas e timestamps RFC 3339 UTC, mas não define normalização nem versão major/minor de envelope, política de aliases ou janela de compatibilidade.
**Risco:** validadores e consumidores podem rejeitar fixtures históricas ou normalizar dados de forma inconsistente.

**Correção necessária:** definir casing canônico, aceitar/rejeitar aliases explicitamente, normalização apenas na camada de migração, versionamento semântico e política de compatibilidade.

## 3. Pontos positivos confirmados

- Separação conceitual entre permission_decision, approval_status, action_status, task_status, event_type e severity.
- Distinção entre request_id, task_id, trace_id, correlation_id e event_id.
- Preservação de eventos históricos por eventos compensatórios.
- Regra fail-closed para ações protegidas.
- Reconhecimento de que evento registrado não prova efeito externo.
- Estruturas iniciais separadas para Reference, EvidenceRef e ApprovalRef.
- Reconhecimento explícito de que testes P0 documentais não equivalem a schema validado, integração ou runtime.
## 4. Disposição recomendada

1. Manter v0.2.2-draft preservada como versão auditada.
1. Não gerar JSON Schema normativo, não congelar enums e não declarar F-01..F-10 encerrados.
1. Preparar próxima revisão documental como v0.2.3-draft, corrigindo AUD-01..AUD-10 e mantendo histórico.
1. Fazer revisão cruzada com OPS, P0 e TECH legado após as correções.
1. Submeter decisões de arquitetura ao CTO formalmente nomeado; pontos de identidade/segurança/privacidade aos respectivos owners.
1. Só após ratificação formal e critérios de aceite, congelar catálogo e gerar JSON Schema; validação local e testes continuam etapas separadas.
## 5. Registro de execução e integridade

**Conclusão:** AUDIT_DOCUMENT_REVIEW_COMPLETE / NOT_READY_FOR_RATIFICATION / V0_2_3_DRAFT_RECOMMENDED / SOURCE_DOCUMENTS_PRESERVED.

## 6. Fontes examinadas

- AIO-TECH-CONTRACT-001 — Reconciliação v0.2.2-draft
- AIO-TECH-CONTRACT-001 — Contratos Compartilhados e Especificações Técnicas v0.1
- AIO-OPS-CONTRACT-001 — Contratos Operacionais Integrados v0.1 (Rascunho)
- AIO-IEE-P0-PACK-001 — Contratos, Evidence Graph e Deduplicação v0.1
- Untitled
**Nota:** este parecer é documental e não representa aprovação formal do CTO, revisão jurídica, threat model ou certificação de segurança.


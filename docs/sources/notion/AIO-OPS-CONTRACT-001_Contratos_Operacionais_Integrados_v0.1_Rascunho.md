# AIO-OPS-CONTRACT-001 — Contratos Operacionais Integrados v0.1 (Rascunho)

**Estado:** RASCUNHO OPERACIONAL v0.1 — derivado de especificações arquiteturais já aprovadas. Não constitui autorização para runtime, integração, persistência, escrita em fontes oficiais ou execução autônoma.

## 1. Objetivo e limites

Consolidar em um único contrato operacional os limites de autoridade, permissões, rastreabilidade, métricas de agentes, interfaces entre módulos e proveniência do Segundo Cérebro. O documento é subordinado à ARQ-001 e não cria novo orquestrador, base concorrente, dashboard ou aplicação independente.

## 2. Orquestrador Central — contrato operacional

**Autoridade:** coordena tarefas e agentes. Não é Jarvis, não substitui o CEO e não aprova decisões reservadas.

**Entrada mínima:** request_id, solicitante, objetivo, projeto, contexto e fontes, restrições, prazo (se informado), risco, autorização disponível e resultado esperado.

**Plano de execução:** task_id, decomposição, responsável/agente, prioridade, dependências, permissões exigidas, riscos, critério de aceite, plano de falha/retomada e evidências esperadas.

**Saída obrigatória:** estado (proposto, aguardando autorização, em execução, parcial, bloqueado, falhou, concluído), resultado, evidências, limitações, readback e próxima ação.

**Regras:** consultar decisões/fontes antes de duplicar; preservar IDs de origem; executar somente dentro de escopo e permissão; bloquear quando contexto, fonte ou permissão forem insuficientes; não fechar como concluído sem aceite e readback.

## 3. Matriz proposta de permissões e autonomia

**Padrão fail-closed:** ausência de identidade, permissão, aprovação, evidência, limite ou confirmação de ferramenta bloqueia a ação. Nenhum agente pode elevar a própria permissão. Aprovação de documento não libera a ação operacional correspondente.

## 4. Execution Trace — contrato mínimo de eventos

Formato técnico proposto: JSONL append-only, com visualização derivada em relatório/HTML e índice consultável dentro do AIO Hub. O formato de visualização não é fonte de verdade concorrente.

Campos mínimos por evento:

- event_id, trace_id, task_id, project_id, parent_event_id
- occurred_at_utc, received_at_utc, sequence
- event_type, actor_type, actor_id, role, agent_id
- action, resource, scope, permission_decision, policy_version
- input_refs, output_refs, source_system, source_record_id
- approval_ref, evidence_refs, idempotency_key
- status, error_code, retry_of, partial_result
- integrity_hash, previous_event_hash (quando houver armazenamento encadeado)
**Eventos mínimos:** REQUEST_RECEIVED, CONTEXT_RETRIEVED, PLAN_CREATED, PERMISSION_CHECKED, APPROVAL_REQUESTED, APPROVAL_GRANTED/REJECTED/EXPIRED/REVOKED, TASK_ASSIGNED, ACTION_STARTED, ACTION_SUCCEEDED/FAILED/PARTIAL, READBACK_COMPLETED, BLOCKED, ESCALATED, TASK_CLOSED.

**Segurança:** não registrar senhas, tokens, chaves ou dados pessoais desnecessários. Aplicar minimização, redação, acesso por papel, retenção aprovada, backups e monitoramento de integridade. Hash encadeado não substitui controle de acesso nem armazenamento imutável.

## 5. IO Coach Intelligent — métricas e unidade de análise

Unidade primária: agente × tarefa × projeto × período × provedor/modelo.

**Custos observados:** tokens/unidades, chamadas, preço de tabela aplicável, custo faturado quando disponível, moeda, câmbio, armazenamento, compute e custo humano atribuível. Separar observado, estimado e imputado.

**Desempenho:** latência, throughput, taxa de sucesso, falhas, retries, custo por tarefa aceita, frescor e cobertura dos dados.

**Qualidade:** taxa de aceite, retrabalho, correções, defeitos, aderência a critérios, precisão avaliada e confiança da evidência.

**Valor:** resultado produzido, tempo poupado medido, custo evitado demonstrável, receita/margem atribuível quando houver método confiável. Separar valor medido, atribuído e proxy; não monetizar proxies sem método aprovado.

**Relatórios:** custo total e unitário; custo por resultado aceito; qualidade/retrabalho; saúde/indisponibilidade; valor medido versus estimado; cobertura e lacunas; tendência e explicação. Sem fonte confiável, mostrar “não medido”, nunca zero.

## 6. Contratos de interface entre módulos

## 7. Segundo Cérebro — proveniência e hierarquia de fontes

Cada objeto de conhecimento deve conservar: knowledge_id, source_system, source_record_id, source_url, source_owner, version/hash quando disponível, observed_at, last_verified_at, status de autoridade, sensitivity, relações, resumo, evidência e confidence.

Hierarquia: decisão formal aprovada > fonte oficial do projeto > especificação aprovada > registro operacional verificado > relatório de auditoria > hipótese/sugestão. Conflitos são preservados com origem e timestamp; não sobrescrever silenciosamente. Memória recuperada não é autorização nem substitui a fonte oficial.

## 8. Testes de aceitação obrigatórios

1. Contexto ausente bloqueia e pede esclarecimento.
1. Permissão ausente bloqueia sem tentar ação.
1. Aprovação expirada/revogada não libera execução.
1. Alteração material após aprovação invalida a autorização anterior.
1. Repetição da mesma solicitação respeita idempotência e não duplica efeitos.
1. Falha de ferramenta produz estado falhou/parcial, nunca sucesso.
1. Resultado parcial não encerra a tarefa.
1. Readback divergente bloqueia fechamento.
1. Evento de auditoria preserva ator, timestamp, política, decisão e referências.
1. IO Coach diferencia custo medido/estimado e valor medido/proxy.
1. Segundo Cérebro retorna fonte, versão/frescor e autoridade; memória conflitante não prevalece sobre fonte oficial.
1. Jarvis não cria uma segunda orquestração nem executa decisão reservada ao CEO.
## 9. Dependências e sequência recomendada

A. Aprovar este contrato operacional v0.1 como referência técnica.
B. Definir owners, fontes de telemetria, retenção, sensibilidade e políticas de identidade.
C. Fazer threat modeling e especificação de segurança.
D. Implementar primeiro um piloto de leitura somente após autorização separada, com dados não sensíveis e readback.
E. Testar eventos, métricas, proveniência e fail-closed.
F. Somente então propor escrita controlada ou execução autônoma, com autorização específica.

## 10. Estado de governança

- Arquitetura e contratos funcionais de Orquestrador/IO Coach: APROVADOS como referência documental em ARQ-001.
- Este documento operacional integrado: RASCUNHO para revisão.
- Matriz de permissões: proposta; não é RBAC/ABAC implementado.
- Execution Trace: esquema proposto; nenhum pipeline/log persistente implantado.
- IO Coach: métricas propostas; telemetria/runtime não comprovados.
- Interfaces: contratos documentais; nenhuma integração ativa declarada.
- Segundo Cérebro: hierarquia de proveniência proposta; ingestão/sincronização não comprovadas.
- Deploy, gastos, migração, alteração de permissões, integração e efeitos externos: NÃO AUTORIZADOS por este documento.
**Critério de encerramento:** nenhum componente será chamado implementado, testado ou verificado sem artefato, execução reproduzível e readback correspondentes.

## Adendo de precedência — Orquestrador Central como papel lógico, não motor/autoridade de dispatch — 2026-11-23

Este contrato v0.1 permanece **RASCUNHO OPERACIONAL**, não aprovado como contrato técnico e sem implementação. As expressões “Orquestrador Central” e “AIO Hub → Orquestrador” descrevem uma relação lógica de coordenação/handoff, não comprovam uma instância ou runtime específico.

Leitura vigente:

- **AIO Hub:** capacidade transversal institucional de inteligência organizacional, comando, controle e coordenação; não é o motor operacional nem precisa despachar todas as Runs.
- **M01:** Catálogo Funcional e Coordenação de Módulos por mandato ratificado; não é o Orquestrador Central nem scheduler/dispatcher.
- **Orquestrador Central:** papel/capacidade lógica de planejamento e coordenação institucional; não cria autoridade operacional concorrente nem substitui o motor especializado.
- **Motor operacional:** executa scheduling/dispatch e lifecycle operacional delegado por Run, sob contratos AIO e limites aprovados; exatamente uma autoridade efetiva por Run.
- **Hub Platform Runtime:** fronteira lógica técnica de contexto, policy/enforcement, execução e traces; instância/SoRs ainda UNKNOWN.
- **Portal:** apresentação/navegação; Hub Console: administração técnica; ambos distintos de AIO Hub.
As interfaces e testes propostos neste contrato continuam documentais. Nenhum evento, trace, JSONL, permission matrix, telemetry, integração ou runtime está declarado implementado. O contrato não autoriza criação de agente, concessão de grant, configuração, teste, escrita em fonte oficial, integração ou ação externa.

**Fontes:** ARQ-001 — Arquitetura Consolidada do AIO Digital Office — v1.0; AIO_HUB_INTEGRATION_CONTRACTS_v3.0; AIO-IF-RECON-001 — Global Interface Contract Reconciliation — v0.1 Draft.

**Estados:** DOCUMENTED — adendo de precedência; VERIFIED — readback pendente; IMPLEMENTED — somente documentação; TESTED — não executado; SYNCED — não realizado.


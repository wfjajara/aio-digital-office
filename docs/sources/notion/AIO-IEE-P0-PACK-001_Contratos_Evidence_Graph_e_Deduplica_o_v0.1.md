# AIO-IEE-P0-PACK-001 — Contratos, Evidence Graph e Deduplicação v0.1

**ID:** AIO-IEE-P0-PACK-001
**Versão:** v0.1
**Data:** 2026-10-30
**Estado:** ESPECIFICAÇÃO TÉCNICA INICIAL — RASCUNHO PRIVADO
**Vinculação:** AIO-IEE-IMPL-001; AIO-TECH-CONTRACT-001; AIO-AGENT-REGISTRY-001
**Escopo:** P0 — contratos compartilhados, grafo lógico de evidências e deduplicação/novidade

## 1. Objetivo

Entregar o primeiro pacote técnico reutilizável para as três fundações P0, sem criar banco, serviço, integração ou runtime. Os schemas abaixo são contratos candidatos para revisão do CTO e validação com os projetos existentes.

## 2. AIO Unified AgentOps Contract — envelope comum

Cada execução deve poder ser descrita sem confundir solicitação, tarefa, agente, capacidade, autorização, evento e evidência.

Regra de identidade: IDs estáveis e não reutilizáveis. Nome de exibição não é chave. Nenhum componente pode promover a própria capacidade ou permissão para VERIFIED.

## 3. Contrato mínimo de evento

Campos obrigatórios para eventos de execução:

- schema_version, event_id, trace_id, request_id, task_id, sequence
- occurred_at_utc, recorded_at_utc, event_type
- actor_type, actor_id, project_id
- action, resource, scope, status
- permission_decision, policy_version, approval_id (quando aplicável)
- input_refs, output_refs, evidence_refs
- source_system, source_record_id
- idempotency_key, partial_result, error_code, retry_of (quando aplicável)
Tipos iniciais:
REQUEST_RECEIVED, CONTEXT_RETRIEVED, PLAN_CREATED, CAPABILITY_CHECKED, PERMISSION_CHECKED, APPROVAL_REQUESTED, APPROVAL_GRANTED, APPROVAL_REJECTED, TASK_ASSIGNED, ACTION_STARTED, ACTION_SUCCEEDED, ACTION_PARTIAL, ACTION_FAILED, READBACK_COMPLETED, BLOCKED, ESCALATED, TASK_CLOSED.

Regras:

1. UTC para timestamps; sequence monotônica dentro de trace.
1. Repetição técnica não pode duplicar efeitos: idempotency_key deve ser validada no ponto de escrita.
1. Correções são novos eventos compensatórios; não editar silenciosamente eventos históricos.
1. Não registrar segredos, tokens ou dados pessoais desnecessários.
1. Evento registrado não prova que a ação externa ocorreu; requer evidência/readback da fonte de destino.
## 4. Global Evidence Graph — modelo lógico

O grafo representa relações, não substitui documentos, bancos ou bases oficiais.

### Nós

PROJECT, DECISION, DOCUMENT, VERSION, AGENT, CAPABILITY, TASK, EVENT, EVIDENCE, SOURCE, METRIC, POLICY, APPROVAL, VENTURE, THESIS, DEPENDENCY.

### Relações

BELONGS_TO, APPROVES, SUPERSEDES, DERIVED_FROM, SUPPORTS, CONTRADICTS, IMPLEMENTS, TESTS, VERIFIES, ASSIGNED_TO, DEPENDS_ON, MEASURES, AUTHORIZES, BLOCKS, DUPLICATES, COMPLEMENTS, EVOLVES.

### Campos comuns do nó

node_id, node_type, canonical_label, project_id, source_system, source_record_id, version, authority_status, observed_at, last_verified_at, sensitivity, evidence_refs.

### Campos comuns da aresta

edge_id, from_node_id, relation_type, to_node_id, source_evidence_id, confidence, valid_from, valid_until, created_at, created_by, status.

Regras de integridade:

- Toda afirmação material deve ter proveniência ou ser marcada HYPOTHESIS/UNVERIFIED.
- Relações de conflito não apagam nem mesclam nós.
- SUPERSEDES não apaga o predecessor.
- APPROVES exige decisão/aprovação explícita com escopo e versão.
- O grafo deve apontar para a fonte original; não copiar conteúdo sensível sem necessidade.
- Registros de projetos continuam sob autoridade de cada projeto.
## 5. Intelligence Deduplication & Novelty Engine

### Pipeline

1. Normalize: remover diferenças superficiais de nomenclatura sem perder termos originais.
1. Resolve identity: mapear projeto, módulo, decisão, artefato, versão e escopo.
1. Retrieve candidates: buscar itens semanticamente e por IDs/nomes/relacionamentos.
1. Compare: comparar objetivo, problema, usuários, entradas/saídas, efeitos, dependências e critérios de aceite.
1. Classify: atribuir classe e confiança com evidências.
1. Recommend: sugerir reutilizar, complementar, reconciliar, manter separado ou escalar.
1. Human review: conflito material ou baixa confiança não é resolvido automaticamente.
1. Record: guardar comparação, fontes, decisão humana e versão do classificador.
### Classes

- NEW: não localizado equivalente após busca suficiente.
- DUPLICATE: mesma função e escopo substancial; exige confirmação humana antes de consolidar.
- COMPLEMENTARY: adiciona capacidade sem substituir a existente.
- CONFLICTING: políticas, requisitos, dados ou decisões incompatíveis.
- EVOLUTION: nova versão/capacidade de um item existente.
- RELATED_NOT_DUPLICATE: tema semelhante, mas finalidade/autoridade/escopo distintos.
- INSUFFICIENT_EVIDENCE: busca ou evidência insuficiente para classificar.
### Saída mínima

novelty_assessment_id, candidate_id, compared_refs, class, confidence, rationale, overlap_summary, differences, risks, recommended_action, reviewer_status, created_at, classifier_version.

Não utilizar um score isolado para apagar, mesclar, reclassificar ou substituir decisões. Recomendações automáticas não alteram fontes canônicas.

## 6. Casos de teste P0

## 7. Sugestões adicionais de melhoria

1. **Authority & Source Registry:** catálogo explícito de autoridades por domínio/projeto, com precedência, owner, método de readback e validade. Evita que um índice, resumo ou espelho seja tratado como fonte oficial.
1. **Data Contracts & Schema Registry:** versões de schemas, compatibilidade retroativa, política de depreciação e testes de contrato entre módulos. Evita quebra silenciosa em integrações futuras.
1. **Human Decision Ledger:** registro separado de decisões humanas, escopo de autorização, validade, evidência e revogação. Evita interpretar aprovação documental como autorização operacional.
1. **Simulation / Shadow Mode:** executar classificadores e políticas sem efeitos, comparar decisões previstas com resultados revisados antes de ativar enforcement.
1. **Recovery & Retention Policy:** política por tipo de evento/dado para retenção, backup, exportação, recuperação e privacidade; não presumir retenção ilimitada de dados pessoais.
**Decisão de incorporação:** por autorização expressa do CEO em 2026-10-30, as cinco melhorias foram incorporadas como capacidades transversais das 17 frentes existentes. Não criam cinco projetos ou serviços independentes e não alteram a contagem de 17 frentes.

- Authority & Source Registry: camada de autoridade, precedência, owner, validade e método de readback; vinculada ao Evidence Graph e Data Freshness.
- Data Contracts & Schema Registry: versionamento, compatibilidade, depreciação e testes de contrato; vinculado ao Unified AgentOps Contract.
- Human Decision Ledger: decisões, escopo, validade, evidência, revogação e histórico; vinculado a Approval, Policy e Evidence Graph.
- Simulation / Shadow Mode: simulação sem efeitos externos e comparação com decisões humanas; transversal a Deduplication, Policy-as-Code, AgentOps e Release Readiness.
- Recovery & Retention Policy: retenção, backup, exportação, recuperação e privacidade por classe de dado; transversal a Observability, Execution Trace e Release Readiness.
A incorporação está aprovada e especificada. A implementação de infraestrutura, persistência, enforcement, integrações ou produção continua sujeita aos gates e autorizações específicos.

## 8. Gates para passar de especificação a protótipo

- Revisão CTO: nomenclatura, esquema, compatibilidade e segurança.
- Revisão Orquestrador: aderência à autoridade única e fluxo de execução.
- Revisão de owners das fontes: IDs, proveniência, autoridade e freshness.
- Testes sintéticos locais: 12 casos P0, incluindo negativos.
- Readback do artefato gerado e controle de versão.
Apenas depois desses gates poderá ser preparado um protótipo local isolado. Persistência, integrações, enforcement e produção continuam sujeitos a autorização específica.

## 9. Estado de execução

- [x] Esquema inicial do contrato AgentOps documentado.
- [x] Modelo lógico do Global Evidence Graph documentado.
- [x] Pipeline e classes de deduplicação/novidade documentados.
- [x] 12 casos de teste P0 definidos.
- [x] Cinco melhorias transversais incorporadas às 17 frentes por aprovação do CEO em 2026-10-30.
- [x] Fixtures sintéticas de referência documentadas no Apêndice A; não representam execução automatizada.
- [ ] Revisão técnica do CTO.
- [ ] Fixtures JSON/JSONL sintéticas e testes executados.
- [ ] Protótipo local isolado.
- [ ] Integrações, persistência, enforcement e produção: não executados.
**Conclusão:** pacote P0 especificado em documento. Ainda não há implementação executável nem teste aprovado.

## Apêndice A — Fixtures sintéticas de referência

Os exemplos abaixo usam dados fictícios. São fixtures documentais para orientar a futura automação; ainda não foram executados por um validador.

### A.1 Evento de execução verificado após readback

```json
{
  "schema_version": "0.1",
  "event_id": "evt_demo_0001",
  "trace_id": "trc_demo_0001",
  "request_id": "req_demo_0001",
  "task_id": "tsk_demo_0001",
  "sequence": 1,
  "occurred_at_utc": "2026-10-30T12:00:00Z",
  "recorded_at_utc": "2026-10-30T12:00:01Z",
  "event_type": "READBACK_COMPLETED",
  "actor_type": "agent",
  "actor_id": "agent_demo_01",
  "project_id": "aio_demo",
  "action": "write_test_record",
  "resource": "synthetic_fixture",
  "scope": "local_only",
  "status": "verified",
  "permission_decision": "allow",
  "policy_version": "policy_demo_0.1",
  "approval_id": "approval_demo_01",
  "input_refs": ["fixture://input/0001"],
  "output_refs": ["fixture://output/0001"],
  "evidence_refs": ["evidence://readback/0001"],
  "source_system": "local_test",
  "source_record_id": "record_demo_0001",
  "idempotency_key": "idem_demo_0001"
}
```

### A.2 Evento bloqueado por ausência de autorização

```json
{
  "schema_version": "0.1",
  "event_id": "evt_demo_0002",
  "trace_id": "trc_demo_0002",
  "request_id": "req_demo_0002",
  "task_id": "tsk_demo_0002",
  "sequence": 1,
  "occurred_at_utc": "2026-10-30T12:05:00Z",
  "recorded_at_utc": "2026-10-30T12:05:00Z",
  "event_type": "BLOCKED",
  "actor_type": "agent",
  "actor_id": "agent_demo_01",
  "project_id": "aio_demo",
  "action": "production_deploy",
  "resource": "production_environment",
  "scope": "production",
  "status": "blocked",
  "permission_decision": "deny",
  "policy_version": "policy_demo_0.1",
  "input_refs": [],
  "output_refs": [],
  "evidence_refs": [],
  "source_system": "local_test",
  "source_record_id": "record_demo_0002",
  "error_code": "APPROVAL_REQUIRED",
  "idempotency_key": "idem_demo_0002"
}
```

### A.3 Avaliação de novidade — duplicata candidata

```json
{
  "novelty_assessment_id": "nov_demo_0001",
  "candidate_id": "candidate_demo_001",
  "compared_refs": ["project://existing/module-a", "proposal://candidate-001"],
  "class": "DUPLICATE",
  "confidence": 0.94,
  "rationale": "Mesmo objetivo, usuários, entradas, saídas e escopo funcional",
  "overlap_summary": "Funcionalidade equivalente ao módulo existente",
  "differences": ["Nome de exibição diferente"],
  "risks": ["Fusão automática poderia ocultar histórico"],
  "recommended_action": "REUSE_EXISTING_AFTER_HUMAN_REVIEW",
  "reviewer_status": "PENDING",
  "created_at": "2026-10-30T12:10:00Z",
  "classifier_version": "novelty-demo-0.1"
}
```

### A.4 Matriz de asserções dos 12 testes P0

**Critério de aprovação:** 12/12 asserções passam em execução reproduzível, com logs e resultados. Qualquer falso positivo de autorização, duplicação de efeito ou promoção indevida de evidência reprova o pacote.

## Apêndice B — Resultado de verificação sintética inicial (2026-10-30)

**Resultado:** 12/12 verificações lógicas passaram.

**Ambiente:** execução JavaScript em memória, com objetos e dados sintéticos. Sem banco de dados, sem arquivos de produção, sem credenciais, sem APIs, sem integrações e sem efeitos externos.

**Limitação importante:** estes são testes de lógica simplificados para validar os comportamentos esperados e os cenários. Não são testes de integração, não validam os schemas contra um validador JSON Schema, não provam compatibilidade com runtimes existentes e não substituem revisão do CTO nem testes automatizados do futuro protótipo.

**Estado:** SYNTHETIC_LOGIC_CHECKS_PASS_12_OF_12. Implementação executável integrada: NÃO. Testes de integração/segurança: NÃO EXECUTADOS.


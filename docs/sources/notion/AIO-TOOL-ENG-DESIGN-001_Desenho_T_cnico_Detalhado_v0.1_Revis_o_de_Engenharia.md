# AIO-TOOL-ENG-DESIGN-001 — Desenho Técnico Detalhado v0.1 — Revisão de Engenharia

**Identificador:** AIO-TOOL-ENG-DESIGN-001
**Versão:** 0.1 — desenho técnico preliminar para revisão do Senior Software Engineer / Full Stack
**Projeto:** AIO Digital Office / AIO Hub — Tool & Integration Management Center
**Data:** 2026-10-30
**Autoridade executiva:** CEO — continuidade aprovada
**Dependências:** AIO-TOOL-ARCH-002 v0.1; AIO-TOOL-CATALOG-001 v0.1; AIO-TOOL-CTO-REV-001 v0.1; AIO-TOOL-G1-MATRIX-001 v1.0; AIO-TOOL-G1-REQUEST-001 v1.0
**Estado:** DOCUMENTO DE DESENHO PRELIMINAR CRIADO — AGUARDANDO VALIDAÇÃO/ATRIBUIÇÃO FORMAL DO ENGENHEIRO
**Natureza:** análise e especificação documental; não é atestado do Senior Software Engineer, não é implementação e não autoriza execução real.

# 1. Objetivo e decisão de escopo

Converter a arquitetura lógica aprovada para continuidade executiva em um desenho técnico suficientemente preciso para revisão de engenharia, mantendo Universal Tool Freedom. O documento detalha contratos, fronteiras, estados, fluxos, segurança, persistência lógica, execução assíncrona, evidência, recuperação e critérios de teste.

Este artefato não escolhe linguagem, framework, banco, cloud, fila, provedor ou ferramenta. A escolha tecnológica permanece uma decisão posterior, comparativa e sujeita aos gates de segurança, custo, reversibilidade e aprovação do CEO.

# 2. Resultado executivo do desenho

A arquitetura deve ser implementada como um plano de controle (control plane) separado dos adaptadores que executam operações. O núcleo decide **se**, **o quê**, **onde** e **sob qual autorização** uma capacidade pode ser executada; o runtime do adaptador executa apenas a operação contratada; o destino ou uma camada de efeito autoritativa confirma o resultado.

Princípios obrigatórios:

- deny-by-default e menor privilégio;
- separação entre pedido, autorização, execução, efeito e evidência;
- identidade de workload distinta da identidade do agente/usuário;
- contratos versionados e compatibilidade explícita;
- nenhuma credencial em catálogo, frontend, prompt ou log;
- nenhuma troca silenciosa de ferramenta com alteração material de custo, dados, jurisdição, risco ou efeito;
- resultado desconhecido ou evidência conflitante bloqueia retry automático;
- toda operação com efeito exige DestinationContract;
- nenhuma operação crítica pode depender apenas de validação local do worker;
- auditoria e readback são parte do fluxo, não tarefas opcionais posteriores.
# 3. Componentes e responsabilidades

# 4. Contratos de interface propostos

## 4.1 CapabilityRequest

Campos mínimos:

- `request_id`, `correlation_id`, `requested_at`;
- `actor_type`, `actor_id`, `agent_id` quando aplicável;
- `project_id`, `capability_id`, `contract_version`;
- `environment`, `purpose`, `requested_action`;
- `input_schema_version`, `input_ref` ou payload minimizado;
- `data_classification`, `data_scope`, `jurisdiction_constraints`;
- `target_scope`, `effect_class`;
- `approval_reference` quando exigida;
- `idempotency_key` quando suportada;
- `deadline`, `resource_limits`, `cost_constraints`.
Regras: IDs são imutáveis; payload sensível deve ser referenciado por armazenamento protegido; schema desconhecido ou incompatível resulta em rejeição; pedido não equivale a permissão.

## 4.2 PolicyDecision

Campos:

- `decision_id`, `request_id`, `policy_version`, `evaluated_at`;
- `decision`: ALLOW, DENY, REQUIRE_APPROVAL, DEFER ou INDETERMINATE;
- `matched_rules`, `denied_reasons`, `required_approvals`;
- `grant_id`, `scope_digest`, `valid_until`;
- `data_constraints`, `destination_constraints`, `spend/volume limits`;
- `evidence_ref`.
Regra: ausência de regra aplicável, conflito não resolvido, falha de identidade ou policy store indisponível resulta em DENY/INDETERMINATE com fail-closed. Aprovação não pode ser inferida do silêncio.

## 4.3 CapabilityResponse

Campos:

- `request_id`, `execution_id`, `attempt_id`;
- `execution_state`, `effect_state`, `evidence_state`;
- `selected_tool_id`, `adapter_id`, `adapter_version`;
- `output_ref`, `evidence_refs`, `readback_ref`;
- `cost_observed` ou `cost_estimated`, moeda, fonte e período;
- `warnings`, `limitations`, timestamps.
Não reduzir as três dimensões de estado a um único booleano `success`.

## 4.4 AdapterManifest

Campos:

- identificador, versão, assinatura/hash do artefato;
- capabilities e versões de contrato implementadas;
- requisitos de runtime e permissões;
- tipos de credencial aceitos por referência;
- egress/domínios necessários;
- limites, timeout, cancelamento e concorrência;
- declaração de idempotência e suporte do destino;
- mapeamento de erro e estados canônicos;
- hooks de evidência/readback;
- health check não destrutivo;
- política de atualização, rollback e desativação.
## 4.5 DestinationContract

Obrigatório para cada par destino/operação com efeito:

- `destination_id`, `operation_id`, versão e owner;
- preconditions e autorização requerida;
- mecanismo de fencing validado no ponto de efeito;
- chave de idempotência, escopo e janela de deduplicação;
- fronteira de commit e comportamento de resposta ambígua;
- consulta de estado e fonte autoritativa de readback;
- estados possíveis: committed, no-effect, partial, unknown, conflict;
- consistência e atraso máximo conhecido do readback;
- reconciliação, compensação e limites de compensação;
- evidências aceitas e retenção;
- critérios de bloqueio e escalonamento humano.
Se o destino não suportar fencing ou deduplicação verificável, a operação deve ser classificada como NÃO ELEGÍVEL PARA AUTOMAÇÃO COM EFEITO, ou submetida a processo manual controlado e aprovado. Não presumir exactly-once.

# 5. Modelo de estados

Manter três máquinas de estado independentes.

**Execution state:** RECEIVED → VALIDATED → POLICY_PENDING → APPROVED → RESERVED → DISPATCHED → RUNNING → FINISHED / CANCEL_REQUESTED / CANCELLED / FAILED_PRE_EFFECT / BLOCKED.

**Effect state:** NOT_ATTEMPTED → EFFECT_PENDING → CONFIRMED_COMMITTED / CONFIRMED_NO_EFFECT / PARTIAL_EFFECT / OUTCOME_UNKNOWN / CONFLICTING_EVIDENCE.

**Evidence state:** NOT_COLLECTED → COLLECTING → SUFFICIENT / INSUFFICIENT / CONFLICTING / UNAVAILABLE.

Regras de transição:

- RESERVED exige reserva durável e token de fencing vigente.
- DISPATCHED exige grant válido, contrato compatível e fencing pronto para validação no destino.
- RUNNING não significa que o efeito foi confirmado.
- FINISHED não significa CONFIRMED_COMMITTED.
- CONFIRMED_NO_EFFECT exige prova autoritativa conforme DestinationContract.
- OUTCOME_UNKNOWN e CONFLICTING_EVIDENCE bloqueiam retry automático e exigem reconciliação.
- PARTIAL_EFFECT exige plano de reconciliação; compensação não é presumida segura.
- CANCELLED só confirma cancelamento da execução, não prova ausência de efeito remoto.
# 6. AUD9-01 — Reservation & Fencing: especificação mínima

O coordenador deve manter autoridade persistente e única para ownership/reserva. Cada aquisição válida emite token monotônico por escopo protegido. A reserva tem lease, mas o lease não é mecanismo suficiente por si só.

Invariantes:

1. Nunca existem dois owners válidos para o mesmo escopo de exclusão.
1. Token de fencing cresce monotonicamente e não é reutilizado.
1. Renovação e liberação exigem owner e token atuais.
1. Worker com token antigo é rejeitado no destino/camada de efeito.
1. Restore/failover não pode regredir contador ou reutilizar token.
1. Perda de autoridade, quorum ou certeza implica fail-closed.
1. Expiração de lease não prova que o worker antigo parou.
1. O ponto de efeito valida token atomicamente com a operação, ou usa mecanismo equivalente não contornável.
Testes obrigatórios:

- dois workers concorrentes tentando adquirir mesma reserva;
- worker A perde lease, worker B adquire token maior, A tenta efetuar;
- partição de rede durante renovação;
- crash antes/depois do commit da reserva;
- failover e restore de backup;
- token duplicado/regredido;
- atraso de relógio e mensagens fora de ordem;
- destino indisponível durante validação.
Critério de aceite: todos os cenários demonstram exclusão e rejeição de worker obsoleto no ponto de efeito, com logs/evidência reproduzíveis e revisão independente. Até lá, AUD9-01 permanece OPEN/P0.

# 7. AUD9-02 — DestinationContract: especificação mínima

Criar catálogo de contratos por destino/operação. Nenhum adaptador pode executar efeito externo se o contrato não estiver aprovado para o escopo.

Para cada operação, definir:

- pré-condições, identidade e grant;
- chave idempotente e semântica real;
- fencing e autoridade que o valida;
- commit boundary;
- consulta/readback autoritativo;
- janelas de consistência;
- evidência para cada outcome;
- reconciliação de parcial/desconhecido;
- procedimento humano e escalonamento;
- política de retry e compensação.
Critério de aceite: contrato versionado, teste positivo/negativo, readback no destino real de teste autorizado, replay e falhas ambíguas testadas. Até lá, AUD9-02 permanece OPEN/P0.

# 8. Segurança, identidade e credenciais

- Identidade humana, identidade de agente e identidade de workload são distintas.
- Toda chamada interna autentica workload e propaga contexto assinado de request/correlation.
- Grants vinculam ator × projeto × capacidade × ação × dados × destino × ambiente × limites × validade.
- Credenciais são obtidas por Credential Broker com TTL curto, escopo mínimo, rotação e revogação.
- Segredos nunca entram em prompt, frontend, catálogo, logs ou evidência.
- Runtime é isolado por workload/projeto conforme classificação e risco.
- Egress é negado por padrão e liberado por destino/porta/propósito.
- Artefatos de adaptador têm versão, hash, origem e verificação de integridade.
- Dados pessoais/confidenciais exigem finalidade, minimização, retenção e base legal aplicável.
- Revogação deve impedir novas execuções e definir o tratamento de execuções em andamento.
# 9. Persistência lógica e integridade

Entidades lógicas mínimas:

- CapabilityContractVersion
- PolicyVersion / PolicyDecision
- ToolRecord / AdapterManifest
- ToolAccessGrant / CredentialReference
- ExecutionRequest / Execution / ExecutionAttempt
- Reservation / FencingToken
- DestinationContractVersion
- EffectRecord / IdempotencyRecord
- EvidenceRecord / ReadbackRecord
- ReconciliationCase
- CostRecord / LifecycleEvent / AuditEvent
Requisitos:

- transações atômicas onde a invariância exigir;
- restrições únicas para chaves idempotentes dentro do escopo definido;
- trilha de auditoria append-only ou mecanismo equivalente de integridade;
- timestamps de servidor e ordenação causal por IDs/versões;
- retenção e expurgo governados;
- exportação com checksums e manifesto;
- backup/restore testado, incluindo monotonicidade do fencing;
- nenhuma escolha de SQL/NoSQL/banco é feita neste documento.
# 10. Fluxo operacional de ponta a ponta

1. Interface recebe pedido e apresenta finalidade/efeito.
1. Gateway autentica ator/workload, valida schema e gera IDs.
1. Policy Engine avalia grant, risco, dados, destino e aprovação.
1. Se necessária aprovação, execução fica BLOCKED_APPROVAL até decisão explícita.
1. Resolver seleciona somente adaptadores elegíveis segundo política.
1. Reservation Coordinator obtém reserva durável e fencing token.
1. Credential Broker entrega segredo efêmero ao workload autorizado.
1. Adapter Runtime executa com limites e egress restrito.
1. Destination Effect Gateway/destino valida fencing e idempotência.
1. Evidence Service captura recibo e consulta readback autoritativo.
1. Estado de efeito é classificado com base na evidência.
1. Trace registra decisão, versão, tentativas, custo, resultado e referências.
1. Orquestrador recebe estado consolidado; IO Coach recebe métricas minimizadas.
1. Resultado desconhecido/parcial/conflitante abre reconciliação e impede retry automático.
# 11. Matriz de falhas e comportamento esperado

# 12. Estratégia de testes e gates

**Testes de contrato:** schemas válidos/inválidos, compatibilidade de versões, erros, limites, campos desconhecidos.

**Testes de política:** deny-by-default, conflito, revogação, expiração, aprovação obrigatória, limites de orçamento e dados.

**Testes do resolver:** elegibilidade, desempate determinístico, indisponibilidade, fallback proibido e explicabilidade.

**Testes do runtime:** isolamento, egress, limites, cancelamento, concorrência, atualização e rollback.

**Testes de fencing:** corrida, lease, stale worker, failover, restore, partição e destino.

**Testes de destino:** idempotência, commit ambíguo, readback, parcial, unknown, conflito e reconciliação.

**Testes de segurança:** segredos em logs, privilege escalation, cross-project access, SSRF/egress, artefato adulterado e revogação.

**Testes de portabilidade:** exportação/importação, checksum, substituição de adapter e recuperação.

Nenhum teste é declarado executado neste documento. A matriz de testes deve registrar ambiente, versão, entrada, oráculo, resultado, evidência, responsável e data.

# 13. Decisões tecnológicas ainda abertas

Não selecionadas: linguagem, runtime, framework, banco, mensageria, coordenador, cloud, região, secret manager, identidade, observabilidade, armazenamento de artefatos e provedores.

Próximo trabalho de engenharia: inventário do que já existe, comparação de pelo menos duas alternativas viáveis por decisão material, trade-offs, custos estimados com fontes, riscos, plano de saída e recomendação. Não criar infraestrutura nem contratar serviço nesta fase.

# 14. Entregáveis exigidos do Senior Software Engineer / Full Stack

1. Revisão deste desenho, com correções e justificativas.
1. Diagramas de componentes e sequência, incluindo fronteiras de commit.
1. Schemas versionados de CapabilityRequest, PolicyDecision, CapabilityResponse e AdapterManifest.
1. Contrato de reserva/fencing e prova de validação no destino.
1. Template e pelo menos um DestinationContract completo em ambiente de teste autorizado.
1. Modelo de persistência lógico/físico recomendado, sem migração.
1. Threat model e desenho de isolamento.
1. Matriz de falhas, testes e critérios de aceite.
1. Inventário do runtime/repositório existente, distinguindo evidência e ausência de evidência.
1. Registro de decisões abertas e recomendação de stack neutra.
# 15. Pendências, dependências e estado dos gates

# 16. Registro de autoridade e limites

A aprovação do CEO autoriza a continuidade do trabalho de análise, desenho e documentação nas etapas previstas. Não equivale a assinatura do CTO ou do Senior Software Engineer, não demonstra execução de testes, não fecha P0 e não autoriza implementação, contratação, gastos, conexões externas, acesso a credenciais, publicação, ativação ou produção.

**Próximo gate:** revisão técnica deste documento pelo Senior Software Engineer / Full Stack e anexação de evidências; em seguida, G2 Segurança & Risco e G3 QA, respeitando dependências.


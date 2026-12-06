# AIO-ENTITY-STATE-CROSSWALK-001 — Matriz Documental de Entidades e Estados v0.1

**Identificador:** AIO-ENTITY-STATE-CROSSWALK-001
**Versão:** v0.1
**Data:** 2026-11-06
**Projeto:** AIO Digital Office / AIO Hub
**Natureza:** CROSSWALK DOCUMENTAL — DRAFT / NÃO NORMATIVO / NÃO RATIFICADO
**Escopo:** Task, Cycle, Attempt, Operation, Reservation, Dispatch, Effect, Verification, Reconciliation e Compensation.
**Método:** leitura comparada de fontes existentes; append-only; UNKNOWN explícito; nenhuma escolha técnica inferida.

## 1. Objetivo e regra de leitura

Organizar o vocabulário de entidades, estados, transições e guardas que aparece nos contratos v0.2.8, v0.2.9, na especificação AUD9-03..08, na auditoria AUDIT-009 e no contrato OPS v0.1.

Este documento **não cria uma máquina normativa nova**. Ele distingue:

1. estado explicitamente escrito para a entidade;
1. estado ou outcome citado em outra entidade;
1. regra/invariante documental;
1. lacuna ainda UNKNOWN.
Um rótulo só é atribuído a uma entidade quando a fonte o faz explicitamente. Estados de Operation não são automaticamente estados de Dispatch, Effect, Reservation, Verification, Reconciliation ou Compensation.

## 2. Fontes examinadas

- Variante A — v0.2.8, comando lógico coordenado START_TASK_EXECUTION: AIO-TECH-CONTRACT-001 — Reconciliação v0.2.8-draft
- Variante B — v0.2.8, Task.STARTING: Untitled
- Contrato v0.2.9 — reserva, fencing e fail-closed: AIO-TECH-CONTRACT-001 — Reconciliação v0.2.9-draft
- AUD9-03..08 Normative Resolution Specification 001: AIO Hub — AUD9-03..08 Normative Resolution Specification 001
- AIO-TECH-AUDIT-009: AIO-TECH-AUDIT-009 — Auditoria Independente da v0.2.9
- AIO-OPS-CONTRACT-001 v0.1 — rascunho: AIO-OPS-CONTRACT-001 — Contratos Operacionais Integrados v0.1 (Rascunho)
- Destination Contract Registry v0.1: AIO Hub — Destination Contract Registry v0.1 — Initial Inventory
- Revisão documental REC-01..REC-09: AIO-TECH-REVIEW-REC-001 — Revisão Documental REC-01..REC-09 — v0.1
- Correção de proveniência da Variante A: AIO-DOC-BLOCKER-CONSOLIDATION-ERRATA-001 — Correção de Proveniência da Variante A v0.1
**Limitação da base:** são fontes documentais recuperadas. Não houve inspeção de código, schema, banco, fila, runtime, destino externo, logs ou testes. A especificação AUD9-03..08 está marcada DRAFT FOR CEO RATIFICATION; v0.2.8/v0.2.9 e OPS v0.1 também são drafts. Este crosswalk herda esses limites.

## 3. Matriz principal — entidade e estados documentados

## 4. Separação entre estados técnicos e estados OPS

O AIO-OPS-CONTRACT-001 v0.1 apresenta vocabulário operacional de saída: **proposto, aguardando autorização, em execução, parcial, bloqueado, falhou, concluído**. A própria fonte é um rascunho e a v0.2.8 declara que não há equivalência presumida entre estados OPS e READY/IN_PROGRESS ou outros estados técnicos.

**Conclusão:** REC-03 permanece OPEN. A matriz acima é um crosswalk de evidência, não um mapeamento operacional ratificado.

## 5. Invariantes e guardas transversais identificados

1. **Identidades separadas:** tenant_id, project_id, workflow_id, task_id, cycle_id, attempt_id, operation_id, dispatch_id, destination_id, operation_type, idempotency_key, reservation_scope_id, fencing_token, event_id, trace_id, evidence_id e contract_version não devem ser confundidos.
1. **Idempotência:** mesma chave + mesma intenção canônica retorna a operação existente; mesma chave + intenção diferente é conflito bloqueante. Retry da mesma intenção cria novo attempt_id, preservando operation_id/idempotency_key.
1. **Concorrência:** perfil padrão documenta no máximo um Cycle OPEN por Task e uma Attempt RUNNING por Cycle; não inferir perfil diferente sem decisão.
1. **Autorização:** START_TASK_EXECUTION consome autorização válida; não concede autorização.
1. **Reserva/fencing:** token monotônico deve ser validado no ponto de efeito; validação somente no worker não basta.
1. **Fail-closed:** UNKNOWN, ownership incerto, evidência conflitante, timeout ou ausência em consulta incompleta não significam ausência de efeito nem sucesso.
1. **Dispatch:** STARTING/RESERVED não autorizam efeito; sem contrato, identidade, permissão, aprovação e fence não há dispatch.
1. **Readback:** sucesso de worker ou resposta HTTP não substitui confirmação autoritativa do destino.
1. **Append-only:** transições/eventos/evidências não são apagados durante compensação ou reconciliação.
1. **Compensação:** é uma nova operação, não reversão silenciosa da operação original.
## 6. Colisões e distinções que não podem ser normalizadas por inferência

- **Variante A v0.2.8:** comando lógico coordenado START_TASK_EXECUTION, com criação lógica de Cycle OPEN + Attempt RUNNING + Task READY → IN_PROGRESS.
- **Variante B v0.2.8 / linhagem v0.2.9:** Task.STARTING e sequência de reserva/inicialização antes de IN_PROGRESS.
- A ratificação específica da Variante A lógica permanece **NOT VERIFIED** nas fontes primárias examinadas, conforme errata de proveniência; não tratar como APPROVED.
- **RESERVED** é listado como estado de Operation na especificação; isso não prova que Reservation tenha o mesmo estado ou enum.
- **READY_TO_DISPATCH/DISPATCHING** são transições de Operation; não provam enum próprio de Dispatch.
- **CONFIRMED_COMMITTED/NO_EFFECT/PARTIAL_EFFECT/OUTCOME_UNKNOWN/CONFLICTING_EVIDENCE** são outcomes; não provam uma máquina de estados própria de Effect ou Verification.
- **COMPENSATION_REQUIRED/COMPENSATING/COMPENSATED** aparecem na máquina de Operation; não provam enum próprio de Compensation.
- P0–P4 do OPS (níveis de permissão/autonomia) e E0–E4 da especificação (classes de risco/modo de execução) são dimensões diferentes e não devem ser fundidas.
## 7. Bloqueadores e dependências que permanecem

## 8. Lacunas que exigem decisão ou evidência futura

- Selecionar, por autoridade competente, qual proposta de início será objeto de revisão normativa; não presumir ratificação.
- Definir mecanismo físico de coordenação (transação única ou saga) com evidência do ambiente real.
- Definir enumeração e transições próprias de Cycle, Attempt, Reservation, Dispatch, Effect, Verification, Reconciliation e Compensation.
- Fechar semântica de fechamento, cancelamento, falha, retry, intervenção manual e reabertura.
- Identificar destinos/operações/owners reais e preencher DestinationContracts; não inventar exemplos.
- Harmonizar estados OPS e técnicos por decisão atribuível de OPS/Orquestrador.
- Definir guardas, autoridade, evento, efeito permitido, crash point, recuperação, compensação e evidência por transição.
- Consolidar AC-01..AC-34 e seus oráculos por camada/destino; testes permanecem não executados.
## 9. Estado e limites desta entrega

- **APPROVED:** escopo documental deste crosswalk autorizado pelo comando do CEO nesta conversa.
- **IMPLEMENTED:** documento crosswalk criado como registro separado.
- **TESTED:** não executado; não aplicável à leitura documental.
- **VERIFIED:** sujeito a readback do conteúdo salvo; a verificação nativa do Notion pode permanecer unverified.
- **SYNCED:** não executado.
- Nenhum documento-fonte foi editado, sobrescrito, movido ou excluído.
- Nenhuma ratificação técnica ou de stakeholder foi presumida.
- Nenhum schema, código, teste, implementação, integração, deploy ou mudança de runtime foi criado/executado.
- Nenhuma decisão sobre variante, engine, banco, provider, destino ou arquitetura física foi tomada.
## 10. Próxima ação documental possível

Após revisão deste crosswalk, a próxima atividade documental independente é produzir uma **matriz de transições por entidade** (origem → destino, guarda, autoridade, evento, efeito permitido, evidência, falha/crash e recuperação), mantendo UNKNOWN onde não houver fonte. A ratificação dessa matriz e qualquer decisão técnica permanecem gates separados.


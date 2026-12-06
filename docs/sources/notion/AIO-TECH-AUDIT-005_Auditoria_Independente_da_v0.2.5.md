# AIO-TECH-AUDIT-005 — Auditoria Independente da v0.2.5

Identificador: AIO-TECH-AUDIT-005
Objeto: AIO-TECH-CONTRACT-001 — Reconciliação v0.2.5-draft
Data: 2026-10-30
Tipo: Auditoria documental independente
Estado: PARECER TÉCNICO DOCUMENTAL — NÃO É RATIFICAÇÃO DOS OWNERS — NÃO É TESTE DE SOFTWARE

# 1. Parecer executivo

A v0.2.5-draft melhora a clareza conceitual em relação à v0.2.4, sobretudo ao separar task, attempt e cycle e ao reconhecer explicitamente a impossibilidade de prometer exactly-once sem cooperação verificável do destino. Contudo, os dois bloqueadores herdados da AUDIT-004 não estão encerrados. A máquina de estados contém inconsistências internas e a recuperação de idempotência ainda não define um protocolo crash-safe completo, especialmente quanto à atomicidade entre intenção, tentativa, despacho e outbox, nem aos critérios de reconciliação do destino.

Resultado desta auditoria:

- 2 BLOQUEADORES.
- 5 ACHADOS ALTOS.
- 3 ACHADOS MÉDIOS.
- Nenhum achado declarado encerrado.
- Nenhum schema, código, fixture ou teste executado nesta auditoria.
# 2. Escopo e método

Leitura cruzada documental de:

- AIO-TECH-CONTRACT-001 v0.2.5-draft.
- AIO-TECH-CONTRACT-001 v0.2.4-draft.
- AIO-TECH-AUDIT-004.
- AIO-TECH-CONTRACT-001 TECH v0.1.
- AIO-OPS-CONTRACT-001 OPS v0.1.
- AIO-IEE-P0-PACK-001 v0.1.
A análise verificou coerência interna, compatibilidade com contratos de origem, cobertura dos achados anteriores, semântica de estados, garantias de idempotência, dependências de owners e critérios de verificabilidade. A auditoria é documental; não executou software, não validou schemas com parser e não testou sistemas de destino.

# 3. Achados

## AUD5-01 — BLOQUEADOR — Máquina de estados ainda inconsistente entre dimensões

A v0.2.5 define task_status com IN_PROGRESS, mas a matriz de transições apresenta RUNNING como estado de origem e destino sem identificar explicitamente a dimensão a que a matriz pertence. RUNNING pertence a attempt_status, não a task_status. A matriz mistura, portanto, estados de task e attempt e não pode ser implementada sem interpretação subjetiva.

Além disso:

- task_status não possui matriz própria completa.
- Não há matriz formal de combinações válidas entre task_status, attempt_status, verification_status, cycle_status e closure_disposition.
- Não está definido quando task_status muda para IN_PROGRESS, ESCALATED, CANCELLED ou retorna a READY após tentativa falha.
- attempt_status=NOT_STARTED não tem transições definidas.
- Não há regras formais para múltiplas tentativas sequenciais, tentativas paralelas proibidas e retomada após ESCALATED.
- A expressão “tentativa final” não define como escolher/identificar a tentativa final quando existem retries.
- A relação entre cycle CLOSED e task_status continua incompleta: por exemplo, como uma task permanece ou muda de estado após fechamento de um ciclo e antes de abrir o próximo.
Correção requerida:

1. Definir máquinas separadas e nomeadas para Task, Attempt, Cycle, Verification e Operation/Idempotency.
1. Criar matriz de transições por dimensão, com estado inicial, estados terminais, guard conditions, ator autorizado, evento emitido e efeitos permitidos.
1. Criar tabela de combinações cruzadas válidas/inválidas e precedência de invariantes.
1. Definir attempt ordinal/lineage e regra inequívoca para tentativa aceita/final.
1. Incluir fixtures de transições válidas e inválidas após ratificação.
Gate: OPS + CTO + Orquestrador.

## AUD5-02 — BLOQUEADOR — Protocolo de idempotência ainda não fecha atomicidade e recuperação

A v0.2.5 reconhece corretamente que reserva local não prova execução exatamente uma vez e que resultado incerto não deve gerar retry automático. Porém, não define como a intenção, a tentativa e a instrução de despacho são persistidas de modo coordenado, nem qual componente é a fonte autoritativa após crash.

Lacunas:

- O passo 2 registra operation_id/idempotency_key/fingerprint atomicamente, mas não especifica a fronteira transacional com a criação de attempt e a emissão de despacho.
- O passo 4 registra tentativa e despacho antes da chamada externa, mas não define um mecanismo durável que impeça perda, duplicação ou despacho fantasma após crash.
- Outbox/inbox é listado como alternativa, sem decisão sobre qual protocolo será usado ou quais garantias são exigidas.
- Não há semântica para dois workers que retomam a mesma operação após timeout/lease expiry; fencing é apenas citado como possível.
- Não há contrato para destino com consistência eventual: readback negativo imediato não prova ausência de efeito se o destino ainda não refletiu a operação.
- Não há definição do intervalo de espera, número de leituras, fonte autoritativa, janela de reconciliação ou escalonamento para resultado inconclusivo.
- Não há regra sobre o que ocorre se o sistema de origem perde o próprio registro local, mas o destino conserva o efeito.
- CONFIRMED_NO_EFFECT exige evidência positiva, mas o tipo mínimo de evidência e quem pode emiti-la não estão definidos.
- A chave e o fingerprint não têm ainda escopo de unicidade, canonicalização, algoritmo/versionamento ou política de retenção aprovados.
Correção requerida:

1. Selecionar arquitetura de durabilidade (por exemplo, transactional outbox com worker idempotente, ou protocolo equivalente) e declarar suas garantias e limites.
1. Definir autoridade e transação para operation, attempt, dispatch intent e deduplication record.
1. Definir lease/fencing ou mecanismo equivalente contra workers concorrentes/obsoletos.
1. Definir contrato de destino: chave idempotente, consulta por referência, consistência, readback e prova de ausência.
1. Definir reconciliação com estados inconclusivos, política temporal e owner.
1. Definir critérios verificáveis para CONFIRMED_COMMITTED e CONFIRMED_NO_EFFECT.
1. Proibir retry quando o destino não oferece evidência suficiente para concluir ausência de efeito, conforme já proposto, e transformar isso em gate operacional explícito.
Gate: CTO + Orquestrador + owner de cada destino + Risk quando aplicável.

## AUD5-03 — ALTO — Identidade e cardinalidade de attempts/cycles incompletas

A relação task→cycles→attempts é proposta, mas faltam constraints de unicidade, ordenação, cardinalidade temporal e exclusão concorrente. Não está definido se uma task pode ter mais de um cycle OPEN, se um cycle pode ter várias attempts RUNNING em paralelo, nem como a regra “não pode haver duas attempts simultaneamente autorizadas” é aplicada atomicamente.

Correção: declarar constraints de unicidade e exclusão por task/cycle/operation, regra de attempt ordinal, e política para concorrência explicitamente autorizada.

## AUD5-04 — ALTO — Operação/idempotência não está integrada ao ciclo de vida da tarefa

A v0.2.5 introduz operation_id e estados de operação separados, mas não define cardinalidade entre task, attempt, operation e efeitos. Uma tentativa pode realizar várias operações? Uma operação pode ser chamada por várias tentativas? Como uma tentativa parcial representa operações confirmadas e desconhecidas? Como um retry retoma apenas operações sem efeito sem repetir as confirmadas?

Correção: definir modelo de relação task/cycle/attempt/operation/effect e agregação de resultado parcial, incluindo idempotência por operação e não apenas por tentativa.

## AUD5-05 — ALTO — Semântica de estados de operação incompleta

CREATED, RESERVED, DISPATCHING, CONFIRMED_COMMITTED, CONFIRMED_NO_EFFECT, OUTCOME_UNKNOWN, CONFLICT, RECONCILIATION_REQUIRED e MANUAL_REVIEW são enumerados, mas não há máquina de transições, regras de entrada/saída, estados terminais, concorrência ou transições proibidas. Alguns parecem estados de fluxo, outros condições de resultado e outros decisões de escalonamento.

Correção: separar dispatch_state, effect_outcome, reconciliation_state e conflict_state, ou justificar formalmente a máquina única; especificar transições e invariantes.

## AUD5-06 — ALTO — Retenção e replay continuam sem política executável

A v0.2.5 reconhece que canonicalização, hash, escopo e retenção permanecem pendentes. Sem retenção mínima e política de tombstone/expiração, uma chave antiga pode ser reutilizada ou um replay tardio pode produzir efeito duplicado.

Correção: owner define retenção por classe de risco, janela máxima de replay, tombstones e comportamento após expiração. Nenhum prazo deve ser inventado pelo contrato.

## AUD5-07 — ALTO — Cobertura de eventos e observabilidade da recuperação não demonstradas

A v0.2.5 não apresenta o catálogo reconciliado de eventos para criação/reserva, despacho, crash recovery, readback, reconciliação, fencing, confirmação, resultado inconclusivo e intervenção manual. A referência ao P0 não demonstra cobertura nem mapeamento semântico command/decision/transition/fact.

Correção: matriz de eventos com produtor, gatilho, payload/version, transição, correlação task/cycle/attempt/operation/effect, classificação e evidência de readback.

## AUD5-08 — MÉDIO — Semântica de verificação e fechamento ainda permite ambiguidade

A regra “VERIFIED quando exigida” depende de policy externa, mas não há referência obrigatória à policy/version e ao critério que determina quando a verificação é exigida. Também falta indicar qual attempt e quais operations/effects são cobertos pela verificação do ciclo.

Correção: closure deve referenciar acceptance criteria, policy version, attempt(s) e operation/effect set verificados, ou dispensa autorizada.

## AUD5-09 — MÉDIO — Estados de escalonamento e intervenção manual sem protocolo

ESCALATED e MANUAL_REVIEW são previstos, mas não há owner de fila, prazo/condição de resolução, autoridade para decidir, evidência requerida, nem regras para retomar, cancelar ou fechar após decisão manual.

Correção: protocolo de escalonamento com owner, decisão permitida, segregação de funções, audit trail e retorno à máquina correspondente.

## AUD5-10 — MÉDIO — Matriz de proveniência e compatibilidade não atualizada

A v0.2.5 registra os achados AUD4-01/02/04/05/07/08/09/10 como abertos, o que é correto. Porém, não inclui uma matriz de impacto que indique quais campos/eventos e consumidores legados são afetados pelas novas entidades task/attempt/cycle/operation. O risco de incompatibilidade com TECH v0.1, OPS v0.1 e P0 permanece sem plano de transição.

Correção: matriz produtor×consumidor×versão×campo/event_type, aliases, adapters, compatibilidade, downgrade e plano de migração, sem executar migração.

# 4. Resumo de classificação

Total: 2 bloqueadores, 5 altos, 3 médios.

# 5. Disposição dos achados anteriores

- AUD4-03: NÃO ENCERRADO. A separação task/attempt/cycle é avanço conceitual, mas a matriz mistura task_status e attempt_status e não define combinações válidas.
- AUD4-06: NÃO ENCERRADO. A v0.2.5 reconhece corretamente o risco de exactly-once, mas não fecha atomicidade, outbox/durabilidade, fencing, consistência do destino e prova de ausência.
- AUD4-01: permanece ABERTO.
- AUD4-02: permanece ABERTO.
- AUD4-04: permanece ABERTO.
- AUD4-05: permanece ABERTO.
- AUD4-07: permanece ABERTO.
- AUD4-08: permanece ABERTO.
- AUD4-09: permanece ABERTO.
- AUD4-10: permanece ABERTO.
# 6. Recomendações

1. Preservar v0.2.5-draft e esta auditoria sem alterações retroativas.
1. Não produzir JSON Schema normativo nem congelar contrato.
1. Próxima versão documental, v0.2.6-draft, deve tratar primeiro AUD5-01 e AUD5-02, integrando explicitamente a operação ao ciclo de vida.
1. Não declarar os achados altos/médios resolvidos por mera inclusão de campos; exigir decisões dos owners e evidências.
1. Após revisão da v0.2.6-draft, executar nova auditoria independente.
1. Qualquer fixture, teste, protótipo executável, persistência ou runtime requer autorização separada.
# 7. Estado de execução e limites

- Auditoria documental AIO-TECH-AUDIT-005: PREPARADA.
- v0.2.5-draft: PRESERVADA.
- Ratificação CTO/OPS/Orquestrador/Segurança/owners: NÃO REALIZADA NESTA AUDITORIA.
- JSON Schema: NÃO CRIADO; BLOQUEADO.
- Código, fixtures e testes: NÃO EXECUTADOS.
- Runtime, integração, persistência, migração, enforcement, deploy e produção: NÃO EXECUTADOS / NÃO AUTORIZADOS.
Conclusão: AUDIT_005_COMPLETE / V0_2_5_NOT_FIT_FOR_RATIFICATION / 2_BLOCKERS_OPEN / 5_HIGH_OPEN / 3_MEDIUM_OPEN / SCHEMA_BLOCKED.

# 8. Fontes e proveniência

- AIO-TECH-CONTRACT-001 v0.2.5-draft: AIO-TECH-CONTRACT-001 — Reconciliação v0.2.5-draft
- AIO-TECH-CONTRACT-001 v0.2.4-draft: AIO-TECH-CONTRACT-001 — Reconciliação v0.2.4-draft
- AIO-TECH-AUDIT-004: AIO-TECH-AUDIT-004 — Auditoria Independente da v0.2.4
- TECH v0.1: AIO-TECH-CONTRACT-001 — Contratos Compartilhados e Especificações Técnicas v0.1
- OPS v0.1: AIO-OPS-CONTRACT-001 — Contratos Operacionais Integrados v0.1 (Rascunho)
- IEE-P0-PACK v0.1: AIO-IEE-P0-PACK-001 — Contratos, Evidence Graph e Deduplicação v0.1
Parecer documental independente. Não constitui ratificação formal do CTO ou dos owners, nem teste de software.


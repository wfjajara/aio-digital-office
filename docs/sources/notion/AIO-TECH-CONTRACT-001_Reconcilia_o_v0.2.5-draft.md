# AIO-TECH-CONTRACT-001 — Reconciliação v0.2.5-draft

Identificador: AIO-TECH-CONTRACT-001
Versão: v0.2.5-draft
Data: 2026-10-30
Estado: DRAFT PARA REVISÃO TÉCNICA — NÃO NORMATIVO — NÃO RATIFICADO

# 1. Objetivo, escopo e preservação

Esta versão documental propõe reconciliação dos achados AIO-TECH-AUDIT-004 (AUD4-01 a AUD4-10), priorizando os dois bloqueadores: máquina de estados e idempotência/recuperação após crash. Preserva integralmente v0.2.4-draft, AUDIT-004 e fontes anteriores. Não substitui nem altera documentos de origem.

Esta versão não é contrato normativo, não é JSON Schema, não é implementação e não autoriza persistência, migração, integração, enforcement, deploy ou produção. Nenhum achado da AUDIT-004 é declarado encerrado apenas por esta redação.

# 2. AUD4-03 — Identidades e ciclo de vida

## 2.1 Entidades distintas

Proposta de separação obrigatória:

- task_id: identidade estável da unidade lógica de trabalho. Não muda em retries ou reaberturas.
- attempt_id: identidade única de cada tentativa de execução. Uma tentativa nunca é reutilizada.
- cycle_id: identidade de um ciclo de trabalho/aceitação. Uma reabertura cria novo cycle_id ligado ao ciclo anterior.
- trace_id: correlação técnica de uma execução/fluxo de eventos; não substitui task_id, attempt_id ou cycle_id.
- event_id: identidade única do evento imutável.
Relações propostas:

- Uma task pode possuir um ou mais cycles em sequência.
- Um cycle pertence a exatamente uma task.
- Um cycle pode conter uma ou mais attempts.
- Cada attempt pertence a exatamente um cycle e uma task.
- Retry cria novo attempt_id dentro do mesmo cycle_id, salvo decisão explícita de encerramento e abertura de novo ciclo.
- Reabertura cria novo cycle_id; não recicla attempt_id nem reescreve eventos anteriores.
- Relações e cardinalidades precisam de ratificação dos owners OPS/CTO/Orquestrador.
## 2.2 Estados separados por dimensão

Não usar um único campo status para representar conceitos diferentes.

- task_status: PROPOSED, AUTHORIZATION_PENDING, READY, IN_PROGRESS, ESCALATED, CANCELLED.
- attempt_status: NOT_STARTED, RUNNING, SUCCEEDED, PARTIAL, FAILED, BLOCKED, CANCELLED, UNKNOWN.
- verification_status: NOT_CHECKED, PENDING, VERIFIED, FAILED, STALE.
- cycle_status: OPEN, CLOSED.
- closure_disposition: COMPLETED, ACCEPTED_PARTIAL, REMAINING_WORK_TRANSFERRED, ABANDONED_WITH_AUTHORIZATION, BLOCKED_CLOSED, FAILED_CLOSED, CANCELLED_CLOSED.
ACTIVE é removido como estado ambíguo. A atividade corrente é derivada de attempt_status=RUNNING e cycle_status=OPEN; não criar um segundo estado ACTIVE.
CLOSED é terminal apenas para aquele cycle_id. A task pode continuar existindo e receber um novo ciclo, mas isso não reabre nem altera o ciclo fechado.

## 2.3 Semântica de reabertura

A reabertura é operação explícita e auditável:

1. Referenciar cycle_id fechado e sua closure_disposition.
1. Exigir ator autorizado, motivo, autorização/policy aplicável e evidência.
1. Criar novo cycle_id com predecessor_cycle_id apontando ao ciclo encerrado.
1. Preservar o ciclo anterior como CLOSED, sem mutação retroativa.
1. Revalidar aprovações, classificação, escopo e evidências no novo ciclo.
Não há transição CLOSED → OPEN no mesmo cycle_id. O termo REOPENED, se mantido para exibição, é uma condição derivada da existência de ciclo sucessor, não um estado persistido concorrente.

## 2.4 Invariantes e matriz preliminar

- attempt_status=SUCCEEDED não implica verification_status=VERIFIED.
- cycle_status=CLOSED exige closure_disposition, close_reason, closing_actor_ref, closed_at e evidência/readback ou dispensa formal permitida por policy.
- COMPLETED exige tentativa final SUCCEEDED e verificação VERIFIED quando exigida.
- ACCEPTED_PARTIAL exige PARTIAL e registro explícito do restante, responsável e destino.
- BLOCKED_CLOSED exige BLOCKED; FAILED_CLOSED exige FAILED; CANCELLED_CLOSED exige CANCELLED.
- UNKNOWN nunca pode ser promovido a sucesso sem reconciliação verificável.
- Uma tentativa terminal não volta a RUNNING; retry cria novo attempt_id.
- Não pode haver duas attempts simultaneamente autorizadas a produzir o mesmo efeito lógico, salvo mecanismo de concorrência explicitamente ratificado.
- Estados e transições incompatíveis devem ser rejeitados, não normalizados silenciosamente.
Matriz mínima proposta:

- PROPOSED → AUTHORIZATION_PENDING | READY | CANCELLED
- AUTHORIZATION_PENDING → READY | ESCALATED | CANCELLED
- READY → RUNNING | CANCELLED
- RUNNING → SUCCEEDED | PARTIAL | FAILED | BLOCKED | CANCELLED | UNKNOWN | ESCALATED
- ESCALATED → READY | BLOCKED | CANCELLED
- attempt terminal → sem transição mutável; nova tentativa é novo registro.
- cycle OPEN → CLOSED, mediante invariantes de fechamento.
- cycle CLOSED → sem transição; reabertura cria novo cycle_id.
Esta matriz não fecha ainda transições de task_status, concorrência entre attempts, suspensão, timeout, cancelamento durante efeito remoto, transferência de trabalho ou composição entre dimensões. Exige tabela formal de combinações válidas e inválidas e ratificação OPS/CTO/Orquestrador.

# 3. AUD4-06 — Idempotência e recuperação crash-safe

## 3.1 Princípio de segurança

Uma reserva atômica local não garante execução exatamente uma vez quando o efeito ocorre em sistema remoto e o processo falha antes de registrar COMMITTED. Portanto, não prometer exactly-once sem suporte comprovado do destino ou protocolo equivalente. A garantia padrão proposta é at-most-one automatic retry while outcome is uncertain, com reconciliação antes de qualquer repetição.

## 3.2 Registro lógico

Identidade lógica proposta mantém os elementos da v0.2.4: owner_namespace_id, principal/effective_actor_id, action_type, resource_namespace, resource_id e idempotency_key. Fingerprint versionado inclui target_scope, parâmetros normalizados e payload relevante. Algoritmo de canonicalização, hash, versionamento, escopo e retenção permanecem decisões pendentes.

Campos conceituais adicionais:

- operation_id estável para a intenção lógica.
- attempt_id único para cada tentativa.
- effect_id quando o destino fornece identificador de efeito.
- destination_idempotency_ref quando o destino aceita chave idempotente.
- dispatch_state e outcome_state separados.
- reconciliation_ref, reconciled_at e reconciler_ref para readback.
- lease/fencing metadata apenas se o mecanismo distribuído for escolhido e formalmente validado.
## 3.3 Estados de operação propostos

- CREATED: intenção registrada, ainda não despachada.
- RESERVED: chave/fingerprint reservado atomicamente.
- DISPATCHING: envio iniciado; pode haver efeito externo.
- CONFIRMED_COMMITTED: efeito confirmado por resposta autoritativa ou readback.
- CONFIRMED_NO_EFFECT: ausência de efeito confirmada por evidência suficiente.
- OUTCOME_UNKNOWN: efeito pode ter ocorrido; proibido retry automático.
- CONFLICT: mesma chave com fingerprint divergente.
- RECONCILIATION_REQUIRED: destino precisa ser consultado.
- MANUAL_REVIEW: reconciliação inconclusiva ou risco elevado.
FAILED_NO_EFFECT deixa de ser um estado que possa ser declarado por exceção/timeout. Só pode ser registrado como CONFIRMED_NO_EFFECT após evidência positiva de ausência de efeito, segundo critério aprovado pelo owner do destino.

## 3.4 Protocolo proposto

1. Validar identidade, autorização, escopo, classificação e fingerprint.
1. Registrar operation_id, idempotency_key e fingerprint de forma atômica antes do despacho.
1. Se o destino oferecer idempotency key nativa, transmitir chave estável e armazenar a referência de destino.
1. Registrar tentativa e despacho antes da chamada externa, com correlação suficiente para readback.
1. Se resposta autoritativa confirmar o efeito, persistir CONFIRMED_COMMITTED e a referência do efeito.
1. Se resposta comprovar que nenhum efeito ocorreu, registrar CONFIRMED_NO_EFFECT com evidência.
1. Em timeout, desconexão, crash ou resposta ambígua após despacho, registrar/assumir OUTCOME_UNKNOWN ou RECONCILIATION_REQUIRED. Não repetir.
1. Consultar o destino por operation_id, chave idempotente, effect_id ou critério de reconciliação ratificado.
1. Se readback confirmar o efeito, registrar CONFIRMED_COMMITTED. Se confirmar ausência, registrar CONFIRMED_NO_EFFECT. Se não resolver, manter MANUAL_REVIEW e escalar.
1. Retry após CONFIRMED_NO_EFFECT exige política, novo attempt_id e preservação da linhagem. Retry com resultado desconhecido é proibido.
## 3.5 Limites e casos sem cooperação do destino

Se o destino não suporta idempotência, consulta de estado ou prova confiável de ausência de efeito, o sistema não pode garantir execução única nem recuperação automática segura. A operação deve ser:

- bloqueada antes do despacho quando o risco de duplicação for material; ou
- encaminhada para procedimento manual controlado, com autorização e reconciliação documentadas.
Outbox/inbox, transactional outbox, leases, fencing tokens, deduplicação no destino e compensação são alternativas arquiteturais a avaliar, não decisões implementadas. Compensação não apaga o efeito original e requer autorização própria.

## 3.6 Testes necessários antes de ratificação

Fixtures e testes futuros devem cobrir, no mínimo:

- crash antes da reserva;
- crash após reserva e antes do despacho;
- crash durante despacho;
- efeito remoto confirmado seguido de crash antes de COMMITTED;
- resposta perdida após efeito;
- destino sem suporte de idempotência;
- duas chamadas concorrentes com mesma chave/fingerprint;
- mesma chave com fingerprint divergente;
- lease expirado com worker antigo ainda ativo;
- readback confirmando efeito, ausência ou resultado inconclusivo;
- retry após CONFIRMED_NO_EFFECT;
- proibição de retry após OUTCOME_UNKNOWN;
- retenção/expiração da chave e replay tardio.
Nenhum desses testes foi executado nesta versão.

# 4. AUD4-01, AUD4-02 e AUD4-04..AUD4-10 — tratamento e pendências

- AUD4-01 ordenação: permanece aberto. Exige autoridade única de alocação, epoch/generation, comportamento em failover, concorrência, lacunas, eventos atrasados e garantia verificável.
- AUD4-02 tenancy: permanece aberto. Exige modelo de tenant/namespace, cardinalidade de alvos, política de GLOBAL, isolamento e autorização transversal.
- AUD4-04 catálogo de eventos: permanece aberto. Exige inventário completo dos eventos P0 e distinção formal entre command, decision, transition e fact.
- AUD4-05 migração: permanece aberto. Exige inventário exaustivo e protocolo aprovado de dry-run, contagens, checksums, checkpoints, rollback, readback e tratamento de permission_decision/policy_version/approval_id.
- AUD4-07 aprovação: permanece aberto. Exige identidade federada, delegação, autoridade, quorum K_OF_N, revalidação e prevenção de corrida.
- AUD4-08 classificação: permanece aberto. Exige propagação por derivados, logs, cache, Evidence Graph, conteúdo misto e fontes legadas, sob catálogo de Segurança.
- AUD4-09 EvidenceRef: permanece aberto. Exige identidade estável separada de locator mutável, hash algorithm/scope, access decision e verifier.
- AUD4-10 compatibilidade: permanece aberto. Exige matriz real produtor/consumidor, negociação de capabilities e política de downgrade.
Não declarar nenhum desses itens resolvido nesta draft.

# 5. Decisões e ratificações exigidas

A existência dos papéis acima não prova que os respectivos owners tenham ratificado esta proposta. Nenhuma ratificação é presumida.

# 6. Matriz de estado AUDIT-004

- AUD4-01: ABERTO — proposta adicional necessária.
- AUD4-02: ABERTO — proposta adicional necessária.
- AUD4-03: PARCIAL — entidades e ciclo propostos; bloqueador não encerrado sem ratificação e matriz completa.
- AUD4-04: ABERTO.
- AUD4-05: ABERTO.
- AUD4-06: PARCIAL — protocolo de reconciliação proposto; bloqueador não encerrado sem decisão do destino, garantias e testes.
- AUD4-07: ABERTO.
- AUD4-08: ABERTO.
- AUD4-09: ABERTO.
- AUD4-10: ABERTO.
# 7. Gates e limites

1. Revisão OPS/CTO/Orquestrador das entidades e estados.
1. Ratificação do protocolo de idempotência por CTO, Orquestrador e owners dos destinos relevantes.
1. Ratificação de tenancy, identidade, classificação e aprovação pelos owners correspondentes.
1. Atualização de inventários de eventos, migração e compatibilidade com evidência de cobertura.
1. Auditoria independente da v0.2.5-draft.
1. Somente após ratificações e auditoria favorável, avaliar autorização separada para JSON Schema local.
1. Fixtures, testes unitários, testes de concorrência/crash, integração, persistência, migração e runtime são etapas distintas; cada uma exige escopo e autorização próprios.
# 8. Estado de execução

- v0.2.5-draft: PROPOSTA DOCUMENTAL.
- AUD4-03: PARCIAL; NÃO ENCERRADO.
- AUD4-06: PARCIAL; NÃO ENCERRADO.
- AUD4-01, AUD4-02, AUD4-04..AUD4-05, AUD4-07..AUD4-10: ABERTOS.
- Ratificações dos owners: PENDENTES.
- Inventário legado exaustivo: PENDENTE.
- JSON Schema normativo: BLOQUEADO.
- Fixtures/testes: NÃO EXECUTADOS NESTA VERSÃO.
- Runtime/integração/persistência/migração/enforcement: NÃO EXECUTADOS / NÃO AUTORIZADOS.
- Produção: NÃO AUTORIZADA.
Conclusão: V0_2_5_DRAFT_PREPARED / AUD4_03_PARTIAL / AUD4_06_PARTIAL / OTHER_AUDIT_FINDINGS_OPEN / RATIFICATION_PENDING / SCHEMA_BLOCKED.

# 9. Proveniência

- v0.2.4-draft: AIO-TECH-CONTRACT-001 — Reconciliação v0.2.4-draft
- AIO-TECH-AUDIT-004: AIO-TECH-AUDIT-004 — Auditoria Independente da v0.2.4
- TECH v0.1: AIO-TECH-CONTRACT-001 — Contratos Compartilhados e Especificações Técnicas v0.1
- OPS v0.1: AIO-OPS-CONTRACT-001 — Contratos Operacionais Integrados v0.1 (Rascunho)
- IEE-P0-PACK v0.1: AIO-IEE-P0-PACK-001 — Contratos, Evidence Graph e Deduplicação v0.1
Parecer e proposta documental apenas. Não houve execução de código, schema, fixtures, testes, runtime, integração ou migração.

> 🗄️ **SUPERADO — NS-1.2**
Substituído por `AIO-TECH-CONTRACT-001 — Reconciliação v0.2.9-draft`
Estado: histórico. Mantido como evidência; não é a versão válida.
Marcado em 2026-11-07.


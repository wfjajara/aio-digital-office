# AIO-TECH-AUDIT-007 — Auditoria Independente da v0.2.7

Tipo: Auditoria documental independente da AIO-TECH-CONTRACT-001 v0.2.7-draft
Data: 2026-10-30
Estado: PARECER DOCUMENTAL — NÃO É RATIFICAÇÃO DE OWNERS — NÃO É TESTE DE SOFTWARE

# 1. Parecer executivo

NÃO APTO PARA RATIFICAÇÃO FINAL OU CONGELAMENTO DE SCHEMA.

A v0.2.7 melhora a separação de estados, define mais transições e apresenta matriz de crash points e template de DestinationContract. Contudo, persiste um bloqueador lógico direto na sequência Task/Attempt, além de lacunas materiais no protocolo de recuperação e na prova de ausência em destinos. Resultado desta rodada: 3 bloqueadores, 5 achados altos e 2 médios. Nenhum achado encerrado.

Esta é auditoria documental. Não foram executados parser, JSON Schema, fixtures, testes, runtime, banco, broker ou chamadas a destinos reais.

# 2. Bloqueadores

## AUD7-01 — Deadlock lógico na transição Task/Attempt

A v0.2.7 define READY → IN_PROGRESS somente depois de Cycle OPEN e primeira Attempt RUNNING confirmados. Porém, a seção Attempt exige RUNNING somente quando Task já está IN_PROGRESS. As duas pré-condições dependem uma da outra: não existe sequência válida de transições conforme escrita.

Além disso, a sequência transacional/saga (criar cycle, criar attempt, iniciar attempt, mover task) não especifica qual estado intermediário autoriza a execução sem violar o guard de RUNNING, nem define atomicidade/compensação de cada passo.

Correção necessária:

- escolher uma ordem sem circularidade, por exemplo: Task READY → IN_PROGRESS como reserva de execução; depois criar Cycle OPEN; depois Attempt RUNNING, com compensação/reconciliação se falhar; OU definir estado explícito STARTING/RESERVED e formalizar sua máquina.
- definir transação/command único, precondições, idempotência e comportamento de falha para cada transição.
- fornecer matriz completa e fixtures de transição, depois de ratificação OPS/CTO/Orquestrador e autorização de testes.
- verificar compatibilidade com o modelo de estados oficial de OPS antes de adotar nomes/semânticas.
Este defeito impede considerar AUD6-01 encerrado.

## AUD7-02 — Crash recovery ainda não é um protocolo operacional verificável

A matriz lista estados desejados, mas não define protocolo concreto para decidir se um request remoto foi enviado quando o worker cai após claim e antes de registrar SENT, nem como correlacionar tentativa, dispatch e efeito no destino. “Verificar logs/contrato” não identifica fonte autoritativa nem prova de ausência. Também não há protocolo concreto de fencing para impedir worker antigo de executar uma chamada externa depois de perder lease; fencing local não impede por si só um request já em trânsito.

Faltam:

- stack/engine/isolation e constraints reais;
- definição de quando dispatch passa a ser irrevogavelmente autorizado;
- fencing aplicado no destino ou deduplicação remota que neutralize workers obsoletos;
- protocolo de commit ambíguo e readback;
- recuperação de backup/restore e reconciliação de checkpoints;
- testes de fault injection e critérios de aceitação, sob autorização específica.
O ADR do CTO é pré-requisito, não evidência de implementação.

## AUD7-03 — CONFIRMED_NO_EFFECT permanece sem critério probatório suficiente

O DestinationContract é um template útil, mas “evidência positiva que confirma ausência” ainda não está operacionalizada. Uma leitura negativa em sistema eventualmente consistente não prova ausência; a janela, escopo de busca, completude, paginação, tombstones, retenção, filtros e autoridade da fonte precisam ser determinados por destino/operação. A tabela também permite retry após CONFIRMED_NO_EFFECT mediante policy/approval, sem exigir nova verificação imediatamente antes do retry para evitar corrida ou efeito tardio.

Correção necessária:

- definir prova de ausência por destino, com autoridade, consulta completa, consistency model, visibility window, paginação, tombstones e cutoff;
- definir validade temporal da prova e re-read/revalidation imediatamente antes do retry;
- definir se retry reutiliza a mesma operation/idempotency key ou cria operação compensatória, e sob quais condições;
- se não houver prova contratual, permanecer OUTCOME_UNKNOWN e proibir retry automático.
Nenhum destino real foi fornecido/ratificado; não é possível declarar este bloqueador resolvido.

# 3. Achados altos

- AUD7-04 — Cardinalidade e concorrência: “uma attempt RUNNING por cycle no perfil padrão” não define perfis alternativos, constraints, lock/lease, corrida de criação de cycles e comportamento de duplicidade.
- AUD7-05 — Dispatch/effect: falta máquina formal de dispatch e efeito; SENT, ACK, ACCEPTED, APPLIED, PARTIAL e CANCELLED não têm transições/guardas/autoridades formalizadas.
- AUD7-06 — Idempotência e replay: falta contrato de escopo e canonicalização da chave, colisão de payload, retenção, tombstone, restauração e proteção contra replay após janela de deduplicação.
- AUD7-07 — Eventos e causalidade: evento de transição é descrito, mas falta catálogo versionado, produtores/consumidores, ordering scope, epoch, causation/correlation, schema evolution, retenção e replay; reconciliar com IEE-P0-PACK e TECH v0.1.
- AUD7-08 — Compatibilidade e migração: não há inventário confirmado de consumidores, versões, payloads persistidos, adapters, dual-read/write, rollback e critérios de corte.
# 4. Achados médios

- AUD7-09 — Verification/closure: snapshot_hash é mencionado, mas não se define algoritmo, canonicalização, inclusão de evidências externas, imutabilidade, assinatura/proveniência e regra de invalidação de closure.
- AUD7-10 — Escalonamento e intervenção: ESCALATED e MANUAL_REVIEW não definem owner obrigatório, SLA, fila, segregação de funções, autoridade, timeout e retorno autorizado.
# 5. Reavaliação de achados anteriores

- AUD6-01: NÃO ENCERRADO; permanece PARCIAL e agora tem contradição de transição identificada em AUD7-01.
- AUD6-02: NÃO ENCERRADO; permanece PARCIAL, detalhado em AUD7-02.
- AUD6-03: NÃO ENCERRADO; permanece PARCIAL, detalhado em AUD7-03.
- AUD6-04 a AUD6-10: permanecem ABERTOS; relacionados aos achados AUD7-04 a AUD7-10.
- Achados AUD5/AUD4 herdados permanecem conforme registros anteriores; nenhum encerrado por inferência.
# 6. Plano de correção recomendado

1. Corrigir primeiro AUD7-01: remover o ciclo lógico Task/Attempt e obter revisão OPS/CTO/Orquestrador.
1. CTO deve produzir ADR baseado no stack realmente existente, com fencing, crash recovery, commit ambíguo e backup/restore.
1. Owners de destinos + Risk devem instanciar DestinationContracts com critérios demonstráveis de presença/ausência e janela de validade.
1. Especificar máquinas de Dispatch/Effect, cardinalidade, idempotência, eventos e compatibilidade.
1. Produzir nova revisão documental e submeter a auditoria independente.
1. Só depois de parecer favorável, ratificações e autorização específica: JSON Schema, fixtures e testes.
1. Persistência, migração, runtime, integração, enforcement, deploy e produção continuam exigindo autorizações próprias.
# 7. Estado e limites

- Resultado: NOT_READY_FOR_RATIFICATION / SCHEMA_FREEZE_BLOCKED.
- Bloqueadores: AUD7-01, AUD7-02, AUD7-03.
- Altos: AUD7-04 a AUD7-08.
- Médios: AUD7-09 e AUD7-10.
- Ratificações CTO/OPS/Orquestrador/Segurança/owners: não obtidas.
- JSON Schema: não criado.
- Fixtures/testes: não executados.
- Runtime, persistência, migração, integração, enforcement, deploy e produção: não executados/não autorizados.
- Natureza: auditoria documental; não comprova comportamento de software/destinos.
# 8. Fontes examinadas

- AIO-TECH-CONTRACT-001 — Reconciliação v0.2.7-draft
- AIO-TECH-AUDIT-006 — Auditoria Independente da v0.2.6
- AIO-TECH-CONTRACT-001 — Reconciliação v0.2.6-draft
- AIO-TECH-AUDIT-005 — Auditoria Independente da v0.2.5
Nova auditoria independente. Fontes anteriores preservadas.


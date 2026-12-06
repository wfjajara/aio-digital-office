# AIO-TECH-AUDIT-008 — Auditoria Independente da v0.2.8

Identificador: AIO-TECH-AUDIT-008
Objeto: AIO-TECH-CONTRACT-001 v0.2.8-draft
Data: 2026-10-30
Natureza: revisão documental independente.

# Parecer

NÃO APTO PARA RATIFICAÇÃO FINAL OU CONGELAMENTO DE SCHEMA.

A v0.2.8 remove a circularidade direta entre READY → IN_PROGRESS e Attempt RUNNING por meio do estado Task.STARTING. A sequência proposta é ordenável e impede dispatch durante STARTING. Entretanto, ainda faltam garantias operacionais e ratificações. Resultado: 2 bloqueadores, 4 achados altos e 2 médios. Nenhum encerrado.

# Escopo

Revisão documental da v0.2.8, v0.2.7, AUDIT-007 e do rascunho OPS v0.1. Não foram examinados código, banco, filas, logs, destinos externos ou consumidores reais. Não foram executados testes.

# Bloqueadores

## AUD8-01 — Reserva exclusiva e concorrência não especificadas

A transição READY → STARTING exige reserva exclusiva, mas não define mecanismo de serialização de requisições concorrentes, autoridade persistida, lease, renovação, fencing ou comportamento de worker antigo após recuperação.
Correção exigida: ADR CTO deve definir mecanismo verificável de reserva, fencing, recuperação após failover e testes de corrida, antes de qualquer implementação.

## AUD8-02 — Retorno STARTING → READY sem prova operacional de ausência

A proposta permite voltar a READY após comprovar ausência de dispatch/efeito pendente, mas não define destino consultado, autoridade, consistência, janela de visibilidade, paginação, tombstones, retenção ou validade temporal da leitura. Uma consulta negativa eventual não prova ausência.
Correção exigida: DestinationContract concreto por destino/operação. Sem prova contratual, manter estado bloqueado/UNKNOWN e proibir retorno automático a READY.

# Achados altos

## AUD8-03 — Máquina de estados incompleta

A matriz cobre apenas o início. Faltam guardas completas, atores, eventos e efeitos para transições de Task, Cycle, Attempt, Verification, dispatch, effect e reconciliation. Faltam regras para BLOCKED/CANCELLED/FAILED após Cycle OPEN e retomada após ESCALATED.

## AUD8-04 — Idempotência sem contrato durável completo

start_command_id não tem escopo de unicidade, armazenamento, retenção, canonicalização do fingerprint, concorrência, restauração e política de replay definidos.

## AUD8-05 — Fronteira durável entre Attempt RUNNING e Task IN_PROGRESS

A ordem é definida, mas não o protocolo para crash entre os passos. Dispatch está corretamente proibido até IN_PROGRESS, porém recuperação, consistência de leitura e persistência dependem de ADR não criado.

## AUD8-06 — Retomada após ESCALATED

Não estão definidos autoridade, fechamento/reconciliação do ciclo anterior e prevenção de duas retomadas concorrentes.

# Achados médios

## AUD8-07 — Mapeamento OPS

Falta tabela aprovada entre estados técnicos e estados operacionais. Ratificações OPS e Orquestrador pendentes.

## AUD8-08 — Evidência e fechamento

Faltam algoritmo/canonicalização do snapshot, proveniência, imutabilidade, invalidação e relação com o estado final.

# Reavaliação AUD7

- AUD7-01: melhoria documental substancial; circularidade direta removida, mas não encerrado por falta de guardas, concorrência e recuperação completas.
- AUD7-02: não encerrado; durabilidade, fencing e recuperação dependem do ADR.
- AUD7-03: não encerrado; prova de ausência e contratos concretos continuam ausentes.
- AUD7-04 a AUD7-10: abertos; parcialmente refinados por AUD8-03 a AUD8-08.
- Achados AUD6/AUD5/AUD4: permanecem conforme histórico; nenhum encerrado por inferência.
# Gates requeridos

1. CTO: ADR de reserva, persistência, fencing, recuperação, idempotência e migração.
1. OPS e Orquestrador: ratificar STARTING e tabela de mapeamento.
1. Segurança/Risk: revisar autorização, concorrência e fail-closed.
1. Owners dos destinos: fornecer contratos concretos de operação e readback.
1. Equipe técnica: somente após autorização separada, produzir matriz executável, fixtures e testes.
1. Auditor independente: reavaliar cada achado com evidências.
# Estado e limites

AUDIT-008: revisão documental.
AUD8-01/AUD8-02: bloqueadores.
AUD8-03 a AUD8-06: altos.
AUD8-07/AUD8-08: médios.
Ratificações não apresentadas. ADR não criado. JSON Schema não criado. Fixtures/testes não executados. Runtime, persistência, migração, integração, enforcement, deploy e produção não executados nem autorizados.

Conclusão: V0_2_8_DOCUMENT_REVIEWED / NOT_READY_FOR_RATIFICATION / SCHEMA_FREEZE_BLOCKED / IMPLEMENTATION_NOT_AUTHORIZED.

Fontes: v0.2.8-draft; v0.2.7-draft; AUDIT-007; OPS v0.1. Todas as fontes anteriores permanecem preservadas.


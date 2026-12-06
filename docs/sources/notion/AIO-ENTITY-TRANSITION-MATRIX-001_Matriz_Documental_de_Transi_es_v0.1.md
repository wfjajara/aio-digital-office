# AIO-ENTITY-TRANSITION-MATRIX-001 — Matriz Documental de Transições v0.1

**Identificador:** AIO-ENTITY-TRANSITION-MATRIX-001
**Versão:** v0.1
**Data:** 2026-11-06
**Projeto:** AIO Digital Office / AIO Hub
**Natureza:** MATRIZ DOCUMENTAL DE TRANSIÇÕES — DRAFT / NÃO NORMATIVA / NÃO RATIFICADA
**Fonte-base:** AIO-ENTITY-STATE-CROSSWALK-001 v0.1
**Método:** append-only; evidência-first; preservar fontes; UNKNOWN explícito.

## 1. Objetivo e regra de interpretação

Detalhar as transições e os requisitos de guarda, autoridade, evento, efeito permitido, evidência, falha/crash e recuperação que estão descritos nas fontes recuperadas.

Esta matriz:

- não escolhe entre Variante A e Variante B;
- não transforma requisitos propostos em mecanismos implementados;
- não cria enums próprios para entidades quando a fonte não os define;
- não presume autoridade nominal, sistema de registro, evento persistido ou evidência que não esteja identificada;
- não encerra findings, REC items ou gates.
**Vocabulário de preenchimento**

- **DOCUMENTADO:** a fonte descreve expressamente a regra ou transição.
- **PARCIAL:** existe requisito, mas falta um ou mais elementos para torná-lo verificável.
- **UNKNOWN:** a fonte não permite afirmar o valor.
- **NÃO DEMONSTRADO:** requisito escrito, sem evidência de implementação ou execução.
## 2. Fontes e proveniência

- Crosswalk de entidades e estados: AIO-ENTITY-STATE-CROSSWALK-001 — Matriz Documental de Entidades e Estados v0.1
- AUD9-03..08 Normative Resolution Specification 001 — DRAFT FOR CEO RATIFICATION / NOT IMPLEMENTED / TESTS NOT RUN: AIO Hub — AUD9-03..08 Normative Resolution Specification 001
- Variante A v0.2.8 — comando lógico coordenado START_TASK_EXECUTION: AIO-TECH-CONTRACT-001 — Reconciliação v0.2.8-draft
- Variante B v0.2.8 — Task.STARTING: Untitled
- Contrato v0.2.9 — reserva, fencing e fail-closed: AIO-TECH-CONTRACT-001 — Reconciliação v0.2.9-draft
- AUDIT-009: AIO-TECH-AUDIT-009 — Auditoria Independente da v0.2.9
- AIO-OPS-CONTRACT-001 v0.1 — rascunho operacional: AIO-OPS-CONTRACT-001 — Contratos Operacionais Integrados v0.1 (Rascunho)
- Destination Contract Registry v0.1 — zero destinos confirmados no inventário: AIO Hub — Destination Contract Registry v0.1 — Initial Inventory
- Errata de proveniência da Variante A — ratificação específica NOT VERIFIED nas fontes examinadas: AIO-DOC-BLOCKER-CONSOLIDATION-ERRATA-001 — Correção de Proveniência da Variante A v0.1
As fontes técnicas são drafts e/ou especificações não ratificadas. A existência de uma transição escrita não prova sua aprovação normativa, implementação, teste ou operação.

## 3. Matriz de transições documentadas

### 3.1 Task

**Nota de variante:** TSK-01A e TSK-01B são propostas alternativas, não caminhos cumulativos. Nenhuma seleção ou ratificação é inferida nesta matriz.

### 3.2 Cycle

### 3.3 Attempt

### 3.4 Operation

A especificação AUD9-05 descreve os estados e as seguintes transições guardadas. A matriz as registra como requisitos documentais, não como fluxo implementado.

## 4. Entidades sem máquina de transições própria confirmada

As condições abaixo são requisitos/invariantes citados em documentos. Não são transições de estado próprias dessas entidades.

## 5. Matriz transversal de falhas e pontos de crash

## 6. Autoridade e eventos — limites conhecidos

1. O CEO é autoridade final para decisões reservadas, conforme governança institucional; isso não significa que o CEO execute cada transição técnica.
1. O Orquestrador Central coordena tarefas/agentes, mas não se autoaprova nem substitui o CEO.
1. P0–P4 no OPS representam níveis de permissão/autonomia; E0–E4 na especificação representam classes de risco/modo de execução. São dimensões distintas.
1. AIO-OPS-CONTRACT-001 v0.1 propõe eventos como REQUEST_RECEIVED, PLAN_CREATED, PERMISSION_CHECKED, APPROVAL_GRANTED/REJECTED/EXPIRED/REVOKED, ACTION_STARTED, ACTION_SUCCEEDED/FAILED/PARTIAL, READBACK_COMPLETED, BLOCKED, ESCALATED e TASK_CLOSED. É um contrato rascunho; a ligação exata entre esses eventos e cada entidade/transição permanece UNKNOWN.
1. Para as entidades sem máquina própria, autoridade, event type, persistência, state_version, correlação e evidência específica permanecem UNKNOWN.
1. Não foi identificada prova de execução, outbox/queue, persistência, CAS, enforcement de fencing ou readback remoto real.
## 7. Lacunas e blockers preservados

## 8. Conclusão documental

A matriz consegue detalhar parcialmente as transições de Task, Cycle, Attempt e Operation. Para Reservation, Dispatch, Effect, Verification, Reconciliation e Compensation, a evidência atual sustenta requisitos e outcomes, mas não uma máquina de estados própria completa.

A conclusão não é uma recomendação para preencher essas lacunas por desenho unilateral. Elas exigem fonte autoritativa, decisão atribuível e revisão correspondente. Até lá, UNKNOWN deve permanecer UNKNOWN e os gates existentes continuam válidos.

## 9. Estado desta entrega

- **APPROVED:** escopo documental autorizado pelo comando do CEO nesta conversa.
- **IMPLEMENTED:** matriz criada como documento separado e append-only.
- **TESTED:** NOT RUN; nenhum teste foi solicitado ou executado.
- **VERIFIED:** sujeito a readback após gravação; verificação nativa do Notion pode retornar unverified.
- **SYNCED:** não executado.
- Fontes originais: preservadas; nenhuma edição, sobrescrita, movimentação ou exclusão.
- Schema, código, testes, runtime, integração, deploy e implementação: não criados nem executados.
- Nenhuma ratificação técnica, decisão de variante ou seleção de arquitetura foi presumida.
## 10. Próxima ação documental possível

A próxima atividade documental, se autorizada, é produzir uma **matriz de evidências e oráculos por transição**: que artefato comprova cada guarda, qual fonte é autoritativa, qual cobertura é necessária, como identificar evidência stale/conflitante e quais critérios permitem declarar cada resultado. Isso não equivale a executar testes; AC-01..AC-34 permanecem NOT RUN até autorização própria.


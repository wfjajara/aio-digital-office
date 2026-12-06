# AIO-TECH-AUDIT-004 — Auditoria Independente da v0.2.4

AIO-TECH-AUDIT-004
Data: 2026-10-30
Estado: CONCLUÍDA — PARECER DOCUMENTAL INDEPENDENTE — NÃO É RATIFICAÇÃO DO CTO

Escopo: auditoria independente de AIO-TECH-CONTRACT-001 v0.2.4-draft, com leitura cruzada de v0.2.3, AUDIT-003, TECH v0.1, OPS v0.1 e IEE-P0-PACK v0.1. Nenhum código, JSON Schema, fixture executável ou runtime foi executado.

# Parecer executivo

NÃO APTO PARA RATIFICAÇÃO FINAL OU CONGELAMENTO DE SCHEMA NESTA RODADA.
A v0.2.4 melhora a precisão conceitual, mas permanecem 2 bloqueadores, 6 achados altos e 2 médios.

# Pontos positivos

- trace_sequence escolhido como único campo físico normalizado; sequence relegado a alias legado.
- Separação de namespace proprietário, projeto proprietário e alvos.
- closure_status como fonte de fechamento administrativo.
- Estados de idempotência e UNKNOWN_EFFECT reconhecidos.
- ApprovalRequirement separado de ApprovalRef.
- Classificação condicionada a catálogo de Segurança.
- Histórico de evidências preservado.
- Perfil de compatibilidade por produtor/consumidor.
- Gates de schema, integração e produção mantidos.
# Achados

## AUD4-01 — ALTO — Ordenação sem geração/epoch

Não define trace generation, failover, autoridade de alocação, atomicidade, nem garantia formal de sequência. Lacunas permitidas não distinguem perda de evento atrasado.
Correção: definir geração, chave de unicidade, autoridade, monotonicidade/contiguidade, reinício e eventos tardios. Gate CTO + Orquestrador.

## AUD4-02 — ALTO — Tenancy e cardinalidade incompletas

Não fecha quando owner_project_id é obrigatório, como namespace contém projetos, atribuição de eventos transversais e interação de GLOBAL/MULTI_PROJECT com autorização por alvo.
Correção: catálogo de namespaces, cardinalidades, isolamento e matriz produtor/proprietário/alvo. GLOBAL nunca pode contornar isolamento. Gate CTO + Orquestrador + Segurança + owners.

## AUD4-03 — BLOQUEADOR — Máquina de estados não fechada

ACTIVE não tem semântica operacional; RUNNING → ACTIVE é indefinido. CLOSED → REOPENED mistura ciclo antigo e novo. Falta matriz completa de combinações e transições, incluindo NOT_STARTED, timeout, retry e cancelamento antes/depois de efeito.
Correção: separar task_id, attempt_id e cycle_id; decidir reabertura do mesmo ciclo ou novo ciclo; definir ACTIVE ou removê-lo; publicar matriz com ator, precondições, evento, efeitos e terminalidade. Gate CTO + Orquestrador + OPS.

## AUD4-04 — ALTO — Catálogo de eventos incompleto

A lista inicial não mapeia os event_types do P0: REQUEST_RECEIVED, CONTEXT_RETRIEVED, PLAN_CREATED, PERMISSION_CHECKED, APPROVAL_REQUESTED/GRANTED/REJECTED, TASK_ASSIGNED, ACTION_STARTED/SUCCEEDED/PARTIAL/FAILED, BLOCKED, ESCALATED e TASK_CLOSED. Não distingue comando, decisão, transição e fato.
Correção: matriz alias legado → nome canônico, classe semântica, produtor, payload, precondições e depreciação. Gate owners TECH/OPS/P0.

## AUD4-05 — ALTO — Migração sem protocolo de reconciliação

Não define lote, checkpoint, dry-run, contagem, checksum, rollback/compensação, eventos parcialmente convertidos ou reconciliação sem perda. Também não fecha permission_decision, policy_version e approval_id/ref.
Correção: plano read-only, dry-run, contagens, checksum, quarentena, checkpoint, rollback e readback. Não executar migração nesta fase.

## AUD4-06 — BLOQUEADOR — Idempotência sem recuperação crash-safe

A tupla pode omitir versão de ação/contrato, conjunto de alvos normalizado, delegação e contexto de política. Reserva atômica não resolve crash após efeito remoto e antes de COMMITTED. FAILED_NO_EFFECT exige prova de ausência de efeito, não só status interno.
Correção: operação durável, fencing/lease ou equivalente, protocolo de reconciliação no destino, owner de UNKNOWN_EFFECT e critérios verificáveis para FAILED_NO_EFFECT. Se destino não oferece readback confiável, bloquear retry. Gate CTO + Orquestrador + owners de destino.

## AUD4-07 — ALTO — Quorum e identidade de aprovação

Não define contagem por pessoa/papel/organização, identidades federadas duplicadas, delegação, conflito de interesse, nem snapshot das aprovações que satisfez K_OF_N. A corrida entre revalidação e efeito permanece aberta.
Correção: quorum por principal canônico e autoridade efetiva, regras de delegação/segregação, conjunto exato de ApprovalRef e revalidação fail-closed. Gate identidade + governança + CTO.

## AUD4-08 — ALTO — Propagação de classificação

Falta propagação por derivação, agregação, transformação, saída, cache, log e Evidence Graph; também conteúdo misto e fontes legadas sem classificação.
Correção: catálogo versionado, dominância, join, incomparáveis, default restritivo, downgrade formal e propagação para derivados. Gate Segurança/Privacidade.

## AUD4-09 — MÉDIO — Identidade e locator de evidência

Não separa reference_id estável de locator mutável, redirects, autorização de acesso e verificador independente. Hash sem algoritmo/escopo/canonicalização não é comparável.
Correção: reference_id, locator_version, source_identity, hash_algorithm/hash_scope, access_decision_ref e verifier_identity.

## AUD4-10 — MÉDIO — Negociação de compatibilidade

Falta handshake, interseção de versões, registro de downgrade e proteção contra consumidor antigo ignorar campo privilegiado.
Correção: matriz produtor × consumidor × versão × event_type, resultado ACCEPT/REJECT/QUARANTINE e teste de contrato por par.

# Disposição

AUD4-01 ALTO; AUD4-02 ALTO; AUD4-03 BLOQUEADOR; AUD4-04 ALTO; AUD4-05 ALTO; AUD4-06 BLOQUEADOR; AUD4-07 ALTO; AUD4-08 ALTO; AUD4-09 MÉDIO; AUD4-10 MÉDIO.
Total: 2 bloqueadores, 6 altos, 2 médios.

# Conclusão e gates

Preservar v0.2.4 e AUDIT-004. Não congelar schema. Próxima versão documental v0.2.5-draft deve priorizar AUD4-03 e AUD4-06, sem tratar os demais como resolvidos.
Ratificação CTO/Orquestrador/Segurança/owners: pendente.
Schema normativo, migração, persistência, integração, enforcement, deploy e produção: bloqueados/não autorizados.
Código, fixtures, testes e runtime: não executados.

# Fontes

v0.2.4: AIO-TECH-CONTRACT-001 — Reconciliação v0.2.4-draft
v0.2.3: AIO-TECH-CONTRACT-001 — Reconciliação v0.2.3-draft
AUDIT-003: AIO-TECH-AUDIT-003 — Auditoria Independente da v0.2.3
TECH v0.1: AIO-TECH-CONTRACT-001 — Contratos Compartilhados e Especificações Técnicas v0.1
OPS v0.1: AIO-OPS-CONTRACT-001 — Contratos Operacionais Integrados v0.1 (Rascunho)
IEE-P0-PACK v0.1: AIO-IEE-P0-PACK-001 — Contratos, Evidence Graph e Deduplicação v0.1

Parecer documental independente; não é ratificação formal nem teste de software.


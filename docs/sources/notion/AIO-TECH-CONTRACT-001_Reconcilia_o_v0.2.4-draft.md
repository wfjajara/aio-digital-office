# AIO-TECH-CONTRACT-001 — Reconciliação v0.2.4-draft

Identificador: AIO-TECH-CONTRACT-001
Versão: v0.2.4-draft
Data: 2026-10-30
Estado: DRAFT PARA REVISÃO TÉCNICA — NÃO NORMATIVO — NÃO RATIFICADO

# Objetivo e preservação

Esta versão responde aos achados AUD3-01 a AUD3-10 de AIO-TECH-AUDIT-003. É uma proposta documental independente. Preserva integralmente v0.2.3-draft, v0.2.2-draft, auditorias e contratos de origem. Não altera fontes anteriores e não autoriza schema normativo, migração, persistência, integração, enforcement, deploy ou produção.

# 1. Representação única de sequência — AUD3-01

Proposta canônica: trace_sequence é o único campo físico no envelope normalizado. sequence é alias legado aceito somente pelo adaptador de compatibilidade na fronteira de entrada/saída.

- Se ambos chegarem com o mesmo valor, normalizar para trace_sequence e registrar que o alias foi observado.
- Se ambos divergirem, rejeitar/quarentenar o evento como SEQUENCE_ALIAS_CONFLICT; nunca escolher silenciosamente um valor.
- Se apenas sequence chegar em versão legada, adaptador converte para trace_sequence preservando schema_version e origem.
- Se apenas trace_sequence chegar em versão nova, não materializar sequence no modelo interno.
- A ordenação é definida por (trace_id, trace_sequence); unicidade proposta dentro de trace_id. Lacunas são permitidas e sinalizadas; duplicatas são conflito.
- A autoridade emissora, serialização concorrente, reinício/epoch, retries e eventos fora de ordem continuam pendentes de ratificação CTO/Orquestrador. Sem garantia de unicidade no ponto de emissão, bloquear alegação de ordenação confiável e não congelar schema.
# 2. Identidade proprietária e alvos — AUD3-02

Separar explicitamente:

- owner_namespace_id: namespace/tenant proprietário do registro; obrigatório.
- owner_project_id: projeto proprietário, quando o namespace exigir projeto; obrigatório nesse perfil.
- target_scope: objeto obrigatório para ações, com scope_type PROJECT, MULTI_PROJECT ou GLOBAL.
- target_project_ids: lista de projetos-alvo, obrigatória para PROJECT (exatamente um) e MULTI_PROJECT (um ou mais); proibida para GLOBAL salvo exceção formal de política.
- producer_id identifica quem emitiu o evento e não substitui owner_namespace_id.
Regras:
- Eventos transversais do Orquestrador são registrados no namespace proprietário institucional designado pelo catálogo aprovado; nenhum ID institucional é inventado nesta proposta.
- Projeto produtor, proprietário e alvo são dimensões distintas; não inferir uma a partir da outra.
- A ausência do namespace ou inconsistência entre owner_project_id e catálogo resulta em rejeição/quarentena.
- O catálogo de namespaces, proprietário institucional e regras multi-tenant precisam de aprovação CTO, Orquestrador e Segurança. Os nomes dos campos são propostas e não equivalem a IDs reais já cadastrados.
# 3. Máquina de estados sem CLOSED duplicado — AUD3-03

Remover CLOSED de task_status. Fonte única do fechamento administrativo: closure_status.

- task_status: PROPOSED, AUTHORIZATION_PENDING, READY, RUNNING, ESCALATED, ACTIVE, CANCELLED.
- action_status: NOT_STARTED, SUCCEEDED, PARTIAL, FAILED, BLOCKED, CANCELLED, UNKNOWN.
- verification_status: NOT_CHECKED, PENDING, VERIFIED, FAILED, STALE.
- closure_status: OPEN, CLOSED, REOPENED.
- closure_disposition: COMPLETED, ACCEPTED_PARTIAL, REMAINING_WORK_TRANSFERRED, ABANDONED_WITH_AUTHORIZATION, BLOCKED_CLOSED, FAILED_CLOSED, CANCELLED_CLOSED.
Invariantes:
- closure_status=CLOSED exige closure_disposition, close_reason, closing_actor_ref, closed_at, acceptance_ref ou autorização de dispensa e evidências/readback conforme política.
- CLOSED nunca altera action_status e nunca converte PARTIAL, FAILED, BLOCKED ou UNKNOWN em SUCCEEDED.
- COMPLETED exige action_status=SUCCEEDED e verification_status=VERIFIED quando a política exigir verificação.
- ACCEPTED_PARTIAL exige PARTIAL e registro explícito do que falta/foi aceito.
- BLOCKED_CLOSED exige BLOCKED; FAILED_CLOSED exige FAILED; CANCELLED_CLOSED exige CANCELLED.
- UNKNOWN não pode ser encerrado como sucesso; quando houver possível efeito externo, requer readback ou escalonamento.
- Reabertura muda closure_status para REOPENED e cria novo ciclo/evento ligado ao anterior; não apaga histórico.
- Retry cria novo attempt_id e referencia retry_of; não sobrescreve tentativa anterior.
Transições propostas:
- PROPOSED → AUTHORIZATION_PENDING ou READY.
- AUTHORIZATION_PENDING → READY ou ESCALATED; aprovação negada → BLOCKED/CANCELLED conforme decisão.
- READY → RUNNING ou CANCELLED.
- RUNNING → ACTIVE, ESCALATED ou terminal action_status; timeout com efeito incerto → UNKNOWN.
- ESCALATED → READY, RUNNING, BLOCKED ou CANCELLED após decisão autorizada.
- PARTIAL/FAILED/BLOCKED/CANCELLED/UNKNOWN podem permanecer com closure OPEN até decisão explícita.
- closure CLOSED → REOPENED somente por ator autorizado e motivo; reabertura cria novo ciclo.
Esta matriz é uma proposta mínima, ainda depende de validação OPS/CTO e precisa de fixtures para cada transição válida e inválida. Nenhuma transição está implementada.
# 4. Catálogo event_type — AUD3-04

Formato canônico: namespace.domain.event_name, lowercase ASCII. Identificadores iniciais propostos:

- aio.execution.capability_checked (alias legado: CAPABILITY_CHECKED)
- aio.approval.expired (alias: APPROVAL_EXPIRED)
- aio.approval.revoked (alias: APPROVAL_REVOKED)
- aio.execution.started
- aio.execution.succeeded
- aio.execution.partial
- aio.execution.failed
- aio.execution.blocked
- aio.execution.cancelled
- aio.execution.readback_completed
- aio.execution.readback_failed
- aio.execution.retry_requested
- aio.execution.unknown_outcome
Cada entrada do catálogo deverá registrar definição, produtor autorizado, condição de emissão, payload schema/version, campos obrigatórios, transições, severidade aprovada, versão introduzida/depreciada e substituto. A lista acima é proposta inicial, não catálogo completo. Aliases só são aceitos no adaptador legado. Evento desconhecido é preservado, marcado UNSUPPORTED_EVENT_TYPE e impedido de acionar comportamento privilegiado.
# 5. Migração legada exaustiva — AUD3-05

Nenhuma migração automática será autorizada a partir da tabela parcial da v0.2.3. Criar inventário de migração com uma linha por combinação observada de campo/valor/origem/versão e colunas:
source_contract, source_version, source_field, source_value, target_field, target_value, mapping_rule_id, preconditions, ambiguity, raw_value_preserved, fixture_id, owner, approval_status.
Regras:

- Valores ambíguos, desconhecidos ou sem fixture → NEEDS_REVIEW/quarentena.
- blocked, pending, cancelled e verified nunca são mapeados apenas pelo literal.
- action/resource/scope em string só convertem com catálogo de equivalência aprovado.
- Preservar valor bruto e proveniência; não reescrever histórico.
- A matriz exaustiva ainda precisa ser extraída de OPS/TECH/P0; esta draft define o formato e guardrails, mas não afirma que o inventário foi concluído.
# 6. Idempotência — AUD3-06

Definir identidade lógica proposta como tupla:
(owner_namespace_id, principal_id/effective_actor_id, action_type, resource_namespace, resource_id, idempotency_key).
O fingerprint versionado inclui target_scope, parâmetros normalizados e payload relevante; algoritmo/serialização canônica precisam ser ratificados antes do uso.
Estados de registro propostos: RESERVED/IN_PROGRESS, COMMITTED, FAILED_NO_EFFECT, UNKNOWN_EFFECT.

- Reserva da chave deve ser atômica antes do efeito.
- Chave/fingerprint igual com COMMITTED retorna referência ao resultado original e não repete o efeito.
- Chave igual com fingerprint diferente → IDEMPOTENCY_CONFLICT.
- Chave em IN_PROGRESS → aguardar/consultar registro; nunca iniciar efeito concorrente.
- FAILED_NO_EFFECT permite retry apenas conforme política e novo attempt_id, mantendo chave/linhagem.
- UNKNOWN_EFFECT exige readback no destino; não repetir enquanto o efeito não for esclarecido.
- Crash entre efeito e commit requer reconciliação do destino antes de qualquer retry.
- Retenção deve impedir reutilização enquanto replay ainda puder duplicar efeito; prazo por classe de risco depende do owner.
Sem armazenamento atômico e teste de concorrência/crash/readback, ações com risco de duplicação permanecem bloqueadas. Desenho, armazenamento e testes não implementados.
# 7. ApprovalRef e corrida — AUD3-07

Separar ApprovalRequirement de ApprovalRef:

- ApprovalRequirement: requirement_id, role/authority, policy_id/version, quorum, composition (AND/OR/K_OF_N), constraints, validity_policy.
- ApprovalRef: approval_id, requirement_id, approver_ref, decision, decision_at, action/resource/target_scope, limits, policy_id/version, valid_from/until, revocation_ref, evidence_refs e source_record_ref.
Regras:
- Quorum e composição devem estar explícitos na policy; não inferir AND/OR por contagem.
- Aprovação duplicada para o mesmo requirement não aumenta quorum, salvo política explícita.
- Substituição de aprovador exige autorização e registro da substituição.
- Alteração de policy/version, ação, recurso, alvo, limites ou contexto material invalida a aprovação anterior conforme policy e exige nova decisão.
- Revalidar identidade, autoridade, expiração e revogação no ponto mais próximo possível da execução.
- Se não houver mecanismo para reduzir a janela entre verificação e efeito, a operação deve ser bloqueada ou escalada; não alegar atomicidade inexistente.
- Conflito entre status agregado e referências individuais invalida a autorização.
Owner de identidade, CTO e governança devem ratificar modelo, quorum e fonte autoritativa.
# 8. Classificação — AUD3-08

Não definir uma ordem inventada por nomes de enum. Segurança/Privacidade deve fornecer catálogo versionado de classificação e relação de dominância.

- A classificação efetiva é o join mais restritivo segundo a lattice aprovada.
- Se níveis forem incomparáveis, aplicar política conservadora definida por Segurança; até lá, marcar CLASSIFICATION_CONFLICT e bloquear divulgação/uso ampliado.
- Ausência, desconhecido ou valor inválido não reduz proteção; aplicar perfil restritivo de quarentena.
- A classificação de referência, payload e envelope deve ser reconciliada; a mais restritiva prevalece apenas quando a relação estiver definida no catálogo.
- Limites de payload, retenção, mascaramento e acesso permanecem decisões de Segurança/Privacidade.
Sem catálogo aprovado, schema de classificação bloqueado.
# 9. Reference/EvidenceRef — AUD3-09

Cada transição de estado gera evento imutável com actor/verifier, timestamp, locator_ref, access_scope, source_version/hash quando efetivamente obtidos, freshness_policy_ref e motivo.

- VERIFIED é relativo a uma versão/hash e critério específicos; não é estado eterno.
- VERIFIED → STALE é permitido sem apagar verificação histórica.
- REVOKED/UNAVAILABLE não apagam READ/VERIFIED anteriores; registram a condição atual separadamente.
- Acesso autorizado não implica conteúdo lido; conteúdo lido não implica verificação.
- Locators devem ser tipados e estáveis; URL temporária/token não é identificador persistente.
- Freshness é definida por tipo de evidência e owner da fonte; sem TTL inventado.
- Histórico de estados é append-only no desenho proposto.
Transições, resolver e integração não implementados.
# 10. Compatibilidade — AUD3-10

Definir perfil de capacidades por produtor e consumidor: contract_name, supported_major, supported_minor_range, accepted_event_types, unknown_field_policy, privileged_field_policy e adapter_version.

- Campo desconhecido não privilegiado pode ser ignorado somente se o perfil e a versão autorizarem explicitamente.
- Campo desconhecido que afete identidade, autorização, escopo, classificação, integridade ou execução causa rejeição/quarentena.
- Consumidor deve declarar versão e perfil; ausência implica modo restritivo.
- Aliases são tratados apenas pelo adaptador versionado e têm data de retirada/owner.
- Depreciação requer aviso, período de coexistência aprovado, métricas de consumidores e plano de retirada.
- Major incompatível exige consumidor compatível; minor não pode alterar semântica privilegiada; patch não altera semântica.
Matriz real de consumidores e janela de suporte ainda precisam ser inventariadas.
# 11. Matriz de fechamento AUD3-01..AUD3-10

AUD3-01: proposta de campo canônico único; autoridade/concorrência pendentes.
AUD3-02: proposta de namespace proprietário e alvos separados; catálogo pendente.
AUD3-03: proposta de fonte única para fechamento; validação OPS/CTO e fixtures pendentes.
AUD3-04: identificadores iniciais propostos; catálogo completo pendente.
AUD3-05: estrutura de inventário definida; extração exaustiva pendente.
AUD3-06: identidade e estados de idempotência propostos; atomicidade/readback pendentes.
AUD3-07: requisitos e instâncias de aprovação separados; quorum/autoridade pendentes.
AUD3-08: exige lattice de Segurança; bloqueado até catálogo aprovado.
AUD3-09: histórico e transições propostos; resolver/freshness pendentes.
AUD3-10: perfis de compatibilidade propostos; matriz real de consumidores pendente.
Todos permanecem PROPOSTA ou PARCIAL; nenhum achado é declarado encerrado.

# 12. Gates

1. Ratificação individual do CTO formalmente nomeado.
1. Decisão do Orquestrador sobre ordenação, estados, retries e idempotência.
1. Segurança/Privacidade aprova classificação, payload, acesso e retenção.
1. Owner de identidade ratifica ApprovalRequirement, autoridade e revogação.
1. Owners OPS/TECH/P0 validam catálogo e mapeamento legado exaustivo.
1. Revisão cruzada independente da v0.2.4 após fechamento das decisões.
1. Somente após os gates e autorização própria avaliar JSON Schema local isolado.
1. Fixtures, testes de contrato, integração, persistência e runtime são etapas distintas e exigem autorização correspondente.
# 13. Estado de execução

v0.2.4-draft: PREPARADA COMO PROPOSTA DOCUMENTAL.
AUD3-01..AUD3-10: TRATADOS COMO PROPOSTAS; NÃO ENCERRADOS.
Fontes anteriores: PRESERVADAS.
Ratificação CTO/Orquestrador/Segurança/owners: PENDENTE.
Inventário legado exaustivo: PENDENTE.
JSON Schema normativo: BLOQUEADO.
Fixtures/testes atualizados: NÃO EXECUTADOS.
Runtime/integração/persistência/migração/enforcement: NÃO EXECUTADOS / NÃO AUTORIZADOS.
Produção: NÃO AUTORIZADA.

Conclusão: V0_2_4_DRAFT_PREPARED / AUD3_FINDINGS_ADDRESSED_AS_PROPOSALS / RATIFICATION_PENDING / SCHEMA_BLOCKED.

# 14. Proveniência

- v0.2.3-draft: AIO-TECH-CONTRACT-001 — Reconciliação v0.2.3-draft
- AIO-TECH-AUDIT-003: AIO-TECH-AUDIT-003 — Auditoria Independente da v0.2.3
- v0.2.2-draft: AIO-TECH-CONTRACT-001 — Reconciliação v0.2.2-draft
- AIO-TECH-AUDIT-002: AIO-TECH-AUDIT-002 — Auditoria Independente da Reconciliação v0.2.2
- TECH v0.1: AIO-TECH-CONTRACT-001 — Contratos Compartilhados e Especificações Técnicas v0.1
- OPS v0.1: AIO-OPS-CONTRACT-001 — Contratos Operacionais Integrados v0.1 (Rascunho)
- IEE-P0-PACK v0.1: AIO-IEE-P0-PACK-001 — Contratos, Evidence Graph e Deduplicação v0.1
- IEE-IMPL-001: Untitled
Parecer documental apenas. Nenhum código, schema, fixture, teste, runtime ou integração foi executado.

> 🗄️ **SUPERADO — NS-1.2**
Substituído por `AIO-TECH-CONTRACT-001 — Reconciliação v0.2.9-draft`
Estado: histórico. Mantido como evidência; não é a versão válida.
Marcado em 2026-11-07.


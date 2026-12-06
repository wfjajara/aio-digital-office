# AIO-TECH-CONTRACT-001 — Reconciliação v0.2.3-draft

**Identificador:** AIO-TECH-CONTRACT-001
**Versão:** v0.2.3-draft
**Data:** 2026-10-30
**Estado:** DRAFT PARA REVISÃO TÉCNICA — NÃO NORMATIVO — NÃO RATIFICADO
**Objeto:** revisão da reconciliação v0.2.2-draft após AIO-TECH-AUDIT-002
**Autoridade arquitetural:** ARQ-001; Orquestrador Central como autoridade única de coordenação; AIO Hub como interface executiva.

## 1. Objetivo e preservação

Esta revisão responde aos dez achados AUD-01 a AUD-10 da auditoria independente da v0.2.2-draft.

- v0.2.2-draft, TECH v0.1, OPS v0.1, IEE-P0-PACK v0.1 e AIO-TECH-AUDIT-002 permanecem preservados.
- Esta página é uma nova versão de trabalho; não altera versões anteriores.
- Não é contrato normativo, não é ratificação do CTO e não comprova compatibilidade com runtime.
- Não autoriza JSON Schema normativo, migração, persistência, integração, enforcement, deploy ou produção.
- As decisões assinaladas como pendentes exigem confirmação do CTO formalmente nomeado e, conforme o assunto, do Orquestrador, Segurança/Privacidade e owners das fontes.
## 2. Decisões de compatibilidade propostas

Para evitar uma quebra silenciosa dos contratos anteriores, esta versão propõe uma fase de compatibilidade explícita:

1. Campos mínimos já exigidos pelo P0/OPS/TECH permanecem obrigatórios durante a fase de compatibilidade, salvo alteração formal aprovada.
1. O envelope v0.2.3 separa conceitos, mas não elimina campos legados sem tabela de migração e versão de consumidor.
1. Um consumidor não deve interpretar silenciosamente valores desconhecidos, aliases ou campos ausentes.
1. Eventos legados não são reescritos; são interpretados por adaptador versionado, com origem e versão preservadas.
1. Nenhuma compatibilidade é declarada comprovada até fixtures e testes de contrato executados.
## 3. Envelope comum — proposta

### 3.1 Identidade do projeto e escopo

Para resolver AUD-02 sem tornar eventos globais incompatíveis com o contrato anterior:

- project_id continua obrigatório e identifica o projeto proprietário/namespace no qual o evento é registrado; não significa, por si só, o alvo ou amplitude da ação.
- scope_type=PROJECT exige scope.project_id igual ao project_id, salvo quando houver separação formal entre projeto proprietário e projeto-alvo documentada no objeto scope.
- scope_type=GLOBAL indica alcance global da ação dentro dos limites aprovados, mas o evento continua pertencendo a um projeto/namespace proprietário identificado por project_id.
- project_id ausente ou divergente é inválido e deve ser rejeitado/quarentenado.
- O valor e registro do namespace/plataforma que representa o escopo global precisam ser confirmados pelo CTO; não inventar um ID reservado.
### 3.2 Sequência e autoridade

- sequence permanece obrigatório para eventos de execução, preservando P0/OPS/TECH.
- trace_sequence é o nome canônico proposto; durante compatibilidade, sequence e trace_sequence devem ser iguais.
- O Orquestrador Central é o candidato a autoridade de atribuição da sequência por trace, mas essa atribuição só pode ser ratificada se a arquitetura garantir monotonicidade, unicidade e serialização no escopo do trace.
- Se o runtime não puder garantir isso, o contrato não deve declarar monotonicidade; será necessária decisão formal de mudança do requisito P0 antes de retirar a obrigatoriedade.
- producer_sequence é independente e opcional, com epoch/generation se houver reinício.
- Lacunas, duplicatas e eventos atrasados são sinalizados; não se inventa ordem global a partir de timestamps.
## 4. AUD-01 — Fechamento da sequência P0

**Proposta de resolução:** preservar sequence obrigatório para eventos de execução. trace_sequence passa a ser nome canônico, com alias compatível sequence durante a migração. Os dois campos, quando presentes, devem ser iguais.

**Gate:** CTO + Orquestrador devem confirmar a autoridade emissora, serialização por trace, concorrência, reinício, epoch e comportamento de retry. Sem garantia demonstrada, não congelar schema nem declarar monotonicidade operacional.

## 5. AUD-02 — Fechamento de project_id e GLOBAL

**Proposta de resolução:** project_id continua obrigatório como namespace proprietário do evento, inclusive quando scope_type=GLOBAL. scope descreve o alcance da ação; project_id descreve a propriedade/namespace do registro.

**Gate:** CTO e owner de arquitetura devem aprovar semântica e catálogo de namespaces. Ações globais não podem contornar isolamento por projeto. Não criar ID reservado sem registro oficial.

## 6. AUD-03 — Migração de action, resource, scope e status

### 6.1 Estruturas tipadas

- action: { action_type, action_name, parameters_ref? }.
- resource: { resource_type, namespace, resource_id }.
- scope: { scope_type, project_id?, boundary?, constraints? }.
- Strings legadas são aceitas somente pelo adaptador legado versionado; não são equivalentes automaticamente aos objetos tipados.
### 6.2 Mapeamento inicial de status legado

Mapeamento de status genérico exige contexto do evento. Se não houver informação suficiente para separar verificação, ação, aprovação e tarefa, o registro é colocado em quarentena para revisão; não escolher a interpretação mais conveniente.

### 6.3 Mapeamento de action/resource/scope

**Gate:** catálogo de migração completo, com fixtures válidas e inválidas para todos os valores existentes em OPS, TECH e P0, antes do schema normativo.

## 7. AUD-04 — Idempotência

Para operações com risco de efeito repetido, idempotency_key é obrigatória e deve ser validada atomicamente no ponto de execução/commit.

Proposta de escopo composto:

- producer_id ou principal autorizado;
- action_type;
- resource namespace + resource_id;
- idempotency_key;
- janela/epoch definida pela política.
Regras:

1. Mesma chave + mesmo fingerprint de ação/recurso/escopo/payload: retornar o resultado previamente registrado, sem segundo efeito.
1. Mesma chave + fingerprint divergente: rejeitar como IDEMPOTENCY_CONFLICT; nunca reutilizar o resultado anterior para ação diferente.
1. Concorrência: reserva/commit da chave precisa ser atômica no executor; sem garantia atômica, ação protegida fica bloqueada.
1. Timeout após possível efeito: consultar fonte de destino/readback antes de retry.
1. Retenção e janela de replay devem ser definidas pela classe de operação e risco; não presumir expiração segura.
1. Retry deve referenciar operação/evento original por retry_of.
1. Testes de concorrência, replay, timeout e payload divergente são obrigatórios antes de qualquer efeito externo.
**Gate:** storage/atomicidade, retenção, fingerprint e comportamento após timeout pendentes de desenho CTO/Orquestrador. Nenhuma implementação autorizada.

## 8. AUD-05 — Classificação e payload

- classification do envelope representa a classificação efetiva do evento.
- payload.classification pode declarar classificação própria; a classificação efetiva do envelope/payload/referências é sempre a mais restritiva entre os elementos associados.
- Divergência para nível menos restritivo não reduz a classificação; registrar conflito e aplicar nível mais restritivo.
- payload.reference_only=true exige data ausente e pelo menos uma Reference válida; data presente simultaneamente é inválido.
- payload.reference_only=false exige payload.data presente e validado.
- Ausência de ambos só é válida para event_type cujo catálogo declare payload vazio.
- Segredos, tokens, credenciais e dados pessoais desnecessários não podem ser embutidos.
- Limites máximos de bytes, profundidade, itens e strings permanecem bloqueadores para schema até decisão de Segurança/Privacidade.
- Dados sensíveis permanecem na fonte autorizada; Evidence Graph e Segundo Cérebro recebem referências mínimas autorizadas, não cópias indiscriminadas.
## 9. AUD-06 — Aprovações

### 9.1 ApprovalRef e composição

ApprovalRef contém: approval_id, approver_ref, approval_status, approved_at, action, resource, scope, limits, policy_id/version, valid_from, valid_until, decision_reason, evidence_refs e source_record_ref.

- approval_refs é array; cardinalidade e composição são definidas pela política da ação.
- Na ausência de regra explícita de composição, múltiplas aprovações exigidas são AND: todas devem estar válidas e concedidas.
- OR só é permitido quando policy_id/version declarar explicitamente essa regra.
- approval_status no envelope é derivado: GRANTED apenas quando todas as aprovações exigidas estão válidas; PENDING se alguma está pendente; REJECTED/EXPIRED/REVOKED/INVALIDATED se qualquer condição aplicável bloquear.
- Divergência entre status agregado e qualquer ApprovalRef invalida o evento.
- A identidade e autoridade do aprovador devem ser verificadas contra fonte autoritativa no momento da decisão e antes da execução.
- Revogação/expiração deve ser revalidada antes de executar; cópia antiga do approval record não basta.
- Mudança de ação, recurso, escopo, limite, política ou contexto de risco exige nova aprovação.
- NOT_REQUIRED só pode ser emitido com policy_id/version e decision_reason verificáveis.
**Gate:** CTO/owner de identidade/CEO governance devem ratificar composição, autoridade, readback e revogação. Esta proposta não cria autorização.

## 10. AUD-07 — Estados e fechamento administrativo

Separar três conceitos:

1. action_status: resultado técnico da ação — SUCCEEDED, PARTIAL, FAILED, BLOCKED, CANCELLED, UNKNOWN.
1. task_status: ciclo de trabalho — PROPOSED, AUTHORIZATION_PENDING, READY, RUNNING, ESCALATED, CLOSED.
1. closure_status: encerramento administrativo — OPEN, CLOSED, REOPENED.
Fechamento administrativo não altera action_status nem converte PARTIAL/FAILED/BLOCKED em SUCCEEDED.

Regras:

- CLOSED requer close_reason, responsável pelo fechamento, critério de aceite/dispensa, evidências e readback exigido.
- PARTIAL só pode ser fechado com disposition explícita: ACCEPTED_PARTIAL, REMAINING_WORK_TRANSFERRED ou ABANDONED_WITH_AUTHORIZATION; nunca como sucesso integral.
- FAILED requer resolução, retry aprovado ou encerramento administrativo com causa e impacto registrados.
- BLOCKED pode ser administrativamente encerrado como BLOCKED_CLOSED, sem alegar execução concluída.
- ESCALATED só fecha após decisão humana e destino definido.
- CANCELLED exige ator autorizado e motivo; não equivale a BLOCKED.
- Reabertura cria novo ciclo/registro ligado ao anterior; não apaga estado histórico.
- Timeout e UNKNOWN exigem readback antes de retry quando houver possibilidade de efeito externo.
Matriz completa de transições, incluindo cancelamento, timeout, retry, reabertura e concorrência, deve ser ratificada antes de schema.

## 11. AUD-08 — Catálogo versionado de event_type

Formato proposto: `<namespace>.<domain>.<event_name>`, minúsculas ASCII, estável e sem reutilização semântica.

Cada registro do catálogo deve conter:

- event_type;
- definição e condição de emissão;
- produtor autorizado;
- payload schema/version;
- campos obrigatórios;
- estados/transições relacionados;
- severidade padrão apenas se explicitamente aprovada;
- versão introduzida/depreciada;
- compatibilidade e substituto.
Catálogo inicial de reconciliação deve incluir, no mínimo, eventos já presentes em OPS/TECH/P0, incluindo CAPABILITY_CHECKED, APPROVAL_EXPIRED e APPROVAL_REVOKED, além de eventos de execução, bloqueio, readback e falha. Nomes e casing legados são aliases apenas na camada de migração.

Evento desconhecido: preservar envelope bruto, marcar UNSUPPORTED_EVENT_TYPE, não executar comportamento privilegiado e encaminhar para revisão; rejeição/quarentena conforme política.

**Gate:** catálogo completo e owners/produtores aprovados pendentes.

## 12. AUD-09 — Resolução de Reference e EvidenceRef

Reference deve distinguir:

- REGISTERED: referência registrada;
- RESOLVED: locator resolvido;
- ACCESSIBLE: acesso autorizado e disponível;
- READ: conteúdo efetivamente lido;
- VERIFIED: conteúdo/versão/hash verificados contra critério declarado;
- STALE: validade/freshness vencida;
- UNAVAILABLE: origem indisponível;
- REVOKED: acesso revogado;
- INVALID: locator ou tipo inválido.
Estados são progressivos, não presumidos. REGISTERED não implica RESOLVED; ACCESSIBLE não implica READ; READ não implica VERIFIED.

EvidenceRef acrescenta evidence_type, claim_supported, authority_status, observed_at, freshness_policy_ref, verification_method e reviewer_status. Freshness é específica ao tipo de fonte/evidência e não recebe TTL universal inventado.

- Acesso é sempre verificado separadamente.
- Hash/versão só são declarados quando efetivamente obtidos da fonte.
- URL temporária, token e segredo não são locators permanentes.
- Evidência contraditória é preservada e marcada CONFLICTING.
- Readback é uma evidência, mas sua suficiência depende do critério de aceite.
## 13. AUD-10 — Casing, tipos e versionamento

- Casing canônico de novos enums: UPPER_SNAKE_CASE.
- event_type canônico segue namespace lowercase da seção 11.
- Aliases históricos são aceitos apenas por adaptador de versão explícito; o envelope normalizado não armazena simultaneamente valores divergentes.
- Normalização não pode alterar semântica, escopo, permissão ou autoridade.
- Timestamps: RFC 3339 UTC; rejeitar valores sem timezone para campos UTC.
- Inteiros não aceitam strings numéricas; boolean, null e ausência permanecem distintos.
- Versão major incompatível exige consumidor compatível ou quarentena; minor adiciona campos/eventos não privilegiados sob política explícita; patch corrige documentação sem mudar semântica.
- A política final de compatibilidade semântica e janela de suporte depende do CTO.
## 14. Matriz de resposta aos achados AUD-01 a AUD-10

“Proposta” ou “parcial” não significa achado encerrado nem decisão ratificada.

## 15. Gates obrigatórios

1. CTO formalmente nomeado ratifica ou rejeita cada proposta AUD-01..AUD-10.
1. Orquestrador confirma sequence, cardinalidades, retries, idempotência e transições.
1. Segurança/Privacidade aprova classificação, limites, retenção, acesso e dados pessoais.
1. Owner de identidade confirma principal, delegação, aprovador e autoridade.
1. Owners das fontes confirmam locators, readback, freshness e catálogo de event_type.
1. Completar mapeamento exaustivo de todos os campos/enums legados OPS/TECH/P0.
1. Executar auditoria estática cruzada independente após ratificação das decisões.
1. Só então congelar enums e preparar JSON Schema em ambiente local isolado autorizado.
1. Validar fixtures e testes de contrato localmente; testes de integração, persistência, enforcement e produção exigem autorizações separadas.
## 16. Estado de execução

**Conclusão:** V0_2_3_DRAFT_PREPARED / AUD01_AUD10_ADDRESSED_AS_PROPOSALS / LEGACY_COMPATIBILITY_NOT_YET_PROVEN / CTO_RATIFICATION_PENDING / SCHEMA_BLOCKED.

## 17. Fontes e proveniência

- AIO-TECH-CONTRACT-001 — Reconciliação v0.2.2-draft
- AIO-TECH-AUDIT-002 — Auditoria Independente da Reconciliação v0.2.2
- AIO-TECH-CONTRACT-001 — Contratos Compartilhados e Especificações Técnicas v0.1
- AIO-OPS-CONTRACT-001 — Contratos Operacionais Integrados v0.1 (Rascunho)
- AIO-IEE-P0-PACK-001 — Contratos, Evidence Graph e Deduplicação v0.1
- Untitled
**Nota de proveniência:** proposta preparada em 2026-10-30 a partir dos documentos recuperados. Não houve alteração dos documentos de origem. A análise é documental e não prova implementação, execução, segurança ou compatibilidade de runtime.

> 🗄️ **SUPERADO — NS-1.2**
Substituído por `AIO-TECH-CONTRACT-001 — Reconciliação v0.2.9-draft`
Estado: histórico. Mantido como evidência; não é a versão válida.
Marcado em 2026-11-07.


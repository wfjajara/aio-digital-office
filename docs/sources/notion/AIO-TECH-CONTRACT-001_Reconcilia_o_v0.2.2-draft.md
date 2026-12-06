# AIO-TECH-CONTRACT-001 — Reconciliação v0.2.2-draft

**Identificador:** AIO-TECH-CONTRACT-001
**Versão:** v0.2.2-draft
**Data:** 2026-10-30
**Estado:** DRAFT PARA REVISÃO TÉCNICA — NÃO NORMATIVO — NÃO RATIFICADO
**Escopo:** AIO Digital Office, com acesso e experiência exclusivamente pelo AIO Hub
**Subordinação:** ARQ-001
**Fontes preservadas:** AIO-OPS-CONTRACT-001 v0.1; AIO-TECH-CONTRACT-001 v0.1; AIO-IEE-P0-PACK-001 v0.1; reconciliação v0.2.1-draft e auditorias documentais relacionadas.

## 1. Objetivo e limites

Esta versão trata os dez achados F-01 a F-10 registrados na auditoria final da reconciliação v0.2.1-draft. Seu objetivo é preparar uma proposta mais completa e internamente coerente para revisão do CTO formalmente nomeado.

Este documento:

- Não altera nem substitui OPS v0.1, TECH v0.1 ou IEE-P0-PACK v0.1.
- Não declara contrato canônico aprovado, schema validado ou compatibilidade de runtime.
- Não cria orquestrador, serviço, banco, painel ou aplicação independente.
- Não autoriza persistência, migração, integração, enforcement, deploy ou produção.
- Mantém decisões que dependem de evidência de runtime, arquitetura de identidade, segurança, privacidade ou capacidade do Orquestrador explicitamente abertas.
O Orquestrador Central permanece a única autoridade de coordenação. O AIO Hub permanece a interface central. Jarvis não coordena em paralelo. Fontes oficiais continuam autoridades sobre seus próprios registros.

## 2. Princípios de compatibilidade e preservação

1. Todo campo relevante dos contratos OPS/TECH deve ter destino explícito, regra condicional, extensão tipada ou justificativa formal de descontinuação.
1. Nenhuma equivalência de campos ou enums será inferida somente pela semelhança de nomes.
1. Ausência, null e valor explícito são estados distintos; não converter ausência em false, zero ou string vazia.
1. Permissão, aprovação, resultado da ação e estado da tarefa são dimensões independentes.
1. Identidade, escopo, autorização ou evidência ausentes/inválidos bloqueiam ações protegidas (fail-closed).
1. Evento registrado não prova efeito externo; efeito externo exige evidência e readback da fonte de destino.
1. Eventos históricos não são editados silenciosamente; correções são novos eventos compensatórios.
1. Nenhum papel, agente ou componente pode elevar sua própria identidade, capacidade ou permissão para VERIFIED.
1. Hashes e encadeamento criptográfico permanecem desativados até protocolo de integridade aprovado.
1. A aprovação deste rascunho não autoriza implementação nem ação externa.
## 3. Envelope comum — proposta v0.2.2

O envelope abaixo é um modelo lógico de referência. Tipos concretos, limites e enums finais dependem de ratificação.

### 3.1 Ausência, null e compatibilidade

- Campo ausente significa não fornecido/desconhecido ou não aplicável conforme regra específica; nunca assumir false.
- null só é permitido quando a definição do campo permitir explicitamente.
- Valor explícito false é distinto de ausência e null.
- Consumidor deve rejeitar, colocar em quarentena ou tratar por regra de compatibilidade documentada versões major não suportadas.
- Campos desconhecidos não podem conceder permissão, alterar escopo ou acionar comportamento privilegiado.
## 4. F-01 — correlation_id e relações de identidade

**Proposta:** manter correlation_id distinto de request_id e trace_id.

- request_id identifica uma solicitação originadora.
- task_id identifica uma unidade de trabalho criada a partir de uma solicitação.
- trace_id identifica uma execução correlacionada ponta a ponta.
- correlation_id agrupa eventos, solicitações ou traces relacionados por um processo/objetivo de negócio, podendo existir antes ou depois de um trace específico.
- event_id identifica um evento individual.
- parent_event_id expressa relação causal direta, quando conhecida.
**Invariantes candidatos:**

1. Um evento tem exatamente um event_id.
1. Um trace pode conter muitos eventos e, conforme arquitetura, várias tarefas.
1. Uma solicitação pode originar uma ou mais tarefas; a cardinalidade final deve ser confirmada com o Orquestrador.
1. correlation_id pode relacionar mais de um request_id/trace_id, mas não substitui relações pai-filho.
1. IDs externos devem manter source_system + source_record_id; não reutilizar IDs externos como IDs internos sem namespace.
1. Não inventar correlation_id se o produtor não o conhece; ausência deve ser explícita.
**Pendente CTO:** confirmar cardinalidade request↔task↔trace e se correlation_id é obrigatório em algum domínio específico.

## 5. F-02 — payload versionado, limitado e classificado

**Proposta:** reintroduzir payload como objeto estruturado e versionado, sem permitir conteúdo arbitrário ilimitado.

Campos lógicos candidatos:

Regras propostas:

- Limites máximos de bytes, profundidade, quantidade de itens e tamanho de strings devem ser definidos antes do schema normativo.
- Segredos, tokens, chaves, credenciais e dados pessoais desnecessários são proibidos.
- Payload grande/binário deve ser armazenado fora do envelope e referenciado por Reference com controles de acesso; não embutir conteúdo por conveniência.
- Classificação deve acompanhar payload e referências; ausência de classificação não autoriza leitura.
- Não copiar dados sensíveis para o Evidence Graph ou Segundo Cérebro sem base e autorização próprias.
**Pendente CTO + responsável por privacidade/segurança:** limites numéricos, enum de classificação, retenção, redação e política de acesso.

## 6. F-03 — ApprovalRef e separação de decisão

### 6.1 ApprovalRef — objeto lógico candidato

### 6.2 Regras de obrigatoriedade

- permission_decision é obrigatório para toda ação protegida avaliada.
- NOT_EVALUATED resulta em bloqueio para ação protegida.
- approval_status é obrigatório quando a política exigir aprovação ou quando houver um ciclo de aprovação registrado.
- NOT_REQUIRED só é válido com policy_id, policy_version e decision_reason que demonstrem regra explícita de dispensa.
- GRANTED não libera ação fora de action/resource/scope/limits/validity aprovados.
- Mudança material de ação, recurso, escopo, limite ou contexto de risco invalida a aprovação anterior.
- Aprovação expirada, revogada, rejeitada ou invalidada bloqueia a ação.
- ALLOW não substitui aprovação humana quando governança exigir; GRANTED não prova execução bem-sucedida.
**Pendente CTO:** definir cardinalidade de ApprovalRef (zero/um/múltiplos por evento), autoridade de emissão e forma de revogação/readback.

## 7. F-04 — consistência project_id ↔ scope

**Proposta:** scope_type e scope são a representação canônica do escopo; project_id é campo de compatibilidade/projeção para facilitar consultas e integração legada.

- Se scope_type=PROJECT, scope.project_id é obrigatório e project_id deve estar presente com o mesmo valor.
- Se os valores divergirem, rejeitar/quarentenar o evento; não escolher um silenciosamente.
- Se scope_type=GLOBAL, project_id deve estar ausente; não preencher com projeto fictício.
- GLOBAL não pode ser usado para contornar isolamento entre projetos.
- Outros tipos de escopo não serão adicionados sem caso de uso documentado, revisão de isolamento e ratificação.
**Pendente CTO:** confirmar se project_id deve permanecer no envelope como campo derivado para compatibilidade ou ser descontinuado em uma futura versão major. Até lá, divergência é inválida.

## 8. F-05 e F-07 — severity, estados e transições

### 8.1 Severity

Proposta de enum candidato: DEBUG, INFO, NOTICE, WARNING, ERROR, CRITICAL.

- severity é metadado opcional do evento, não status de tarefa ou ação.
- Ausência significa não informado; não inferir LOW/INFO.
- error_code pode sugerir severidade, mas não a define sozinho sem catálogo versionado.
- Severidade não concede permissão nem substitui prioridade de tarefa.
- Mapeamento legado deve ser explícito e versionado.
**Pendente CTO/SRE:** aprovar enum, mapeamento, uso em alertas e política de eventos sem severity.

### 8.2 Dimensões independentes

- event_type: fato ocorrido.
- permission_decision: decisão de política de permissão.
- approval_status: ciclo de aprovação humana/política.
- action_status: resultado da ação.
- task_status: ciclo de vida da tarefa.
- severity: gravidade operacional do evento.
Nenhum campo pode ser usado como substituto de outro.

### 8.3 Estados candidatos de tarefa

PROPOSED → AUTHORIZATION_PENDING → READY → RUNNING → (SUCCEEDED | PARTIAL | FAILED | BLOCKED | ESCALATED) → CLOSED.

Regras:

- CLOSED só após critério de aceite, evidência suficiente e readback exigido.
- PARTIAL exige descrição do concluído, restante, motivo e outputs; não é sucesso integral.
- BLOCKED não pode transitar diretamente para CLOSED como sucesso; exige encerramento administrativo explícito e motivo, se permitido.
- ESCALATED transfere decisão/continuidade ao responsável humano; não equivale a sucesso.
- FAILED não pode ser reclassificado como SUCCEEDED sem nova execução ou evidência corretiva.
- Transições não listadas devem ser rejeitadas ou encaminhadas para revisão; não inferir transição automática.
### 8.4 Matriz preliminar de transições

Esta matriz é proposta, não máquina de estados validada. Condições de reabertura, cancelamento, timeout, retry, concorrência e encerramento de bloqueios precisam de decisão técnica.

## 9. F-06 — sequências, produtor e concorrência

Dois campos podem coexistir, mas não são intercambiáveis:

- trace_sequence: ordenação local dentro de um trace, atribuída pelo coordenador do trace se houver garantia real.
- producer_sequence: ordenação local de eventos emitidos por um producer_id.
Regras:

1. Cada sequência deve declarar autoridade emissora, escopo de unicidade e chave de partição.
1. Monotonicidade só pode ser afirmada se o runtime a garantir.
1. Reinício do produtor deve usar epoch/generation ou outra estratégia aprovada; não reiniciar silenciosamente uma sequência no mesmo escopo.
1. Lacunas, duplicatas e eventos fora de ordem devem ser detectáveis, mas não corrigidos por reordenação especulativa.
1. Timestamps não provam causalidade global.
1. parent_event_id representa causalidade explícita; correlation_id não substitui causalidade.
1. Se não houver garantia, omitir a sequência em vez de fabricar valor.
**Pendente CTO/Orquestrador:** autoridade de atribuição, chave de partição, concorrência, reinício, epoch, reprocessamento, lacunas e eventos atrasados. Nenhuma sequência deve ser considerada garantida antes de teste de runtime.

## 10. F-08 — migração semântica de partial_result

O boolean legado será tratado apenas como dado de origem, não como verdade suficiente para determinar o estado.

Proposta de objeto:

Regras de migração:

- partial_result=true ou status legado PARTIAL → candidato a action_status=PARTIAL; exigir objeto estruturado.
- partial_result=false explícito + status de sucesso integral → candidato a SUCCEEDED, mas somente com critério de aceite e evidência/readback.
- partial_result ausente → UNKNOWN/NEEDS_REVIEW; nunca assumir false.
- partial_result=null → válido somente se schema legado permitia null; caso contrário, inválido.
- Combinações contraditórias devem ser rejeitadas/quarentenadas.
- Migração histórica exige plano separado, backup, validação, autorização e readback; este rascunho não autoriza migração.
## 11. F-09 — cardinalidade e invariantes dos IDs

IDs são imutáveis, não reutilizáveis e namespaced quando externos. Relações entre IDs devem ser verificáveis por referências, não inferidas de timestamps ou nomes.

**Pendente CTO:** confirmar cardinalidades definitivas, especialmente request↔task↔trace e approvals por ação/evento.

## 12. F-10 — catálogo Reference, EvidenceRef e ApprovalRef

### 12.1 Reference base

### 12.2 EvidenceRef

EvidenceRef estende Reference com:

- evidence_id;
- evidence_type (DOCUMENT, READBACK, TEST_RESULT, LOG, SCREENSHOT, API_RESPONSE ou enum ratificado);
- claim_supported;
- authority_status (AUTHORITATIVE, DERIVED, OBSERVATIONAL, HYPOTHESIS, UNVERIFIED);
- observed_at e freshness/validity quando conhecidos;
- integrity metadata somente quando protocolo aprovado;
- reviewer/verification status, sem promover evidência automaticamente.
### 12.3 ApprovalRef

ApprovalRef é o objeto da seção 6, vinculado a registro de decisão/autoridade, escopo, validade, limites e readback.

Regras:

- Reference não implica permissão de leitura; autorização de acesso é avaliada separadamente.
- EvidenceRef não é aprovação.
- ApprovalRef não é prova de execução.
- URLs assinadas, tokens e segredos não devem ser registrados como locators permanentes.
- Conteúdo sensível deve permanecer na fonte autorizada; preferir referência mínima.
- Relações de conflito preservam todas as fontes; não mesclar evidências contraditórias.
**Pendente CTO/Segurança:** catálogo final de ref_type, namespaces, resolução, retenção, sensibilidade e acesso.

## 13. Mapeamento de compatibilidade OPS/TECH → v0.2.2

## 14. Matriz de fechamento dos achados F-01 a F-10

**Importante:** “Tratado em rascunho” significa que há proposta explícita para revisão; não significa achado encerrado, decisão ratificada ou requisito validado.

## 15. Gates obrigatórios antes de congelar o contrato

1. CTO formalmente nomeado revisa cada decisão aberta, confirma/ajusta/rejeita e registra justificativa.
1. Orquestrador confirma cardinalidade e garantias de sequência/causalidade.
1. Segurança/privacidade define classificação, payload limits, retenção, redação e acesso.
1. Owner de identidade confirma principal, ator efetivo e delegação.
1. Owners das fontes confirmam locators, autoridade, freshness e readback.
1. Tabela de transições e compatibilidade é ratificada.
1. Auditoria estática independente verifica consistência interna e mapeamento completo.
1. Somente após os gates: congelar enums, gerar JSON Schema e validar fixtures em ambiente local isolado aprovado.
1. Testes de integração, persistência, enforcement e produção exigem autorização separada.
## 16. Estado de governança e execução

**Estado final:** V0_2_2_DRAFT_PREPARED / F01_F10_ADDRESSED_AS_PROPOSALS / SOURCE_CONTRACTS_PRESERVED / CTO_RATIFICATION_PENDING / SECURITY_REVIEW_PENDING / CANONICAL_SCHEMA_BLOCKED.

## 17. Referências de origem

- ARQ-001 — Arquitetura Consolidada do AIO Digital Office — v1.0
- AIO-OPS-CONTRACT-001 — Contratos Operacionais Integrados v0.1 (Rascunho)
- AIO-TECH-CONTRACT-001 — Contratos Compartilhados e Especificações Técnicas v0.1
- AIO-IEE-P0-PACK-001 — Contratos, Evidence Graph e Deduplicação v0.1
- Untitled
**Nota de proveniência:** este rascunho foi preparado a partir do conteúdo recuperado dessas fontes em 2026-10-30. Não constitui ratificação formal nem substitui readback posterior das fontes originais.

> 🗄️ **SUPERADO — NS-1.2**
Substituído por `AIO-TECH-CONTRACT-001 — Reconciliação v0.2.9-draft`
Estado: histórico. Mantido como evidência; não é a versão válida.
Marcado em 2026-11-07.


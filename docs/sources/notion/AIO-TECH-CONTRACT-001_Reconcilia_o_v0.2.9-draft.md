# AIO-TECH-CONTRACT-001 — Reconciliação v0.2.9-draft

Estado: DRAFT PARA REVISÃO TÉCNICA — NÃO NORMATIVO — NÃO RATIFICADO.
Data: 2026-10-30.
Base: v0.2.8-draft e AIO-TECH-AUDIT-008.

## Objetivo

Atualizar o contrato para responder aos bloqueadores AUD8-01 e AUD8-02 sem inventar stack, banco, destino, mecanismo de locking ou evidência de readback ainda não fornecidos. Esta revisão define requisitos obrigatórios e comportamento fail-closed; não afirma que a arquitetura operacional já está resolvida.

## 1. Política de reserva STARTING — requisito, não implementação

READY → STARTING somente pode ocorrer se uma autoridade de coordenação persistente aceitar atomicamente a reserva para a Task. A implementação deve demonstrar:

- unicidade da reserva ativa por task_id/cycle_id no perfil padrão;
- compare-and-set ou mecanismo equivalente de exclusão concorrente;
- owner_id, reservation_id, fencing_token monotônico e lease;
- fencing validado na persistência e no ponto de dispatch, não apenas pelo worker;
- renovação e expiração com relógio/autoridade definidos;
- worker com token antigo não pode efetuar dispatch após perda de ownership;
- recuperação de failover não pode reutilizar token ou conceder duas reservas válidas.
Nenhuma tecnologia ou engine é escolhida nesta versão. CTO deve registrar ADR com stack, isolamento, constraints, durabilidade, backup/restore e provas. Até ADR e testes aprovados, STARTING permanece especificação documental e nenhuma execução externa pode ser liberada.

## 2. Regra fail-closed para retorno STARTING → READY

A v0.2.9 remove qualquer interpretação de que uma consulta negativa genérica autoriza retornar a READY.

- Retorno automático a READY fica PROIBIDO.
- Sem DestinationContract concreto e aprovado, resultado após tentativa de dispatch ou estado ambíguo permanece OUTCOME_UNKNOWN/RECONCILIATION_REQUIRED e a Task deve ser ESCALATED ou bloqueada.
- A ausência de registro em leitura eventual, timeout, lease expirado, worker indisponível ou ausência de resposta não prova ausência de efeito.
- READY só pode ser restaurado antes de qualquer dispatch, quando a autoridade local persistente provar que nenhum dispatch foi autorizado/enfileirado/liberado e não existe operação pendente. A regra e a prova devem ser demonstradas no ADR.
- Se houve possibilidade de dispatch, é obrigatório reconciliar o destino antes de nova execução.
## 3. DestinationContract obrigatório por destino/operação

Cada contrato deve identificar:

1. destination_id e operation_type;
1. autoridade de leitura e endpoint/consulta de readback;
1. chave de correlação/idempotency key e sua unicidade/escopo;
1. consistência, janela máxima de visibilidade e cutoff;
1. paginação, filtros, tombstones, retenção e cobertura histórica;
1. semântica de confirmação positiva, ausência confirmada, parcialidade e conflito;
1. validade temporal da evidência e necessidade de re-read imediatamente antes de retry;
1. compensação permitida, owner e autorização exigida;
1. limites de retry e condições de bloqueio.
Sem contrato preenchido, revisado pelo owner do destino e ratificado por Segurança/Risk e CTO, o sistema não pode classificar CONFIRMED_NO_EFFECT. Deve manter OUTCOME_UNKNOWN e bloquear retry automático.

## 4. Requisitos de fencing e dispatch

- Dispatch exige Task IN_PROGRESS, Cycle OPEN, Attempt RUNNING, autorização válida e fencing token atual.
- STARTING nunca autoriza dispatch.
- Todo dispatch deve referenciar operation_id, attempt_id, cycle_id, dispatch_id, idempotency_key e fencing_token.
- O destino deve aceitar idempotência/fencing de forma verificável ou a operação deve ser classificada como não recuperável automaticamente.
- Se o destino não suporta fencing nem deduplicação, a política padrão é execução manual controlada, sem retry automático após outcome incerto.
## 5. Matriz de decisão para recuperação

## 6. Gates e evidências

Antes de fechar AUD8-01:

- ADR CTO aprovado;
- prova do mecanismo de reserva/fencing;
- matriz de concorrência e failover;
- testes de corrida e crash recovery, somente após autorização de teste.
Antes de fechar AUD8-02:

- DestinationContract real por operação/destino;
- evidência de autoridade, completude e validade do readback;
- política de retry/compensação ratificada;
- teste de falha/visibilidade, somente após autorização.
## 7. Estado dos achados

- AUD8-01: PARCIAL — requisitos de reserva/fencing explicitados; mecanismo e prova ausentes.
- AUD8-02: PARCIAL — retorno automático a READY proibido por padrão; DestinationContracts e provas concretas ausentes.
- AUD8-03 a AUD8-08: ABERTOS; esta revisão não os encerra.
- AUD7-01: melhoria documental mantida; não encerrado até matriz completa, guardas, concorrência e recuperação verificadas.
- AUD7-02 e AUD7-03: NÃO ENCERRADOS.
## 8. Ratificações e limites

Pendentes: CTO, OPS, Orquestrador, Segurança/Risk e owners dos destinos. Nenhuma ratificação é presumida.
ADR CTO não criado. JSON Schema não criado. Fixtures/testes não executados. Runtime, persistência, migração, integração, enforcement, deploy e produção não executados nem autorizados.

Conclusão: V0_2_9_DRAFT_PREPARED / AUD8_01_AUD8_02_PARTIALLY_ADDRESSED_DOCUMENTARILY / INDEPENDENT_REAUDIT_REQUIRED / SCHEMA_FREEZE_BLOCKED.

## Proveniência

Preservar integralmente v0.2.8-draft e AUDIT-008. Esta é uma nova revisão documental; não substitui versões anteriores.

## 10. Nota de reconciliação global — linhagem e autoridade — 2026-10-30

A revisão global identificou páginas Notion coexistentes v0.2.2, v0.2.3, v0.2.4, v0.2.5, v0.2.6, v0.2.7, v0.2.8 (duas páginas) e v0.2.9-draft. A v0.2.9 declara explicitamente como base a v0.2.8-draft e AUDIT-008; não é normativa nem ratificada. O AIO-DOC-INDEX-001 contém referência histórica de que v0.2.1 seria a única candidata de reconciliação, o que diverge da sequência de drafts posteriores agora localizados.

Esta nota registra a divergência, não promove nem revoga qualquer versão. AUDIT-009 mantém AUD9-01/AUD9-02 como bloqueadores; ADR CTO, DestinationContracts concretos e ratificações continuam ausentes. Schema freeze e implementação permanecem bloqueados/não autorizados.

**TESTE_POS2**

> ⚖️ **CANÔNICO VIGENTE — NS-1.2**
Família `AIO-TECH-CONTRACT-001` · estado: **rascunho vigente (não ratificado)**
Declarado em 2026-11-07. As versões anteriores estão marcadas como superadas; nada foi apagado.
Fonte: `ns_taxonomy.json` + `registro_autoridade.json`

## Adendo de precedência — M01 funcional, Hub Platform Runtime e autoridade de dispatch — 2026-11-23

Este AIO-TECH-CONTRACT-001 v0.2.9-draft permanece **DRAFT PARA REVISÃO TÉCNICA — NÃO NORMATIVO — NÃO RATIFICADO**. Seus requisitos de reserva STARTING, fencing, lease, dispatch, fail-closed e DestinationContract são requisitos documentais, não implementação.

M01 tem mandato funcional ratificado de **Catálogo Funcional e Coordenação de Módulos**. M01 não é scheduler/dispatcher, runtime ou autoridade de enforcement. AIO Hub é capacidade transversal institucional de inteligência, comando, controle e coordenação; Hub Platform Runtime é fronteira lógica técnica de contexto, policy/enforcement, execução e traces, ainda sem instância/SoRs/owners comprovados.

O scheduling/dispatch pertence ao motor operacional especializado e substituível sob contratos AIO; exatamente uma autoridade efetiva de scheduling/dispatch por Run. O motor pode manter seu próprio estado operacional, mas não substitui o SoR de negócio do módulo proprietário nem a autoridade de aprovação humana.

O contrato não seleciona Paperclip, AIOX, Orca ou outro motor; não escolhe banco/locking/lease provider; não congela schemas; não identifica DestinationContracts reais; não fecha AUD9-01/02; não autoriza testes, grants, credenciais, integração, gasto ou deploy. ACC-TR e TECH gates permanecem conforme P0.31.

**Fontes:** ARQ-001 — Arquitetura Consolidada do AIO Digital Office — v1.0; AIO-IF-RECON-001 — Global Interface Contract Reconciliation — v0.1 Draft; Untitled.

**Estados:** DOCUMENTED — adendo de precedência; VERIFIED — readback pendente; IMPLEMENTED — somente documentação; TESTED — não executado; SYNCED — não realizado.

## Revisão de continuidade e estado técnico — 2026-11-28

Readback documental realizado durante a preparação Phase A. A versão v0.2.9-draft permanece **DRAFT PARA REVISÃO TÉCNICA — NÃO NORMATIVO — NÃO RATIFICADO**.

- STARTING, reserva atômica, fencing, lease, dispatch e fail-closed continuam requisitos documentais; nenhum ADR/stack/mecanismo operacional foi ratificado nesta reconciliação.
- DestinationContract continua sem destino real escolhido, owner do destino, autoridade de readback ou evidência autenticada.
- ACC-TR-01..09: OPEN/NOT VERIFIED.
- AIO-IF-01..17: DRAFT / sem ratificação técnica integral.
- AUD8-01/02: parcialmente endereçados documentalmente; mecanismo e prova operacional ausentes.
- AUD8-03..08: OPEN.
- AUD9-01/02: OPEN/P0; provas locais de referência não fecham fencing no limite do efeito real nem contrato/readback de destino real.
- Nenhum schema JSON, fixture de conformance, teste runtime, migração, integração, grant, credencial, deploy ou produção foi executado nesta atualização.
**Precedência preservada:** AIO Hub institucional; M01 catálogo funcional e coordenação de módulos; Hub Platform Runtime fronteira técnica lógica; exatamente uma autoridade efetiva de scheduling/dispatch por Run, ainda não comprovada. Nenhum motor operacional é selecionado por esta nota.

**Disposição:** manter v0.2.9 como draft. Não ratificar, implementar ou promover requisitos a operação sem ADR, owners, SoRs, DestinationContracts e evidências/testes autorizados.

**Estados desta nota:** DOCUMENTED; IMPLEMENTED — somente registro append-only; TESTED — nenhum teste novo; VERIFIED — readback textual após gravação; SYNCED — não declarado.

## 11. Reconciliação de escopo — AUD9-01/02 e regime MANUAL_ONLY / ZERO DESTINATIONS — 2026-11-28

**Finalidade:** resolver a diferença de redação entre registros que descrevem AUD9-01/02 como CLOSED WITH CONDITION e registros que os descrevem como OPEN/P0, sem apagar histórico nem ampliar autorização.

### Estado por envelope de uso

### Evidências e limites

- A prova sandbox e a prova SQLite demonstram apenas o comportamento do mecanismo de referência sob fixtures; não demonstram enforcement no destino real.
- AUD9-01 não tem ADR ratificado, stack operacional aprovado, mecanismo no ponto de efeito comprovado nem testes de concorrência/failover/restore no alvo real.
- AUD9-02 não tem destino real escolhido/autorizado, DestinationContract concreto, owner do destino ou readback autoritativo.
- AUD9-03..08 permanecem OPEN conforme a matriz especializada; esta nota não os altera.
- P03-R03 permanece sem seleção entre as variantes A e B.
- O estado condicional atual não autoriza dispatch, destino real, automação, integração, grant, credencial, gasto, deploy ou produção.
### Interpretação normativa desta nota

A expressão “CLOSED WITH CONDITION” aplica-se exclusivamente ao envelope MANUAL_ONLY / ZERO DESTINATIONS. A expressão “OPEN / P0” aplica-se à homologação técnica de qualquer destino real, operação com efeito ou automação futura. Quando o escopo da frase não estiver explícito, registrar a ambiguidade e não promover o gate.

**Estado da versão:** AIO-TECH-CONTRACT-001 v0.2.9 continua DRAFT PARA REVISÃO TÉCNICA — NÃO NORMATIVO — NÃO RATIFICADO. Esta reconciliação é DOCUMENTAL e não fecha ACC-TR-01..09, AIO-IF-01..17, AUD9-01/02 para automação, nem cria ADR, schema, DestinationContract ou implementação.

## 12. Revisão técnica consolidada — pendências para ratificação — 2026-11-28

**Escopo:** revisão documental da v0.2.9-draft e de seus cross-references. Não é ratificação, ADR, implementação, teste de runtime ou autorização para destino real.

### 12.1 Achados de revisão

### 12.2 Inconsistências e correções de leitura

- AUD9-01/02 são CLOSED WITH CONDITION somente no envelope MANUAL_ONLY / ZERO DESTINATIONS; continuam OPEN/P0 para qualquer destino real, operação com efeito ou automação.
- Provas sandbox/SQLite são evidência do mecanismo de referência, não do sistema real.
- AUD8-01/02 parcialmente endereçados documentalmente não equivalem a fechamento operacional; AUD8-03..08 permanecem abertos.
- P03-R03 permanece sem escolha entre variantes A e B; esta revisão não seleciona uma.
- AIO-TECH-CONTRACT-001 v0.2.9 continua DRAFT PARA REVISÃO TÉCNICA — NÃO NORMATIVO — NÃO RATIFICADO.
- AIO-AUTH-MATRIX-001 permanece PROPOSTA DOCUMENTAL — NÃO RATIFICADA.
- Não há ADR CTO, DestinationContract real, schema freeze, fixture de conformance ou evidência de runtime aprovada.
### 12.3 Trabalho documental concluído nesta rodada

- Organizada a matriz TR-01..TR-10 para impedir que requisitos documentais sejam confundidos com capacidades implementadas.
- Explicitadas dependências entre autoridade, runtime, dispatch, destino, contratos, segurança e auditoria.
- Mantido o regime corrente MANUAL_ONLY / ZERO DESTINATIONS.
- Nenhuma versão foi substituída; nenhum requisito foi ratificado; nenhum serviço externo, gasto, grant, credencial, integração, teste de destino real, deploy ou produção foi executado.
**Estados:** DOCUMENTED — matriz de revisão; IMPLEMENTED — somente adendo documental; TESTED — não houve teste novo; VERIFIED — readback textual após gravação; SYNCED — não declarado.


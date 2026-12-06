# Hub — ADR-001 Technical Resolution & Engineering Decision Matrix v0.1 — 2026-10-31

**Identificador:** HUB-ADR001-RESOLUTION-001
**Versão:** 0.1 — proposta técnica para revisão atribuível de CTO/Engenharia
**Data:** 2026-10-31
**Projeto:** AIO Digital Office / Hub
**Fonte de autoridade:** DEC-ADR001-CEO-RATIFICATION-001
**Estado:** DOCUMENTED — PROPOSED ENGINEERING BASELINE / CTO REVIEW NOT RECEIVED / NOT IMPLEMENTED
**Escopo:** ADR-01..ADR-08; suporte à decomposição AUD9-01 e AUD9-02
**Natureza:** especificação analítica; não é parecer CTO, não é decisão tecnológica final, não é autorização de implementação.

# 1. Resultado executivo

A direção lógica Alternativa A já foi ratificada pelo CEO, dentro dos limites registrados em DEC-ADR001-CEO-RATIFICATION-001. Este documento transforma essa direção em oito decisões técnicas estruturadas, com recomendação preliminar, alternativas, critérios de decisão, dependências e evidências de aceite.

**Resultado desta etapa:** as oito decisões foram detalhadas documentalmente. Nenhuma delas pode ser marcada como tecnicamente fechada porque faltam inventário real de infraestrutura, workload, destino/operação concreto, revisão atribuível de CTO/Engenharia, pareceres de segurança/operação, e evidência de testes em ambiente durável.

A proposta mantém neutralidade tecnológica. Ela não escolhe banco, versão, cloud, provider, região concreta, fila, runtime, framework, identity provider ou ferramenta.

# 2. Autoridade, fontes e limites

## 2.1 Decisão executiva já existente

- DEC-ADR001-CEO-RATIFICATION-001: Alternativa A ratificada como direção lógica para detalhamento de engenharia.
- Single-region: orientação inicial aprovada, sem região concreta selecionada.
- Universal Tool Freedom: neutralidade e portabilidade preservadas.
- AUD9-01 e AUD9-02: OPEN / P0.
- CTO formal review: NOT RECEIVED / NOT ATTESTED.
- Engineering review: PENDING.
- Security & Risk G2: NOT STARTED.
- CFO cost review: NOT STARTED.
- QA independente: NOT STARTED.
## 2.2 Fontes internas reconciliadas

1. Hub — ADR-001 Recovery & Architecture Decision Package v1.0.
1. AIO-TOOL-G1-MATRIX-001 — Matriz de Validação Formal do CTO v1.0 (16 itens, ainda pendentes de atestação).
1. AIO-TOOL-ENG-DESIGN-001 v0.1 — desenho técnico preliminar para revisão de engenharia.
1. AIO-TOOL-G3-QA-PACK-001 v0.1 — plano de QA; testes NOT RUN.
1. Hub P0 Blocker Decomposition Register v1.0 — 18 subentregáveis AUD9-01/AUD9-02.
1. AIO HUB — FASE 2.2 — Technical Review & Decision Closure — Checkpoint 01.
1. AIO Hub — AUD9-03..08 Normative Resolution Specification 001.
1. Repositório privado wfjajara/aio-hub, checkpoint read-only de 2026-10-30: branch main, commit-base c969ca31d7a8ef70fc57eb51ff4f41061fdd60c9; checkpoint documental ff5307d9bcde831ed5a530a7b813782e603323f1 na branch audit/p0-technical-execution-checkpoint-001, PR #1 draft aberto e não mesclado.
A inspeção registrada do repositório encontrou artefatos documentais, mas nenhum runtime, migration, worker, dispatcher, adapter, CI executável ou deployment comprovado. A conclusão é limitada ao repositório/ref inspecionado e não é prova sobre ambientes externos não vinculados.

## 2.3 Limites

Este documento não altera a ratificação executiva, não substitui CTO/Engenharia, não fecha gates e não autoriza compra, gasto, contratação, provisionamento, credenciais, integração, mutação externa, migração, deploy ou produção. PRs existentes permanecem intocados.

# 3. Arquitetura lógica de referência

A proposta lógica contém:

1. **Authority Store:** autoridade persistente única por escopo protegido, responsável por estado de reserva, ownership, geração de fencing, transições e intenção de dispatch.
1. **Reservation Protocol:** aquisição atômica e renovação condicionada à posse/versão esperada; uma única reserva válida por escopo.
1. **Transactional Outbox:** intenção de dispatch gravada na mesma transação lógica que autoriza a transição para READY_TO_DISPATCH.
1. **Controlled Dispatcher/Workers:** consumidores sem autoridade autônoma para inventar ou renovar ownership; cada tentativa revalida autorização, estado, versão e token.
1. **Destination Contract Boundary:** contrato por destino/operação, com semântica de commit, idempotência, fencing, readback e reconciliação.
1. **Evidence & Reconciliation:** trilha append-only, correlação de operation/attempt/dispatch, readback autoritativo e tratamento explícito de resultado incerto.
1. **Manual-only fallback:** destinos sem enforcement, deduplicação ou readback suficiente não recebem dispatch automático com efeito.
A outbox não torna o efeito remoto atômico. A entrega pode ser at-least-once. “Exactly once” não deve ser prometido sem cooperação e prova do destino.

# 4. Matriz das oito decisões ADR

# 5. ADR-01 — Engine, versão, provider e deployment

**Pergunta:** qual autoridade de persistência e ambiente de deployment satisfazem os invariantes da Alternativa A com custo, risco, recuperação e portabilidade aceitáveis?

**Recomendação preliminar:** não escolher tecnologia nesta etapa. Primeiro produzir inventário read-only do que existe e definir workload. Depois comparar candidatos em uma matriz comum. PostgreSQL 18, CockroachDB e YugabyteDB constam apenas como candidatos preliminares em documentos anteriores; nenhum está selecionado ou comprovado como adequado. Classes gerenciadas AWS RDS, Google Cloud SQL e Azure PostgreSQL também não são escolha executiva. Neon permanece não aprovado/não disponível como opção do projeto conforme o registro existente.

**Critérios obrigatórios de comparação:**

- transações e constraints necessárias para reserva atômica;
- isolamento e comportamento sob concorrência;
- failover, eleição de primário, split-brain e monotonicidade;
- backup, PITR, restore e replay;
- disponibilidade regional e operação single-region;
- observabilidade, logs, métricas e exportabilidade;
- identidade, rede, criptografia, segregação e gestão de segredos;
- custo total com workload e retenção comparáveis;
- lock-in, reversibilidade, exportação e substituição;
- maturidade operacional e capacidade real de manutenção.
**Entradas bloqueantes:** inventário do repositório/runtime/ambiente; volume, concorrência, picos, payload, latência, retenção; jurisdição; RPO/RTO/SLO; teto de custo e análise CFO; requisitos de disponibilidade.

**Aceite ADR-01:** inventário evidenciado; workload aprovado; pelo menos duas opções comparáveis com versões e preços datados; análise de riscos e recuperação; recomendação assinada por CTO; revisão de segurança e custo; decisão executiva separada quando houver escolha de fornecedor, região ou gasto.

**Estado:** OPEN. Não há engine/provider/deployment selecionado.

# 6. ADR-02 — Transação, isolamento e aquisição atômica

**Recomendação preliminar:** modelar a aquisição como uma única operação transacional no Authority Store, com:

- escopo de reserva explicitamente canonicalizado;
- condição sobre estado/versão esperada;
- unicidade persistente por escopo protegido;
- incremento de geração/fencing na mesma fronteira transacional;
- criação de evento/outbox apenas quando a transição válida for confirmada;
- resultado inequívoco: acquired, already-owned/same-operation, conflict, blocked ou authority-unavailable.
Não prescrever SERIALIZABLE, READ COMMITTED ou outro nível sem engine definido. O CTO deve demonstrar qual combinação de isolamento, constraint, row lock/CAS ou mecanismo equivalente garante exclusividade sob concorrência e crash. A aplicação não pode confiar em “check then write” separado.

**Condições de segurança:**

- conflito de unicidade não pode ser reinterpretado como sucesso;
- atualização obsoleta deve falhar por version/CAS;
- transação abortada não pode produzir dispatch;
- commit desconhecido deve ser reconciliado por operation_id/idempotency_key, não repetido cegamente;
- relógio do cliente não decide validade de ownership.
**Aceite:** teste concorrente de N workers com exatamente um vencedor por escopo; testes de crash antes/depois do commit; transições obsoletas rejeitadas; prova em engine real selecionado; logs e readback reproduzíveis.

**Estado:** OPEN — desenho lógico proposto, sem schema físico e sem teste.

# 7. ADR-03 — Autoridade de ownership, reservation, lease e fencing

**Recomendação preliminar:** a autoridade persistente única é o Authority Store. Workers recebem concessão limitada, não autoridade. O registro lógico deve distinguir pelo menos:

- reservation_scope_id;
- operation_id e attempt_id;
- owner/workload identity;
- reservation_id;
- fencing token/generation;
- lease/renewal metadata;
- state_version;
- created/updated/expiry metadata;
- audit/evidence references.
Lease é mecanismo de expiração/recuperação de posse; não é prova suficiente para impedir worker antigo. A validade de um worker é determinada por token/geração e estado persistido. O destino ou gateway que aplica o efeito precisa rejeitar tokens obsoletos.

**Aceite:** fonte de verdade única demonstrada; worker não consegue renovar/usar posse de outro owner; perda/expiração não libera efeito sem novo token; tokens antigos rejeitados no limite de efeito; isolamento por tenant/projeto/escopo demonstrado.

**Estado:** OPEN — modelo lógico, sem runtime.

# 8. ADR-04 — Monotonicidade após failover, backup e restore

**Risco crítico:** restore de snapshot ou failover pode reintroduzir estado antigo e, portanto, token que parece válido para worker obsoleto. Incremento monotônico dentro de um banco não basta se o próprio estado puder regredir no restore.

**Recomendação preliminar:** a implementação deve provar uma destas propriedades:

1. o mecanismo de recuperação preserva uma geração monotônica que não pode regredir; ou
1. após qualquer recuperação que possa regredir estado, uma nova epoch/generation é estabelecida a partir de uma fonte de autoridade independente e segura, antes de reabrir dispatch.
Se nenhuma das propriedades puder ser demonstrada, o escopo recuperado fica em quarentena, dispatch bloqueado e operação MANUAL_ONLY até reconciliação. Não inferir monotonicidade de sequence/auto-increment, timestamp ou backup recente.

**Aceite:** cenários de failover, restore point-in-time, rollback, replay e retorno de worker antigo; prova de não regressão/reutilização; tokens pré-recovery rejeitados; evidência independente e repetível. Teste de banco isolado não substitui enforcement no destino.

**Estado:** OPEN / CRITICAL PROOF REQUIRED. Bloqueia AUD9-01.

# 9. ADR-05 — Enforcement no ponto efetivo do efeito

**Recomendação preliminar:** cada destino/operação precisa de DestinationContract próprio. O contrato define owner, identidade de serviço, semântica de commit, idempotency key, fencing capability, autoridade de readback, cobertura/paginação, consistência, janela de visibilidade, retenção/tombstones, efeitos parciais, retry e compensação.

O token precisa ser validado no componente que efetivamente aceita/commita o efeito ou em gateway autoritativo que não possa ser contornado. Validar apenas no worker, dispatcher ou API gateway genérico não prova rejeição do worker obsoleto se a mutação puder ocorrer por outra rota.

**Fallback obrigatório:** destino sem enforcement de fencing, deduplicação e readback suficientemente demonstráveis fica MANUAL_ONLY/UNSUPPORTED para mutações automatizadas. Não criar DestinationContract fictício nem assumir que um conector disponível no ChatGPT é runtime do Hub.

**Aceite:** destino e operação reais identificados; owner confirmado; contrato aprovado; teste com token atual aceito e token antigo rejeitado no limite de efeito; idempotência demonstrada; readback autoritativo positivo/negativo/parcial/conflitante; janela e tombstones cobertos.

**Estado:** OPEN — nenhum destino inicial/owner confirmado. Bloqueia AUD9-02 e parte de AUD9-01.

# 10. ADR-06 — Quorum, partição, clock e lease expirado

**Recomendação preliminar:** adotar fail-closed em qualquer situação em que não seja possível provar que a autoridade é única e atual. Worker isolado não pode continuar mutações com base em cache, lease local ou relógio próprio. Single-region é orientação inicial, mas não elimina partições de rede, failover ou perda de autoridade.

**Regras propostas:**

- sem conexão verificável à autoridade: sem nova reserva e sem dispatch;
- conflito de primário/quorum ou estado de failover desconhecido: congelar escopos afetados;
- relógio do worker não decide fencing nem ownership;
- clock skew deve ser tratado como incerteza operacional, não como autorização;
- lease expirado não prova ausência de efeito;
- renovação exige owner, reservation_id, token e state_version atuais;
- retorno de worker antigo deve ser rejeitado no limite do efeito;
- reabertura após incidente exige health check, reconciliação e autorização conforme policy.
**Aceite:** matriz determinística para partição, perda de quorum, failover, clock skew, lease expirado, retorno tardio e indisponibilidade do destino; evidência de bloqueio seguro e recuperação.

**Estado:** OPEN — failure model depende de engine/provider e revisão OPS/Security.

# 11. ADR-07 — Outbox, dispatch e crash recovery

**Recomendação preliminar:** a intenção de dispatch deve ser gravada na mesma transação lógica que autoriza READY_TO_DISPATCH. O dispatcher lê outbox durável e faz claim atômico/idempotente. Antes do efeito, revalida approval, policy, identity, contract version, operation state, reservation e fencing. O destino recebe idempotency key estável para a mesma intenção.

**Janelas de falha obrigatórias:**

1. crash antes da transação: nenhuma reserva/dispatch válido;
1. crash durante transação: commit/rollback reconciliável;
1. commit confirmado, dispatcher ainda não leu: outbox preserva intenção;
1. dispatcher faz claim e cai antes de enviar: claim recuperável sem perder identidade;
1. request enviado, resposta perdida: OUTCOME_UNKNOWN, sem retry de efeito;
1. efeito confirmado no destino, processo cai antes de persistir readback: reconciliar por chave/consulta autoritativa;
1. resposta positiva sem readback suficiente: não declarar CONFIRMED_COMMITTED;
1. duplicata de evento/outbox: idempotência impede duplicação de intenção e efeito conforme contrato.
**Estados separados:** execution state, dispatch state, effect state e evidence state. STARTING/RESERVED não liberam efeito. OUTCOME_UNKNOWN, PARTIAL_EFFECT e CONFLICTING_EVIDENCE bloqueiam retry automático.

**Aceite:** testes de crash em cada janela, outbox sem perda, claim idempotente, deduplicação, readback e reconciliação; nenhum efeito duplicado dentro das garantias do contrato.

**Estado:** OPEN — desenho proposto, sem dispatcher/runtime.

# 12. ADR-08 — Backup, restore, replay, RPO/RTO

**Recomendação preliminar:** estabelecer estratégia de backup e recuperação somente após workload, criticidade e requisitos de negócio serem definidos. A estratégia deve incluir backup consistente, PITR quando suportado, criptografia, controle de acesso, retenção, exportação, checksums/manifestos, restore isolado, runbooks, replay controlado e validação de integridade.

RPO, RTO, SLO, retenção e janela de recuperação permanecem NOT DEFINED. Não inventar metas. CFO/CEO aprovam custo e risco residual depois de opções concretas.

**Regra crítica:** restore/replay de projeção read-only pode reconstruir estado derivado, mas não pode reexecutar adapters/efeitos externos. Replay de efeito externo é proibido por padrão e requer nova aprovação, identidade, contrato, fencing e evidência. Se restore puder regredir token, ADR-04 deve bloquear dispatch até nova epoch segura.

**Aceite:** metas mensuráveis aprovadas; backup válido; restore testado em ambiente isolado; integridade/referências verificadas; RPO/RTO medidos; fencing preservado ou re-epoch seguro; replay não dispara efeitos; runbook exercitado e revisado.

**Estado:** OPEN — metas e ambiente desconhecidos; nenhum restore testado nesta etapa.

# 13. Dependências e sequência de fechamento

# 14. Critérios de encerramento vinculados aos P0

## AUD9-01 — autoridade, reserva, fencing e dispatch

Permanece OPEN/P0 até haver, no mínimo:

- autoridade persistente implementada e inventariada;
- aquisição atômica concorrente comprovada;
- fencing monotônico após failover/restore;
- enforcement de token obsoleto no ponto efetivo do efeito;
- outbox/dispatcher e crash recovery;
- backup/restore/replay exercitados;
- AC-01..AC-22 e testes adicionais aplicáveis executados em infraestrutura durável;
- logs/readbacks/evidências recuperáveis;
- revisão atribuível de CTO/Engineering, OPS, Security/Risk e QA independente.
## AUD9-02 — DestinationContracts

Permanece OPEN/P0 até haver:

- inventário real de destinos/operações;
- owner e identidade confirmados para cada destino;
- contrato por destino/operação com versão;
- idempotência e fencing demonstrados no limite do efeito;
- readback autoritativo cobrindo paginação, consistência, janelas, tombstones e efeitos parciais;
- política de retry/compensação validada;
- homologação e testes de conformance em ambiente autorizado;
- auditoria independente.
Documentação de contrato sem destino/owner real não fecha o P0.

# 15. Pendências objetivas que impedem decisão tecnológica

- Inventário real do runtime, banco, fila, worker, dispatcher, adapters e deployment: NOT VERIFIED.
- Workload e padrões de concorrência: UNKNOWN.
- Destino/operação inicial e respectivos owners: NOT IDENTIFIED.
- Jurisdição e região concreta: NOT SELECTED.
- RPO/RTO/SLO: NOT DEFINED.
- Budget ceiling e TCO comparável: NOT PROVIDED; CFO REVIEW NOT STARTED.
- CTO formal review: NOT RECEIVED / NOT ATTESTED.
- Engineering review: PENDING.
- Security & Risk G2: NOT STARTED.
- QA G3: NOT RUN.
- Ambiente durável de teste: NOT CONFIRMED.
# 16. Registro de estado desta resolução

**Conclusão:** o comando /aio resolve-adr001 produziu uma base técnica documental mais precisa para as oito decisões, mas não pode declarar ADR-001 tecnicamente fechado. O próximo bloqueio determinante é obter o inventário real e a revisão formal atribuível de CTO/Engenharia; para ADR-05, também identificar destinos e owners reais. Nenhum efeito externo foi executado.


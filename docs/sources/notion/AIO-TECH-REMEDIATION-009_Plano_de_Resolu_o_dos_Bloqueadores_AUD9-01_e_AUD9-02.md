# AIO-TECH-REMEDIATION-009 — Plano de Resolução dos Bloqueadores AUD9-01 e AUD9-02

Identificador: AIO-TECH-REMEDIATION-009
Data: 2026-10-30
Estado: PLANO DE TRABALHO — DRAFT — NÃO NORMATIVO.
Base: AIO-TECH-CONTRACT-001 v0.2.9-draft e AIO-TECH-AUDIT-009.
Objetivo: transformar AUD9-01 e AUD9-02 em decisões técnicas verificáveis, sem inventar stack, destinos, autoridade ou ratificações.

# 1. Decisão de abordagem

Não criar v0.3.0 como se os bloqueadores já estivessem resolvidos. Primeiro produzir dois artefatos de decisão com owners identificados e evidências; depois atualizar o contrato com decisões ratificadas. A auditoria independente deve verificar os artefatos antes de qualquer schema freeze.

# 2. Workstream A — ADR de coordenação, persistência e fencing

Owner responsável: CTO. Consultados: OPS, Orquestrador, Segurança/Risk e Engenharia.

## A1. Decisões obrigatórias do ADR

1. Stack e mecanismo de persistência/coordenação, incluindo engine e versão.
1. Modelo de transação, isolation level, constraints e operação atômica de aquisição da reserva.
1. Fonte autoritativa para owner, reservation_id, lease e fencing_token.
1. Como fencing_token é monotônico mesmo após failover, backup/restore e recuperação point-in-time.
1. Como o ponto de dispatch valida fencing de forma efetiva; distinguir validação local de enforcement no destino.
1. Política de quorum, network partition, perda de autoridade, lease expirado e worker antigo ainda ativo.
1. Protocolo durável para outbox/dispatch e recuperação de crash em cada fronteira.
1. Backup/restore, replay, reconciliação e prevenção de reutilização de identificadores.
## A2. Evidências exigidas

- Diagrama de sequência e fronteiras de commit.
- Matriz de falhas: antes/depois da reserva, commit, enqueue, envio remoto, resposta, readback e confirmação local.
- Demonstração de concorrência com dois workers e worker obsoleto.
- Demonstração de failover/restore sem token reutilizado ou dispatch duplo.
- Critérios de aprovação, logs e resultados reproduzíveis.
## A3. Regra provisória

Até ADR ratificado e evidência aprovada: STARTING não libera dispatch externo; perda de autoridade ou fencing incerto bloqueia; nenhum retry automático em outcome incerto.

# 3. Workstream B — DestinationContract concreto

Owners: owner técnico de cada destino; ratificação de Segurança/Risk e OPS. CTO define padrão comum.

Criar um registro independente por par destino/operação. Não preencher nomes, endpoints ou semânticas por suposição.

## B1. Campos mínimos

- destination_id, operation_type, owner e ambiente.
- Identidade/autenticação e autoridade oficial de readback.
- Endpoint/método de consulta, filtros, paginação, limites e cobertura histórica.
- Semântica de consistência, visibility window, cutoff e relógio de referência.
- Retenção, tombstones, exclusões, estados intermediários e operações parciais.
- Idempotency key: formato, escopo, duração, persistência e comportamento em repetição.
- Evidência positiva, negativa, parcial e conflitante; fonte, timestamp, hash e validade.
- Critério de ausência comprovável e re-read obrigatório antes de retry.
- Compensação, reversibilidade, owner de intervenção e aprovação necessária.
- Limites de retry, bloqueio, escalonamento e procedimento manual.
## B2. Classes de resultado

- CONFIRMED_COMMITTED: prova positiva autoritativa e dentro da validade.
- CONFIRMED_NO_EFFECT: prova contratual completa de ausência, cobrindo todo o intervalo e a superfície de efeito.
- PARTIAL_EFFECT: evidência de efeito parcial; não repetir operação integral automaticamente.
- OUTCOME_UNKNOWN: evidência insuficiente, janela aberta ou readback incompleto; bloquear retry automático.
- CONFLICTING_EVIDENCE: fontes incompatíveis; bloquear e escalar.
Uma resposta negativa eventual, timeout, erro HTTP, worker indisponível ou lease expirado não é, isoladamente, prova de CONFIRMED_NO_EFFECT.

# 4. Registro de decisões e gates

Nenhum owner é considerado ratificado por aparecer nesta tabela. Atribuições são papéis propostos, não aceite formal.

# 5. Matriz mínima de aceitação

- Aquisição simultânea: no máximo um owner válido por recurso/ciclo, com prova da autoridade.
- Worker antigo: fencing obsoleto é rejeitado no ponto efetivo de dispatch.
- Perda de quorum/autoridade: fail-closed; sem dispatch novo.
- Crash em cada fronteira: recuperação não duplica efeito nem declara ausência sem prova.
- Commit ambíguo: reconciliação antes de retry.
- Restore: não reutiliza fencing token, dispatch_id ou idempotency key dentro da janela contratual.
- Readback: cobre paginação, retenção, tombstones, estados parciais e janela de visibilidade.
- Evidência expirada: não autoriza retry; exige re-read.
- Destino sem deduplicação/fencing comprovado: operação classificada como manual controlada ou bloqueada.
Os critérios acima são requisitos propostos; não são resultados de testes.

# 6. Sequência de trabalho

1. CTO produz ADR-01..03 com decisão explícita ou registra alternativas e trade-offs.
1. OPS/Orquestrador revisam ownership, ciclo, retomada, concorrência e estados.
1. Owners identificam destinos e operações reais; cada um preenche seu DestinationContract.
1. Segurança/Risk ratifica controles e limites por classe de operação.
1. Engenharia transforma decisões ratificadas em plano de validação, sem executar testes ainda.
1. Auditor independente reavalia AUD9-01 e AUD9-02, além dos achados altos/médios afetados.
1. Só após parecer apto e ratificações documentadas considerar v0.3.0 e schema normativo.
1. Qualquer implementação, fixture, teste, persistência, migração, integração, enforcement ou deploy requer autorização separada.
# 7. Estado atual

- AUD9-01: BLOQUEADOR — ADR e evidências ainda inexistentes.
- AUD9-02: BLOQUEADOR — DestinationContracts reais ainda inexistentes.
- ADR CTO: NÃO CRIADO.
- DestinationContracts concretos: NÃO APRESENTADOS.
- Ratificações de CTO/OPS/Orquestrador/Segurança/owners: NÃO PRESUMIDAS.
- Testes/fixtures/schema/runtime: NÃO EXECUTADOS/NÃO CRIADOS.
- Implementação, integração, migração, enforcement, deploy e produção: NÃO AUTORIZADOS.
Conclusão: REMEDIATION_PLAN_DRAFT / BLOCKERS_OPEN / SCHEMA_FREEZE_BLOCKED / IMPLEMENTATION_NOT_AUTHORIZED.

# 8. Proveniência

- v0.2.9-draft: AIO-TECH-CONTRACT-001 — Reconciliação v0.2.9-draft
- AUDIT-009: AIO-TECH-AUDIT-009 — Auditoria Independente da v0.2.9
- AUDIT-008: AIO-TECH-AUDIT-008 — Auditoria Independente da v0.2.8
- OPS v0.1: AIO-OPS-CONTRACT-001 — Contratos Operacionais Integrados v0.1 (Rascunho)
Este plano não altera nem substitui contratos e auditorias anteriores.

## Checkpoint SDEP — execução inicial — 2026-10-30

O AIO Same-Day Execution Protocol v1.0 foi aprovado globalmente pelo CEO. Este workstream passa a obedecer ao ciclo CAPTURE → TRIAGE → APPROVE → PLAN → EXECUTE → VERIFY → CLOSE.

**Estado atual:** PLAN — preparar o pacote ADR-01..03, sem execução técnica. Próxima ação: decompor cada decisão obrigatória em alternativas, trade-offs, fronteiras de commit, cenários de falha e evidências necessárias. Papel responsável indicado neste plano: CTO; aceite/atribuição operacional ainda não verificados.

**Restrições mantidas:** nenhum stack/engine escolhido; nenhum custo assumido; nenhum teste/fixture/schema/código/runtime executado; nenhum DestinationContract inventado; nenhuma implementação, integração, migração, enforcement, deploy ou produção autorizados por este registro.

**Critério de avanço:** ADR documental revisável e decisões/gates/owners explicitados. AUD9-01 e AUD9-02 permanecem BLOQUEADORES até evidência e auditoria independente.

## ADR preparation worksheet — Workstream A — SDEP first execution pass

**Status:** EXECUTE — DOCUMENTARY DECOMPOSITION IN PROGRESS. This worksheet structures the decisions; it does not make them.

**Next execution action:** CTO role to prepare a recommendation/alternatives for ADR-01..08; OPS, Orchestrator, Security/Risk and Engineering review the relevant boundaries. This is a role-based assignment in the source plan, not confirmation that a named person accepted the work.

**Gate:** no technical selection, paid service, repository change, code, test, fixture, schema, integration or deployment until the corresponding authority and environment are explicitly confirmed. After documentary review, obtain required ratifications, then authorize a separate validation plan. AUD9-01 remains OPEN/BLOCKER until independently verified evidence closes it.

## SDEP v1.0 — Pacote de recomendação técnica preliminar para ADR-01..08 — 2026-10-30

**Classificação:** EXECUÇÃO DOCUMENTAL / RECOMENDAÇÃO PARA REVISÃO DO CTO. NÃO É ADR RATIFICADO. NÃO SELECIONA FORNECEDOR, STACK OU ENGINE. Não altera a v0.2.9-draft.

### A. Constatações de fonte (readback documental)

1. AIO-TECH-CONTRACT-001 v0.2.9-draft exige autoridade persistente, aquisição atômica, lease, fencing token monotônico e validação no ponto de dispatch; declara expressamente que nenhuma tecnologia/engine foi escolhida.
1. AUDIT-009 mantém AUD9-01 e AUD9-02 como bloqueadores; não houve inspeção de código, banco, fila, configuração, logs ou destino real.
1. AIO-OPS-CONTRACT-001 v0.1 é rascunho operacional; Execution Trace e telemetria não têm pipeline persistente comprovado.
1. ARQ-001/CC-SPEC-001 declaram que backend, autenticação, persistência e integrações em runtime do AIO Hub não estão comprovados.
1. A auditoria inicial registra Neon como desconectado e há decisão anterior de não o utilizar. Nenhuma alternativa pode ser conectada ou contratada por inferência.
### B. Recomendação técnica preliminar

**Recomendação ADR-01 (classe de solução, não fornecedor):** usar uma autoridade transacional durável como fonte canônica de ownership/reservation/fencing; exigir operações atômicas condicionais (compare-and-set ou transação equivalente), constraints de unicidade e commit durável. Não tratar fila, cache, worker ou lease isolado como fonte final de verdade.

**Recomendação ADR-02:** aquisição da reserva deve ser uma única operação atômica na autoridade persistente, condicionada ao estado/ciclo/versão esperados. Deve retornar reservation_id e fencing_token estritamente crescente no escopo definido. Concorrência deve produzir um único vencedor verificável.

**Recomendação ADR-03:** separar autoridade de coordenação (ownership, reservation, lease, token e estado de dispatch) do executor. O executor nunca pode autoatribuir ownership nem inferir que ainda possui autoridade a partir de estado local.

**Recomendação ADR-04:** o token deve ser monotônico e não reutilizável após failover, backup/restore ou recuperação point-in-time. Se a estratégia de restore puder regredir/reutilizar tokens, o sistema permanece bloqueado até reconciliar/avançar a época de fencing por procedimento comprovável.

**Recomendação ADR-05 — limite crítico:** o gate local antes do envio não prova, por si só, fencing efetivo no destino. O destino deve rejeitar tokens obsoletos ou oferecer idempotência/consulta autoritativa contratualmente suficiente. Se não suportar isso, classificar como MANUAL_CONTROLLED ou BLOCKED; não prometer exactly-once nem permitir retry automático em outcome incerto.

**Recomendação ADR-06:** perda de quorum/autoridade, partição de rede, divergência temporal, lease expirado com worker antigo vivo, token desconhecido ou falha de readback ⇒ fail-closed; nenhum novo dispatch; estado de reconciliação/escalonamento.

**Recomendação ADR-07:** usar padrão transacional de outbox/dispatch: persistir a intenção de dispatch e seus identificadores na mesma transação da mudança de estado que a autoriza; dispatcher verifica autoridade atual imediatamente antes do envio. Isso reduz a janela de inconsistência, mas não substitui fencing/idempotência no destino nem elimina sozinho efeitos remotos ambíguos.

**Recomendação ADR-08:** backup/restore/replay devem preservar monotonicidade ou iniciar uma nova época/fencing generation sob autoridade controlada, com prova de não reutilização de reservation_id, dispatch_id e idempotency_key durante a janela aplicável. Restore não pode reabilitar worker/token antigo.

### C. Opções arquiteturais para o CTO comparar

### D. Fronteiras de commit e falha que o ADR deve desenhar

1. Antes da aquisição da reserva.
1. Reserva adquirida e commitada; resposta ao worker perdida.
1. Worker iniciou, mas ainda não há autorização de dispatch.
1. Intenção/outbox commitada; dispatcher ainda não leu.
1. Dispatcher validou token; processo cai antes do envio.
1. Envio pode ter ocorrido; resposta remota perdida.
1. Destino confirmou; confirmação local não foi commitada.
1. Lease expirou enquanto worker antigo continua vivo.
1. Failover durante reserva/dispatch.
1. Backup/restore/replay com tokens ou mensagens pendentes.
Para cada fronteira: estado durável, ator autorizado, evidência disponível, recuperação, possibilidade de efeito remoto e se retry é proibido/permitido. Caso ambíguo = OUTCOME_UNKNOWN e reconciliação; nunca inferir ausência por timeout.

### E. Critérios objetivos para o ADR ficar pronto para ratificação

- Engine/versão e configuração concretas, com fonte de autoridade definida.
- Semântica transacional/isolation/constraints documentadas e compatíveis com a aquisição atômica.
- Escopo de unicidade e monotonicidade de todos os IDs/tokens definido.
- Protocolo de quorum/partição/lease/failover/restore fechado em tabela de estados.
- Fronteira de dispatch/outbox e crash recovery representados em sequência.
- Enforceability no destino demonstrada por DestinationContract real; onde não existir, operação classificada manual/bloqueada.
- Plano de testes com cenários, oráculos, critérios PASS/FAIL e evidências reproduzíveis.
- Revisão/ratificação dos owners competentes; auditoria independente posterior.
### F. Próximas ações e ownership proposto

1. CTO: transformar as recomendações B–E em ADR com stack real somente após inventário da infraestrutura/repos autorizados e documentação das alternativas.
1. Engenharia: produzir diagramas de sequência e matriz de falhas, sem executar testes nesta fase.
1. OPS/Orquestrador: validar estados, autoridade de retomada e escalonamento.
1. Segurança/Risk: revisar fail-closed, execução manual e risco de efeitos duplicados.
1. CEO: decidir apenas escolhas que impliquem orçamento, contratação, risco estratégico ou mudança de escopo; nenhuma decisão reservada está sendo solicitada neste pacote.
1. Owners de destino: continuam necessários para AUD9-02 em workstream separado.
**Estado do pacote:** recomendações preliminares produzidas; ADR formal ainda NÃO CRIADO/RATIFICADO; stack não selecionada; testes NÃO EXECUTADOS; AUD9-01 ABERTO/BLOQUEADOR. O próximo resultado esperado é a revisão técnica do CTO e a conversão das recomendações em ADR concreto, não a criação de mais uma versão do contrato.

## SDEP — ação imediata: inventário de repositórios autorizados — 2026-10-30

**Ação executada:** consulta somente leitura aos repositórios GitHub acessíveis à conexão atual.

**Resultado observado:**

- `wfjajara/aiomoney`: público, branch padrão `main`, tamanho reportado 0 KB; não é evidência de código do AIO Hub.
- `wfjajara/aio-prop-control-plane-dev`: privado, branch padrão `main`, tamanho reportado 404 KB; nome/escopo é AIO Prop Control Plane, não deve ser confundido com AIO Hub.
- Nenhum repositório identificado como AIO Hub apareceu na listagem de repositórios acessíveis nesta conexão.
**Conclusão:** não há base segura para o CTO fazer inventário de código do AIO Hub a partir dos repositórios atualmente visíveis. Não foi feita busca de arquivos, alteração de branch, commit, criação de ADR no GitHub ou mudança de código, para evitar misturar AIO Hub com AIO Prop Control Plane.

**Bloqueio objetivo para a revisão técnica do CTO:** localizar/autorizar o repositório correto do AIO Hub e confirmar branch/ref de leitura. Até isso ocorrer, o CTO pode revisar os contratos e recomendações documentais, mas não pode declarar stack/implementação observada nem emitir ADR baseado em inspeção de código.

**Próxima ação concreta:** identificar o repositório canônico do AIO Hub e disponibilizar acesso de leitura ao CTO/Engenharia. Depois, executar inventário read-only de manifestos, migrations, modelos de dados, filas, workers, deploy config e testes; reconciliar os achados com ADR-01..08. Nenhuma escrita no GitHub foi executada.

## SDEP — continuidade após aprovação CEO: reconciliação documental do repositório — 2026-10-30

**Ação executada:** busca e leitura somente de registros Notion relacionados ao AIO Hub, repositório, CTO e ADRs; sem alterações em código ou infraestrutura.

**Novas evidências documentais:**

1. Foi localizado **ADR-CTO-001 — Decisão de Stack e Protocolo de Coordenação v0.1 — DRAFT**: ADR-CTO-001 — Decisão de Stack e Protocolo de Coordenação v0.1 — DRAFT. O documento declara stack canônica não identificada, decisão não tomada, não ratificado e sem autorização de implementação.
1. Foi localizado **ADR-CTO-002 — Remediação da Rota Wave2 e Isolamento de Testes v0.1**: ADR-CTO-002 — Remediação da Rota Wave2 e Isolamento de Testes v0.1. Ele identifica explicitamente o repositório `wfjajara/aio-prop-control-plane-dev` e o commit `a0624730eb1a694a19e10f502fe812cb671abf93` como escopo de AIO Prop Control Plane / Wave2, não como repositório canônico do AIO Hub. A ADR é draft e instrui DO NOT RUN para workflows/rotas de risco; nenhuma execução foi feita.
1. Foi localizado **ADR-CTO-003 — Comparação de Arquitetura de Autenticação e Dados v0.1 — PROPOSTA**: ADR-CTO-003 — Comparação de Arquitetura de Autenticação e Dados v0.1 — PROPOSTA. É proposta documental não ratificada; não seleciona fornecedor, não autoriza conexão, contratação ou implementação. Reitera que autenticação e coordenação/fencing são problemas separados.
1. A auditoria inicial do AIO Hub permanece explícita: sem backend, autenticação, persistência, integrações ou operação de produção comprovados.
**Conclusão atualizada:** o repositório privado visível `wfjajara/aio-prop-control-plane-dev` está documentalmente associado ao AIO Prop Control Plane/Wave2. Não deve ser inspecionado ou reaproveitado como AIO Hub por inferência. `wfjajara/aiomoney` também não foi identificado como AIO Hub. A busca documental realizada não revelou URL de repositório canônico do AIO Hub.

**Estado:** revisão documental adicional EXECUTADA; ADRs 001/002/003 localizados e lidos; nenhum ADR ratificado; repositório canônico AIO Hub NÃO IDENTIFICADO; AUD9-01 permanece BLOQUEADOR; nenhuma escrita GitHub, workflow, teste, conexão, deploy ou mudança de infraestrutura executada.

**Próxima ação mínima:** localizar o link/repositório canônico do AIO Hub ou confirmar formalmente que ainda não existe repositório dedicado. Se não existir, o CTO deverá propor arquitetura greenfield documental separada da arquitetura em produção; criação de repositório/código só poderá ocorrer após autorização específica.

## CEO authorization — criação do repositório dedicado do AIO Hub — 2026-10-30

**Decisão recebida:** CEO confirmou que o AIO Hub ainda não possui repositório próprio e autorizou sua criação no GitHub, caso necessária agora.

**Inventário GitHub revalidado nesta sessão:**

- `wfjajara/aiomoney`: público, branch `main`, tamanho reportado 0 KB.
- `wfjajara/aio-prop-control-plane-dev`: privado, branch `main`, tamanho reportado 404 KB.
- Nenhum terceiro repositório foi retornado pela listagem atual da conta conectada.
- A identificação “AIO Money” é confirmada pelo slug `aiomoney`; a grafia “Ion Money” mencionada na conversa parece ser apenas uma referência oral, não um terceiro repositório identificado.
**Necessidade:** SIM — um repositório dedicado é necessário para separar o código-fonte do AIO Hub dos projetos AIO Money e AIO Prop Control Plane.

**Proposta de configuração inicial, pendente de execução:**

- Nome: `aio-hub`
- Owner: `wfjajara` (conta observada na listagem anterior)
- Visibilidade recomendada: PRIVATE, por se tratar de control plane interno e conter futuramente contratos, configuração e arquitetura operacional.
- Inicialização: repositório vazio, sem README, .gitignore ou licença gerados automaticamente, para permitir primeiro commit controlado e evitar conflitos de histórico.
- Branch principal pretendida: `main`.
- Sem secrets, credenciais, integrações, Actions workflows, deploy, banco, código de produção ou permissões adicionais nesta etapa.
**Limitação operacional desta execução:** a conexão GitHub disponível expõe listagem, leitura e operações de conteúdo/branches, mas não disponibiliza uma ação de criação de repositório. Portanto, a criação remota NÃO foi executada e o repositório NÃO existe por efeito desta atualização. Não foi usada API externa nem contornada a limitação.

**Estado:** CEO AUTHORIZED / REPOSITORY CREATION REQUIRED / TOOL CAPABILITY UNAVAILABLE / NOT CREATED. A autorização permanece válida para a criação do repositório dedicado com a configuração proposta, mas a operação exige criação pela interface GitHub ou disponibilização de uma ação/conexão que permita criar repositórios. Após a criação, executar readback de owner, nome, visibilidade, branch e estado vazio antes de qualquer commit.

**Próxima ação:** criar `wfjajara/aio-hub` como PRIVATE e vazio. Em seguida, retornar ao inventário/arquitetura greenfield; não copiar código do AIO Prop Control Plane nem do AIO Money.

## SDEP — criação e verificação do repositório AIO Hub — 2026-10-30

**Estado:** REPOSITORY CREATED / METADATA VERIFIED / INITIAL DOCUMENTATION COMMITTED / READBACK VERIFIED.

**Repositório:** wfjajara/aio-hub — URL de clone: `https://github.com/wfjajara/aio-hub.git`.

**Readback de metadados GitHub:**

- Repository ID: `1440114668`.
- Owner: `wfjajara`.
- Nome: `aio-hub`.
- Visibilidade: `private`.
- Default branch: `main`; busca de branches confirmou `main` após o primeiro commit.
- Permissões da conexão: admin/maintain/push/pull confirmadas.
- Estado inicial observado antes do primeiro commit: size 0; sem branch retornada na busca inicial.
**Estrutura documental criada em **`main`**:**

- `README.md` — identidade, escopo, governança, limites e mapa do repositório.
- `docs/README.md` — mapa documental e vocabulário de estados.
- `docs/decisions/README.md` — padrão de ADR e estado de ADR-CTO-001/002/003; preserva a separação do AIO Prop Control Plane.
- `docs/operations/README.md` — controles de reserva, fencing, fail-closed e evidência.
- `docs/audit/README.md` — registro de auditoria e separação AUD9-01/AUD9-02.
- `schemas/README.md` — governança de schemas, sem declarar schema ratificado.
- `tests/README.md` — padrão de evidência; registra que nenhum teste foi executado por este scaffold.
- `.gitignore` — exclusões básicas de segredos, dependências, builds, logs e arquivos locais.
**Commits retornados pela operação GitHub:**

- Primeiro commit / `README.md`: `91a3509a702b9b4afac97659bdc438ef2fa5aa53`.
- `docs/README.md`: `9d29d5ea5472088c98f3d632b7a88e39bff33524`.
- `docs/decisions/README.md`: `26582e6db58ef6646d81378305f2b3b3bacec383`.
- `docs/operations/README.md`: `bb067cfceb27fa1ccb7d04a3060138b2e842a8ab`.
- `docs/audit/README.md`: `022520e90086d73041d5a87da9d423773ff9f619`.
- `schemas/README.md`: `c1d6555a2b60f152cc8954d3704fc277391f8dea`.
- `tests/README.md`: `be1c89a8323e92df755a230f8f792651c583a287`.
- `.gitignore`: `e4ec70b3a44b024daf2725a2f2776e40b352bb97`.
**Verificação pós-escrita:** `get_repo` confirmou novamente owner, nome, visibilidade privada e branch padrão `main`; busca de branches retornou `main`; readback de `README.md`, `docs/decisions/README.md`, `docs/operations/README.md`, `schemas/README.md` e `tests/README.md` retornou o conteúdo esperado. Os commits individuais foram aceitos pelo GitHub. A estrutura é documental e greenfield.

**Limites mantidos:** nenhum código de produto, backend, autenticação, persistência, mecanismo de reserva/fencing, dispatcher, integração, secret, workflow Actions, teste automatizado, migração, deploy ou produção foi criado/executado/autorizado por este scaffold. Nenhuma tecnologia/engine foi selecionada. ADR-CTO-001 continua DRAFT e ADR-CTO-003 continua PROPOSTA; AUD9-01 permanece OPEN/BLOCKER até decisão técnica ratificada e evidência reproduzível. AUD9-02 continua workstream separado.

**Próxima ação técnica:** CTO/Engenharia devem revisar os contratos e preparar ADR-01..08 concreto para AIO Hub usando este repositório como destino canônico; registrar stack/engine apenas após análise documentada e ratificação dos owners competentes. Não inferir que a criação do repositório autoriza implementação, integração, custos, testes em ambiente real ou deploy.

## SDEP — ação imediata: ADR-001 e arquitetura preliminar no repositório AIO Hub — 2026-10-30

**Estado:** DOCUMENTATION CREATED / GITHUB READBACK VERIFIED / CTO REVIEW REQUIRED / NO IMPLEMENTATION.

**Repositório canônico:** wfjajara/aio-hub, branch `main`, privado.

**Artefatos criados:**

1. ADR-001 — Coordination Authority, Reservations, Fencing and Dispatch — commit `a7d8e52bb57ee79b97647c78b48449e236b5ea67`.
1. AIO Hub — Coordination and Dispatch Architecture — commit `eae69c85bfb44ba479a376b597242ab86cdae71e`.
**Conteúdo consolidado:** alternativas arquiteturais; recomendação preliminar de classe de solução baseada em autoridade transacional durável; invariantes de reserva e fencing; separação entre Orquestrador, autoridade de coordenação, worker, outbox, dispatcher, adaptador de destino e reconciliação; fronteiras de confiança; cenários de crash/failover/partition/restore; dependência de DestinationContracts; plano de validação projetado e gates de ratificação.

**Verificação GitHub pós-commit:** `get_repo` confirmou `wfjajara/aio-hub`, visibilidade `private` e branch `main`. `fetch_file` recuperou os dois arquivos no branch `main`; o ADR contém status DRAFT/CTO REVIEW REQUIRED e AUD9-01 OPEN/BLOCKER; o documento de arquitetura confirma ausência de stack selecionada e ausência de implementação. Readback executado com sucesso.

**Decisões que continuam abertas:** tecnologia/engine/provedor não selecionados; inventário de runtime não verificado; ADR-001 não ratificado; AUD9-01 permanece OPEN/BLOCKER; AUD9-02 permanece OPEN como bloqueador independente. A recomendação de autoridade transacional durável é uma classe de solução para avaliação, não escolha de produto.

**Limites da ação:** somente documentação versionada foi criada. Nenhum backend, banco, fila, worker, dispatcher, schema, fixture, teste, credencial, integração, serviço pago, migração, workflow, deploy ou operação de produção foi criado/executado/autorizado. Não houve teste automatizado nem validação de runtime.

**Próxima ação operacional:** revisão técnica do CTO e Engenharia sobre o inventário real e comparação de candidatos concretos; registrar decisão fundamentada e pareceres OPS/Orquestrador/Segurança antes de qualquer ratificação. Separadamente, owners dos destinos precisam fornecer DestinationContracts reais para AUD9-02.

## SDEP — aprovação executiva da matriz de responsabilidades técnicas do AIO Hub — 2026-10-30

**Estado:** CEO APPROVED / ROLE ASSIGNMENT DOCUMENTED / GITHUB COMMIT CREATED.

O CEO aprovou a matriz de responsabilidades por função para a próxima etapa técnica do AIO Hub, workstream AUD9-01 / ADR-001. O registro não nomeia pessoas físicas nem presume que indivíduos tenham sido formalmente designados.

**Responsabilidades aprovadas:**

- CTO — accountable técnico; lidera inventário, comparação de candidatos e submissão do ADR-001.
- Senior Software Engineer / Full Stack — liderança da execução técnica sob direção do CTO; arquitetura detalhada, diagramas, análise de falhas, viabilidade e plano de testes.
- Central Orchestrator — coordenação, dependências, gates, evidências e escalonamento.
- OPS — revisão operacional de ciclo de vida, recuperação, retry, reconciliação e runbooks.
- Security / Risk — revisão independente de fronteiras de confiança, fail-closed e riscos.
- CEO — ratificação/rejeição final de arquitetura e decisões reservadas; autorizações separadas permanecem necessárias para implementação, gastos, integrações e produção.
**Sequência aprovada:** inventário CTO; comparação e evidência técnica pelo Senior Software Engineer / Full Stack; submissão CTO do ADR-001; pareceres explícitos OPS, Central Orchestrator e Security/Risk; pacote completo ao CEO para ratificação. A implementação continua sujeita a gates próprios.

**Repositório:** criado `docs/governance/technical-workstream-responsibilities.md` no `main` de wfjajara/aio-hub. Commit: `7547fd2fab602e4780f48782aab82edf56e78020`.

**Limites:** nenhuma pessoa nominal foi designada; nenhuma stack/engine/provedor foi selecionado; ADR-001 continua DRAFT; AUD9-01 permanece OPEN/BLOCKER e AUD9-02 permanece separado. A aprovação da matriz não autoriza implementação, custos, integrações, testes em ambiente real, migração, deploy ou produção.

## SDEP — execução imediata dos critérios AUD9-01 e inventário digital-first — 2026-10-30

**Estado:** DOCUMENTARY BASELINE COMPLETED / GITHUB READBACK VERIFIED / AUD9-01 OPEN-BLOCKER.

**Contexto de autoridade:** CTO, Senior Software Engineer / Full Stack, OPS, Security/Risk e Central Orchestrator são funções da organização digital em construção. A existência do cargo não significa que exista pessoa física designada nem agente de IA implementado/operacional. O CEO humano mantém a autoridade final de aprovação.

### Inventário técnico 001

Criado `docs/inventory/technical-inventory-001.md` em `wfjajara/aio-hub`, branch `main`.
Commit: `6259aa30174bb7abfd762d665fb7375a96f438e5`.
Readback verificado. Conclusão limitada: GREENFIELD — nenhum runtime AIO Hub foi identificado nos artefatos inspecionados. Não foram verificados backend, auth, database, queue, worker, dispatcher, reservation authority, fencing, destination adapters, trace persistente, CI/test harness ou deployment. Não é uma afirmação de inspeção exaustiva de todas as contas/ambientes externos.

### Matriz de evidências AUD9-01

Criado `docs/audit/AUD9-01-completion-evidence-matrix.md` em `wfjajara/aio-hub`, branch `main`.
Commit: `a3b9aa4d07f8d7b7f93b332ad2962b1094ba0cfd`.
Readback verificado. A matriz separa PASS documental, PARTIAL, OPEN, NOT RUN e BLOCKED, e define pacotes de trabalho digitais para CTO, Engenharia, OPS, Segurança/Risk e Orquestrador, além do gate de decisão do CEO.

### Resultado dos critérios

- Inventário documental e baseline greenfield: PASS com escopo limitado e evidência.
- Separação AIO Hub / Prop Control Plane: PASS documental.
- Arquitetura lógica e solução-classe: PASS documental; engine/provedor não selecionado.
- ADR-001 draft: existente; NÃO ratificado.
- Atomic reservation, lease/fencing monotônico, stale-worker rejection e dispatch enforcement: OPEN, sem implementação/prova executável.
- Outbox/crash recovery: PARTIAL, apenas desenho lógico.
- Revisões digitais CTO/Engenharia/OPS/Orchestrator/Security: OPEN; agentes ainda não verificados como operacionais.
- Testes de concorrência, stale worker, crash, failover, restore: NOT RUN.
- DestinationContracts e readback real: AUD9-02 separado e OPEN.
- Schema freeze e fechamento AUD9-01: BLOCKED.
Nenhum backend, serviço pago, integração, segredo, migração, teste em destino real, deploy ou produção foi criado ou executado. Neon permanece excluído. A matriz não converte drafts em ratificações nem autoriza ações futuras reservadas.

**Conclusão:** critérios documentais que podiam ser comprovados foram registrados e relidos. Critérios que dependem de agente operacional, escolha ratificada de tecnologia, implementação e testes permanecem explicitamente abertos. AUD9-01 não está concluído.

## SDEP — próxima fase: comparação preliminar de tecnologias ADR-001 — 2026-10-30

**Estado:** CANDIDATE COMPARISON PREPARED / GITHUB READBACK VERIFIED / NO ENGINE SELECTED / AUD9-01 OPEN.

**Contexto digital-first:** a comparação foi preparada como apoio documental à futura função CTO digital. Não é parecer assinado por um agente CTO operacional, pois esse agente ainda não foi verificado como implementado/ativado. A decisão final permanece com o CEO.

**Artefato:** ADR-001 Candidate Technology Evaluation v0.1

Repositório: `wfjajara/aio-hub`, branch `main`.
Commit: `e9ed544320d70a1c665384e73671da7de33967a8`.
Readback confirmado; blob SHA `5d30058a6cb8b8e8e13ed547f548f343f4648fe5`.

**Shortlist documental, sem seleção:**

- PostgreSQL 18 — candidato baseline para autoridade transacional single-region, se os requisitos de disponibilidade/região permitirem.
- CockroachDB — candidato distribuído, caso requisitos explícitos justifiquem o modelo e seu custo/complexidade.
- YugabyteDB YSQL — candidato distribuído com SQL transacional; versão/configuração e recuperação exigem validação específica.
Fontes primárias oficiais foram vinculadas no artefato. Capacidades documentadas não provam adequação da configuração futura, fencing end-to-end nem enforcement no destino.

**Conclusão:** não ratificar engine agora. Workload, concorrência, regiões, RPO/RTO, orçamento, modelo operacional e contratos de destino ainda não estão definidos. Sem benchmark, teste de failover/restore, prova de token monotônico ou prova de stale-worker rejection. Nenhum serviço pago, conexão, credencial, ambiente, integração, teste real, migração ou deploy foi iniciado.

**Próximas entradas para decisão:** definir workload inicial e concorrência de pico; requisitos de disponibilidade e RPO/RTO; teto de orçamento e permissão para serviço gerenciado; modelo de operação; depois submeter uma prova isolada não produtiva para autorização específica. AUD9-02 permanece separado e aberto.

## SDEP — próxima fase: requisitos de implantação single-region AIO Hub — 2026-10-30

- Direção executiva single-region preservada: é uma restrição de topologia inicial, não seleção de região geográfica, provedor, hosting, engine ou orçamento.
- Criado no repositório canônico AIO Hub: Single-Region Deployment Requirements Worksheet v0.1.
- Commit do worksheet: `757403654d4b6ace1a052e0f0bd985f02ba31cd3`; readback confirmou conteúdo e limites.
- Atualizada AUD9-01 Completion Evidence Matrix, commit `876011978a6cac19fd621504952b154bb9bc555d`; readback confirmou worksheet e critérios ainda OPEN.
- Worksheet enumera SR-01..SR-16: região, provedor, engine, disponibilidade, falha regional, RPO/RTO, workload, HA, backup/PITR, fencing epoch, observabilidade, segurança, custo, capacidade operacional e DestinationContracts (AUD9-02 separado).
- PostgreSQL 18 permanece candidato baseline preliminar; nenhuma engine selecionada ou ratificada.
- Nenhuma região, provedor, custo teto, RPO/RTO ou workload foi inventado. Nenhuma compra, provisionamento, credencial, integração, teste live, migração, deploy ou produção foi executado/autorizado.
- Próximo pacote: DIGITAL-CTO-01 evidence pack com opções e recomendações documentadas, reconhecendo que o agente CTO digital ainda não está comprovado operacional.
- AUD9-01 permanece OPEN/BLOCKER; AUD9-02 permanece OPEN e independente.
## SDEP — DIGITAL-CTO-01 provider evidence pack — 2026-10-30

- Criado e lido de volta no repositório AIO Hub: DIGITAL-CTO-01 Single-Region Infrastructure Evidence Pack v0.1.
- Commit do artefato: `dbaebbe3058c8d4a25cb47a2e85d85a71ee14fb1`; blob readback `7ccbe7a1df929682561422e29b6b5ad2b31e76e4`.
- Pesquisa documental baseada em documentação oficial de Amazon RDS for PostgreSQL Multi-AZ, Google Cloud SQL for PostgreSQL regional HA e Azure Database for PostgreSQL Flexible Server HA.
- Recomendação preliminar: avaliar managed PostgreSQL com HA dentro da mesma região. Não é escolha de provedor, banco, região, versão, plano ou compra.
- Registrada a diferença entre HA multi-zona dentro de uma região e recuperação de desastre por perda da região inteira.
- Atualizada a matriz AUD9-01: `docs/audit/AUD9-01-completion-evidence-matrix.md`, commit `64ca8e2206d1928ad0512427a9a6cdd5521c61b8`; readback confirmou o registro e os bloqueios ainda abertos.
- Inputs ainda desconhecidos: residência de dados/geografia, workload, disponibilidade, RPO/RTO, custo teto, capacidade operacional. Nenhum número de custo foi fabricado.
- Sem CTO-agent sign-off, sem reviews OPS/Security/Orchestrator, sem ratificação ADR-001.
- Sem compra, provisionamento, credenciais, integração, testes live, migração, deploy ou produção.
- AUD9-01 e AUD9-02 permanecem OPEN/BLOCKER.
## SDEP — DIGITAL-CTO-01 acceptance criteria — CEO approval — 2026-10-30

**Estado:** CEO APPROVED / CRITÉRIOS REGISTRADOS / DIGITAL-CTO-01 OPEN.

O CEO aprovou todos os critérios de aceitação e gates de encerramento de DIGITAL-CTO-01. A aprovação define o padrão de evidência; não representa conclusão da fase, ratificação técnica do ADR-001, autorização de implementação, gastos, provisionamento, integrações, testes em ambiente real, migração, deploy ou produção.

**Critérios aprovados:** CT-01..CT-12 — requisitos de infraestrutura; avaliação de país/região e residência de dados; comparação de provedores; ADR-001; HA e falhas regionais; RPO/RTO, backup/PITR e restauração; reserva atômica; fencing monotônico e rejeição de worker obsoleto; enforcement no dispatcher; custos; segurança/observabilidade; dependências e riscos.

**Revisões obrigatórias:** CTO, Senior Software Engineer / Full Stack, Central Orchestrator, OPS, Security/Risk e CFO, com artefatos atribuíveis. Atribuição de função não prova que agente esteja implementado ou operacional.

**Gates:** GATE-1 Specification; GATE-2 Technical Review; GATE-3 Implementation; GATE-4 Testing; GATE-5 Ratification. Nenhum gate é inferido do anterior. Implementação e testes dependem de autorização específica; produção possui gate separado.

**Regra de encerramento:** somente marcar COMPLETE com critérios obrigatórios comprovados, ausência de bloqueador crítico, revisões/aprovações registradas, consistência e readback de GitHub/Notion e relatório final separando especificado, implementado, testado e ratificado.

**GitHub:** DIGITAL-CTO-01 Acceptance Criteria — commit `e84ce3877017f95928c868745175d8b994d16e3b`; AUD9-01 Completion Evidence Matrix — commit `70308f0bdd6b5f348e291360a4f1e4b4ee6d5de0`. Readback GitHub confirmado.

**Status preservado:** DIGITAL-CTO-01 OPEN; AUD9-01 OPEN/BLOCKER; AUD9-02 OPEN e independente. País/região, provedor, engine, workload, RPO/RTO e teto de orçamento continuam pendentes. Nenhuma infraestrutura ou serviço pago foi selecionado ou provisionado.

## SDEP — DIGITAL-ENGINEERING-01 — desenho lógico de transações e oráculos de teste — 2026-10-30

**Estado:** DOCUMENTARY DESIGN DRAFT / GITHUB COMMIT CREATED / READBACK PENDING.

Criado no repositório canônico AIO Hub o artefato DIGITAL-ENGINEERING-01 — Transaction, Data Model and Test Oracle Design v0.1, commit `223f87ae3c7bda3fbe70b13c0eba7b172a0246e0`.

O documento especifica, sem selecionar engine ou schema físico: invariantes; modelo lógico de autoridade, histórico, intenção, outbox, tentativas e trace; fronteiras T1–T4 (aquisição/renovação, intenção+outbox, validação antes do dispatch, resultado/reconciliação); requisitos de fencing e recuperação; matriz de falhas; oráculos determinísticos O1–O9; dependências e decisões em aberto.

Atualizada a AUD9-01 Completion Evidence Matrix, commit `e68ca83a5adc739514259dad53bd4d0f197fc039`.

**Limites e estado:** desenho lógico documental, não CTO sign-off, não ADR ratificado, não schema freeze, não implementação e não evidência de teste. Engine, versão, isolation, política de relógio e estratégia de epoch após restore dependem de ADR-001. DestinationContracts continuam em AUD9-02, independente. Nenhum código, banco, fila, worker, dispatcher, fixture, teste, infraestrutura, integração, gasto ou deploy foi criado/executado/autorizado. AUD9-01 permanece OPEN/BLOCKER; AUD9-02 permanece OPEN.

## DIGITAL-OPS-01 — Operational Readiness & Recovery Audit — 2026-10-30

Status: DOCUMENTARY PACKAGE CREATED IN GITHUB; NOT HOMOLOGATED. COO/OPS, CTO, Engineering, Security/Risk and Orchestrator reviews remain pending.

Artifacts created and read back from GitHub:

- docs/operations/DIGITAL-OPS-01-operational-failure-control-matrix.md — 24 operational failure scenarios. Commit 7024902445aa5e626f31186a399946acb20484cc.
- docs/operations/DIGITAL-OPS-01-operational-runbooks.md — RB-01 through RB-10. Commit d7d2de3a5b403be28317af1a7ff8b1df3baaeb17.
- docs/operations/DIGITAL-OPS-01-ownership-blockers-homologation.md — role matrix, 10 blockers and homologation criteria. Commit 0df632c28682147a64aba4b57efc14ee7c1890cf.
- docs/audit/AUD9-01-completion-evidence-matrix.md — section K added. Commit c969ca31d7a8ef70fc57eb51ff4f41061fdd60c9.
Operational conclusions: worker-local clocks do not authorize takeover; fencing must be enforced at the protected boundary; possible post-dispatch send with missing outcome means OUTCOME_UNKNOWN and no blind retry; restore/failover keeps dispatch disabled until epoch monotonicity and stale-worker invalidation are proven; trace gaps must be reconciled from durable sources; AUD9-02 destination-specific contracts and authoritative readback remain independent prerequisites.

P0 blockers: no ratified engine-specific lease/clock/failover semantics; no DestinationContracts; no verified authority/dispatcher runtime; no reproducible concurrency/crash/failover/restore/stale-worker tests. P1 blockers: RPO/RTO and residency unresolved; backup/epoch recovery unproven; operator/on-call model undefined; trace and break-glass not implemented/homologated.

No live failure injection, restore, failover, dispatch, destination readback, purchase, provisioning, integration, migration, deployment or production operation was performed. DIGITAL-OPS-01 remains a documentary review package, not operational homologation. AUD9-01 remains OPEN/BLOCKER; AUD9-02 remains independently OPEN. CEO submission follows attributable role reviews.

## O1-F.1 — GF-07 Documentary Reconciliation — 2026-11-24

O1-F GF-07 foi reconciliado com AIO-TECH-REMEDIATION-009 e o Hub P0 Blocker Decomposition Register. O plano já contém questões de ADR-001, fencing no limite do efeito, autoridade persistente, idempotência, durabilidade, recuperação, backup/restore/replay e revisão independente. O O1-F complementa a trilha com o cruzamento explícito para GF-03 (DestinationContracts), GF-04 (identity/policy/enforcement) e GF-05 (Audit Ledger/evidence integrity), sem fundir os quatro gaps.

AIO-TECH-REMEDIATION-009 permanece plano documental; ADR-001/engine/infraestrutura não ratificados; AUD9-01 OPEN/BLOCKER e AUD9-02 OPEN independente. A autoridade decisória técnica interina é o CEO; revisão independente Security/QA e titulares operacionais permanecem separados e não confirmados.

Nenhuma implementação, teste de falha, restore, failover, dispatch, destination readback, compra, provisionamento, integração, migração, deploy ou produção foi executada/autorizada por este adendo.

**Estados:** DOCUMENTED — cross-reference O1-F; IMPLEMENTED — documentação; TESTED — nenhum teste novo; VERIFIED — readback pendente; SYNCED — não.

**O1-F.1 Readback — 2026-11-24:** o adendo desta página foi recuperado após a gravação. READBACK documental confirmado. Isto confirma presença textual, não implementação, teste, validação técnica ou sincronização externa. Estados desta atualização: DOCUMENTED; IMPLEMENTED — somente documentação; TESTED — nenhum teste técnico novo; VERIFIED — readback textual; SYNCED — não.

## G3 — Remediação SEC-REV-001 / AUD9-01 — especificação de fechamento — 2026-11-26

## G3 — Especificação de integridade, autorização e revogação ponta a ponta — 2026-11-26

**Estado:** PROPOSTA TÉCNICA DOCUMENTAL · AUD9-01 OPEN/P0 · não ratifica ADR-001, engine, schema físico, provider, destination, owner ou runtime; não autoriza implementação ou teste em ambiente real.

## 1. Diagnóstico de referência

A revisão dos PRs AIO Hub #5/#6 confirmou que a geração de autorização pode ser persistida no ledger de coordenação, mas não é propagada pelo worker até o adapter/destino; a admission SQL atua no banco de coordenação, não prova enforcement remoto; a migration 006 pode atribuir geração atual a attempts históricos com generation NULL; e a resposta idempotente de conflito não prova readback integral do registro existente. No PR #4, o payload SHA é calculado na reserva, mas não é recalculado e comparado de forma demonstrada em cada fronteira posterior. Esses são findings estáticos dos SHAs revistos, não uma exploração executada.

## 2. Invariantes obrigatórios

1. **Permit imutável e contextual:** a autorização deve ser representada por permit/decision attestation emitido por autoridade designada e verificável, contendo issuer/provenance, principal, tenant/contexto, policy/version, decision, resource, action, environment, destination, operation, intent/command binding, payload digest, idempotency scope/key, authority/authorization generation, fencing epoch e validade temporal.
1. **Binding integral:** o permit deve vincular exatamente o efeito permitido. Alterar principal, tenant, recurso, operação, destino, ambiente, command, payload, idempotency key ou generation invalida a admissão.
1. **Propagação obrigatória:** geração e permit devem percorrer contrato → reservation/attempt → outbox → worker → adapter → boundary do destino. Interfaces não podem aceitar execução sem esses campos/validação; não usar parâmetros opcionais que permitam caminho permissivo.
1. **Re-hash em cada fronteira crítica:** recalcular hash do payload canônico no dispatch e imediatamente antes do efeito, usando canonicalização/versionamento definidos. Comparar command ↔ intent ↔ outbox ↔ permit ↔ payload real. Divergência, ausência ou canonicalização desconhecida = BLOCKED.
1. **Revogação linearizável no destino:** a decisão de revoke/suspend e o efeito devem compartilhar autoridade atômica/linearização no boundary que controla o efeito, ou mecanismo provider-side equivalente. Checagem apenas no banco local antes de chamada remota não fecha a corrida entre commit local e efeito remoto.
1. **Admission obrigatória no adapter:** o contrato do adapter deve exigir verificação do permit e prova de admissão do destino antes de execute. Se o destino não oferece fencing/admission equivalente, o adapter não pode alegar execução segura; permanece MANUAL_ONLY / ZERO DESTINATIONS.
1. **Sem rebind de legado:** attempts históricos sem generation comprovada não recebem geração atual por backfill. Devem ficar BLOCKED/LEGACY_UNBOUND/UNKNOWN e exigir nova intenção explicitamente autorizada, preservando vínculo temporal e histórico.
1. **Idempotência por comparação exata:** em conflito/ON CONFLICT, reler o registro persistido e comparar todos os campos vinculantes (contract, generation, principal/context, destination, operation, idempotency key, payload digest, status e timestamps/validity aplicáveis). Só retornar sucesso idempotente quando igualdade integral for demonstrada; conflito divergente = fail-closed.
1. **Precisão numérica:** não converter BIGINT/monotonic counters para Number quando exceder Number.MAX_SAFE_INTEGER; usar string/BigInt ou tipo seguro end-to-end e testar limites.
1. **Append-only enforced:** eventos de revogação/admission/dispatch devem ter proteção no banco/permissions/triggers contra UPDATE/DELETE, não apenas convenção de código INSERT-only. Mudanças de estado devem gerar novos eventos.
1. **Outcome unknown:** se timeout, queda ou resposta perdida ocorrer depois que o efeito pode ter começado, marcar OUTCOME_UNKNOWN e reconciliar por readback autenticado; não retry automático até prova de NO_EFFECT ou idempotência provider-side.
## 3. Ordem técnica recomendada

- G3.1 — Definir schema lógico versionado do permit e binding; manter v0.2.2.1 como candidate não ratificado até revisão aplicável.
- G3.2 — Atualizar port/interface do adapter para exigir permit/generation e operação de destination admission; eliminar caminhos de execução que não possam provar autorização.
- G3.3 — Fazer worker carregar geração e binding imutável; re-hash e comparar command/outbox/intent antes de dispatch.
- G3.4 — Retirar backfill de geração atual em attempts históricos; criar tratamento explícito de legado sem geração.
- G3.5 — Implementar exact readback em idempotent conflict e teste de conflito divergente.
- G3.6 — Definir a semântica atômica provider-side de revoke/admission/effect; se não disponível, manter destino desativado.
- G3.7 — Enforce append-only no ledger e representação numérica segura para generation/fencing.
## 4. Provas negativas e de concorrência exigidas

- Permit ausente, issuer não confiável, signature/provenance inválida, expirado, revogado, policy version divergente, principal/tenant/resource/action/destination/environment mismatch: nenhuma chamada ao destino.
- Payload alterado entre reservation, outbox, worker e adapter: re-hash detecta divergência e bloqueia.
- Revogação antes do dispatch, durante a corrida entre admission e effect, e após lease takeover: efeito não autorizado não pode ocorrer; teste precisa executar no boundary que controla o efeito.
- Worker antigo com fencing/authorization generation obsoleta: destino rejeita atomicamente.
- ON CONFLICT com registro exatamente igual: retorna idempotent success após readback; registro pré-existente divergente: falha.
- Legacy attempt com generation NULL: permanece bloqueado, sem backfill para generation corrente.
- BIGINT próximo/acima de 2^53: preservação exata sem truncamento/rounding.
- Crash entre commit local, envio, efeito remoto e confirmação; resposta perdida; retry/replay; restore/failover: resultado reconciliado sem duplicar efeito.
- UPDATE/DELETE direto no ledger: negado pelo banco/permissions, não apenas pela API.
- Readback pós-efeito: autenticado por identidade/provider authority, vinculado a idempotency key, digest e referência do efeito.
## 5. Limites de prova e separação AUD9-01/AUD9-02

- Testes existentes em PostgreSQL efêmero, SQLite de referência ou mocks demonstram somente o comportamento do mecanismo e do ambiente testado; não provam revogação no provider real.
- AUD9-01 exige prova de fencing/revogação no boundary real que controla o efeito, incluindo concorrência, crash, stale worker e restore/failover no stack escolhido e autorizado.
- AUD9-02 exige DestinationContract específico, SoR/owner/service identity, semântica de commit, idempotência, consistência, readback autenticado e verificador provider-specific. Não pode ser fechado por SQL admission no banco de coordenação.
- Sem destino e enforcement aprovados: MANUAL_ONLY / ZERO DESTINATIONS; nenhum adapter externo é habilitado.
- Nenhum provider, banco ou cloud deve ser escolhido por este aditivo. ADR-001 e seleção de infraestrutura continuam sujeitos à decisão e gates próprios.
## 6. Estados e evidência

- APPROVED: preparação da especificação técnica documental dentro da delegação do CEO.
- IMPLEMENTED: somente este aditivo documental, após readback.
- TESTED: nenhum teste novo executado nesta etapa.
- VERIFIED: readback textual do documento, não validação de código ou terceiro.
- SYNCED: não executado.
- AUD9-01: OPEN/P0.
- AUD9-02: OPEN/P0, independente de AUD9-01.
- Nenhum patch, migration, test, workflow, secret, credential, destination call, merge, deployment ou production activation realizado.
**Precedência:** este aditivo detalha o plano existente sem substituir ADR-001, o registro P0, o contrato AIO-ACC-001, a matriz de evidências AUD9-01 ou o Plano de Prova. As provas SQLite/PostgreSQL históricas permanecem provas limitadas do mecanismo/ambiente de referência e não fecham AUD9-01.


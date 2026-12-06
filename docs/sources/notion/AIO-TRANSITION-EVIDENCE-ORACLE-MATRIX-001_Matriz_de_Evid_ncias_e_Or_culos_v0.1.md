# AIO-TRANSITION-EVIDENCE-ORACLE-MATRIX-001 — Matriz de Evidências e Oráculos v0.1

**Identificador:** AIO-TRANSITION-EVIDENCE-ORACLE-MATRIX-001
**Versão:** v0.1
**Data:** 2026-11-06
**Projeto:** AIO Digital Office / AIO Hub
**Natureza:** MATRIZ DOCUMENTAL DE EVIDÊNCIAS E ORÁCULOS — DRAFT / NÃO NORMATIVA / NÃO RATIFICADA
**Fonte-base:** AIO-ENTITY-TRANSITION-MATRIX-001 v0.1
**Método:** append-only; evidence-first; UNKNOWN explícito; sem execução de testes.

## 1. Objetivo e limites

Mapear, para cada transição identificada na matriz-base, quais evidências seriam necessárias, qual domínio deve ser autoridade da informação, qual cobertura mínima é exigida e como tratar evidência antiga, incompleta ou conflitante.

Esta matriz é um plano documental de oráculos. Não afirma que fontes de dados, logs, outbox, contratos, endpoints, event stores, destinos ou mecanismos de verificação existam ou estejam configurados.

**Distinções obrigatórias**

- **Fonte candidata:** domínio que deveria fornecer a evidência; ainda não equivale a fonte real selecionada.
- **Autoridade concreta:** sistema/registro/owner efetivamente designado em contrato aprovado. Quando não identificado, UNKNOWN.
- **Oráculo:** regra para decidir se a evidência é suficiente para sustentar um resultado.
- **Cobertura:** conjunto de entidades, identificadores, eventos, intervalo temporal, páginas/partições e estados que precisam estar incluídos.
- **Frescor:** evidência ainda válida para a decisão no instante em que será consumida.
- **Readback:** nova leitura independente ou autoritativa do estado/efeito, correlacionada com a intenção original.
- **NOT RUN:** nenhum teste foi executado nesta atividade.
## 2. Fontes examinadas e proveniência

- Matriz de transições v0.1: AIO-ENTITY-TRANSITION-MATRIX-001 — Matriz Documental de Transições v0.1
- Crosswalk de entidades/estados v0.1: AIO-ENTITY-STATE-CROSSWALK-001 — Matriz Documental de Entidades e Estados v0.1
- AUD9-03..08 Normative Resolution Specification 001: AIO Hub — AUD9-03..08 Normative Resolution Specification 001
- Contrato v0.2.9-draft: AIO-TECH-CONTRACT-001 — Reconciliação v0.2.9-draft
- AUDIT-009: AIO-TECH-AUDIT-009 — Auditoria Independente da v0.2.9
- AIO-OPS-CONTRACT-001 v0.1: AIO-OPS-CONTRACT-001 — Contratos Operacionais Integrados v0.1 (Rascunho)
- Destination Contract Registry v0.1: AIO Hub — Destination Contract Registry v0.1 — Initial Inventory
As fontes são documentais e possuem status draft/não ratificado, conforme seus próprios registros. O inventário consultado não apresenta DestinationContracts concretos preenchidos. AUD9-01 e AUD9-02 permanecem blockers P0; os testes AC-01..AC-34 permanecem NOT RUN.

## 3. Modelo de autoridade da evidência

**Regra:** não elevar fonte candidata a fonte autoritativa sem identificar o sistema, o owner, a política de acesso, a semântica de consistência, o mecanismo de readback e a aprovação exigida.

## 4. Contrato mínimo de um Evidence Object

Os campos abaixo são uma lista documental de requisitos; não constituem schema nem proposta de implementação.

A evidência deve ser preservada sem reescrever o fato histórico. Correções são novas entradas referenciando a evidência anterior; não apagar ou substituir silenciosamente registros.

## 5. Oráculos transversais

### 5.1 Autorização válida

Só aceitar autorização se ator/autoridade forem identificáveis, escopo cobrir exatamente a intenção, digest corresponder, decisão estiver vigente e não revogada, e política exigida estiver satisfeita.

Não prova autorização: mensagem sem atribuição, aprovação genérica, aprovação para outro digest/escopo, silêncio, solicitação enviada ou status local APPROVED sem registro atribuível.

Fonte autoritativa concreta: UNKNOWN. Exigir referência de aprovação, identidade do aprovador, papel, escopo, digest, validade, política e readback.

### 5.2 Estado interno consistente

Estado lido deve corresponder à entidade/versão esperada; transição anterior e nova devem ser compatíveis; não pode existir gravação obsoleta, duplicidade incompatível ou ownership inválido.

Cobertura: IDs completos, state_version, eventos concorrentes, transições anteriores e posteriores e leitura após escrita. Fonte autoritativa concreta: UNKNOWN. Uma resposta do worker ou cache isolado não prova o estado canônico.

### 5.3 Reserva e fencing válidos

Reserva exclusiva para o escopo, owner vigente, lease conforme autoridade de tempo definida, token estritamente monotônico e rejeição do token obsoleto no ponto real do efeito.

Cobertura: concorrência, expiração/renovação, worker antigo ainda vivo, partição, failover, backup/restore, rollback e reuso de token.

Fonte autoritativa concreta: UNKNOWN. Verificação apenas no worker é insuficiente segundo AUDIT-009. Enforcement real NÃO DEMONSTRADO; AUD9-01 P0 OPEN.

### 5.4 Dispatch não enviado versus envio possível

**Oráculo de não envio local:** só classificar LOCAL_NOT_DISPATCHED_PROVEN quando a autoridade local durável provar que dispatch não foi autorizado, enfileirado ou liberado, e não existe operação pendente na fronteira definida.

**Oráculo de envio possível:** se dispatch foi liberado, entregue, ou não for possível excluir essa possibilidade, classificar OUTCOME_UNKNOWN até readback remoto autoritativo.

Não prova não envio: worker ausente, log sem entrada, timeout, lease expirado, fila consultada parcialmente, crash, resposta perdida ou consulta eventualmente consistente sem cobertura completa.

Fonte autoritativa concreta: UNKNOWN; fronteira durável de dispatch ainda não definida. AUD9-02 P0 OPEN.

### 5.5 Efeito confirmado

- **CONFIRMED_COMMITTED:** prova positiva do destino, autoritativa, vigente, correlacionada à operação e contrato, com semântica explícita de commit e cobertura do objeto/efeito.
- **CONFIRMED_NO_EFFECT:** prova contratual completa de ausência, cobrindo toda superfície, janela de visibilidade, filtros, paginação, histórico, tombstones e operações assíncronas aplicáveis. Sem contrato concreto, este outcome não pode ser afirmado.
- **PARTIAL_EFFECT:** prova de subconjunto aplicado, com identificação dos itens/efeitos e limites do conjunto.
- **OUTCOME_UNKNOWN:** evidência insuficiente, atrasada, cobertura incompleta, janela aberta ou destino indisponível.
- **CONFLICTING_EVIDENCE:** fontes autoritativas ou observações relevantes incompatíveis sem regra contratual de precedência.
### 5.6 Compensação concluída

Compensação é nova Operation, vinculada à operação original, com aprovação e contrato próprios; exige readback positivo do efeito compensatório e avaliação do estado residual.

Não prova: comando de compensação enviado, resposta HTTP isolada, intenção de reversão ou ausência de erro no worker.

Fonte autoritativa concreta e regra de reversibilidade: UNKNOWN. Não executar compensação automática com base apenas nesta matriz.

## 6. Matriz por transição — Task, Cycle e Attempt

## 7. Matriz por transição — Operation

## 8. Entidades sem máquina de estados própria confirmada

## 9. Frescor, validade e expiração da evidência

Não existe duração universal de validade aprovada. Cada contrato deverá definir a janela por tipo de evidência. Até isso ocorrer:

1. **Autorização:** revalidar imediatamente antes da transição que a consome; checar expiração, revogação, escopo e digest.
1. **Reservation/lease/fencing:** validar no limite da transição e no ponto de efeito; leitura anterior não garante ownership atual.
1. **Estado interno:** usar versão/estado atual e readback após gravação; cache ou snapshot antigo não prova estado atual.
1. **Dispatch:** evidência deve identificar a fronteira durável e o momento em que envio se tornou possível.
1. **Destination readback:** respeitar janela de visibilidade, consistência, paginação e retenção definidos pelo contrato; antes disso, ausência é inconclusiva.
1. **Compensação:** revalidar precondições, estado do efeito original e autorização antes de executar; confirmar resultado por novo readback.
1. **Auditoria:** preservar observed_at e recorded_at separadamente; relógio e precisão oficiais permanecem UNKNOWN.
**Regra fail-closed:** se a validade não puder ser determinada, a evidência não autoriza efeito nem classificação conclusiva de ausência.

## 10. Cobertura mínima e completude

Uma declaração de evidência completa exige, conforme aplicável:

- todos os IDs de correlação relevantes (tenant/project/task/cycle/attempt/operation/dispatch/destination);
- toda a sequência de eventos desde a última fronteira conhecida até a decisão;
- todas as páginas/partições/filtros e intervalos temporais do readback;
- estados assíncronos, callbacks, tombstones, exclusões e operações pendentes;
- janela máxima de visibilidade do destino e retenção de histórico;
- todas as tentativas anteriores com idempotency_key e digest;
- todas as reservas/fencing relevantes, inclusive failover/restore;
- prova de que nenhuma superfície omitida pode conter o efeito procurado.
Cobertura UNKNOWN ou parcial nunca equivale a ausência confirmada. A lista concreta por destino só poderá ser completada com DestinationContract aprovado.

## 11. Regras para evidência stale, incompleta ou conflitante

### 11.1 Precedência de conflito

Não há hierarquia universal de fontes aprovada. Cada DestinationContract deve declarar:

- fonte autoritativa por tipo de fato;
- regra para fontes com consistência/latência diferentes;
- como resolver eventos fora de ordem;
- tratamento de timestamps conflitantes;
- processo e autoridade para decisão humana;
- preservação de evidências divergentes.
Até a definição contratual, conflito permanece CONFLICTING_EVIDENCE e bloqueia qualquer efeito repetido.

## 12. Critérios de aceitação documental por outcome

## 13. Relação com AC-01..AC-34 e estado de testes

A matriz mapeia requisitos de oráculo que podem orientar futura validação documental/técnica, mas não cria casos de teste executáveis, fixtures, harness, código ou infraestrutura.

- AC-01..AC-34: conforme plano documental AUD9-06; execução NOT RUN.
- Cobertura de testes por transição: proposta futura; não calculada.
- Evidência de execução: inexistente nesta atividade.
- Critérios mensuráveis de cada destino: dependem de DestinationContract concreto.
- Revisão independente: não realizada nesta atividade.
## 14. Bloqueadores e questões abertas

## 15. Conclusão

A documentação permite definir os tipos de prova necessários e critérios conservadores para evitar inferir sucesso ou ausência de efeito sem evidência suficiente. Contudo, as fontes autoritativas concretas, os owners, os contratos de destino, as janelas de visibilidade e as regras específicas de precedência ainda não foram estabelecidos.

Portanto:

- a matriz é um artefato de preparação documental, não um mecanismo operacional;
- UNKNOWN permanece para todos os campos sem fonte comprovada;
- nenhum outcome real foi classificado nesta atividade;
- nenhum teste foi executado;
- nenhum blocker ou gate foi encerrado.
## 16. Estado desta entrega

- **APPROVED:** escopo documental autorizado pelo comando do CEO nesta conversa.
- **IMPLEMENTED:** documento criado separadamente, append-only.
- **TESTED:** NOT RUN; nenhum teste foi solicitado ou executado.
- **VERIFIED:** depende de readback após gravação; integridade nativa Notion poderá permanecer unverified.
- **SYNCED:** não executado.
- Originais e histórico: preservados; nenhuma fonte alterada.
- Schema, código, fixtures, testes, runtime, integrações, deploy e produção: não criados/executados.
- Nenhuma autoridade, ratificação, fonte concreta ou decisão técnica foi presumida.
## 17. Próxima ação documental possível

Preparar um DestinationContract Readiness & Evidence Gap Register sem selecionar destinos: consolidar, por campo obrigatório, se existe fonte, owner, autoridade, cobertura, frescor, readback, retenção, semântica de ausência, idempotência, fencing e compensação; marcar cada item como PRESENT / PARTIAL / UNKNOWN / NOT PROVIDED com referência à evidência documental. Não criar contratos reais nem preencher valores por suposição.


# AIO-TECH-CONTRACT-001 — Reconciliação v0.2.8-draft

Identificador: AIO-TECH-CONTRACT-001
Versão: v0.2.8-draft
Data: 2026-10-30
Estado: DRAFT PARA REVISÃO TÉCNICA — NÃO NORMATIVO — NÃO RATIFICADO

# 1. Objetivo e escopo

Esta revisão trata prioritariamente do bloqueador AUD7-01 identificado em AIO-TECH-AUDIT-007: circularidade entre READY → IN_PROGRESS da Task e NOT_STARTED → RUNNING da Attempt.

A revisão define um comando lógico coordenado, pré-condições, pós-condições e tratamento de falha. A implementação depende da decisão arquitetural do CTO e da ratificação de OPS/Orquestrador.

Escopo desta versão: abertura coerente de execução e sua compensação imediata. AUD7-02/AUD7-03 e demais achados permanecem abertos conforme AUDIT-007.

# 2. Fontes e hierarquia

- AIO-TECH-AUDIT-007 — Auditoria Independente da v0.2.7
- AIO-TECH-CONTRACT-001 — Reconciliação v0.2.7-draft
- AIO-OPS-CONTRACT-001 — Contratos Operacionais Integrados v0.1 (Rascunho)
O OPS v0.1 é rascunho operacional, não fonte normativa ratificada para esta máquina. Seus estados operacionais (proposto, aguardando autorização, em execução, parcial, bloqueado, falhou, concluído) devem continuar preservados como vocabulário de saída até harmonização formal. Não se presume que READY/IN_PROGRESS substituam ou sejam equivalentes aos estados OPS.

# 3. Regra central — comando coordenado de início

## 3.1 Remoção da circularidade

É proibido validar as duas transições como comandos independentes com pré-condições mutuamente dependentes.

Introduz-se o comando lógico único START_TASK_EXECUTION, que coordena:

1. validação de autorização, escopo, policy, ausência de outro cycle OPEN e ausência de attempt concorrente incompatível;
1. criação de um novo cycle em OPEN;
1. criação de uma attempt em RUNNING;
1. transição da Task de READY para IN_PROGRESS;
1. gravação dos eventos e referências de causalidade.
A aceitação do comando é definida pelo estado agregado anterior e pelo estado agregado posterior. Não existe estado observável em que a Task esteja IN_PROGRESS sem a Attempt RUNNING correspondente, ou em que a Attempt esteja RUNNING enquanto a Task permaneça READY.

## 3.2 Pré-condições do comando

- Task existe e está READY.
- Autorização exigida está válida, não expirada nem revogada.
- Policy e versão de contrato são identificadas.
- Não existe outro cycle OPEN para a mesma task.
- Não existe outra attempt RUNNING incompatível com o perfil de concorrência aprovado.
- Identidades novas de cycle_id e attempt_id foram reservadas sem colisão.
- Idempotency key do comando está definida e vinculada ao payload/fingerprint.
- Permissões e limites foram verificados pelo ator autorizado.
Falha em qualquer pré-condição rejeita o comando sem iniciar execução nem produzir efeito externo.

## 3.3 Pós-condições de sucesso

Uma aceitação confirmada deve produzir, como uma única transição lógica:

- Task: READY → IN_PROGRESS.
- Cycle: inexistente → OPEN.
- Attempt: inexistente → RUNNING.
- Evento de domínio: TASK_EXECUTION_STARTED, correlacionado por task_id, cycle_id, attempt_id, command_id e trace_id.
Os três registros e o evento/outbox correspondente devem ser persistidos na mesma fronteira atômica local ou por protocolo alternativo formalmente aprovado pelo ADR do CTO. Se o mecanismo não conseguir demonstrar a atomicidade lógica, o comando não pode ser declarado concluído.

## 3.4 Idempotência do comando

Repetição da mesma command_id/idempotency key e mesmo fingerprint retorna o resultado persistido original; não cria outro cycle nem outra attempt.

Mesma chave com fingerprint diferente resulta em CONFLICT e bloqueio.

Nova execução intencional após falha/fechamento exige novo command_id e, quando aplicável, novo cycle_id. A chave antiga não é reutilizada para representar intenção diferente.

## 3.5 Falha antes/depois do commit

- Falha comprovadamente anterior ao commit: nenhum dos três estados é publicado; comando pode ser submetido novamente sob as regras de idempotência.
- Commit confirmado: os três estados e o evento correspondente existem; retorno ao chamador pode ser repetido por readback.
- Commit de resultado desconhecido: estado do comando é OUTCOME_UNKNOWN; não criar novo cycle nem attempt até leitura da fonte autoritativa e reconciliação.
- Falha parcial observada: violação de invariante; bloquear novas execuções da task, emitir incidente e encaminhar para reconciliação. Não corrigir silenciosamente nem inferir sucesso.
# 4. Alternativa se não houver transação local única

Se o stack escolhido não suportar a fronteira atômica necessária, o CTO deve propor ADR de saga com estado explícito de reserva/inicialização e compensações determinísticas.

A saga deverá:

- introduzir um estado técnico de inicialização/reserva, sem confundi-lo com estado operacional OPS;
- impedir dispatch/efeitos externos durante a inicialização;
- registrar cada passo e sua confirmação;
- definir timeout, fencing, recuperação, compensação e estado UNKNOWN;
- garantir que falha ou crash não deixe task/attempt em combinação que autorize execução indevida;
- manter a task bloqueada para novas tentativas até reconciliação.
A saga é alternativa arquitetural não selecionada. Não se deve implementar transições parciais por conveniência sem ADR e ratificação.

# 5. Matriz mínima de invariantes para início

Combinações não listadas não são autorizadas. Esta matriz cobre apenas o comando de início; não substitui a matriz exaustiva de todo o ciclo de vida.

# 6. Relação com OPS e Orquestrador

- O Orquestrador continua sendo autoridade de coordenação, sem se tornar executor de permissões reservadas.
- A Task operacional deve continuar apresentando os estados e resultados definidos no contrato OPS. A correspondência entre estados operacionais e estados técnicos deve ser formalizada em tabela de mapeamento aprovada, não inferida.
- O comando START_TASK_EXECUTION não concede autorização; apenas consome uma autorização previamente válida.
- CEO/owners mantêm as aprovações reservadas por política.
- Nenhuma aprovação documental desta proposta libera runtime ou ação externa.
# 7. Critérios de aceite documental de AUD7-01

AUD7-01 somente poderá ser considerado encerrado após:

1. revisão independente confirmar ausência de pré-condições circulares;
1. OPS ratificar o mapeamento de estados e a semântica de início;
1. Orquestrador ratificar autoridade, comando e idempotência;
1. CTO ratificar a fronteira transacional ou ADR de saga;
1. Segurança/Risk revisar autorização, concorrência e fail-closed;
1. matriz completa de estados e corridas ser produzida;
1. fixtures e testes de transição serem autorizados e executados separadamente, com resultados e readback.
# 8. Disposição dos achados

- AUD7-01: CORREÇÃO DOCUMENTAL PROPOSTA — NÃO ENCERRADO; depende de ratificações, ADR e auditoria.
- AUD7-02: ABERTO — protocolo real de crash recovery/fencing não demonstrado.
- AUD7-03: ABERTO — DestinationContracts e prova operacional de ausência não fornecidos.
- AUD7-04 a AUD7-10: ABERTOS.
- Achados AUD6/AUD5/AUD4 herdados: permanecem conforme auditorias anteriores; nenhum é encerrado por inferência.
# 9. Estado de execução e limites

- Documento: v0.2.8-draft.
- Natureza: proposta documental focada em AUD7-01.
- Ratificações OPS/CTO/Orquestrador/Segurança: pendentes.
- ADR CTO: não criado.
- JSON Schema: não criado.
- Fixtures/testes: não executados.
- Runtime, persistência, migração, integração, enforcement, deploy e produção: não executados/não autorizados.
- Nenhuma mudança foi feita no AIO-OPS-CONTRACT-001; ele foi consultado apenas como referência.
Conclusão: V0_2_8_DRAFT_PREPARED / AUD7_01_DOCUMENTARY_CORRECTION_PROPOSED / OWNER_RATIFICATION_PENDING / ADR_PENDING / SCHEMA_BLOCKED.

# 10. Proveniência

- AIO-TECH-AUDIT-007 — Auditoria Independente da v0.2.7
- AIO-TECH-CONTRACT-001 — Reconciliação v0.2.7-draft
- AIO-OPS-CONTRACT-001 — Contratos Operacionais Integrados v0.1 (Rascunho)
Nova página independente. Versões e auditorias anteriores preservadas.

> 🗄️ **SUPERADO — NS-1.2**
Substituído por `AIO-TECH-CONTRACT-001 — Reconciliação v0.2.9-draft`
Estado: histórico. Mantido como evidência; não é a versão válida.
Marcado em 2026-11-07.


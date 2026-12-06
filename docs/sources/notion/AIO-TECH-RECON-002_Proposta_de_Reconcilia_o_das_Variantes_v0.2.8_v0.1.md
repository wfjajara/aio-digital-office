# AIO-TECH-RECON-002 — Proposta de Reconciliação das Variantes v0.2.8 — v0.1

**Identificador:** AIO-TECH-RECON-002
**Projeto:** AIO Digital Office / AIO-TECH-CONTRACT-001
**Versão:** v0.1 — PROPOSTA DOCUMENTAL
**Data:** 2026-11-06
**Estado:** DRAFT — NÃO NORMATIVO — NÃO RATIFICADO — NÃO SUBSTITUI FONTES
**Autoridade decisória:** CEO
**Natureza:** reconciliação documental das duas páginas com mesmo título e versão v0.2.8-draft.

## 1. Objetivo e limites

Resolver a ambiguidade de linhagem causada por duas páginas distintas intituladas “AIO-TECH-CONTRACT-001 — Reconciliação v0.2.8-draft”, preservando ambas e explicando sua relação com AUDIT-008, v0.2.9-draft, AUDIT-009 e os artefatos de remediação existentes.

Esta proposta:

- não promove nenhuma variante a contrato normativo;
- não declara ratificação de CTO, OPS, Orquestrador, Segurança/Risk ou owners;
- não encerra achados de auditoria;
- não altera os documentos-fonte;
- não seleciona stack, engine, banco, fila ou protocolo de produção;
- não autoriza schema, código, testes, runtime, integração, migração, deploy ou produção.
## 2. Fontes primárias preservadas

### Variante A — comando lógico coordenado

AIO-TECH-CONTRACT-001 — Reconciliação v0.2.8-draft

Propõe o comando lógico único `START_TASK_EXECUTION`, que coordena validação de autorização, criação do Cycle OPEN, criação da Attempt RUNNING e transição Task READY → IN_PROGRESS como resultado agregado. Exige fronteira atômica local ou protocolo alternativo formalmente aprovado pelo ADR do CTO. Se não houver transação local única, admite uma saga com estado explícito de inicialização/reserva, sem dispatch durante a inicialização.

### Variante B — estado intermediário explícito

Untitled

Propõe Task.STARTING como estado transitório de reserva e inicialização. A sequência cria Cycle OPEN e Attempt, valida ownership/lease, confirma Attempt RUNNING e somente então move Task para IN_PROGRESS. STARTING proíbe dispatch. Inclui matriz mínima de falhas, compensação explícita e reconciliação quando ownership ou resultado forem incertos.

As duas páginas têm IDs diferentes, conteúdos diferentes e devem permanecer preservadas como fontes distintas.

## 3. Comparação técnica

## 4. Leitura da linhagem documental

1. AUDIT-007 identificou a circularidade entre READY → IN_PROGRESS e Attempt RUNNING.
1. As duas variantes v0.2.8 propuseram correções documentais distintas para AUD7-01.
1. AUDIT-008 examinou a abordagem com Task.STARTING (Variante B). Considerou a sequência ordenável e o dispatch bloqueado durante STARTING, mas manteve AUD8-01 e AUD8-02 como bloqueadores e os achados adicionais abertos.
1. A v0.2.9 declara como base a v0.2.8-draft e AUDIT-008; mantém STARTING, amplia requisitos de reserva/fencing e proíbe retorno automático a READY sem prova adequada. A nota de linhagem não promove nem revoga nenhuma versão.
1. AUDIT-009 examinou v0.2.9 e identificou AUD9-01/AUD9-02 como bloqueadores, além de AUD9-03..08.
1. A existência da Variante A não demonstra que ela foi selecionada, auditada ou incorporada integralmente à sucessora.
**Conclusão de linhagem:** a Variante B é a proposta v0.2.8 diretamente coberta pela cadeia AUDIT-008 → v0.2.9 → AUDIT-009. Isso é uma constatação de proveniência, não uma ratificação técnica ou declaração de superioridade normativa. A Variante A permanece uma fonte independente e não deve ser apagada ou tratada como duplicata idêntica.

## 5. Proposta de síntese — sujeita à decisão técnica

Recomenda-se considerar a seguinte composição como base para uma futura revisão, sem aprová-la por este documento:

### 5.1 Comando e protocolo

- `START_TASK_EXECUTION` pode representar o comando lógico de início e a intenção idempotente do solicitante.
- O protocolo interno pode usar transação local única ou saga com Task.STARTING, conforme decisão documentada no ADR-CTO-001.
- Se a saga for adotada, STARTING é estado explícito e persistido; não é sinônimo de READY ou IN_PROGRESS.
- Se uma transação local única for adotada, a implementação deve provar a fronteira atômica e o resultado agregado. Não se deve afirmar que a transação é atômica apenas porque existe um comando único.
### 5.2 Invariantes comuns propostas

1. Uma autorização válida e identificada precede o início.
1. No perfil padrão, não pode haver mais de uma reserva/cycle/attempt incompatível ativa para a mesma Task.
1. STARTING nunca autoriza dispatch ou efeito externo.
1. Dispatch exige estado agregado confirmado, autorização válida e fencing atual, validado no ponto efetivo de efeito.
1. Resultado de commit ou dispatch desconhecido implica OUTCOME_UNKNOWN/RECONCILIATION_REQUIRED e bloqueia retry automático.
1. Timeout, lease expirado, worker indisponível ou leitura negativa eventual não provam ausência de efeito.
1. Idempotência deve ter escopo, unicidade, fingerprint, retenção, replay e recuperação definidos.
1. Compensações não apagam histórico e não podem liberar READY sem prova durável de que nenhum dispatch foi possível e nenhuma operação permanece pendente.
1. Se destino não suportar fencing/deduplicação verificável, classificar a operação como não elegível a retry automático; execução manual controlada exige autoridade e registro explícitos.
### 5.3 Limites da síntese

A síntese não resolve por si só:

- autoridade persistente, engine, isolamento, constraints e compare-and-set;
- lease, relógio, fencing monotônico e comportamento após failover/restore;
- enforcement no destino ou ponto de efeito;
- fronteira durável de autorização/enqueue/dispatch;
- DestinationContracts concretos por destino/operação;
- máquina completa de Task, Cycle, Attempt, Verification, Operation, Dispatch, Effect e Reconciliation;
- semântica completa de retry, compensação, intervenção humana e retomada;
- mapeamento ratificado entre estados técnicos e estados OPS;
- oráculos, critérios de aceite e testes autorizados.
## 6. Artefatos existentes que devem ser reutilizados

Esta proposta não substitui nem duplica os trabalhos existentes:

- AIO-TECH-AUDIT-008 — Auditoria Independente da v0.2.8
- AIO-TECH-CONTRACT-001 — Reconciliação v0.2.9-draft
- AIO-TECH-AUDIT-009 — Auditoria Independente da v0.2.9
- AIO-TECH-REMEDIATION-009 — Plano de Resolução dos Bloqueadores AUD9-01 e AUD9-02
- ADR-CTO-001 — Decisão de Stack e Protocolo de Coordenação v0.1 — DRAFT
- AIO HUB — P0 Resolution Design — AUD9-01 & AUD9-02 — Draft 0.1
- AIO-TECH-INVENTORY-001 — Inventário Técnico e Evidências da Arquitetura v0.1
O ADR-CTO-001 e o P0 Resolution Design já estruturam parte das decisões de reserva, fencing e DestinationContracts. A próxima revisão deve apontar para esses documentos e preencher lacunas, não reescrever seu conteúdo.

## 7. Decisões e revisões ainda necessárias

Nenhum responsável nominal aceitou essas atribuições por este registro; os papéis acima são os participantes exigidos nos documentos existentes.

## 8. Estado dos achados e gates

- AUD7-01: melhoria documental proposta nas variantes, mas não encerrado.
- AUD8-01/AUD8-02: parcialmente abordados pela v0.2.9, não encerrados.
- AUD9-01/AUD9-02: BLOQUEADORES abertos.
- AUD9-03..AUD9-06: achados altos abertos.
- AUD9-07..AUD9-08: achados médios abertos.
- Ratificações: não presumidas.
- ADR-CTO-001: draft; decisão não tomada.
- DestinationContracts concretos: não apresentados nas fontes examinadas.
- Schema freeze: bloqueado.
- Testes/fixtures: não executados.
- Implementação, integração, migração, enforcement, deploy e produção: não executados nem autorizados.
## 9. Recomendação e encaminhamento

**Recomendação documental:** manter a Variante B como a linhagem diretamente examinada por AUDIT-008 e utilizada como base declarada da v0.2.9; preservar a Variante A como proposta alternativa complementar; submeter a síntese da seção 5 à revisão CTO/OPS/Orquestrador/Security, usando ADR-CTO-001, REMEDIATION-009 e P0 Resolution Design como artefatos de trabalho existentes.

Não escolher a arquitetura nem promover a síntese a contrato normativo nesta etapa.

**Próxima ação autorizável:** revisão técnica documental da síntese e preenchimento das decisões REC-01..REC-09. Qualquer schema, código, fixture, teste, runtime, integração, mudança de permissão, migração, deploy ou produção exige autorização específica posterior.

## 10. Proveniência e preservação

Fontes primárias:

- Variante A: AIO-TECH-CONTRACT-001 — Reconciliação v0.2.8-draft
- Variante B: Untitled
- AUDIT-008: AIO-TECH-AUDIT-008 — Auditoria Independente da v0.2.8
- v0.2.9: AIO-TECH-CONTRACT-001 — Reconciliação v0.2.9-draft
- AUDIT-009: AIO-TECH-AUDIT-009 — Auditoria Independente da v0.2.9
Preservação: as duas variantes, auditorias, contrato sucessor e artefatos de remediação permanecem como fontes independentes. Este documento é uma nova proposta de reconciliação e não altera, move, substitui ou ratifica nenhum deles.

**Registro de execução:** APPROVED — preparação autorizada pelo CEO nesta conversa; IMPLEMENTED — proposta documental preparada e criada nesta página; TESTED — não aplicável; VERIFIED — readback do conteúdo a realizar; SYNCED — não executado.

## Correção de linhagem — adendo append-only — 2026-11-22

**Aprovado pelo CEO:** correção da formulação de linhagem desta página, conforme a verificação de proveniência (AIO-TECH-PROVENANCE-ADDENDUM-001, 2026-11-06).

**Correção:** a afirmação de que a direção lógica "Alternativa A" foi ratificada pelo CEO **não está comprovada** nas fontes primárias verificadas. Essa atribuição não deve ser usada como evidência.

**Distinções obrigatórias:**

- **Variante A (v0.2.8):** proposta de comando lógico coordenado START_TASK_EXECUTION.
- **Variante B (v0.2.8):** proposta com estado intermediário Task.STARTING.
- **Alternativa A (ADR-001 v0.2):** banco relacional transacional com constraints, CAS, locks, outbox e workers. Pertence a outra matriz de alternativas.
- **Alternativas B a D (ADR-001 v0.2):** coordenador dedicado, arquitetura híbrida e execução manual controlada.
**Formulação corrigida:** a direção lógica associada à Variante A permanece registrada como proposta de comando coordenado. A revisão atual não localizou ratificação específica dessa variante. A autorização do CEO para o fluxo G1 a G5 autoriza a revisão, não a seleção da variante. Quanto ao protocolo físico (transação única ou saga com STARTING), a decisão tomada pelo CEO em REC-02 é STARTING persistido como padrão, com transação única apenas com prova de atomicidade no ambiente real.

**Limites:** este adendo corrige a linhagem. Não altera o conteúdo original, não ratifica nenhuma variante e não encerra REC ou AUD9.

**Estados:** APPROVED — correção de linhagem decidida pelo CEO; IMPLEMENTED — adendo append-only gravado; VERIFIED — readback pendente.


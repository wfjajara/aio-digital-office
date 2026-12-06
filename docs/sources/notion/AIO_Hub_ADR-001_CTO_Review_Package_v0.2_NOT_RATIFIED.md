# AIO Hub — ADR-001 CTO Review Package v0.2 — NOT RATIFIED

**Identificador:** AIO-HUB-ADR-001-REVIEW-002
**Versão:** 0.2 — Pacote para revisão CTO
**Estado:** DRAFT / REVIEW PACKAGE / NOT RATIFIED / NOT IMPLEMENTATION AUTHORIZATION
**Escopo:** AUD9-01 — coordenação, reserva transacional, fencing e dispatch

## 1. Objetivo

Consolidar as perguntas, alternativas, critérios de comparação e evidências necessárias para que o CTO emita uma recomendação técnica atribuível e o CEO ratifique as decisões reservadas. Este documento não escolhe engine, fornecedor ou região, não substitui ADR-CTO-001 v0.1 e não autoriza implementação.

## 2. Decisões executivas já conhecidas

- A direção inicial single-region foi aprovada como orientação.
- A decisão Universal Tool Freedom estabelece neutralidade de ferramenta/fornecedor.
- Nenhum banco, engine, cloud provider, região concreta ou arquitetura de produção foi ratificado.
- PostgreSQL 18, CockroachDB e YugabyteDB aparecem como candidatos preliminares, não selecionados.
- AWS RDS, Google Cloud SQL e Azure PostgreSQL aparecem em comparação preliminar de classes de infraestrutura, não como escolha.
- Neon não deve ser selecionado/conectado por inferência; registros anteriores dizem que não é opção disponível/aprovada para este projeto.
## 3. Problema a resolver

O sistema precisa de uma autoridade durável para:

1. aquisição atômica de reserva por escopo protegido;
1. ownership exclusivo e lease;
1. fencing token monotônico e não reutilizável;
1. rejeição de worker obsoleto no ponto efetivo do efeito;
1. dispatch/outbox com recuperação determinística;
1. fail-closed diante de incerteza, partição, falha de autoridade ou restore;
1. histórico auditável de tentativas e reconciliação.
Um lease isolado, lock local ou validação apenas no worker não prova fencing efetivo. Outbox não torna efeito remoto atômico. Exactly-once não deve ser prometido sem cooperação/idempotência do destino.

## 4. Alternativas a comparar pelo CTO

Nenhuma alternativa está escolhida. CTO deve avaliar adequação ao workload e ao ambiente real, não por familiaridade.

## 5. Matriz de decisões ADR

## 6. Invariantes obrigatórios propostos

- Uma única autoridade persistente de coordenação por escopo protegido.
- Aquisição de reserva atômica e exclusiva.
- Token de fencing estritamente crescente e não reutilizado após recuperação.
- Worker sem ownership atual não pode produzir efeito.
- Validação de fencing ocorre no ponto efetivo do efeito, não apenas antes no worker.
- STARTING não autoriza dispatch.
- Perda/incerteza da autoridade bloqueia novos dispatches.
- OUTCOME_UNKNOWN bloqueia retry automático até reconciliação.
- CONFIRMED_NO_EFFECT requer prova contratual completa; timeout/HTTP error/lease expirado não bastam.
- Sem fencing ou deduplicação no destino, classificar como execução manual controlada ou bloqueada.
- Não alegar exactly-once sem prova e cooperação do destino.
## 7. Testes de aceitação a planejar

AC-01..AC-22 estão definidos no harness da branch experimental. Cenários MODEL/MIXED/REAL devem ser preservados. Testes reais exigem engine, schema, adapter, destino, ambiente e autorização específicos. A execução de testes não está autorizada por este pacote.

## 8. Pareceres e ratificações

## 9. Critério de ratificação

ADR só pode ser proposto para ratificação após inventário real, recomendação CTO atribuível, reviews de OPS/Engineering/Security, matriz de falhas, modelo de fencing, custos e plano de teste. A ratificação do ADR não autoriza automaticamente compras, provisionamento, credenciais, integração, testes externos, migração, deploy ou produção.

## 10. Estado

- AUD9-01: OPEN / P0.
- ADR-001: REVIEW PACKAGE DRAFT / NOT RATIFIED.
- Engine/provider/region: UNKNOWN / NOT SELECTED (single-region direction approved only).
- Runtime/dispatcher/durable fencing: NOT VERIFIED.
- Tests against durable infrastructure: NOT RUN.
- Implementation and production: NOT AUTHORIZED.
## 11. Proveniência

- AIO-TECH-AUDIT-009 — Auditoria Independente da v0.2.9
- AIO-TECH-REMEDIATION-009 — Plano de Resolução dos Bloqueadores AUD9-01 e AUD9-02
- AIO HUB — P0 Resolution Design — AUD9-01 & AUD9-02 — Draft 0.1
- Branch experimental P0

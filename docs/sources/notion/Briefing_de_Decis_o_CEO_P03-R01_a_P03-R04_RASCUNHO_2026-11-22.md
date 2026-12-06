# Briefing de Decisão CEO — P03-R01 a P03-R04 — RASCUNHO — 2026-11-22

> **Estado:** DOCUMENTADO — briefing de decisão para o CEO. Nenhuma decisão presumida.
**Origem:** AIO-REC-MATRIX-001, seção P04 (2026-11-06) e checkpoints de 17/11.
**Escopo:** P03-R01 a P03-R04. Não altera contratos, ratifica nada ou autoriza implementação.

## Decisão 1 — Authorization × approval_id (P03-R01)

**Recomendação técnica:** B. Usar Authorization como nome canônico do registro e approval_id como seu identificador. Manter Decision/decision_id separado.
**Alternativas:** A (Approval como entidade canônica); C (entidades distintas, só se tiverem autoridade e ciclo de vida diferentes).
**Decisão do CEO:** ☐ A  ☒ B  ☐ C  ☐ devolver para análise — APROVADO 2026-11-22

## Decisão 2 — Máquinas de estado de Project, Task e Operation (P03-R02)

**Recomendação técnica:** A. Manter máquinas distintas por entidade. Project tem estado agregado derivado de tarefas, decisões e bloqueios. Não há equivalência automática entre Project, Task e Operation. O modelo BACKLOG/READY/IN_PROGRESS/REVIEW/DONE fica só como vocabulário de interface.
**Alternativas:** B (máquina única); C (Project como único estado normativo).
**Decisão do CEO:** ☒ A  ☐ B  ☐ C  ☐ devolver para análise — APROVADO 2026-11-22

## Decisão 3 — Início de Task: Variante A × Variante B (P03-R03)

**Recomendação técnica:** C agora. Manter as duas abertas até existir comparação técnica reproduzível com stack candidato e critérios de prova. A exige atomicidade lógica comprovada; B exige reserva exclusiva, lease e fencing no ponto de efeito. Nenhuma das duas tem prova hoje. Ligado a REC-01, REC-02 e REC-05 (P0).
**Alternativas:** A (escolher condicionada a ADR e prova); B (escolher condicionada a ADR e prova).
**Decisão do CEO:** ☐ A  ☐ B  ☒ C  ☐ devolver para análise — APROVADO 2026-11-22

## Decisão 4 — Envelope comum de Event / Execution Trace (P03-R04)

**Recomendação técnica:** A. Usar o envelope de AIO-TECH-CONTRACT-001 como base candidata única, com mapeamento de compatibilidade para os campos de AIO-OPS-CONTRACT-001. Campos de timestamp e sequência precisam de semântica definida antes do schema. Continua sujeito à ratificação técnica e a testes de contrato.
**Alternativas:** B (envelope OPS como base); C (novo envelope unificado, que cria terceira fonte).
**Decisão do CEO:** ☒ A  ☐ B  ☐ C  ☐ devolver para análise — APROVADO 2026-11-22

## Consequências das decisões

- Nenhuma delas fecha REC-01 a REC-09, que continuam OPEN.
- Schema freeze continua BLOCKED até as quatro serem decididas e os REC resolvidos.
- Nenhum teste, integração, runtime, deploy ou acesso a Neon é autorizado por estas decisões.
## Limites

Este briefing não é decisão, ratificação ou baseline. Se o CEO escolher a alternativa C na decisão 3, o gate de comparação técnica deve ser aberto como item separado.


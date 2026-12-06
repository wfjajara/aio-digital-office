# AIO HUB — P0 Resolution Design — AUD9-01 & AUD9-02 — Draft 0.1

# Finalidade

Este documento transforma AUD9-01 e AUD9-02 em uma proposta técnica verificável. É um **DESENHO DE REMEDIAÇÃO**, não uma decisão ratificada nem evidência de implementação.

# 1. Resultado da inspeção atual

- Fontes Notion recuperadas: AIO-TECH-REMEDIATION-009, AIO-TECH-AUDIT-009, ADR-CTO-001 e AIO-TECH-CONTRACT-001.
- Repositório privado wfjajara/aio-hub acessível; README inspecionado.
- Buscas de código por fencing token, DestinationContract, orchestrator reservation lease, AUD9-01 e AUD9-02 não retornaram arquivos correspondentes.
- Não foi demonstrado runtime, banco, fila, worker, deployment, destino remoto ou owner de integração. A busca de código vazia não prova inexistência de arquivos, mas não oferece evidência positiva de implementação.
# 2. Proposta de resolução — AUD9-01

## 2.1 Autoridade única

Usar um registro durável e transacional de autoridade de execução, com unicidade por escopo protegido. A operação de aquisição deve ser atômica e retornar um identificador de geração monotônico (fencing epoch/token) associado à reserva e ao owner.

## 2.2 Validação no ponto de efeito

Toda operação protegida deve validar o token atual imediatamente antes de produzir efeito. O componente que efetivamente grava/aciona o efeito deve rejeitar tokens inferiores à geração vigente. Verificação somente no worker, lock local, TTL ou lease sem fencing no destino não são suficientes para impedir worker antigo.

## 2.3 Recuperação

A geração não pode regredir nem ser reutilizada após failover, restore ou recuperação de backup. Se a autoridade não puder ser provada, o sistema falha fechado: bloqueia dispatch, marca OUTCOME_UNKNOWN e exige reconciliação.

## 2.4 Testes de aceitação obrigatórios

- Dois workers disputando a mesma reserva: exatamente um adquire.
- Worker A perde lease; worker B adquire geração maior; A tenta escrever: destino rejeita A.
- Partição de rede e retorno tardio de A: sem efeito obsoleto.
- Reinício, failover e restore: geração nunca retrocede ou se repete.
- Crash antes/depois do commit da reserva e antes/depois do efeito.
- Testes repetidos e auditáveis com logs correlacionados por operation_id, owner_id, reservation_id e fencing_token.
# 3. Proposta de resolução — AUD9-02

Criar um DestinationContract separado para cada par destino/operação real. Nenhum destino deve ser presumido. Cada contrato deve especificar:

- destino, ambiente, operação, owner técnico e identidade de serviço;
- endpoint/API ou mecanismo de escrita e sua chave de idempotência;
- fonte autoritativa de leitura posterior e permissões necessárias;
- cobertura da consulta: paginação, filtros, consistência, janela de visibilidade e retenção;
- evidência que caracteriza efeito confirmado, ausência confirmada, efeito parcial e conflito;
- comportamento de tombstones, soft delete, operações assíncronas e callbacks;
- janela mínima de espera e reconciliação;
- retry permitido, proibido ou condicionado;
- procedimento de compensação e escalonamento humano.
## 3.1 Regra de segurança para retry

- CONFIRMED_COMMITTED: não repetir.
- CONFIRMED_NO_EFFECT: retry somente se o contrato provar cobertura integral e idempotência/segurança da repetição.
- PARTIAL_EFFECT: parar e reconciliar; nunca repetir a operação integral cegamente.
- OUTCOME_UNKNOWN: bloquear retry automático.
- CONFLICTING_EVIDENCE: bloquear e escalar.
Um timeout, erro de transporte, HTTP 5xx, lease expirado ou ausência em uma busca não constitui, isoladamente, prova de CONFIRMED_NO_EFFECT.

# 4. Dependências que impedem encerramento imediato

1. Inventário de infraestrutura e runtime implantados, com acesso somente leitura e evidência de versão/configuração.
1. Identificação dos destinos e operações que realmente podem produzir efeitos.
1. Identificação formal dos owners técnicos e identidades de serviço.
1. Confirmação de banco/engine e semântica transacional, filas, workers e estratégia de backup/restore.
1. Revisão CTO, Engenharia, OPS e Security & Risk.
1. Testes em ambiente isolado e auditoria independente dos resultados.
# 5. Decisões reservadas

O CTO deve selecionar e justificar a implementação concreta com base no ambiente real. Security & Risk deve aprovar os controles e cenários de falha. O CEO ratifica a arquitetura e qualquer mudança de orçamento, fornecedor, permissão ou risco relevante. Este documento não autoriza compras, contratação, novas integrações, acesso a dados sensíveis, deploy ou produção.

# 6. Critério de status

**AUD9-01: OPEN — DESIGN PROPOSED — IMPLEMENTATION EVIDENCE MISSING.**

**AUD9-02: OPEN — CONTRACT TEMPLATE DEFINED — DESTINATIONS/OWNERS UNKNOWN.**

**Fase 2.2: IN PROGRESS.** Não avançar para Fase 3 até evidência de implementação, testes e ratificação aplicável.

# 7. Próxima ação operacional

Solicitar ao CTO e ao Senior Software Engineer / Full Stack inventário do ambiente real e proposta de ADR com os artefatos concretos. Solicitar aos owners de cada destino o preenchimento dos contratos. Após receber evidências, executar revisão e testes; somente então submeter encerramento dos P0.


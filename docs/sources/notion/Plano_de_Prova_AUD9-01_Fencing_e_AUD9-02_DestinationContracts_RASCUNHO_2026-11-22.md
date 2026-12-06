# Plano de Prova — AUD9-01 (Fencing) e AUD9-02 (DestinationContracts) — RASCUNHO — 2026-11-22

> **Estado:** DOCUMENTADO — plano de prova para revisão do CEO. Nada foi executado.
**Origem:** AIO-REC-MATRIX-001 (adendo de 2026-11-22), itens AUD9-01 e AUD9-02, e REC-05 e REC-06.
**Escopo:** documental. Nenhum teste, integração, acesso a Neon ou serviço pago é autorizado por este plano.

## 1. Objetivo

Definir que provas são necessárias para fechar AUD9-01 (fencing no ponto de efeito) e AUD9-02 (DestinationContracts), com critérios objetivos e o ambiente necessário, para decisão do CEO.

## 2. AUD9-01 — Fencing no ponto de efeito (REC-05, P0)

**Problema:** não há prova de que a reserva e o fencing token impedem efeito de um executor antigo após troca de owner.
**Prova necessária:**

1. Teste negativo: um executor com token antigo tenta gerar efeito e é bloqueado no ponto de efeito, não só na coordenação.
1. Teste de lease expirado: owner perde lease, novo owner assume, e o antigo não consegue efeito.
1. Teste de falha e recuperação: queda do coordenador no meio da transição, com recuperação sem efeito duplicado.
1. Readback: estado final do destino confere com o registro de evidência.
**Critério de fechamento:** os quatro testes passam com evidência reproduzível (log, versão, ambiente, resultado).
**Depende de:** decisão P03-R03 (Variante A ou B, hoje em comparação), porque o mecanismo de fencing depende da variante escolhida.
## 3. AUD9-02 — DestinationContracts (REC-06, P0)

**Problema:** o Destination Registry tem zero destinos e operações confirmados.
**Prova necessária:**

1. Para cada destino real a ser usado: contrato com identidade, operações permitidas, limites, e comportamento em erro.
1. Teste de conformidade: operação fora do contrato é recusada (fail-closed).
1. Teste de contrato contra o destino em ambiente de teste autorizado, com readback.
**Critério de fechamento:** cada destino usado tem contrato aprovado, e os testes de conformidade passam.
**Depende de:** escolha do primeiro destino real, que é decisão sua.
## 4. Ambiente necessário

- Ambiente local ou de staging, sem Neon.
- Qualquer serviço pago, conta externa ou integração real exige autorização específica sua. Hoje não há autorização.
- Dados de teste sintéticos. Nenhum dado pessoal ou RESTRICTED.
## 5. Itens que dependem de você

1. Confirmar o ambiente de teste autorizado (local, staging ou outro).
1. Decidir a variante de início de Task (P03-R03), pois ela condiciona o mecanismo de fencing.
1. Escolher o primeiro destino real para o DestinationContract.
1. Autorizar, se for o caso, qualquer serviço externo necessário.
## 6. O que este plano não faz

- Não executa testes.
- Não fecha AUD9-01, AUD9-02, REC-05 ou REC-06.
- Não cria destino, contrato operacional ou integração.
- Não acessa Neon.
## 7. Estado

DOCUMENTADO — plano proposto; IMPLEMENTED — não; TESTED — não; VERIFIED — pendente de readback; SYNCED — não.

## Decisões técnicas do assistente e prova em sandbox — 2026-11-22

**Autorização:** o CEO delegou as decisões técnicas ao assistente e reserva para si apenas a aprovação. Esta seção registra o que foi decidido e executado dentro dos limites já autorizados.

**Decisões técnicas tomadas (sem serviço pago, sem Neon, sem integração externa, sem dados reais):**

1. **Ambiente:** sandbox local e isolado, sem rede. Sem Neon. Sem staging externo.
1. **Destino de teste:** simulado localmente com dados sintéticos. Nenhum destino real é escolhido, porque nenhum destino real está autorizado.
1. **Serviço externo:** nenhum. Não há custo nem integração.
1. **P03-R03 (Variante A × B):** a decisão do CEO de manter as duas abertas permanece. A prova em sandbox cobre apenas o mecanismo de fencing, que é próprio da Variante B. Não seleciona variante.
**Prova executada:** script `fencing_sandbox.py`, com controle sem fencing para confirmar que o teste discrimina. Resultados:

- Efeito de executor com token obsoleto: **bloqueado** com fencing, **aceito** sem fencing.
- Retry com mesma chave: **sem efeito duplicado**.
- Os três critérios passaram. Saída em `resultado_fencing_sandbox.json`.
- SHA-256 do script: 3aa2ccb63799f6cd37650a98204505ec1f9b8003db580eb4b93013ae8763c176
- SHA-256 do resultado: d04a30da435c1bcfb9f422e8b7d331d733d8ea6ff0d6720e5c47bcdb2043a311
**O que esta prova demonstra e o que não demonstra:**

- Demonstra que o mecanismo de fencing por token monotônico, aplicado no ponto de efeito, bloqueia efeito obsoleto e evita duplicação na simulação.
- **Não demonstra** que o sistema real aplica esse mecanismo. O código foi escrito pelo assistente, não revisado por terceiro, e não usa o stack de produção.
- Por isso, **AUD9-01 não é fechado por esta prova.** Ele exige prova no sistema real ou no ambiente de staging autorizado.
**Estados:** APPROVED — decisões técnicas delegadas e tomadas dentro do escopo autorizado; TESTED — prova em sandbox executada, com resultado positivo e controle; VERIFIED — readback pendente; AUD9-01 — OPEN / P0; AUD9-02 — OPEN / P0 (sem destino real autorizado); SYNCED — não executado.

## Stack de referência e prova AUD9-01 sobre SQLite — 2026-11-22

**Decisão técnica do assistente (delegada pelo CEO):** stack de referência = Python 3.12 + SQLite 3.45, local, sem rede, custo zero, sem Neon.
**Justificativa:** oferece semântica transacional real (BEGIN IMMEDIATE, UPDATE condicional, constraint UNIQUE). Assim, a barreira de fencing fica no banco, e não na lógica do cliente, como ocorria na versão anterior em Python puro.
**Limite:** o stack de produção do AIO ainda não foi definido em ADR. Esta prova é de referência, não do sistema final.

**Prova executada:** `fencing_sqlite.py`, com controle sem fencing.

- Efeito com token obsoleto: REJECTED_STALE_TOKEN pelo banco com fencing; aceito sem fencing.
- Retry com mesma chave: DUPLICATE_IGNORED pela constraint UNIQUE.
- Os três critérios passaram. Saída em `resultado_fencing_sqlite.json`.
- SHA-256 do script: daa0115ba2a9adab2f40fa3a7baed3edaa5ea638b10e15e8ebb72bcac0af6625
- SHA-256 do resultado: 23e31cb725c163fd614e2278ed9cb974c79a42e81b3e24521257d6cefba92532
**Observação de rastreabilidade:** uma primeira execução falhou por configuração de transação (autocommit do Python). Foi corrigida antes de qualquer resultado ser usado. O arquivo de resultado anterior, vazio, foi substituído, e não serve como evidência.

**O que esta prova cobre e o que não cobre:**

- Cobre: o mecanismo de fencing e a idempotência aplicados pelo banco, em um stack transacional real.
- Não cobre: o sistema de produção, falhas de rede reais, concorrência em múltiplos processos, nem recuperação de crash em disco. Não é revisão independente.
**Estados:** TESTED — prova executada sobre stack de referência, com controle; AUD9-01 — OPEN / P0 (prova de referência não substitui prova no sistema real); AUD9-02 — OPEN / P0; VERIFIED — readback pendente; SYNCED — não executado.


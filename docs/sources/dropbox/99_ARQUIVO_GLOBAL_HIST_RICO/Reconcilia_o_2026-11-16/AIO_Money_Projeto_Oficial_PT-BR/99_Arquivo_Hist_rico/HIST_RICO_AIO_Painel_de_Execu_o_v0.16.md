# Gate Mínimo v1 do MVP — Relatório de Execução

| Campo | Valor |
|---|---|
| Projeto | AIO Money |
| Código | AIO-GATE-MVP-001 |
| Versão | 1.0 |
| Data-base | 5 de setembro de 2026 |
| Decisões relacionadas | DEC-P02, DEC-026, DEC-027, DEC-029 e DEC-030 |
| Estado final | **HOLD_BLOCKER_OPEN** |

## 1. Parecer executivo

O Gate Mínimo v1 foi executado até o limite da evidência disponível. Os indicadores DEC-P02 foram definidos, o Golden Dataset Multimercado v1 foi materializado e a Primeira Ação de Valor foi preparada para teste.

O núcleo **não está autorizado a avançar para validação com usuários**. Não foi localizado um PWA financeiro canônico e executável que permita testar o fluxo real “capital inicial → operação → saldo, resultado líquido, custos e ROI”. Também não existe evidência de execução do baseline crítico de segurança DEC-030.

Por isso, a classificação correta é **HOLD_BLOCKER_OPEN**: há blockers objetivos e identificados, não uma falha funcional comprovada nem mera insuficiência genérica de informação.

## 2. Indicadores DEC-P02 definidos

| ID | Indicador | Critério de aprovação |
|---|---|---|
| MVP-01 | Tempo para Primeira Ação de Valor | Mediana ≤ 5 min e p90 ≤ 8 min |
| MVP-02 | Conclusão ponta a ponta | ≥ 80% sem ajuda, com amostra inicial de pelo menos 5 usuários |
| MVP-03 | Exatidão dos cálculos | 100% dos casos críticos e ≥ 99,9% dos cálculos determinísticos |
| MVP-04 | Integridade dos dados | 0 perdas, 0 duplicações e 100% das duplicidades conhecidas bloqueadas |
| MVP-05 | Confiança dos números | 100% dos KPIs críticos explicáveis por origem, moeda, fórmula, câmbio, atualização e condição do dado |
| MVP-06 | Quarentena de importações | 100% dos registros inválidos ou duplicados impedidos de alterar saldos |
| MVP-07 | Segurança DEC-030 | 100% dos controles críticos aprovados e 0 acesso cruzado entre usuários |
| MVP-08 | Cobertura PWA | Instalação, atualização e fluxo crítico aprovados em Android móvel e navegador desktop; offline controlado |
| MVP-09 | Recuperação e estados | 100% dos erros críticos apresentam estado compreensível e ação recuperável |
| MVP-10 | Compreensão do usuário | ≥ 80% interpretam corretamente saldo, líquido, custos e ROI sem depender somente de cor |

## 3. Golden Dataset materializado

O arquivo `AIO Golden Dataset Multimercado — v1.0` contém dados fictícios e versionados para teste determinístico:

- 28 casos de operação, quatro por mercado;
- 7 mercados: Apostas, Forex, Futuros, Opções, Prop Firms, Cripto e Ações & ETFs;
- 5 moedas: BRL, USD, EUR, GBP e USDT;
- resultados positivos, negativos, neutros e extremos;
- 8 transferências, incluindo câmbio cruzado, cripto/fiat e taxas;
- 10 casos de importação com quarentena esperada;
- 6 cenários de duplicidade e idempotência;
- 8 controles do gate de segurança;
- fórmulas de resultado líquido, saldo final, ROI, conversão em BRL e patrimônio próprio;
- regra explícita de exclusão do capital nominal de Prop Firms do patrimônio próprio.

O dataset não contém dados pessoais reais. Sua fórmula e sua estrutura foram verificadas sem erros `#REF!`, `#DIV/0!`, `#VALUE!`, `#NAME?` ou `#N/A` no artefato gerado.

## 4. Resultado dos testes

| Grupo | Resultado | Evidência |
|---|---|---|
| DEC-P02 | **PASS_SPEC** | 10 indicadores mensuráveis materializados |
| Cobertura do Golden Dataset | **PASS_DATASET** | 28 operações, 7 mercados e 5 moedas |
| Cálculos de referência | **PASS_DATASET** | Fórmulas e casos esperados materializados |
| Primeira Ação de Valor — capital inicial | **BLOCKED_NO_EXECUTABLE** | PWA financeiro do usuário não localizado |
| Primeira Ação de Valor — registrar operação | **BLOCKED_NO_EXECUTABLE** | PWA financeiro do usuário não localizado |
| Primeira Ação de Valor — ler saldo, líquido, custos e ROI | **BLOCKED_NO_EXECUTABLE** | Fluxo existe como requisito, não como evidência executável |
| Tempo ≤ 5 minutos | **NOT_MEASURED** | Sem PWA funcional e sem sessão com usuários |
| Segurança DEC-030 | **NOT_TESTED** | 8 controles críticos sem ambiente executável |
| Instalação, atualização e offline do PWA | **BLOCKED_NO_EXECUTABLE** | Bundles encontrados são do Painel de Execução, não do núcleo financeiro do usuário |
| Compreensão dos números | **NOT_MEASURED** | Teste com usuários ainda não executado |

## 5. Blockers abertos

| ID | Blocker | Condição para fechamento |
|---|---|---|
| B-01 | Núcleo PWA financeiro executável não localizado | Disponibilizar ou buildar o artefato canônico do usuário |
| B-02 | Primeira Ação de Valor não executável | Implementar o fluxo capital inicial → operação → painel consolidado |
| B-03 | DEC-030 sem evidência de execução | Executar isolamento, autorização, importações, limites, trilha, credenciais, acesso cruzado e recuperação |
| B-04 | Testes reais de tempo e compreensão ausentes | Executar sessão com pelo menos 5 usuários após B-01 e B-02 |

## 6. Regra de reclassificação

- **READY_FOR_VALIDATION:** todos os critérios críticos aprovados, sem blocker P0 aberto.
- **READY_WITH_CONDITIONS:** fluxo funcional aprovado; somente condições não críticas, com responsáveis e prazo.
- **HOLD_BLOCKER_OPEN:** blocker crítico conhecido impede a validação. **Estado atual.**
- **FAILED_CRITICAL_GATE:** teste crítico executado e reprovado.
- **INSUFFICIENT_EVIDENCE:** não há evidência suficiente sequer para identificar o estado do gate.

## 7. Próxima ação obrigatória

Consolidar e buildar o núcleo PWA financeiro canônico com o fluxo da Primeira Ação de Valor. Em seguida, executar o Golden Dataset contra o produto, rodar o baseline DEC-030 e realizar o teste cronometrado com pelo menos 5 usuários. Somente depois o Gate deve ser reaberto para possível promoção a `READY_FOR_VALIDATION` ou `READY_WITH_CONDITIONS`.


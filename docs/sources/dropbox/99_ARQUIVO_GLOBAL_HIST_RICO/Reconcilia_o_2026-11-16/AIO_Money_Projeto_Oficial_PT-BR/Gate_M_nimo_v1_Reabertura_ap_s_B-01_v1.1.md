# Gate Mínimo v1 — Reabertura após B-01

| Campo | Valor |
|---|---|
| Projeto | AIO Money |
| Código | AIO-GATE-MVP-001 |
| Revisão | 1.1 |
| Data-base | 5 de setembro de 2026 |
| Escopo | B-01, B-02, DEC-P02, DEC-026, DEC-027, DEC-029 e DEC-030 |
| Classificação | **HOLD_BLOCKER_OPEN** |

## Parecer

O Blocker B-01 foi encerrado em nível de artefato: o núcleo PWA financeiro canônico v1.0 foi construído, empacotado e disponibilizado. O fluxo da Primeira Ação de Valor foi implementado para registrar capital inicial, registrar uma operação e exibir saldo consolidado, resultado líquido, custos e ROI por mercado.

O motor financeiro foi executado contra o Golden Dataset DEC-027 e aprovou **28 de 28 casos**, cobrindo sete mercados e cinco moedas. O manifesto PWA, os ícones, os arquivos críticos e o cache offline também passaram na validação automatizada.

O Gate permanece em **HOLD_BLOCKER_OPEN**, porque a aprovação do motor e do pacote não substitui os controles críticos DEC-030 nem o teste com usuários reais exigido pela DEC-P02.

## Resultado por indicador DEC-P02

| ID | Estado | Evidência / pendência |
|---|---|---|
| MVP-01 | NOT_MEASURED | Mediana ≤ 5 min e p90 ≤ 8 min exigem sessão real |
| MVP-02 | NOT_MEASURED | Exige pelo menos cinco usuários sem ajuda |
| MVP-03 | PASS_ENGINE | 28/28 casos determinísticos aprovados |
| MVP-04 | PARTIAL | Persistência local e IDs únicos implementados; reconciliação e deduplicação de importações ainda não executadas no produto |
| MVP-05 | PASS_IMPLEMENTED | Cada KPI expõe fórmula, moeda, cotação, atualização e condição |
| MVP-06 | HOLD_BLOCKER_OPEN | Dataset de quarentena existe; fluxo de importação ainda não está no núcleo |
| MVP-07 | HOLD_BLOCKER_OPEN | Isolamento multiusuário, autorização por objeto e acesso cruzado dependem do backend autenticado |
| MVP-08 | PASS_STATIC | Manifesto, ícones, service worker e cache offline validados; dispositivos reais pendentes |
| MVP-09 | PARTIAL | Validação, mensagens e recuperação local implementadas; conflitos/sincronização remota pendentes |
| MVP-10 | NOT_MEASURED | Compreensão precisa ser medida com usuários reais |

## Blockers

| ID | Situação | Próxima condição |
|---|---|---|
| B-01 | **CLOSED** | PWA canônico v1.0 construído e empacotado |
| B-02 | **CLOSED_ENGINE / USER_TEST_PENDING** | Fluxo implementado e cálculo aprovado; teste humano pendente |
| B-03 | **OPEN_CRITICAL** | Executar o baseline DEC-030 em backend autenticado |
| B-04 | **OPEN_CRITICAL** | Executar a Primeira Ação de Valor com pelo menos cinco usuários |

## Evidência automatizada

- Golden Dataset: 28/28 casos aprovados.
- Mercados: 7/7.
- Moedas: 5/5.
- Asserções do motor: 8/8.
- Arquivos PWA obrigatórios: 9/9.
- Elementos críticos do fluxo: 7/7.
- Manifesto: válido.
- Cache offline: completo.
- Sintaxe JavaScript: aprovada.
- Busca por `eval`, `new Function` e injeção HTML dinâmica: sem ocorrência no código da aplicação.

## Decisão

O núcleo está **pronto para validação técnica controlada**, mas ainda não está pronto para piloto nem para promoção a `READY_FOR_VALIDATION`. A próxima reabertura deve ocorrer após implementar o backend autenticado/Supabase, executar DEC-030 e completar a amostra inicial de usuários.


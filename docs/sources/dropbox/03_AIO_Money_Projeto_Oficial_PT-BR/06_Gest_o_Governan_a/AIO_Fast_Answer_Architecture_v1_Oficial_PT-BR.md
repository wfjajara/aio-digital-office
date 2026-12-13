# AIO Fast Answer Architecture v1 — Oficial

**Status:** Aprovado e oficializado em 02/09/2026  
**Escopo:** AIO Money / AIO Prop Intelligence / Jarvis  
**Objetivo principal:** reduzir drasticamente o tempo entre a pergunta do usuário e a primeira resposta útil, sem reduzir os Evidence Gates.

## Princípio central

**Pesquisa e resposta não são a mesma operação.**

- **Research Plane** mantém a inteligência atualizada.
- **Read / Answer Plane** responde usando conhecimento já consolidado.
- Pesquisa externa só deve ocorrer quando o dado necessário estiver ausente, desatualizado ou contraditório.

## Componentes aprovados

1. **Jarvis Query Router v1**  
   Decide se a pergunta pode ser respondida pelo banco/index ou se precisa de pesquisa.  
   **Para quê:** evitar pesquisa desnecessária.  
   **Objetivo:** mandar cada pergunta para o caminho mais rápido e correto.

2. **AIO Answer Index v1**  
   Camada pronta para consulta com os principais campos por Prop Firm e programa.  
   **Para quê:** evitar ler e cruzar muitas abas para cada pergunta.  
   **Objetivo:** transformar perguntas comuns em consultas rápidas.

3. **Known-Data Zero-Research Gate**  
   Regra: `KNOWN_DATA → ZERO_WEB_CALLS`.  
   **Para quê:** impedir que o sistema pesquise novamente algo que já conhece.  
   **Objetivo:** reduzir tempo, chamadas externas e custo.

4. **Materialized Rankings / Comparison Views**  
   Rankings e comparações comuns ficam pré-calculados e são atualizados quando a Base muda.  
   **Para quê:** não recalcular Top Forex, Futures, Crypto, custos, scaling etc. a cada pergunta.  
   **Objetivo:** resposta quase instantânea para consultas repetidas.

5. **Hot Cache + Semantic Cache**  
   Reutiliza resultados válidos e semanticamente equivalentes enquanto a Base não muda.  
   **Para quê:** acelerar perguntas repetidas ou muito parecidas.  
   **Objetivo:** elevar Cache Hit Rate e reduzir processamento repetido.

6. **Progressive Answer**  
   Entrega primeiro uma resposta útil curta e depois aprofunda quando necessário.  
   **Para quê:** evitar longos períodos de “pensando” antes de mostrar qualquer valor.  
   **Objetivo:** melhorar Time to First Answer e percepção de velocidade.

7. **Separação Read Plane ≠ Research Plane**  
   O cliente consome inteligência pronta; agentes de pesquisa atualizam a inteligência em outro fluxo.  
   **Para quê:** impedir que manutenção do banco bloqueie a experiência do usuário.  
   **Objetivo:** tornar o produto rápido mesmo com pesquisa profunda acontecendo no ecossistema.

8. **Política de agentes**  
   Mais agentes não são a primeira solução para consultas. Novos agentes só entram no Research Plane quando a telemetria provar ganho.  
   Especializações aprovadas: Corporate, Rules, Payout, Payments, Platforms, Availability e Scaling.  
   **Objetivo:** paralelizar pesquisa independente sem aumentar duplicidade ou conflito.

9. **Regra de resposta parcial segura**  
   `MISSING NON-MATERIAL → ANSWER NOW + FLAG GAP`.  
   **Para quê:** não segurar 90% de uma resposta útil por causa de 10% de dados não materiais ainda ausentes.  
   **Objetivo:** responder cedo sem esconder incerteza.

10. **Lanes de resposta**  
    - `INSTANT-0`: cache/resposta já pronta — meta de engenharia <1 s.  
    - `INSTANT-1`: banco/index — meta de engenharia 1–3 s.  
    - `FAST-1`: blocker curto / poucas fontes.  
    - `TARGETED`: pesquisa específica.  
    - `DEEP`: investigação complexa.  
    As metas são objetivos de engenharia, não promessa contratual.

11. **Métricas obrigatórias de latência**  
    Time to First Answer; Time to Full Answer; Cache Hit Rate; DB-only Answer Rate; External Research Rate; Database Roundtrips; Source Calls; p50/p95/p99; Known-Data Research Waste.  
    **Objetivo:** otimizar com medição real, nunca por percepção apenas.

12. **Evolução técnica aprovada**  
    Protótipo: Google Sheet continua como Base operacional, mas não deve ser o runtime definitivo de consulta.  
    Caminho aprovado: snapshot/index normalizado (JSON/SQLite/Parquet/memória) → futuramente PostgreSQL + materialized views + Redis/cache + API Jarvis.  
    **Objetivo:** preservar `Prototype UI ≠ Database ≠ Production Backend`.

## Invariantes

- **Nenhuma otimização de latência pode enfraquecer Evidence Gates.**
- Ausência de dado não vira evidência negativa.
- Dado conhecido não deve gerar pesquisa externa repetida.
- Pesquisa profunda não deve bloquear uma resposta que já pode ser dada com segurança.
- Read Plane e Research Plane permanecem separados.

## Ordem de implementação aprovada

1. Jarvis Query Router v1
2. AIO Answer Index v1
3. Materialized Rankings / Comparison Views
4. Hot Cache + Semantic Cache
5. Known-Data Zero-Research Gate
6. Progressive Answer UI
7. Escalar Research Agents apenas com telemetria favorável
8. Migrar runtime de consulta para banco próprio somente na evolução além do protótipo

## Situação atual

**Implementado e ativo no protótipo em 02/09/2026.**  
O RLO-v1 existente continua ativo e complementar; esta arquitetura atua principalmente no caminho de resposta ao usuário.

### Implementação realizada no protótipo

- `Answer_Index` — índice query-ready com 814 registros atuais de firmas/programas.
- `Materialized_Rankings` — 206 linhas de rankings pré-calculados.
- `Query_Router` — 11 regras ativas para INSTANT-0, INSTANT-1, FAST-1, TARGETED, DEEP e GATED.
- `Answer_Cache` — 8 entradas semânticas/result-pointer iniciais.
- `Answer_Latency_Metrics` — telemetria forward-only ativa.
- `Known-Data Zero-Research Gate` — ativo e aplicado ao caminho de resposta.
- Path test inicial confirmado com uma única leitura limitada e zero chamadas externas para uma consulta de ranking já materializada.

### Permanecem fora desta implementação imediata

- Streaming/Progressive Answer completo na interface final do produto.
- Migração do runtime para PostgreSQL/Redis/API Jarvis.
- Escala automática de especialistas além do roteamento aprovado; continua dependente de telemetria.

Esses itens continuam aprovados, mas pertencem à evolução da camada de produto/produção, não ao núcleo do protótipo já implementado.

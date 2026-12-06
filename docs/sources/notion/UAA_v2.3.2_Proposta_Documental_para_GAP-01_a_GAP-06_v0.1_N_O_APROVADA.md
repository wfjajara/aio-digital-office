# UAA v2.3.2 — Proposta Documental para GAP-01 a GAP-06 — v0.1 NÃO APROVADA

**Identificador:** UAA-2.3.2-GAP-PROP-001
**Data:** 2026-11-17
**Natureza:** proposta documental independente — NÃO APROVADA PARA INCORPORAÇÃO
**Baseline normativa:** UAA v2.1 — RATIFICADA E VIGENTE
**Documento avaliado:** UAA v2.3.2 — CANDIDATA, seção 23 da ARQ-002 v2.3
**Autorização:** avaliação documental autorizada pelo CEO. Preparação desta proposta aprovada; incorporação à especificação candidata não autorizada.

## 1. Objetivo e limites

Apresentar seis correções documentais propostas para fechar as lacunas de rastreabilidade identificadas no crosswalk da seção 25 da ARQ-002. Cada proposta identifica requisito original da v2.1, redação sugerida, justificativa, impacto e critério de aceitação.

Esta página é um artefato separado. Não altera a seção 23, a baseline v2.1, a Skill AIO-UAA-SK-001, prompts ativos, testes, execução, ativação ou ratificação. Nenhum dos textos abaixo está aprovado para incorporação.

## 2. GAP-01 — Execution Memory

**Requisito original:** v2.1 §21.19.4(A) — manter trilha de tentativas, resultados, falhas, causas conhecidas, alternativas testadas e decisões anteriores; reutilizar apenas o que continua válido; revalidar memória antiga antes de tratá-la como evidência atual.

**Lacuna observada:** v2.3.2 §23.4(E/F) aborda lineage de tentativas, checkpoints, falhas e reconciliação de resultado incerto, mas não demonstra explicitamente todos os campos da memória de execução nem as regras completas de revalidação.

**Redação proposta para avaliação:**

> **Execution Memory — memória de execução.** Manter registro rastreável de cada tentativa relevante, incluindo identificador do item/escopo, data, ação tentada, resultado observado, falha e causa conhecida (quando demonstrada), alternativa testada, decisão tomada, evidência/fonte e estado de validade. A memória deve distinguir fato confirmado, hipótese, resultado incerto e informação histórica. Antes de reutilizar qualquer registro, verificar atualidade, escopo, versão, autoridade e compatibilidade com o estado presente. Registro histórico não substitui evidência atual nem autoriza repetição de ação. Quando a causa não estiver demonstrada, registrar como desconhecida, sem inferência.

**Justificativa:** torna explícito o requisito transversal da v2.1 e impede que histórico de tentativas seja confundido com evidência atual ou autorização.

**Impacto esperado:** aumento de rastreabilidade e qualidade de retomada; pequeno aumento de metadados e esforço de manutenção. Não concede permissão de retry, escrita ou execução.

**Critério de aceitação:** crosswalk demonstra todos os campos e regras; cenário documental consegue recuperar uma tentativa anterior, classificar sua validade e impedir reutilização como evidência atual sem revalidação.

## 3. GAP-02 — Continuous Optimization

**Requisito original:** v2.1 §21.19.4(E) — ao final de cada ciclo, analisar retrabalho, espera, duplicidade, bloqueios recorrentes e etapas redundantes; recomendações de mudança no padrão são propostas separadas e não alteram automaticamente a especificação.

**Lacuna observada:** v2.3.2 §23.4(G) trata redução de volume e preservação de evidência, mas não descreve explicitamente o ciclo de otimização contínua da v2.1.

**Redação proposta para avaliação:**

> **Continuous Optimization — otimização contínua.** Ao final de cada ciclo concluído ou interrompido, avaliar, quando houver dados suficientes, retrabalho, tempo de espera, duplicidade, bloqueios recorrentes, etapas redundantes e oportunidades de simplificação. Registrar período, universo analisado, evidências, limitações, causas confirmadas e hipóteses separadamente. Toda melhoria do próprio padrão operacional deve ser apresentada como proposta autônoma, com justificativa, impacto, riscos e critério de validação. Nenhuma recomendação altera automaticamente a baseline, a candidata, os prompts, as permissões ou os processos; exige aprovação específica da autoridade competente.

**Justificativa:** preserva a capacidade transversal sem transformar uma análise de eficiência em autorização implícita para alterar regras.

**Impacto esperado:** cria ciclo explícito de aprendizagem e melhoria; exige evidência mínima e registro de limitações. Não altera automaticamente qualquer padrão.

**Critério de aceitação:** a proposta descreve entrada, análise, saída e gate de aprovação; demonstra que recomendação não equivale a mudança implementada.

## 4. GAP-03 — Consolidação de lotes e inteligência de bloqueios

**Requisitos originais:** v2.1 §21.19.3(E) — agrupar por objetivo comum, dependências, competência, risco e evidência compartilhada, justificando agrupamentos/separações; §21.19.3(F) — classificar bloqueios, indicar desbloqueio mínimo e identificar itens independentes que podem continuar.

**Lacuna observada:** v2.3.2 M05/M06 e §23.4(D) tratam compatibilidade, dependências, colisões e autorização; §23.4(F) lista classes de falha técnica, mas não fecha explicitamente todos os critérios de agrupamento e as classes de bloqueio de negócio/execução previstas na v2.1.

**Redação proposta para avaliação:**

> **Batch Rationale & Blocker Intelligence.** Antes de consolidar itens em lote, registrar objetivo comum, dependências, competência necessária, classe de risco, evidência compartilhada, recursos/colisões e motivo para agrupar ou separar. Classificar cada bloqueio, no mínimo, como evidência, autoridade, dependência, acesso, capacidade, conflito, custo ou terceiro; indicar evidência do bloqueio, ação mínima para desbloqueio, responsável e dependências, quando conhecidos. Identificar itens independentes que podem prosseguir sem contornar o bloqueio. Classificadores de falha técnica da §23.4(F) complementam, mas não substituem, essa taxonomia. Nenhuma classificação autoriza execução.

**Justificativa:** separa bloqueio de negócio/autoridade de falha técnica de ferramenta e torna auditável a decisão de formar lotes.

**Impacto esperado:** melhora a qualidade dos lotes e a retomada de itens não bloqueados; aumenta o esforço de classificação e pode reduzir o tamanho dos lotes quando faltarem evidências.

**Critério de aceitação:** cada lote tem racional de composição; cada bloqueio tem classe e desbloqueio mínimo ou declaração explícita de informação não disponível; nenhum item é liberado por mera conveniência.

## 5. GAP-04 — Estrutura mínima de checkpoint

**Requisito original:** v2.1 §21.19.3(L) — checkpoint retomável com último estado confirmado, próximo passo, fontes lidas, ações tentadas, erros, itens não avaliados e condições de retomada.

**Lacuna observada:** v2.3.2 M13 e §23.4(E/F) distinguem estados granulares e tratam reconciliação de resultados incertos, mas não enumeram em um único esquema todos os campos mínimos obrigatórios do checkpoint.

**Redação proposta para avaliação:**

> **Checkpoint mínimo obrigatório.** Todo checkpoint de continuidade deve registrar: (1) identificador e escopo; (2) data/hora da captura, quando disponível; (3) último estado confirmado e respectiva evidência; (4) itens tentados, falhos, incertos, bloqueados e não iniciados; (5) ações tentadas e resultados observados; (6) erros e classificações, sem presumir causa; (7) fontes/documentos consultados e limites de cobertura; (8) próximo passo seguro; (9) dependências, permissões e aprovações ainda válidas ou pendentes; (10) condições necessárias para retomada. RESULTADO INCERTO exige reconciliação antes de retry. Campo desconhecido deve ser marcado como NÃO INFORMADO, não inferido.

**Justificativa:** concentra os requisitos de continuidade em um esquema verificável e evita perda de contexto entre sessões ou após falhas.

**Impacto esperado:** maior consistência e custo de registro ligeiramente maior; reduz repetição cega e falsa declaração de conclusão.

**Critério de aceitação:** um terceiro consegue retomar o trabalho sem inferir estados, ações ou aprovações ausentes; campos desconhecidos permanecem explicitamente desconhecidos.

## 6. GAP-05 — Proveniência por afirmação versus Freshness Gate

**Requisitos originais:** v2.1 §21.19.3(02) — proveniência por afirmação, com fonte, localização, data, versão, autoridade, evidência, confiança e última leitura; §21.19.3(01) e controles de frescor — cobertura e atualidade da evidência.

**Lacuna observada:** M02/M03 da v2.3.2 preservam Freshness Gate e proveniência, mas a matriz pode ser interpretada como se fossem um único controle, embora respondam a perguntas diferentes.

**Redação proposta para avaliação:**

> **Separação entre Provenance Record e Freshness Gate.** Proveniência identifica de onde veio a afirmação e sob qual contexto: fonte, localização, data, versão, autoridade, evidência, confiança e última leitura. Freshness Gate avalia se a evidência continua atual e adequada para a decisão presente, classificando-a como atual, desatualizada, conflitante ou sem data, conforme critérios aplicáveis ao domínio. Toda afirmação material deve preservar proveniência; toda decisão que dependa de atualidade deve passar pelo Freshness Gate. Uma fonte bem identificada pode estar desatualizada; uma fonte recente pode ter autoridade insuficiente. Os controles são relacionados, mas não intercambiáveis.

**Justificativa:** evita confusão entre identidade/proveniência da fonte e validade temporal/decisória da evidência.

**Impacto esperado:** melhora a interpretação dos estados de evidência e a auditabilidade; exige registrar separadamente os dois resultados quando ambos forem relevantes.

**Critério de aceitação:** exemplos documentais demonstram fonte identificada porém stale e fonte recente porém sem autoridade suficiente, sem colapsar os estados.

## 7. GAP-06 — Crosswalk por cláusula para M01–M18

**Requisito original:** v2.1 §§21.19.3–21.19.4 e §21.20; critério de rastreabilidade/aceitação da v2.3.2 §23.7.1, que requer reconciliação sem requisito órfão ou enfraquecido.

**Lacuna observada:** M01–M18 apresentam nomes e regras de preservação, mas nem todas as linhas apontam para a cláusula exata da v2.1 que fundamenta o mecanismo. As cinco capacidades transversais também não estão todas representadas nominalmente.

**Redação proposta para avaliação:**

> **Matriz normativa de rastreabilidade.** Cada linha M01–M18 deve indicar: (1) ID do requisito de origem; (2) referência exata à cláusula/subcláusula da v2.1; (3) resumo fiel do requisito original; (4) tratamento correspondente na candidata; (5) classificação — explícito, parcial, distribuído, não demonstrado ou conflito; (6) evidência textual/localização; (7) gap e ação documental necessária, se houver. As capacidades transversais A–E da §21.19.4 devem possuir linhas próprias ou referências cruzadas inequívocas. Nenhum requisito pode ser declarado removido, substituído, não aplicável ou satisfeito apenas por ausência de menção; divergência ou ausência de evidência permanece NEEDS EVIDENCE até reconciliação.

**Justificativa:** transforma a alegação geral de preservação em rastreabilidade auditável e permite verificar o critério 23.7.1 sem depender de interpretação implícita.

**Impacto esperado:** maior precisão e custo documental de manutenção; facilita revisão adversarial e futuras mudanças. Não altera hierarquia normativa nem cria novos poderes.

**Critério de aceitação:** 100% dos requisitos e capacidades da baseline têm referência e disposição explícitas; todo parcial, conflito ou não demonstrado possui gap e destino identificados; nenhuma linha órfã.

## 8. Matriz consolidada de impacto

## 9. Sequência recomendada para avaliação

1. CEO examina as seis propostas e seus impactos.
1. Se aprovadas, autoriza separadamente a incorporação documental à candidata v2.3.2.
1. Após eventual incorporação autorizada, executar readback e atualizar o crosswalk.
1. Reavaliar gaps residuais e o critério 23.7.1.
1. Somente depois deliberar sobre autorização dos testes combinados 18 + 6 e revisão adversarial, em etapa separada.
## 10. Decisão e estado

- **Preparação da proposta:** autorizada e concluída documentalmente.
- **Aprovação das correções:** AGUARDANDO DECISÃO DO CEO.
- **Incorporação à seção 23:** NÃO AUTORIZADA / NÃO REALIZADA.
- **Testes 18 + 6:** NÃO EXECUTADOS.
- **Revisão adversarial:** NÃO EXECUTADA.
- **Impact & Regression Gate:** NÃO CONCLUÍDO.
- **UAA v2.1:** RATIFICADA E VIGENTE.
- **UAA v2.3.2:** CANDIDATA / EM AVALIAÇÃO.
- **Implementação, ativação ou ratificação:** NÃO REALIZADAS.
**Responsável pela preparação:** agente de avaliação documental.
**Autoridade decisória:** CEO.
**Prazo para decisão:** não definido.

**Critério de conclusão desta etapa:** seis propostas apresentadas com requisito original, redação sugerida, justificativa, impacto e critério de aceitação, mantendo separação entre proposta e especificação candidata.


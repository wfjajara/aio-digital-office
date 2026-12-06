# AIO-MODULE-REGISTRY-SPEC-001 — AIO Module Registry — Especificação Documental v0.1 CANDIDATE

**Identificação**

- ID candidato: AIO-MODULE-REGISTRY-SPEC-001
- Título: AIO Module Registry — Especificação Documental
- Versão: v0.1 — CANDIDATE FOR CEO REVIEW
- Data: 2026-11-17
- Projeto: AIO Digital Office
- Autoridade final: CEO do AIO Ecosystem
- Padrão superior: Untitled
- Estado: CANDIDATO DOCUMENTAL — não aprovado como baseline; não implementado como database/registry operacional
- Origem principal: Untitled
> **Limite executivo:** esta especificação foi preparada para avaliação do CEO. Não cria database, não converte/renomeia a página AIO-14M, não migra registros, não altera fontes canônicas, não modifica fases/maturidades, não altera contratos, owners, gates, permissões ou estados técnicos. A página AIO-14M e seus checkpoints permanecem intactos.

# 1. Objetivo

Definir uma arquitetura documental expansível para cadastrar, identificar, acompanhar e navegar pelos módulos do AIO Digital Office sem limitar o modelo a 14 módulos e sem criar autoridades documentais concorrentes.

A solução recomendada é um **AIO Module Registry**: catálogo institucional dinâmico, com uma identidade persistente por módulo, que mantém a visão consolidada e aponta para as fontes canônicas. A quantidade de módulos será variável; o nome e o identificador do Registry não conterão um total fixo.

O Registry não será uma segunda especificação arquitetural, uma matriz técnica, um índice documental geral, um cadastro de agentes, um cadastro de produtos ou uma cópia de todos os documentos dos módulos.

# 2. Decisão arquitetural proposta

**Alternativa recomendada:** converter funcionalmente o AIO-14M em AIO Module Registry expansível, após aprovação específica da especificação e de um plano de transição.

A conversão funcional não significa apagar ou substituir a página original. O artefato AIO-14M v0.1 deverá permanecer preservado como fonte histórica e proveniência dos dados e decisões de origem. A forma final de sucessão — manter a página original como arquivo histórico e estabelecer um Registry novo ou reaproveitar a mesma página com histórico preservado — será objeto de decisão posterior, após avaliação desta especificação.

**Alternativas não recomendadas:**

- Incorporar o cadastro e o acompanhamento completos ao AIO-REC-MATRIX-001 — Matriz de Reconciliação Técnica e Documental v1.0: mistura cadastro institucional com reconciliação técnica e amplia indevidamente o escopo da matriz.
- Incorporar tudo ao AIO-DOC-INDEX-001 — Índice Mestre do AIO Digital Office v1.1: transforma um índice de navegação em base operacional de acompanhamento.
- Incorporar ao Untitled: escopo específico de conciliação documental AIO Money ↔ Digital Office; não é registro modular.
- Criar um segundo cadastro concorrente sem antes reconciliar a função e os dados do AIO-14M: aumenta fragmentação e duplicação.
# 3. Princípios de desenho

1. **Quantidade variável:** o modelo não terá limite estrutural de 14 módulos.
1. **Identidade estável:** o Module ID permanece estável durante a vida do módulo, mesmo se o nome mudar.
1. **Não reutilização:** IDs de módulos aposentados não serão reciclados.
1. **Uma autoridade por campo:** cada informação terá uma fonte responsável; o Registry guarda o valor de catálogo ou uma referência, não replica conteúdo técnico.
1. **Referência antes de cópia:** preferir links e IDs de fontes canônicas a transcrever seus conteúdos.
1. **Histórico append-only:** mudanças materiais preservam valor anterior, fonte, data, motivo e decisão.
1. **Estados separados:** ciclo de vida institucional, progresso de desenvolvimento, maturidade, evidência e aprovação são dimensões diferentes.
1. **Evidência-first:** ausência de evidência resulta em NÃO VERIFICADO / NÃO LOCALIZADO / A_CLASSIFICAR, nunca em conclusão positiva.
1. **Sem automação implícita:** a existência de um registro não concede permissão, execução, integração, owner ou implantação.
1. **Evolução sem renumeração:** incluir ou aposentar módulos não exige renomear o Registry nem reestruturar os módulos existentes.
# 4. Escopo e fronteiras

## 4.1 Dentro do Registry

- Identidade institucional e nome oficial do módulo.
- Finalidade e resumo curto de responsabilidade, com referência à especificação canônica.
- Estado do ciclo de vida institucional.
- Datas e decisões de criação, aprovação, ativação, suspensão e aposentadoria, quando comprovadas.
- Referências à especificação canônica, mapa, contratos, decisões, evidências e registros de reconciliação.
- Visão resumida de fase, maturidade e progresso, sempre com fonte e data de corte.
- Dependências e relações entre módulos como referências a IDs compartilhados.
- Bloqueios e riscos em formato resumido, com link ao registro especializado.
## 4.2 Fora do Registry

- Conteúdo integral das especificações de módulo.
- Definição ou ratificação de arquitetura, contratos e interfaces.
- Gestão de agentes, instâncias, identidades, capabilities, grants e permissões.
- Cadastro de produtos, ventures, oportunidades, clientes ou soluções.
- Evidências técnicas brutas, logs, resultados completos de testes ou telemetria.
- Cálculo independente de maturidade ou MMI.
- Resolução autônoma de divergências, gates ou decisões reservadas ao CEO.
- Operação, orquestração, automação, deploy, integração ou alteração de runtime.
# 5. Modelo lógico de dados — candidato

A unidade lógica será **um registro por módulo**. A futura implementação poderá usar uma database do Notion ou outra estrutura documental aprovada, mas nenhuma database será criada nesta etapa.

**Campos mínimos para uma entrada inicial:** Module ID, nome oficial, status institucional, finalidade resumida, referência canônica ou estado explícito de fonte não localizada, data de corte e proveniência. Campos desconhecidos permanecem explicitamente desconhecidos.

# 6. Vocabulários e regras de estado

## 6.1 Ciclo de vida institucional — proposta para decisão do CEO

Vocabulário candidato:

- PROPOSED — proposta identificada, ainda sem aprovação institucional.
- UNDER_REVIEW — em análise documental/executiva.
- APPROVED — existência e identidade aprovadas pelo CEO.
- ACTIVE — módulo reconhecido como parte vigente da estrutura institucional.
- SUSPENDED — atividade ou evolução suspensa por decisão explícita, sem apagar identidade ou histórico.
- RETIRED — módulo aposentado por decisão explícita; permanece no histórico e no Registry.
Este vocabulário é uma proposta, não uma taxonomia já aprovada. A entrada em APPROVED/ACTIVE e a aposentadoria exigem decisão com escopo, justificativa e data efetiva. Não inferir ACTIVE a partir de uma menção em mapa ou documento.

## 6.2 Fase de desenvolvimento — F0 a F7

A escala atualmente descrita no AIO-14M é:

- F0 — Fundação e organização.
- F1 — Requisitos e concepção funcional.
- F2 — Arquitetura e contratos.
- F3 — Construção.
- F4 — Integração.
- F5 — Testes e validação.
- F6 — Release e implantação.
- F7 — Operação e otimização.
A fase representa desenvolvimento, não maturidade documental. Uma fase só pode ser atribuída com evidência de entrada e saída; frentes internas podem estar em fases distintas. O Registry deve guardar a referência e a data de corte, não inferir a fase a partir de um documento isolado. A titularidade normativa definitiva dos critérios F0–F7 ainda deverá ser confirmada; até lá, preservar a definição histórica do AIO-14M como fonte de origem, sem promovê-la silenciosamente a novo padrão.

Estados de classificação já usados no AIO-14M: A_CLASSIFICAR; NÃO INICIADA; EM ANDAMENTO; BLOQUEADA; CONCLUÍDA COM EVIDÊNCIA; NÃO APLICÁVEL (justificativa obrigatória). A adoção futura deve preservar a semântica e reconciliar eventuais divergências antes de alterar registros.

## 6.3 Maturidade N0–N6

A autoridade metodológica é o Untitled; a aplicação e o dashboard seguem o AIO DIGITAL OFFICE — MMI Implementation & Dashboard Standard v1.0.

- O Registry apenas referencia o último resultado válido, sua fonte, data de corte, cobertura e limitações.
- Não recalcula níveis, não altera pesos MMI e não transforma NÃO VERIFICADO em zero.
- Nível N0–N6 e fase F0–F7 são controles independentes.
- Aprovação não comprova implementação; implementação não comprova teste; teste não comprova operação real.
- Histórico de avaliações e justificativas permanece na fonte de avaliação.
## 6.4 Estados de evidência

Preservar os estados definidos no AIO Maturity Standard e no MMI, incluindo VERIFICADO, IMPLEMENTADO, APROVADO, PENDENTE, NÃO INICIADO, BLOQUEADO, NÃO APLICÁVEL e NÃO VERIFICADO. A semântica não pode ser alterada pelo Registry.

# 7. Identidade e inclusão de módulos

## 7.1 Identificador

- Manter o padrão de identificação modular já existente (M01, M02, …) como chave estável, sujeito à confirmação executiva da convenção final.
- Novos módulos recebem o próximo ID disponível após decisão explícita; o total de módulos não integra o identificador do Registry.
- Um ID não é reutilizado, mesmo após aposentadoria.
- Renomear um módulo não altera seu ID.
- Divisão ou fusão de módulos exige decisão explícita, mapa de sucessão, tratamento das dependências e preservação dos IDs históricos; não executar renumeração em massa por conveniência.
## 7.2 Fluxo candidato de inclusão

1. Registrar a proposta como PROPOSED, com origem, problema, finalidade, escopo inicial e justificativa.
1. Verificar se a capacidade já existe em módulo, componente ou capacidade transversal, evitando duplicação.
1. Mapear impacto sobre arquitetura de sete camadas, módulos existentes, interfaces, contratos, owners, dados, segurança, custos e governança.
1. Definir fronteiras, dependências, fontes de autoridade e critérios de não sobreposição.
1. Submeter ao CEO a decisão de criar/incluir o módulo.
1. Somente após aprovação, atribuir/confirmar Module ID, registrar nome oficial, decisão e data efetiva.
1. Preparar especificação canônica e mapas/relações necessários em etapas autorizadas próprias.
1. Atualizar Registry e índice mestre por procedimentos separados e autorizados; fazer readback.
**Regra:** nenhum módulo é criado, ativado ou adicionado à arquitetura apenas por constar em uma proposta, conversa, mapa candidato ou backlog.

# 8. Suspensão, aposentadoria, sucessão e fusão

## 8.1 Suspensão

- Exige decisão explícita, justificativa, escopo, data efetiva e condição de retomada, se definida.
- Mantém ID, histórico, fontes e dependências.
- Não significa aposentadoria nem exclusão.
## 8.2 Aposentadoria

- Exige decisão explícita do CEO ou autoridade formalmente delegada no escopo registrado.
- Registrar motivo, data efetiva, decisão, último estado conhecido, sucessor (se houver), dependências afetadas e plano de encerramento.
- Preservar especificações, mapas, contratos, evidências e histórico; marcar RETIRED sem apagar.
- Atualizar referências de consumidores e dependências somente após análise e autorização próprias.
- IDs aposentados permanecem reservados permanentemente.
## 8.3 Sucessão, divisão ou fusão

- Registrar relação predecessor/successor com IDs explícitos.
- Não transferir automaticamente contratos, owners, permissões, dados, SoR, score ou responsabilidades.
- Exigir reconciliação de cada relação, contrato, dependência e fonte afetada.
- Preservar a linhagem e as datas de validade dos estados anteriores.
# 9. Autoridade dos campos e fontes de verdade

**Regra de conflito:** o Registry não resolve conflito por precedência editorial ou data de edição. Marca CONFLICTED / PENDENTE, aponta as fontes e encaminha a decisão à autoridade competente.

# 10. Relação com o AIO-REC-MATRIX-001

O AIO-REC permanece uma matriz especializada de reconciliação técnica e documental por componente/frente, em revisão e não aprovada como baseline operacional na versão consultada.

- O Registry é primário para identidade e visão de catálogo dos módulos.
- O AIO-REC é primário para análise de divergências, lacunas, dependências, evidências e gates técnicos por componente/frente.
- O crosswalk M01–M14 existente no AIO-REC é uma relação de cobertura, não um cadastro alternativo.
- O Registry aponta para o item de reconciliação correspondente; o AIO-REC aponta para Module ID e fonte canônica do módulo.
- Fase, maturidade, owner, contrato e status não devem ser mantidos como valores independentes e concorrentes nas duas estruturas.
- Se uma evidência técnica do AIO-REC contradisser o estado resumido no Registry, abrir divergência e reconciliar; não atualizar silenciosamente.
- Componentes/frentes sem módulo correspondente permanecem SEM CLASSIFICAÇÃO / TRANSVERSAL / EXTERNO conforme evidência e decisão, sem forçar vínculo.
# 11. Relação com os demais registros

- **AIO-DAG-001:** norma superior; define governança documental.
- **AIO-DOC-INDEX-001:** índice canônico; localiza o Registry e as fontes, não replica as linhas do cadastro.
- **ARQ-001:** arquitetura lógica; define contexto e fronteiras arquiteturais, não é cadastro operacional.
- **AIO-DAG-REC-MATRIX-001:** mantém seu escopo específico AIO Money ↔ Digital Office; não é matriz de cadastro modular.
- **Especificações individuais:** fontes de autoridade sobre seus módulos.
- **AIO-AGENT-REGISTRY-001:** inventário de agentes e capacidades, não inventário de módulos; papéis e instâncias não se confundem com Module ID.
- **AIO-M09-SPEC-001 e outros registries de domínio:** cadastros de objetos próprios do domínio (por exemplo, itens de portfólio/produtos), não substituem o Module Registry.
# 12. Visões e painéis derivados

O Registry poderá suportar visões filtradas, sem bases concorrentes:

- catálogo de módulos por Lifecycle Status;
- visão geral de identidade, finalidade e fonte canônica;
- módulos por fase F0–F7, com data de corte;
- maturidade N0–N6 e cobertura somente conforme avaliação válida;
- dependências e relações;
- bloqueios e riscos com links para a fonte especializada;
- histórico de alterações e módulos aposentados.
Painéis são visualizações derivadas do cadastro e das evidências canônicas. Não se tornam fontes de verdade independentes. Totais de módulos devem ser calculados a partir dos registros elegíveis, distinguindo PROPOSED, APPROVED, ACTIVE, SUSPENDED e RETIRED.

# 13. Regras de qualidade e integridade

- Um Module ID não pode estar duplicado.
- Nome semelhante não prova identidade igual; identidade diferente exige justificativa.
- Toda relação de dependência aponta para Module ID válido ou permanece pendente.
- Cada campo material deve ter fonte, data de corte e estado de verificação.
- Mudanças de nome, escopo, owner, estado ou dependência devem preservar histórico.
- Dados desconhecidos ficam vazios com estado explícito, não preenchidos por inferência.
- Não usar fase, maturidade, percentual ou status de projeto como substituto de evidência.
- Mudança de arquitetura exige análise de impacto e decisão da autoridade competente.
- Aposentadoria não exclui documentos nem libera IDs para reutilização.
# 14. Plano de transição do AIO-14M — proposta, sem execução

A transição deverá ocorrer somente após aprovação desta especificação e autorização específica do plano de migração.

**Etapa T0 — Congelamento de escopo e preservação**

- Tratar a página AIO-14M v0.1 como fonte histórica somente para fins da transição.
- Não editar, renomear, mover ou excluir a página nesta etapa.
- Registrar snapshot de referência, data, URL e versão recuperada.
**Etapa T1 — Inventário de conteúdo**

- Enumerar todas as seções, tabelas, mapas, links, decisões, checkpoints e referências.
- Identificar conteúdo normativo, cadastro, acompanhamento, análise técnica, mapa, painel, histórico e evidência.
- Marcar lacunas e conteúdo sem destino seguro.
**Etapa T2 — Reconciliação por campo e por módulo**

- Conferir os 14 Module IDs, nomes e fontes canônicas.
- Conferir os dados dos checkpoints 01 e 02, sem assumir que todo item está aprovado ou atualizado.
- Reconciliar fases F0–F7, maturidade N0–N6, owners, dependências, contratos e bloqueios com as respectivas autoridades.
- Manter UNKNOWN / NÃO VERIFICADO / PENDENTE onde faltar evidência.
**Etapa T3 — Preparação do cadastro candidato**

- Construir uma matriz de mapeamento origem → campo/registro destino → fonte → regra de transformação → evidência → estado.
- Nenhum dado será considerado migrado apenas por ter sido copiado para um rascunho.
**Etapa T4 — Validação executiva**

- Apresentar contagem, cobertura, exceções, conflitos, duplicidades e itens sem destino.
- CEO aprova ou rejeita o plano e o mapeamento.
- Resolver decisões reservadas antes de qualquer alteração estrutural.
**Etapa T5 — Migração autorizada**

- Executar somente após autorização expressa separada.
- Preservar origem e histórico; usar inserção controlada, sem sobrescrever a página antiga.
- Registrar proveniência, IDs de origem, valores anteriores/novos e data.
- Não criar/alterar database, views, propriedades ou registros antes dessa autorização.
**Etapa T6 — Readback e sucessão**

- Conferir todos os registros, campos obrigatórios, relações e contagens.
- Confirmar que os checkpoints e links históricos continuam recuperáveis.
- Apresentar relatório de diferenças e exceções.
- Somente após decisão do CEO, declarar qual artefato assume a função operacional principal.
- A página AIO-14M permanece preservada como arquivo histórico; não excluir nem apagar.
# 15. Matriz de destino de todo o conteúdo do AIO-14M

A matriz abaixo cobre as seções numeradas 1–21 e os checkpoints 01/02 identificados na página consultada. É um destino arquitetural proposto, não confirmação de migração.

**Regra para conteúdo sem destino inequívoco:** permanece na página histórica AIO-14M até decisão específica. Não descartar, resumir de modo destrutivo ou forçar classificação.

# 16. Riscos e controles

# 17. Critérios de aceite da especificação

A especificação estará pronta para decisão do CEO quando:

1. A identidade e a função do Registry estiverem claras e sem conflito com registros existentes.
1. O modelo lógico cobrir identidade, ciclo de vida, fases, maturidade, relações, evidências e proveniência.
1. Cada campo tiver autoridade definida ou pendência explícita.
1. As regras de inclusão, suspensão, aposentadoria, sucessão, divisão e fusão estiverem definidas.
1. A relação com AIO-REC, AIO-DAG, AIO-DOC-INDEX, ARQ-001 e fontes de módulo estiver delimitada.
1. Todas as seções 1–21 e os checkpoints 01/02 do AIO-14M tiverem destino proposto ou preservação histórica explícita.
1. O plano de transição preservar integralmente a origem e exigir autorização separada para migração.
1. Não houver decisão implícita de implementação, migração, renomeação ou exclusão.
# 18. Decisões reservadas ao CEO

Esta versão apresenta recomendações, não decisões já tomadas:

- Aprovar ou rejeitar a conversão funcional do AIO-14M em AIO Module Registry.
- Aprovar o vocabulário de ciclo de vida institucional.
- Ratificar a convenção final de Module ID e as regras para divisão/fusão.
- Definir a fonte normativa definitiva dos critérios F0–F7, se diferente da preservação referencial atual.
- Aprovar a estrutura lógica e, em etapa posterior, a tecnologia/database.
- Autorizar separadamente o plano de transição e qualquer migração.
- Decidir quando o Registry poderá assumir a função operacional principal e quando o AIO-14M será marcado como histórico.
# 19. Fontes consultadas

- Untitled — fonte principal da estrutura, conteúdo e checkpoints.
- AIO-REC-MATRIX-001 — Matriz de Reconciliação Técnica e Documental v1.0 — escopo e crosswalk técnico.
- Untitled — padrão superior, autoridade e unidade institucional.
- AIO-DOC-INDEX-001 — Índice Mestre do AIO Digital Office v1.1 — navegação e hierarquia documental.
- Untitled — escopo de conciliação específico.
- Untitled — autoridade N0–N6.
- AIO DIGITAL OFFICE — MMI Implementation & Dashboard Standard v1.0 — método e evidência MMI.
- Untitled — exemplo de fronteira entre registry de agentes e registry de módulos.
- AIO-M09-SPEC-001 — Organization Management — Architecture & Operational Registry Specification v0.1 — exemplo de registry de domínio, sem equivalência com cadastro de módulos.
**Limite de pesquisa:** a especificação foi baseada nas fontes recuperadas nesta rodada e nos checkpoints previamente reconciliados. Não representa auditoria exaustiva de todos os arquivos, repositórios, conversas e registros do ecossistema. Conflitos e lacunas permanecem explicitados.

# 20. Estado desta emissão

- **APPROVED:** autorização do CEO para preparar esta especificação candidata em 2026-11-17.
- **IMPLEMENTED:** especificação documental candidata preparada como página privada de avaliação; não implementada como Registry operacional.
- **TESTED:** nenhum teste de database, automação, runtime ou integração executado.
- **VERIFIED:** readback textual da página candidata necessário após a criação.
- **SYNCED:** não executado; nenhuma sincronização externa realizada.
**Próxima ação:** apresentar a especificação ao CEO para revisão. Somente após decisão explícita serão preparados ajustes ou uma etapa separada de aprovação do modelo e do plano de transição.

**Responsável:** agente de arquitetura e documentação — preparação e rastreabilidade; CEO — aprovação final.

**Critério de conclusão desta etapa:** especificação candidata completa, matriz de destino das seções e checkpoints do AIO-14M, regras de expansão e plano de transição sem perda histórica, apresentada ao CEO sem criar database, converter a página original ou migrar registros.

## Readback pós-criação — 2026-11-17

A página candidata foi recuperada após a criação. O readback confirmou: identificação AIO-MODULE-REGISTRY-SPEC-001; versão v0.1 CANDIDATE; modelo lógico de dados; ciclo de vida e regras de inclusão/aposentadoria; autoridade dos campos; relação com AIO-REC-MATRIX-001; plano de transição; matriz de destino das seções 1–21 e checkpoints 01/02; decisões reservadas ao CEO; limites de não implementação, não criação de database, não conversão da página AIO-14M e não migração.

**APPROVED:** preparação da especificação candidata autorizada pelo CEO em 2026-11-17. O conteúdo da especificação ainda não foi aprovado como baseline.
**IMPLEMENTED:** página privada de especificação candidata criada e readback textual realizado.
**TESTED:** nenhum teste técnico, de database, automação, runtime ou integração executado.
**VERIFIED:** readback textual pós-criação confirmado; a verificação nativa da página no Notion permanece `unverified`.
**SYNCED:** não executado; nenhuma sincronização externa realizada.

**Limite:** o readback confirma presença e legibilidade do texto, não aprovação executiva do conteúdo, integridade independente, implementação ou migração.

## 21. Avaliação executiva da especificação — revisão 01 — 2026-11-17

**Natureza:** parecer técnico-documental para decisão do CEO. Esta avaliação não aprova a especificação como baseline, não ratifica os vocabulários propostos e não autoriza conversão, criação de database, alteração da página AIO-14M ou migração.

### 21.1 Parecer executivo

**RECOMENDAÇÃO: APROVAR A DIREÇÃO ARQUITETURAL COM AJUSTES OBRIGATÓRIOS ANTES DA APROVAÇÃO FINAL DA ESPECIFICAÇÃO.**

A proposta resolve adequadamente a limitação de um registro cujo nome e estrutura estão vinculados a 14 módulos. A separação funcional entre catálogo modular (Registry), reconciliação técnica (AIO-REC), navegação documental (AIO-DOC-INDEX) e governança documental (AIO-DAG) é consistente com as fronteiras documentadas.

Não recomendo rejeitar a proposta. Também não recomendo aprovar a v0.1 sem ajustes, pois há ambiguidades de governança e uma compatibilidade arquitetural que precisa ser explicitada.

### 21.2 Achado crítico — capacidade expansível não equivale a autorização para expandir a arquitetura

O AIO-DAG-001 contém direção anteriormente aprovada para preservar a arquitetura oficial de 14 módulos, até aprovação específica de qualquer mudança estrutural. A especificação do Registry propõe um catálogo sem limite fixo de registros, mas não separa com suficiente clareza:

- capacidade técnica/lógica do Registry para armazenar um número variável de registros;
- catálogo de módulos oficialmente reconhecidos em determinado momento;
- autoridade para criar, aprovar, ativar, dividir, fundir ou alterar módulos da arquitetura institucional.
**Ajuste obrigatório:** declarar que a expansibilidade é uma propriedade do modelo de registro, não uma autorização para ampliar, reduzir, renumerar ou reestruturar a arquitetura aprovada. Enquanto não houver decisão específica do CEO, a baseline institucional continua sendo M01–M14. Registros candidatos ou propostos devem ser identificados separadamente e não entram na contagem de módulos oficiais.

### 21.3 Ajustes obrigatórios

**AR-01 — Separar aprovação e ciclo de vida.**
O vocabulário atual mistura APPROVED com ACTIVE, SUSPENDED e RETIRED. Criar dimensões independentes: (a) estado de decisão/aprovação e (b) estado de ciclo de vida. Definir transições e autoridade de cada dimensão. A aprovação não deve ser confundida com ativação.

**AR-02 — Definir identidade e emissão de Module ID.**
Especificar quando o ID pode ser reservado, atribuído a um candidato e reconhecido como identidade oficial. Atribuição de ID não equivale a aprovação do módulo. IDs não são reutilizados; candidatos rejeitados ou retirados mantêm trilha de proveniência, sem serem contados como módulos oficiais.

**AR-03 — Regras de sucessão, divisão e fusão.**
Exigir decisão autorizadora, IDs de origem e destino, tipo de relação, justificativa, data efetiva e preservação do histórico. Uma fusão ou divisão não apaga nem reaproveita IDs anteriores. A mudança na arquitetura institucional permanece sujeita à aprovação do CEO.

**AR-04 — Autoridade e governança de cada campo.**
Para cada campo material, indicar fonte autorizada, autoridade de decisão, responsável pela atualização, data de referência e estado da evidência. Functional Owner não pode ser inferido. Fase F0–F7 permanece pendente de confirmação de autoridade normativa; maturidade N0–N6 deve seguir o AIO Maturity Standard e o MMI aplicável. O Registry referencia essas fontes e não cria escalas paralelas.

**AR-05 — Tipagem das relações.**
Dependências, interfaces e contratos devem registrar ao menos tipo de relação, direção, objeto relacionado, estado, fonte e evidência. Relação conceitual, proposta, aprovada, implementada e testada não podem ser tratadas como equivalentes. Dependência sem evidência permanece pendente ou não verificada.

**AR-06 — Proveniência e histórico por campo.**
Definir como preservar valor anterior, valor novo, fonte, data efetiva, autor/responsável e justificativa para alterações relevantes. “Last Reconciled At” não substitui histórico de alteração nem comprova que todos os campos foram reconciliados.

**AR-07 — Contagem e views.**
Definir formalmente quais estados entram no total de módulos oficiais. Registros propostos, em análise, rejeitados ou retirados não devem ser somados ao total oficial. Views são derivadas e não constituem fonte de verdade.

### 21.4 Melhorias recomendadas, não bloqueantes

- Distinguir campos obrigatórios para todo registro de campos condicionais ou aplicáveis somente quando houver evidência.
- Definir cardinalidade e formato das dependências e interfaces, inclusive relações muitos-para-muitos.
- Definir tratamento de registros sem classificação, módulos transversais e relações com projetos ou componentes que não sejam módulos.
- Definir critérios de qualidade para duplicidade semântica, mudança de nome e alteração substancial de escopo.
- Manter dados desconhecidos explicitamente como UNKNOWN / NOT VERIFIED / PENDING, sem preencher por inferência.
### 21.5 Compatibilidade com a arquitetura e os registros existentes

A separação de funções proposta é aprovada como direção recomendada:

- AIO-DAG-001 mantém a governança documental superior e a autoridade transversal.
- AIO-DOC-INDEX-001 mantém navegação e descoberta, sem replicar cadastro.
- AIO-14M permanece a fonte histórica do acompanhamento M01–M14 até eventual sucessão formal, sem alteração nesta etapa.
- AIO-REC-MATRIX-001 permanece especializado em reconciliação técnica por componente/frente; não absorve o catálogo.
- Especificações e fontes canônicas de domínio mantêm autoridade sobre seus próprios conteúdos.
- AIO-AGENT-REGISTRY-001 continua sendo registro de agentes/capacidades, sem confusão com Module ID.
### 21.6 Decisão recomendada ao CEO

Submeter a v0.1 a uma revisão controlada que incorpore AR-01 a AR-07, mantendo a direção de Registry expansível e a baseline oficial M01–M14 protegida. Após os ajustes, emitir uma versão candidata revisada para nova avaliação do CEO.

A aprovação da direção arquitetural não significa aprovação do modelo de dados final, dos estados, da convenção de IDs, da tecnologia ou do plano de migração. Cada um desses pontos deverá ser decidido explicitamente.

### 21.7 Limites da avaliação

Esta revisão é uma avaliação documental de consistência, governança e compatibilidade com as fontes recuperadas, incluindo AIO-DAG-001, AIO-14M, AIO-REC-MATRIX-001 e os padrões de maturidade/MMI consultados. Não é auditoria exaustiva de todos os repositórios, nem teste técnico, validação de database, implementação ou migração.

### 21.8 Estados desta avaliação

- **APPROVED:** autorização do CEO para executar a avaliação documental nesta etapa. A direção arquitetural recebe recomendação favorável condicionada; a especificação v0.1 não está aprovada como baseline.
- **IMPLEMENTED:** parecer append-only registrado nesta página.
- **TESTED:** nenhum teste técnico, database, automação, runtime ou integração executado.
- **VERIFIED:** readback textual pós-registro a realizar; não declarar verificado antes da conferência.
- **SYNCED:** não executado.
**Próxima ação:** incorporar os ajustes AR-01 a AR-07 em uma revisão candidata, sem criar database, converter AIO-14M ou migrar registros. A versão revisada deverá voltar ao CEO para decisão explícita.

## Adendo de precedência — mandato M01 ratificado e preservação do rótulo histórico — 2026-11-23

Esta especificação v0.2 permanece CANDIDATE, não aprovada como baseline. A consulta ao CEO-M01-MANDATE-DEC-001 / APPROVE_ALTERNATIVE_A, AIO-W0-P01 ADENDO 22, resolve o mandato funcional de M01: **Catálogo Funcional e Coordenação de Módulos**.

A referência desta especificação a M01 “em reconciliação” é histórica e fica atualizada somente quanto ao mandato funcional. O registro oficial mantém o rótulo histórico “M01 — Hub — Command & Orchestration” até decisão separada de nomenclatura. A aprovação do mandato não preenche Functional Owner, não designa DO-M01, não cria instância/agente, não define SoR físico, não ratifica contratos ou BOC-01/02 tecnicamente.

A regra de arquitetura M01–M14 permanece: 14 módulos oficiais; componentes transversais (AIO Hub, ATLAS, SMA, ANOA, Jarvis, ORB e Hub Platform Runtime) não criam M15. AIO Hub é capacidade transversal institucional; Hub Platform Runtime é fronteira lógica técnica; M01 é catálogo funcional. Não confundir Registry expansível com autorização para alterar o número de módulos.

**Fontes:** Untitled; ARQ-001 — Arquitetura Consolidada do AIO Digital Office — v1.0.
**Estados:** DOCUMENTED — adendo; VERIFIED — readback pendente; IMPLEMENTED — somente documentação; TESTED — não executado; SYNCED — não realizado.

### Correção editorial — identificação da versão desta fonte — 2026-11-23

O adendo imediatamente anterior foi inserido nesta página AIO-MODULE-REGISTRY-SPEC-001 **v0.1 CANDIDATE**, mas sua primeira frase reutilizou incorretamente a expressão “Esta especificação v0.2”. A referência correta é **“Esta especificação v0.1”**. O conteúdo de precedência M01, os estados e os limites permanecem inalterados. Esta correção não promove a v0.1 a baseline aprovada.


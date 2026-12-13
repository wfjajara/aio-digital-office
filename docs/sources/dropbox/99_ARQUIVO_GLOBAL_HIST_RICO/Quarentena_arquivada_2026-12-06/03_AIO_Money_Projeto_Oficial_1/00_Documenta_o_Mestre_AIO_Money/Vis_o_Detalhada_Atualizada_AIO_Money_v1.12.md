# Visão Detalhada Atualizada — AIO Money

## Controle documental

| Campo | Informação |
|---|---|
| Projeto | AIO Money |
| Documento | Visão Detalhada Atualizada |
| Código permanente | `AIO-VIS-DET-002` |
| Família documental | Visões Oficiais |
| Versão | 1.12 |
| Status | Aprovado e vigente |
| Data-base | 11/09/2026 |
| Última atualização | 11/09/2026 |
| Abrangência | Global, multimercado, multimoeda e multijurisdicional |
| Horizonte | MVP, expansão e ecossistema completo |
| Documento superior | Visão Macro Atualizada — `AIO-VIS-MAC-001`, v3.4 |
| Documento complementar | Visão de Inventário Atualizada — `AIO-VIS-INV-003`, v1.10 |
| Controle central | Registro Mestre Documental Oficial — `ADM-REG-001` |
| Implementação | Projetada e progressiva, organizada em quatro fases |
| Refresh corrente | 11/09/2026 — reconciliação cross-view com Inventário v1.10 sobre a base substantiva da v1.11; preservação do AIO Trade Core / AIO Trader / AIO Prop Trade Operation System, Automation Compatibility e estado DIS-19 exact-head; sem promoção automática |
| Idioma canônico atual | Português do Brasil — PT-BR |
| Paridade linguística | PT-BR → EN obrigatória em até 24 horas |
| Situação da paridade EN v1.7 | Sincronizada; paridade semântica e revisão de naturalidade concluídas |
| Situação da paridade EN v1.8 | Atualização Native English correspondente pendente; PT-BR v1.8 não implica paridade EN automática |
| Situação da paridade EN v1.9 | Native English materializado; equivalência semântica e readback aprovados para a promoção referencial v1.9 |
| Situação da paridade EN v1.10 | Native English v1.10 materializado; equivalência semântica e readback PT↔EN aprovados |
| Situação da paridade EN v1.11 | Native English v1.11 materializado; equivalência estrutural e readback físico PT-BR↔EN em MD+HTML concluídos em 11/09/2026 — `PARITY_READBACK_PASS` |
| Situação da paridade EN v1.12 | **PENDENTE DE MATERIALIZAÇÃO E READBACK — não inferir paridade a partir da v1.11** |
| Responsável estratégico | Fundador e proprietário do AIO Money |
| Autoridade | Documentação Mestre Oficial do AIO Money |

### Histórico de versões

| Versão | Data | Alteração | Situação |
|---|---|---|---|
| 1.1 | 26/08/2026 | Consolidação inicial da Visão Detalhada | Substituída |
| 1.2 | 27/08/2026 | Inclusão da governança 00–16, Documento 16 e paridade PT-BR → EN | Substituída |
| 1.3 | 30/08/2026 | Incorporação da fundação operacional DEC-026 a DEC-031, AIO Prop Intelligence, aprendizagem multimercado e terminologia bilíngue | Substituída |
| 1.4 | 30/08/2026 | Incorporação da DEC-032 e oficialização do AIO Native English Standard | Substituída |
| 1.5 | 01/09/2026 | Incorporação do AIO Intelligence Orchestrator, execução canônica, O38, portfólio, completude, autoridade primária e decisão orientada por evidências | Substituída |
| 1.6 | 03/09/2026 | Incorporação de Decision Readiness, arquitetura profissional do protótipo, dossiê canônico, Enforcement Composite, CM-RVS, Availability Gate, AGRC, telemetria, sincronização canônica, WFS, CDM, EVL e Jarvis | Substituída |
| 1.7 | 06/09/2026 | Incorporação da arquitetura operacional Jarvis–Orchestrator–Hermes, evolução governada do Prop Web, reconciliação P0, SaaS Control Plane, RBAC, entitlements e estado validado D1–D3 | Substituída |
| 1.8 | 06/09/2026 | Hotfix controlado de referências superiores: Macro v3.1 e Inventário v1.8; preservação integral do conteúdo técnico da v1.7 e controle explícito de paridade EN | Substituída |
| 1.9 | 06/09/2026 | Fechamento do version-cascade: referência superior atualizada exclusivamente de Macro v3.1 para v3.3; Inventário v1.8 e conteúdo substantivo preservados | Substituída |
| 1.10 | 06/09/2026 | Context Baseline Remediation; refresh corrente de 07/09/2026 sem version-cascade: Macro v3.4, Inventário v1.9, DOC-16 v1.3, Base 141 abas, Runtime 25 e governança de promoção em `PROMOTION_HOLD` | Substituída |
| 1.11 | 11/09/2026 | Incorporação do AIO Trade Core / AIO Trader / AIO Prop Trade Operation System, motores de política, risco, portfólio, compatibilidade e alocação; Automation Compatibility Dataset; fronteira Intelligence → Execution; e estado corrente do DIS-19 exact-head | Substituída |
| 1.12 | 11/09/2026 | Reconciliação cross-view controlada após promoção da Visão de Inventário para v1.10; atualização da referência complementar e do baseline corrente, sem alteração substantiva da arquitetura técnica da v1.11 | Aprovada e vigente; reconciliação RMD/Macro/derivado pendente |

---

## 1. Definição estratégica oficial

> **AIO Money é uma plataforma global de inteligência financeira multimercado que consolida capital, operações, performance e patrimônio, transforma dados em informações e insights úteis e mantém rastreabilidade suficiente para apoiar a organização financeira, fiscal e patrimonial do usuário de acordo com sua realidade e jurisdição.**

O AIO Money não será apenas um painel de resultados. Será uma infraestrutura pessoal de inteligência financeira capaz de acompanhar a evolução do usuário, preservando a origem, a movimentação, o resultado e o destino dos recursos.

O **AIO Money**, como produto principal de organização e inteligência financeira, não executa operações financeiras autonomamente. A execução de trading pertence a uma trilha separada do ecossistema — **AIO Trader / AIO Prop Trade Operation System** — inicialmente privada e governada por políticas, risco, elegibilidade e Kill Switch. Essa separação não altera o posicionamento responsável: o ecossistema não garante rentabilidade, não promete dinheiro fácil e não substitui a responsabilidade do usuário nem contadores, advogados, consultores ou outros profissionais habilitados.

## 2. Problema central

Usuários multimercado mantêm dados fragmentados entre bancos, corretoras, exchanges, casas de apostas, carteiras digitais, Prop Firms, planilhas e plataformas isoladas. Essa fragmentação dificulta:

- visualizar o capital e o patrimônio reais;
- separar capital próprio, capital operacional e recursos de terceiros;
- medir resultados líquidos com precisão;
- identificar taxas, custos e conversões cambiais;
- acompanhar valores pendentes, a receber e efetivamente recebidos;
- comparar mercados, estratégias, instituições e moedas;
- preservar documentos e evidências;
- compreender a origem e o destino do dinheiro;
- organizar informações fiscais e patrimoniais;
- manter continuidade histórica quando a residência fiscal muda;
- produzir dados confiáveis para especialistas.

O AIO Money transforma essa fragmentação em uma visão única, organizada, histórica, rastreável e progressivamente inteligente.

## 3. Proposta central de valor

O AIO Money deverá permitir que o usuário:

1. centralize contas, instituições, mercados, moedas e atividades financeiras;
2. registre fatos financeiros e operações multimercado;
3. acompanhe capital, movimentações, resultados, custos e saldos;
4. compreenda sua performance por período, mercado, estratégia e instituição;
5. diferencie patrimônio próprio, capital operacional e recursos de terceiros;
6. preserve a rastreabilidade dos fatos e das evidências;
7. gere relatórios financeiros universais;
8. organize informações para especialistas e futuras interpretações fiscais;
9. receba análises e insights progressivamente inteligentes;
10. compreenda a origem, a fórmula e o nível de confiança dos números exibidos;
11. importe dados por um fluxo controlado, sem alterar saldos antes da confirmação;
12. evolua do registro básico para uma organização financeira global estruturada.

## 4. Princípios estruturantes

### 4.1 Complexidade invisível

A arquitetura poderá ser sofisticada, mas a experiência do usuário deverá permanecer simples, progressiva e compreensível.

### 4.2 Fato financeiro universal versus interpretação fiscal

O fato financeiro será registrado de forma universal e independente da interpretação tributária. Depósito, saque, compra, venda, lucro, prejuízo, taxa, transferência, conversão, payout e aquisição patrimonial permanecem preservados como fatos originais.

O Motor Fiscal Multijurisdicional interpretará esses fatos conforme residência fiscal, jurisdição, período, natureza da operação, ativo, instituição, moeda e legislação aplicável, sem reescrever o histórico original.

### 4.3 Continuidade histórica e temporal

O histórico financeiro acompanha a pessoa. A interpretação tributária acompanha a residência fiscal e as regras aplicáveis em cada período.

### 4.4 Rastreabilidade contínua

Todo fato financeiro relevante deve nascer rastreável, permanecer historicamente preservado e poder ser relacionado a conta, instituição, titularidade, beneficiário, operação, estratégia, mercado, documento, moeda, patrimônio, obrigação fiscal, origem e destino do dinheiro.

### 4.5 Separação patrimonial

Patrimônio próprio, capital operacional, capital empresarial, recursos de terceiros, capital nominal de Prop Firm, valores bloqueados, pendentes, a receber, efetivamente recebidos, obrigações e passivos não podem ser artificialmente somados como uma única disponibilidade.

### 4.6 Neutralidade monetária

Moeda original, valor original, conversão, taxa, data, fonte da cotação e valor convertido deverão permanecer rastreáveis. A apuração brasileira poderá exigir conversão final para BRL sem apagar a moeda e o percurso originais.

### 4.7 Confiança numérica

Todo número relevante deverá ser explicável, rastreável e classificado conforme sua condição: confirmado, estimado, simulado ou incompleto. Fórmula, moeda, taxas, cotação, fonte e atualização deverão ser preservadas quando aplicáveis.

### 4.8 Ingestão controlada

Dados externos não alterarão saldos oficiais antes de passar por pré-visualização, mapeamento, validação, detecção de duplicidade e confirmação.

### 4.9 Segurança antes do piloto

Isolamento por usuário, autorização por objeto, proteção de importações, limites de consumo, trilha de alterações, proteção de credenciais, integridade dos dados e teste de acesso cruzado constituem gates obrigatórios antes de usuários reais.

### 4.10 Posicionamento responsável

O produto oferece controle, organização, inteligência e apoio à decisão. Não promete lucro, enriquecimento, resultado garantido ou substituição do julgamento humano.

### 4.11 Implementação progressiva

> O detalhamento completo protege a direção do produto, mas não amplia automaticamente o escopo da Fase 1.

Funcionalidades avançadas entram conforme prioridade, dependências, testes, evidências e validação.

## 5. Estrutura funcional do AIO Money

### 5.1 Núcleo financeiro multimercado

Responsável por registrar e consolidar entradas, saídas, depósitos, saques, transferências, saldos, custos, taxas, lucros, prejuízos, movimentações internas e entre instituições, múltiplas moedas e conversões cambiais.

### 5.2 Contas e instituições

O usuário poderá organizar bancos, corretoras, exchanges, carteiras digitais, casas de apostas, Prop Firms, plataformas de investimento, instituições de pagamento e contas nacionais e internacionais.

Cada conta deverá possuir identidade própria, titularidade, instituição, finalidade, jurisdição, moeda-base, saldo, condição, fonte dos dados e histórico.

### 5.3 Operações multimercado

A arquitetura deverá suportar progressivamente trading, mercado à vista, futuros, opções, Forex, ações, ETFs, fundos, renda fixa, criptomoedas, apostas, Prop Firms e outros mercados compatíveis com a evolução do produto.

### 5.4 Central de performance

A plataforma deverá analisar resultado bruto e líquido, retorno percentual, ROI, evolução do capital, custos, taxas, drawdown, consistência e desempenho por período, mercado, estratégia, instituição, conta, moeda e operação.

### 5.5 Gestão de risco

Deverá acompanhar exposição, concentração, perdas acumuladas, drawdown, limites do usuário, risco por mercado, conta e estratégia, risco cambial, alertas comportamentais e desvios do planejamento.

### 5.6 Metas, alertas e acompanhamento

Poderá oferecer metas financeiras, limites de perda, objetivos de economia e crescimento patrimonial, limites operacionais, alertas de risco, inconsistência, documentação e obrigações.

## 6. Primeira Ação de Valor e núcleo do MVP

A Primeira Ação de Valor, aprovada pela `DEC-026`, deverá tornar o benefício central observável em até cinco minutos:

> **O usuário cadastra o capital inicial, registra uma operação e visualiza saldo, resultado líquido, custos e ROI por mercado e no consolidado.**

Esse fluxo funciona como contrato operacional da Fase 1. O MVP deverá incluir acesso, registros essenciais, contas, mercados, movimentações, operações, resultados, visão central, estados vazios, mensagens de erro e sucesso, instalação PWA, testes e validação real.

## 7. AIO Golden Dataset Multimercado

O AIO Golden Dataset, aprovado pela `DEC-027`, será a base oficial, permanente e versionada de cenários fictícios usados para construção, testes, demonstração e validação.

Deverá abranger:

- os sete mercados iniciais;
- BRL, USD, EUR, GBP, USDT e outras moedas relevantes;
- depósitos, saques, taxas e transferências;
- operações positivas, negativas e neutras;
- Prop Firms, challenges e payouts;
- conversões cambiais;
- duplicidades;
- dados ausentes ou incompletos;
- situações extremas e inconsistentes;
- diferentes estados de confiança numérica.

O dataset ainda deverá ser materializado e não deve conter dados pessoais reais.

## 8. Importação e quarentena de dados

A `DEC-028` estabelece o fluxo oficial:

**Importar → Pré-visualizar → Mapear → Validar → Detectar duplicidade → Confirmar**

Nenhum dado importado poderá afetar saldos, performance ou patrimônio oficial antes da confirmação. O sistema deverá preservar fonte, arquivo original, mapeamento, transformações, erros, avisos, duplicidades e autoria da confirmação.

## 9. Padrão AIO de Confiança dos Números

A `DEC-029` determina que indicadores relevantes preservem:

- valor e moeda originais;
- fórmula de cálculo;
- custos e taxas considerados;
- cotação e fonte cambial;
- data e horário de atualização;
- origem dos dados;
- estado de confirmação;
- qualidade e completude.

Ganhos e perdas não dependerão exclusivamente de cores; textos, símbolos e contexto deverão garantir entendimento e acessibilidade.

## 10. Baseline de segurança financeira

A `DEC-030` define como gates antes do piloto:

- isolamento dos dados por usuário;
- autenticação e autorização por objeto;
- proteção contra acesso cruzado;
- validação de importações;
- limites de consumo e abuso;
- trilha de alterações relevantes;
- proteção de credenciais e segredos;
- integridade, recuperação e consistência dos dados;
- testes de segurança aplicáveis ao estágio do produto.

## 11. Prop Firms e Mesas Proprietárias

O AIO Money deverá controlar o ciclo completo de uma conta de Prop Firm:

1. empresa e entidade relacionada;
2. compra do challenge;
3. moeda, forma de pagamento e beneficiário;
4. taxas e custos;
5. fases da avaliação;
6. resultado de cada fase;
7. aprovação ou reprovação;
8. conta funded;
9. capital nominal disponibilizado;
10. operações realizadas;
11. payout solicitado;
12. payout aprovado;
13. valor a receber;
14. recebimento efetivo;
15. moeda recebida;
16. conversão cambial;
17. incorporação ao patrimônio próprio.

Indicadores principais incluem investimento total, custo médio por tentativa, taxa de aprovação e conclusão por fase, payouts recebidos, tempo até o primeiro payout, ROI e desempenho por empresa e modelo de conta.

O capital nominal de challenge ou conta funded não integra o patrimônio próprio do usuário.

## 12. AIO Prop Intelligence

O **AIO Prop Intelligence** integra oficialmente o ecossistema como vertical especializada de inteligência para Prop Firms. Sua finalidade é descobrir, verificar, classificar e acompanhar empresas, regras, entidades legais, plataformas, meios de pagamento, riscos, mudanças e evidências.

### 12.1 Pipeline mestre

**Discovery → Entity Resolution → Corporate Registry Verification → Regulatory Verification/Relevance → Corporate Identity Graph → Risk & Evidence Assessment → Seed/Staging → Cadastro Mestre**

### 12.2 Regra de estados

> **DISCOVERED ≠ VERIFIED ≠ APPROVED**

Uma empresa descoberta não será apresentada como verificada; uma entidade verificada não será automaticamente aprovada, recomendada ou considerada de baixo risco.

### 12.3 Resolução e classificação institucional

Antes da classificação definitiva, o sistema deverá distinguir Prop Firm, Broker, Exchange, Fund, Asset Manager, Platform e modelos híbridos. Marcas, domínios, entidades legais e beneficiários de pagamento não serão tratados automaticamente como equivalentes.

### 12.4 Verificação de claims e divergências

Claims públicos deverão ser comparados com fontes oficiais ou independentes. Divergências seguirão:

**Investigar → Explicar → Classificar**

Classificações previstas: `RESOLVED`, `MINOR`, `MATERIAL`, `UNRESOLVED` e `CRITICAL`.

Evidência privada, restrita ou confidencial será classificada como não verificável publicamente, sem gerar automaticamente uma red flag.

### 12.5 Verificação da identidade de pagamento

O sistema deverá comparar checkout, processador e beneficiário real do pagamento com marca, entidade legal, termos e Corporate Identity Graph.

### 12.6 Corporate Identity Graph

O grafo poderá relacionar:

**Brand → Domain → Legal Entity → Registration Number → Directors/Officers → Parent/Group → Broker → Trading Platform → Payment Processor → Related Prop Firms**

Mudanças de razão social, holding, aquisição, rebranding, domínio e estrutura de pagamento deverão permanecer historicamente rastreáveis.

### 12.7 Scores independentes

- **AIO Entity Trust Score:** identidade corporativa, transparência e consistência das evidências.
- **AIO Prop Overall Score:** avaliação geral de produto, risco, regras, experiência e demais dimensões, incorporando o Trust Score sem se limitar a ele.

Metodologia, pesos, fontes, incertezas e histórico deverão ser governados e versionados.

### 12.8 Descoberta, auditoria e revalidação

- **Descoberta Diária:** identidade, disponibilidade, campos leves, novidades e mudanças.
- **Auditoria Rotativa:** regras e campos profundos, distribuídos por prioridade e risco.
- **Revalidação:** atualização de dados antigos, divergentes ou afetados por eventos.
- **Legacy Backfill:** auditoria retroativa de 100% do cadastro legado até conclusão.

O relatório diário deverá destacar Novidades de Hoje, Ações Automatizadas Executadas e Fila de Revisão.

### 12.9 Taxonomia Mestre de Campos

Todos os campos úteis encontrados na base inicial de 221 empresas e em outras fontes confiáveis deverão ser avaliados e incorporados a uma **Taxonomia Mestre de Campos própria, normalizada, expansível e versionada**.

A taxonomia não será uma cópia de fonte externa. Ela consolidará sinônimos, definições, tipos, obrigatoriedade, fonte, confiança, vigência, histórico e finalidade de cada campo.

### 12.10 Base operacional do protótipo

A Google Sheet **“AIO Prop Intelligence — Base Oficial do Protótipo v1”** é a base operacional viva do protótipo. Arquivos `.xlsx` cumprem função secundária de snapshot, backup e exportação periódica.

### 12.11 Resolver global de registros corporativos

O **AIO Global Corporate Registry Resolver** deverá identificar a jurisdição e consultar, quando possível, registros oficiais correspondentes. A cobertura evoluirá por tiers:

1. Tier 1 — Prop Core;
2. Tier 2 — Related Ecosystem;
3. Tier 3 — Long Tail.

A futura **AIO Global Company Registry API** seguirá abordagem Prop-First e expansão orientada por jurisdição e evidência.

### 12.12 AIO Prop News e distribuição

O fluxo editorial poderá seguir:

**Discovery Watch → Evidências e validação → Classificação → AIO Prop News → Conteúdo multiformato → Revisão humana quando necessária → Distribuição**

Distribuição futura poderá incluir portal, YouTube, Shorts/Reels, newsletter, Telegram e X. O roteamento combinará **Content Opportunity Score** e **Editorial Risk Score**.

### 12.13 Pesquisa multilíngue Native-First

> **Pesquisar localmente → Validar globalmente → Distribuir nativamente.**

Agentes por jurisdição e idioma poderão pesquisar fontes locais, preservar a evidência no idioma original e produzir conteúdo natural para cada público. O Discovery Feedback Loop deverá ajustar continuamente consultas, fontes e pesos.

### 12.14 Independência e integridade

Publicidade, assinatura, parceria ou pagamento não poderão influenciar evidência, metodologia, score, ranking ou conclusão editorial.

> **Dinheiro compra exposição publicitária, não evidência, confiança ou pontuação.**

> **Uma empresa pode comprar audiência, não opinião, evidência ou metodologia.**

Serão adotados Anti-Pay-to-Rank, Anti-Pay-to-Influence, transparência publicitária, firewall técnico entre comercial e inteligência, registro de incidentes de integridade e os campos `COMPANY_RESPONSE` e `CORRECTION_STATUS`.

### 12.15 AIO Intelligence Orchestrator

O **AIO Intelligence Orchestrator** é a camada central de coordenação das rotinas, agentes, pesquisas e decisões do ecossistema de inteligência. Sua função é decidir **o que investigar, por quê, com qual profundidade, em qual ordem e quando parar**.

Metodologia operacional oficial:

**Observar → Detectar → Pontuar → Priorizar → Rotear → Selecionar Profundidade → Pesquisar → Validar Evidências → Decidir → Persistir → Medir Resultado → Aprender → Recalibrar**

O Orquestrador deverá:

- coordenar rotinas diárias e semanais, auditorias profundas, revalidações e backfills;
- aplicar Stop Rules, Evidence Sufficiency e prioridade por risco, incerteza, impacto e valor informacional;
- selecionar agentes, fontes, jurisdições e profundidade adequados a cada caso;
- controlar contradições, merges evitados, incidentes, falsos positivos e falsos negativos;
- medir custo, tempo, cobertura, qualidade das fontes e resultado das investigações;
- aprender com decisões, erros, revisões humanas e resultados posteriores;
- recalibrar pesos, thresholds, rotas, fontes e critérios quando houver ganho comprovável;
- aperfeiçoar a metodologia existente antes de criar rotinas paralelas.

> **Legacy Backfill = Dados + Treinamento do Orquestrador.**

Cada auditoria de registro legado deverá melhorar simultaneamente a base e o método: campos ausentes, fontes eficazes, jurisdições difíceis, padrões corporativos, divergências recorrentes e esforço de investigação deverão alimentar as autoauditorias periódicas do Orquestrador.

### 12.16 Autoridade do Orquestrador e Agent Mesh

O ecossistema operará com **um Orquestrador como autoridade primária e um Agent Mesh subordinado**, distribuído por domínio, jurisdição, idioma e função.

> **Paralelizar o trabalho, não a autoridade.**

Agentes poderão descobrir, coletar, comparar, validar e propor. A consolidação do estado canônico, o roteamento final e o encerramento da execução permanecerão sob a governança do Orquestrador e dos registros oficiais. Nenhum agente isolado poderá promover evidência, alterar metodologia ou declarar conclusão fora dos gates aprovados.

Na primeira etapa operacional do mesh, as capacidades prioritárias são:

1. autoridade primária e registro oficial;
2. resolução de entidades e jurisdição;
3. inteligência de regras e mudanças;
4. validação de evidências.

### 12.17 Execução canônica e Execution Trace

Toda execução governada seguirá o fluxo:

**Comando → Orquestrador → Execution Trace → Pesquisa, rotinas e decisões → Readback → Validação → Run Close → Relatório pós-execução**

Uma execução somente poderá ser declarada concluída após:

**Write → Readback → Validation → Run Close → Final Report**

O **Execution Trace** deverá preservar comando, escopo, agentes e fontes acionados, decisões intermediárias, evidências, blockers, alterações persistidas, validação, encerramento e relatório final. Feedback humano registrado no Trace é informativo: ele não altera automaticamente score, gate, ranking, evidência, metodologia ou estado canônico. Qualquer alteração dependerá do fluxo oficial de análise, decisão e persistência.

### 12.18 O38 Strict Resolution Engine

O **O38 Strict Resolution Engine** integra o Orquestrador como mecanismo rigoroso de resolução de identidade corporativa. Um registro somente poderá alcançar **Strict Resolved** quando cumprir integralmente o gate de evidência, sem flexibilização para acelerar a promoção.

Estados operacionais de distância:

- **Near Strict — 1 blocker**;
- **2 blockers remaining**;
- **3+ blockers remaining**;
- **Primary Authority available**;
- **Primary Authority missing**;
- **Material contradiction open**.

Fluxo completo:

**Observar → Identificar Strict Blocker → Calcular Distância → Estimar Ganho de Informação → Selecionar Fonte → Resolver Blocker → Reavaliar Gate → Promover ou Rotear Próximo Blocker**

Loop curto:

**Detectar Blocker → Calcular Distância → Priorizar Quick Wins → Resolver → Retestar Strict Gate**

A execução será organizada por:

- **Onda B — Identity Resolution**;
- **Onda C — Multi-Entity Graph**;
- **Onda D — Hard Cases**.

### 12.19 Autoridade primária e rota conhecida

Quando existir uma rota primária conhecida, aplica-se:

**Rota Primária Conhecida → Consultar Registro Oficial → Capturar Primary Authority → Retestar Strict Gate**

A **Referência Permanente de Jurisdição e Autoridade Primária** deverá registrar, por jurisdição, autoridade competente, rota de consulta, requisitos de busca, limitações, cobertura e evidência necessária para o Strict Gate.

O **Sunbiz — Florida Division of Corporations** é fonte formal do AIO Global Corporate Registry Resolver para entidades encaminhadas à Flórida. A correspondência de nome, isoladamente, não resolve identidade: deverão ser reconciliados nome legal, número do documento, status e função da entidade. Resultados condicionais ou insuficientes serão preservados como evidência negativa limitada, nunca como prova automática de inexistência.

### 12.20 AIO Portfolio System e Profile Completeness Meter

O **AIO Portfolio System** organizará e acompanhará de forma consolidada as empresas registradas. Seu **Profile Completeness Meter** classificará cada campo e perfil como:

- completo;
- parcial;
- pendente;
- inválido;
- ausente.

A existência material de um valor não basta para declarar completude. O cálculo deverá considerar validade, suficiência, consistência, atualidade e qualidade da evidência, permitindo priorizar blockers, quick wins, revalidações e investigações de maior impacto.

### 12.21 Stop Rules, reabertura e saturação

O Orquestrador aplicará conjuntamente:

- **Evidence Sufficiency:** prosseguir apenas quando a próxima pesquisa puder alterar materialmente a decisão;
- **Stop Rule:** interromper buscas repetitivas quando a evidência já sustentar o estado permitido ou não houver rota adicional de alto valor;
- **Event-Triggered Reopen:** reabrir o caso somente diante de evento relevante, nova fonte, mudança corporativa, contradição material ou evidência primária antes indisponível;
- **Negative Discovery Evidence:** registrar buscas sem resultado como evidência metodológica limitada, sem converter ausência de descoberta em prova de inexistência;
- **Native-First Discovery:** pesquisar primeiro no idioma, jurisdição e ecossistema local;
- **Discovery Saturation:** medir cobertura, novidade marginal, repetição de fontes, rendimento por consulta e regiões ou idiomas ainda fracos.

Fontes observadas no fluxo real de cadastro, checkout, pagamento e transação poderão revelar beneficiários, processadores, entidades contratuais e relações corporativas, mas continuarão sujeitas à verificação e à classificação de evidência.

### 12.22 Padrão AIO de decisão orientada por evidências

As respostas comparativas do AIO Prop Intelligence deverão transformar dados em decisões úteis sem ocultar incerteza. Quando aplicável, deverão:

- separar **fato confirmado**, **insight** e **hipótese**;
- não tratar ausência de informação como evidência negativa;
- informar confiança, completude e atualidade;
- destacar blockers, contradições, lacunas e dados pendentes ou desatualizados;
- explicar inclusão e exclusão em comparações;
- indicar verificações necessárias antes de uma decisão final;
- preservar neutralidade, independência comercial e rastreabilidade até a fonte.

A biblioteca de perguntas deverá evoluir de **dados → evidência → insight → comparação → decisão responsável**. Rankings e shortlists serão contextuais, explicáveis e condicionados à suficiência da evidência; nunca representarão garantia de resultado.

### 12.23 Progressão até a inteligência comparativa

O fluxo oficial de maturação da inteligência será:

**Descobrir → Identificar → Verificar → Completar → Monitorar → Comparar → Decidir**

Após a aprovação no Strict Gate, cada registro seguirá para:

**Completar Dados Críticos para Decisão → Decision Readiness → Inteligência Comparativa**

As seguintes dimensões permanecerão independentes e visíveis:

- **Strict Resolution:** identidade corporativa resolvida pelo gate de evidência;
- **Completeness:** proporção do perfil necessário preenchida com qualidade;
- **Evidence Confidence:** autoridade, força, atualidade e consistência das evidências;
- **Decision Readiness:** suficiência dos dados para uma decisão contextual específica;
- **Availability:** possibilidade real de nova compra no país, mercado, programa e momento considerados;
- **Firm Quality:** avaliação do produto, operação, regras, risco e experiência da empresa.

Completude elevada não significa identidade estrita, evidência forte, prontidão decisória, disponibilidade ou qualidade elevada. Nenhuma dessas dimensões substituirá as demais.

### 12.24 Arquitetura profissional do protótipo

O AIO Prop Intelligence formaliza três papéis independentes:

1. **Base Oficial do Protótipo v1:** fonte operacional viva e canônica dos dados;
2. **Prop Web/Painel Central:** interface navegável e laboratório funcional de validação;
3. **Produção futura:** frontend, backend, API e banco de dados próprios que consumirão o modelo canônico sem redefini-lo.

> **Prototype UI ≠ Database ≠ Production Backend.**

O protótipo deverá evoluir com HTML semântico e acessível, AIO Design System em CSS, JavaScript modular, Data Schema formal e versionado, validação antes da persistência, Data Access Layer, autosave, snapshots, histórico recuperável, tratamento de erros, testes dos fluxos críticos, preparação PWA e estados explícitos `Local`, `Pending Sync`, `Synced` e `Conflict`.

A arquitetura poderá preparar TypeScript, React/Next.js, API, Supabase, Vercel e outras dependências futuras sem apresentar essa preparação como migração ou produção concluída.

### 12.25 Dossiê canônico, Pesquisa Universal e centros operacionais

Cada empresa terá um único dossiê canônico, acessível por:

- PF-ID;
- marca ou nome comercial;
- entidade legal;
- número de registro;
- aliases reconhecidos;
- comandos em linguagem natural, como “abrir o dossiê completo da empresa”.

Todos os identificadores convergirão para o mesmo registro, sem duplicar empresas, incidentes ou case files. O dossiê reunirá identidade, jurisdição, autoridade primária, regras, programas, plataformas, pagamentos, instrumentos, Corporate Identity Graph, evidências, completude, confiança, riscos, incidentes, mudanças, histórico e inteligência comparativa.

A interface incluirá progressivamente Command Bar universal, Strict Resolution Center, Evidence Center, Conflict Center, Change & Diff Center, Sync & Reconciliation Center, Research Mission Center, Next Best Action, timeline, provenance por campo, freshness, comparação, workspaces e exportação preservando fato, insight, hipótese, pendência, conflito e nível de evidência.

### 12.26 AIO Enforcement Composite Model

O **AIO Enforcement Composite Model** apresentará eixos independentes:

- **ECS — Enforcement Case Strength:** força e composição das evidências dos casos observados;
- **EFS — Enforcement Fairness Score:** consistência, transparência e justiça do processo de enforcement;
- **Enforcement Risk:** risco estrutural decorrente de regras, discricionariedade, execução e exposição do usuário.

Os eixos não serão fundidos prematuramente em uma nota única. O modelo poderá classificar perfis como evidência forte com processo justo, evidência fraca com processo fraco, processo razoável com alta discricionariedade ou `insufficient enforcement visibility`.

O dossiê deverá mostrar ECS e Evidence Mix, EFS, Enforcement Risk, Composite Profile, cautela principal, cobertura da evidência e drill-down até os case files. Casos isolados, ausência de informação ou incerteza não produzirão condenação automática.

### 12.27 CM-RVS, elegibilidade e Combined Eligibility Quick Wins

O **CM-RVS — Cross-Metric Research Value Score** ordenará pesquisas capazes de remover blockers em múltiplas dimensões. Ele representa prioridade e valor esperado de pesquisa, não probabilidade de sucesso.

Os **Combined Eligibility Quick Wins** concentrarão missões de curta distância capazes de desbloquear comparação ou elegibilidade. Cada missão deverá registrar previsão, tempo, resultado realizado, unlock obtido e motivo de eventual desvio.

Métricas versionadas poderão incluir:

**CM Information Gain = Resolution Units Removed × Authority Closure Factor**

**Research Efficiency = Research Minutes × CM Information Gain × Eligibility Unlock**

O Orquestrador deverá comparar ganho previsto e realizado antes de recalibrar pesos. Nenhuma amostra pequena ou resultado isolado autorizará alteração automática da metodologia.

### 12.28 Availability Gate e Decision Readiness

O **Availability Gate** permanecerá separado de identidade, completude, evidência, qualidade, elegibilidade e recomendação. Um programa somente poderá ser apresentado como comprável no momento após validação contextual de país, mercado, programa, cohort/versão e data.

Estados oficiais:

- `AVAILABLE_NEW_PURCHASE`;
- `AVAILABLE_CONDITIONAL_LIFECYCLE`;
- `EXISTING_ONLY_NO_NEW_PURCHASE`;
- `TEMPORARILY_UNAVAILABLE`;
- `DISCONTINUED`;
- `REGION_RESTRICTED`;
- `CONFLICTING_OFFICIAL_EVIDENCE`;
- `CONFLICTING_VERSION_SCOPE`;
- `UNKNOWN`.

Estados `HOLD`, `FAIL`, `UNKNOWN` ou `CONFLICT` não poderão ser apresentados como `BUYABLE_NOW`.

O contrato mínimo do gate deverá exigir identidade consistente, disponibilidade contextualizada, evidência suficiente, freshness válido, conflitos explícitos, readback confirmado e trilha completa **dado → evidência → decisão → exibição**. O Availability Gate só poderá entrar em operação depois que a integração canônica correspondente estiver validada; sua aprovação arquitetural não equivale a ativação em produção.

As respostas de elegibilidade utilizarão: **Eligible**, **Potential Match**, **Not Eligible** e **Insufficient Evidence**.

### 12.29 AGRC Profile Compression e lanes de pesquisa

O **AGRC Profile Compression** é a metodologia permanente para reduzir dívida de perfil ponderada pelo ganho esperado:

`PROFILE_DEPTH_FIRST + EVIDENCE_CONVERSION + HYBRID_STRICT_PROFILE`

Somente campos diretamente sustentados por fonte **Authority-A** poderão ser promovidos. Dados insuficientes permanecerão `GAP` ou `PARTIAL`. A resolução de Primary Registry continuará em uma **Primary Registry Hard Lane** própria e não será misturada artificialmente ao preenchimento de perfil.

Antes de cada Wave, o Orquestrador recalculará a dívida remanescente por viabilidade da fonte, ganho esperado e AGRC realizado por minuto. Uma nova Wave somente seguirá quando o ganho marginal esperado permanecer alto; caso contrário, o trabalho migrará para **Strict Quick Wins** seletivos ou para a **Primary Registry Hard Lane**.

### 12.30 Telemetria e sincronização canônica

Toda execução comparável deverá medir:

- tempo total e tempo por caso;
- chamadas, autoridade e qualidade das fontes;
- unidades nativas de ganho informacional;
- closures, unlocks e blockers removidos;
- reutilização de evidências;
- ganho direto por minuto;
- previsão versus resultado realizado.

Execuções não medidas não serão comparadas como se possuíssem telemetria equivalente.

O contrato de integração seguirá:

**Base Oficial → Orchestrator → Prop Web canônico → PAER/Execution Trace → Readback → Validação → Run Close → Relatório final**

Para artefatos canônicos:

**Reconstruir → Publicar → Ler novamente o mesmo arquivo → Validar snapshot → Finalizar métricas → Encerrar execução**

A sincronização somente será concluída após readback e validação de 100% do artefato canônico. O **PAER — Primary Authentic Evidence Register** e o **Io Execution Trace Log** preservarão fontes, evidências primárias, decisões, mutações, estados, exceções, validações e encerramento.

Aplica-se permanentemente o **No False Synced Guard**: nenhum painel, relatório ou registro poderá declarar `SYNCED`, `VALIDATED` ou equivalente quando a Base Oficial, o artefato publicado e o readback divergirem. Durante qualquer reconciliação, o estado deverá permanecer `PENDING_RECONCILIATION`, `PENDING_SYNC` ou outra condição explícita de pendência até a validação final.

### 12.31 WFS, CDM e EVL

Os indicadores especializados permanecerão independentes:

- **WFS — AIO Withdrawal Freedom Score:** liberdade prática de saque, frequência, limites, buffers, consistency rules, payout mínimo e restrições;
- **CDM — Confidence Deterioration Monitor:** mudança da confiança em `Stable → Watch → Deteriorating → Confidence Event`, acompanhada de Coverage Confidence;
- **EVL — Enforcement Verifiability Level:** grau em que enforcement ou payout denial pode ser verificado por regras determinísticas, evidência observável ou mecanismos black-box/discricionários.

O WFS deverá ser interpretado com **Time-to-First-Cash**, **Expected Value**, **Survival Probability** e custo da conta. O CDM não mede qualidade absoluta; mede deterioração ao longo do tempo. O EVL não decide sozinho se houve violação; informa a auditabilidade da conclusão.

O `Incident_Log` deverá preservar `EVL Level`, `Required Evidence`, `Adjudication State`, `Firm Assertion`, `Independent Reconstruction`, `False-Positive Risk` e `Final Enforcement Confidence`.

A taxonomia de exposição a ações distinguirá `STOCK_NATIVE`, `MULTI_ASSET_STOCK_CONFIRMED` e `EQUITY_ADJACENT_NOT_STOCK_CONFIRMED`.

### 12.32 Arquitetura de respostas rápidas e Jarvis

Para reduzir latência sem sacrificar qualidade, o protótipo deverá incorporar:

- `Answer_Index`;
- `Materialized_Rankings`;
- `Query_Router`;
- `Answer_Cache`;
- `Answer_Latency_Metrics`.

Consultas totalmente respondidas por dados canônicos atuais seguirão **Known-Data Zero-Research**. Alterações materiais na Base Oficial invalidarão caches e rankings afetados. Evidência ausente, vencida ou conflitante continuará exigindo pesquisa ou classificação explícita de insuficiência.

O **Jarvis/Pré-Jarvis** será a camada oficial de continuidade operacional. Ao encerrar uma análise, apresentará a próxima pergunta ou ação recomendada, alinhada ao blocker, ganho informacional e prioridade vigentes. O Jarvis não substituirá o Orquestrador, não alterará o estado canônico e não agendará trabalho por conta própria; ele traduzirá o próximo passo metodológico em comando direto e executável pelo usuário.

### 12.33 Arquitetura operacional Jarvis, Master Orchestrator e Hermes

A arquitetura operacional oficial do AIO Prop Intelligence passa a seguir:

**Usuário → Jarvis → AIO Master Orchestrator → Hermes AIO → Specialist Agent Mesh → Evidence & Quality Gates → Inteligência Canônica → Publishing Gate**

As responsabilidades permanecem separadas:

- **Jarvis:** interface estratégica, síntese, explicação e recomendação do próximo comando;
- **AIO Master Orchestrator:** priorização, decisão, roteamento, profundidade de pesquisa, metodologia e autoridade sobre mudanças estratégicas;
- **Hermes AIO Operations Agent:** execução operacional, continuidade, acompanhamento de tarefas e pendências, handoffs, readback e fechamento;
- **Specialist Agent Mesh:** investigação especializada por domínio, jurisdição, fonte ou função;
- **Evidence & Quality Gates:** bloqueio de promoções, publicações ou recomendações sem evidência suficiente.

O Hermes opera inicialmente em modo **piloto/Assisted** e respeita a regra permanente:

> **Hermes não cria estratégia para justificar a sua própria execução.**

Quando uma tarefa exigir mudança de prioridade, ampliação de escopo, nova autoridade ou decisão estratégica, Hermes deverá escalar ao Master Orchestrator/Jarvis em vez de ampliar o próprio contrato.

### 12.34 Evolução governada do Prop Web

O `aio-prop-web.html` permanece o protótipo canônico da experiência futura do **Customer Plane**, não um banco de dados, CRM, sistema de cobrança ou backend de produção.

A evolução aprovada do Prop Web é incremental e validada por fase:

- **Fase 1:** fundação do painel, pesquisa, comparação e dossiê canônico;
- **Fase 2:** `What Changed Since Last Visit` e **Evidence Drawer por campo**, mostrando apenas mudanças materialmente relevantes para decisão, com provenance completa;
- **Fase 3:** evolução de pesquisa, comparação e dossiês, iniciada somente após reconciliação P0 das fontes e representação integral do universo canônico.

Cada fase deverá preservar snapshot recuperável, alteração controlada, validação estrutural e visual quando aplicável, publicação no mesmo arquivo canônico, readback, reconciliação com a Base Oficial e registro do resultado. A aprovação de uma fase não autoriza alterar simultaneamente todos os módulos subsequentes.

### 12.35 Reconciliação P0 e representação integral

A reconciliação P0 da Fase 3 estabeleceu que nenhuma empresa ou estado operacional poderá desaparecer das métricas por não pertencer ao grupo principal exibido. Buckets principais e overlays diagnósticos devem ser semanticamente distintos e matematicamente reconciliáveis.

No snapshot validado `DATA-20260905-P0-13-RECON-v0105`, o universo canônico de 228 empresas foi reconciliado em quatro buckets mutuamente exclusivos:

| Bucket | Empresas |
|---|---:|
| `STRICT_RESOLVED` | 53 |
| `NEAR_STRICT` | 94 |
| `TWO_BLOCKERS` | 33 |
| `THREE_PLUS_BLOCKERS` | 48 |
| **Total** | **228** |

Os overlays `BLOCKED_NEGATIVE_IDENTITY_EVIDENCE` — 12 empresas — e `RESEARCH_IN_PROGRESS` — 1 empresa — estão explicitamente incluídos em `THREE_PLUS_BLOCKERS` e não são somados novamente. O AGRC validado nesse snapshot é 69,9%, com sincronização Base/Web validada em 100%.

Esses números constituem um **snapshot operacional rastreável**, não metas imutáveis da visão. Atualizações futuras deverão preservar a mesma regra de reconciliação, indicar versão do dataset e impedir dupla contagem, omissão silenciosa ou falsa sincronização.

### 12.36 SaaS Control Plane e separação de ambientes

O AIO Prop Intelligence adota a separação estrutural:

> **Customer Plane ≠ Control Plane ≠ Intelligence Operations Plane**

- **Customer Plane:** entrega pesquisa, comparação, dossiês, rankings, Evidence Center publicável, Decision Readiness, Availability Gate, alertas, workspaces e demais experiências autorizadas ao cliente;
- **Control Plane:** administra organizações, usuários, planos, assinaturas, entitlements, billing, suporte, analytics, feature flags, publicação, incidentes, auditoria e saúde do sistema;
- **Intelligence Operations Plane:** pesquisa, valida, reconcilia, mede, aprende e prepara inteligência para publicação por meio de Jarvis, Orchestrator, Hermes, agentes especializados e gates.

O cliente acessará somente **published views** por API/BFF. Nunca acessará diretamente a Base Oficial, filas internas, evidência não aprovada, prompts operacionais, logs privados, tokens, tentativas de pesquisa ou dados administrativos.

O modelo de identidade e autorização seguirá **Organization/Tenant → Users → Memberships → Roles → Permissions → Entitlements**, com least privilege, autorização server-side, isolamento por tenant, audit trail append-only e, para ações materiais, autenticação reforçada ou dupla aprovação conforme a política.

O entitlement será a fonte de decisão de acesso a recursos. Search, cache e analytics não serão fontes de verdade transacional. Eventos de cobrança somente alterarão assinatura e acesso após validação, idempotência, reconciliação e registro de auditoria.

### 12.37 Transição para backend canônico e estado D1–D3

> **Baseline histórico controlado:** o estado D1–D3 abaixo preserva a trilha de Development que antecedeu o refresh corrente. Para decisão atual de promoção, prevalecem a seção 12.38 e o Current-State Refresh de 07/09/2026.

A Google Sheet oficial continua como base operacional viva do protótipo de Intelligence Operations, enquanto o Prop Web permanece a referência de experiência do Customer Plane. Nenhum deles será promovido diretamente a backend transacional de produção.

A migração seguirá gates progressivos:

**M0 — espelho read-only → M1 — validação dual-read → M2 — ingestão controlada → M3 — backend como source of truth de produção → M4 — Sheets como interface operacional, quando ainda útil**

No Control Plane Development:

- **D1:** fundação técnica e identidade de Development estabelecidas, com separação entre identidade do provedor e autorização AIO;
- **D2:** RBAC, isolamento por tenant e audit writer validados;
- **D3:** camada de dados e autorização para customers, organizations, subscriptions e entitlements validada, incluindo 8/8 testes de isolamento aprovados e bloqueio de `UPDATE`/`DELETE` no audit append-only;
- **D3 global:** permanece `D3_PARTIAL_PASS`, pois o build/deploy compartilhado, o Preview D3 e o smoke test final ainda dependem de uma rota CI/CD canônica disponível e validada;
- **Produção, Stripe Live e D4:** permanecem não iniciados.

Nenhum `D3_PASS` poderá ser emitido apenas porque o código ou a camada de dados existem. O gate exige source canônico, pipeline executado, build e testes aprovados, Preview `READY`, validação das APIs e do Customer 360, readback e ausência de promoção para produção não autorizada.

### 12.38 Governance Promotion Blocker Closure — Wave A

Em 07/09/2026, a trilha de promoção do AIO Prop Intelligence avançou para fechamento governado de candidatos, **sem autorização de promoção automática para produção**.

Estado corrente registrado no controle operacional:

- `PILOT_GOVERNANCE / LIVE_PRODUCTION_VALIDATED / PROMOTION_HOLD`;
- `PRC_W1_CANDIDATE_PASS`;
- `D10_MATRIX_READBACK`;
- `A3 = NOT_STARTED`;
- `no_synthetic_evidence = true`.

O `PRC_W1_CANDIDATE_PASS` comprova o fechamento do **candidato** da Wave 1, mas **não equivale a Production-real closure**. A promoção continua condicionada a evidência primária e readback para Production SLO/canary real e Canonical Auth UX, ao recálculo explícito da `Promotion Decision` e à ausência de blockers independentes.

`DIS-20 Billing Hardening` e `DIS-19 Decision API Resilience` permanecem gates separados. Cada um exige primary source + readback próprio e não pode ser absorvido por PRC, D10, Jarvis ou outro gate.

Nenhum merge ou promoção para produção é autorizado apenas por esta visão. A3 não inicia nesta wave.

## 13. Área de apostas

A área de apostas deverá controlar plataformas, depósitos, saques, bônus, apostas, odds, mercados, estratégias, resultados, taxas, saldos, exposição, lucro e prejuízo e performance por esporte, campeonato, estratégia e período.

## 14. Criptoativos e múltiplas moedas

A plataforma deverá tratar moedas fiduciárias, criptomoedas, stablecoins, tokens, redes, taxas de rede, conversões, transferências, pagamentos em uma moeda e recebimentos em outra, valor original, valor convertido, taxa de câmbio, data e fonte da cotação.

Uma operação poderá ser paga em BRL, executada em USD e recebida em USDT. O sistema deverá preservar todas as etapas dessa movimentação.

## 15. Gestão patrimonial

A área patrimonial deverá consolidar progressivamente dinheiro disponível, saldos bancários, investimentos, criptoativos, bens, participações, valores a receber, obrigações, dívidas, passivos, patrimônio líquido e patrimônio por país, moeda e instituição.

A ferramenta deverá diferenciar saldo operacional, disponibilidade financeira e patrimônio efetivamente incorporado.

## 16. Relatório Financeiro Universal

O **Relatório Financeiro Universal — RFU** será a camada independente de jurisdição responsável por reunir capital, contas, instituições, operações, movimentações, ganhos, perdas, taxas, saldos, moedas, conversões, valores recebidos e pendentes, patrimônio e documentos relacionados.

O RFU poderá ser utilizado mesmo quando ainda não existir um motor fiscal específico para a jurisdição do usuário.

## 17. Motor Fiscal Multijurisdicional e Matriz Tributária Mestre

O Motor Fiscal interpretará fatos conforme país, residência fiscal, período, categoria de renda, mercado, ativo, moeda, origem, destino e regras aplicáveis.

A Matriz Tributária Mestre organizará jurisdições, regras, vigências, tipos de renda e ativos, obrigações, alíquotas, limites, exceções, documentos, fontes normativas e necessidade de validação profissional.

O controle temporal impedirá que alterações legislativas reescrevam interpretações históricas. A implementação será posterior ao núcleo inicial e não deverá ser apresentada como aconselhamento profissional definitivo sem validação adequada.

## 18. Horizonte regulatório

A `DEC-031` estabelece um radar versionado de jurisdições, normas, fontes, períodos de vigência, eventos afetados e campos que precisam ser preservados.

Essa arquitetura prepara o futuro sem implementar o Motor Fiscal nem ampliar o escopo funcional do MVP.

## 19. Fotografia Fiscal

A Fotografia Fiscal representa a situação do usuário em determinado momento ou período: nacionalidades, residência migratória e fiscal, jurisdições empresariais, fontes de renda, mercados, instituições, contas, moedas, patrimônio, empresas, obrigações, declarações, pendências e documentação disponível.

## 20. Assistente de Inteligência de Performance

O **AIP** analisará os dados e apresentará informações úteis mesmo quando o usuário não souber o que perguntar. Poderá identificar mercados eficientes, estratégias consistentes, fontes recorrentes de prejuízo, concentração, custos, padrões de risco, mudanças de comportamento, inconsistências, documentos ausentes e movimentações sem classificação.

O assistente deverá explicar a base de suas conclusões e não executará decisões financeiras em nome do usuário.

No AIO Prop Intelligence, o Jarvis/Pré-Jarvis complementará essa experiência propondo a próxima pergunta útil após cada análise, sem substituir decisão humana, governança do Orquestrador ou gates de evidência.

## 21. Documentos, evidências e relatórios

A plataforma deverá relacionar comprovantes, extratos, notas, contratos, faturas, relatórios, recibos, payouts e documentos fiscais e empresariais aos fatos financeiros. Cada evidência deverá possuir metadados, origem, data, categoria, vínculos, idioma, confiança, validade e histórico.

O Centro Global de Relatórios deverá evoluir para oferecer relatórios financeiro, operacional, de performance, risco, patrimônio, Prop Firms, apostas, câmbio, fiscal e documental, além de pacotes para especialistas.

## 22. Inteligência, aprendizagem e transformação em produto

O ecossistema adota o **AIO Continuous Multimarket Learning Principle**: aprendizado contínuo orientado à evolução multimercado.

Descobertas deverão percorrer o **AIO Knowledge-to-Product Pipeline**:

**Descoberta → Evidência → Conhecimento → Aplicação → Validação → Metodologia → Conteúdo → Formação → Produto**

Uma descoberta não se transforma automaticamente em funcionalidade, recomendação ou conteúdo oficial. Cada transição exige o nível adequado de evidência, validação e governança.

Permanecem aprovados arquiteturalmente:

- **AIO Multimarket Maturity Model:** Conhecer → Operar → Organizar → Integrar → Analisar → Gerenciar → Evoluir;
- **AIO Contextual Learning Layer:** educação contextual futura integrada ao produto;
- **AIO Market Knowledge Graph:** grafo de conhecimento do ecossistema multimercado;
- **AIO Intelligence Network:** rede de agentes por domínio, jurisdição e função;
- **AIO Portfolio Governance:** governança coordenada das iniciativas e verticais;
- **Intelligence-to-Audience Flywheel:** Inteligência → Confiança → Conteúdo → Distribuição → Audiência → Produto → Retenção → Dados.

As rotinas oficiais diárias e semanais deverão ser executadas sob comando do Orquestrador, registradas no Execution Trace e encerradas somente após readback, validação, Run Close e relatório final. Aprendizado operacional poderá propor ajustes, mas nenhuma proposta alterará automaticamente a fonte canônica ou a metodologia aprovada.

## 23. AIO Academy e Rede AIO de Especialistas

A AIO Academy será uma frente futura de educação sobre organização financeira, controle multimercado, gestão de capital e risco, performance, rastreabilidade e organização fiscal e patrimonial, sem promessas de lucro.

A Rede AIO poderá conectar futuramente usuários a contadores, advogados, consultores tributários, planejadores financeiros e especialistas patrimoniais. A plataforma organiza os dados; o profissional valida, orienta e executa quando necessário.

## 24. Jornada de maturidade do usuário

1. desorganização financeira;
2. registro básico;
3. centralização;
4. compreensão do capital e dos resultados;
5. gestão de risco;
6. consistência operacional;
7. expansão multimercado;
8. organização patrimonial;
9. organização fiscal;
10. atuação internacional estruturada.

Onboarding, interface, alertas, relatórios, AIP, aprendizagem contextual e Academy deverão respeitar o estágio de maturidade do usuário.

## 25. Fases oficiais de implementação

| Fase | Objetivo | Escopo principal |
|---|---|---|
| Fase 1 — PWA | Funcionar | Primeira Ação de Valor, núcleo financeiro, registros essenciais, confiança numérica, quarentena arquitetural, segurança, testes e validação |
| Fase 2 — Web App | Expandir | Relatórios avançados, integrações, importação, conciliação, IA, automações, patrimônio e primeiras camadas fiscais |
| Fase 3 — Website | Apresentar e captar | Presença institucional, conteúdo, SEO, páginas comerciais e aquisição |
| Fase 4 — Plataforma | Formar o ecossistema | Unificação do produto, serviços, IA, relatórios universais, motor fiscal, Academy, especialistas e expansão global |

O AIO Prop Intelligence e as demais verticais especializadas seguirão trilhas próprias e coordenadas de prototipagem e validação, sem desviar a prioridade executiva do núcleo financeiro da Fase 1.

O **AIO Trader / AIO Prop Trade Operation System** seguirá trilha própria, inicialmente privada. Sua arquitetura pode reutilizar serviços compartilhados do ecossistema e consumir AIO Prop Intelligence, mas sua autorização de execução, risco e estado operacional são independentes do MVP financeiro e dos gates informacionais do Prop Intelligence.

## 26. Prioridade executiva atual

A prioridade estratégica do produto principal em 11/09/2026 permanece:

1. definir os indicadores iniciais do MVP — `DEC-P02`;
2. materializar o AIO Golden Dataset;
3. implementar a Primeira Ação de Valor;
4. preparar os gates de confiança, importação e segurança;
5. validar o núcleo financeiro antes de expandir funcionalidades avançadas.

As decisões `DEC-026` a `DEC-031` estão aprovadas e documentadas, mas sua implementação técnica permanece progressiva. Aprovação conceitual, arquitetural ou documental não equivale a implementação concluída.

O AIO Intelligence Orchestrator, O38 Strict Resolution Engine, AIO Portfolio System, Profile Completeness Meter e as rotinas governadas permanecem aprovados dentro de seus contratos. Essa expansão não altera nem infla o MVP financeiro da Fase 1.

Na vertical AIO Prop Intelligence, a prioridade operacional corrente é **Governance Promotion Blocker Closure**, e não expansão funcional automática. O contrato vigente é:

1. preservar `PROMOTION_HOLD` enquanto a Promotion Decision não for recalculada;
2. reconhecer `PRC_W1_CANDIDATE_PASS` e `D10_MATRIX_READBACK` como evidência de fechamento de candidato, não como promoção;
3. concluir Production SLO/canary real e Canonical Auth UX somente com evidência primária + readback;
4. manter `DIS-20 Billing Hardening` e `DIS-19 Decision API Resilience` como gates independentes;
5. executar merge/promoção somente após readback e recálculo explícito da Promotion Decision;
6. manter `A3 = NOT_STARTED` e `no_synthetic_evidence = true` nesta wave.

A integração **Base Oficial → Orchestrator → Prop Web → PAER → readback/validação** permanece o contrato de sincronização operacional. Gates de Availability/Decision Readiness e evidência continuam independentes: nenhuma classificação, score, DIS ou candidato de produção substitui o gate específico aplicável.

Em paralelo, a nova trilha **AIO Trader / AIO Prop Trade Operation System** está em estado arquitetural aprovado/projetado. Ela **não substitui a prioridade do MVP**, não herda automaticamente autorização do AIO Prop Intelligence e não está autorizada como produção. O princípio operacional é `Signal ≠ Order`: um sinal só pode virar ordem após Policy, Risk, Portfolio, Eligibility e Kill Switch.

No Control Plane, `DIS-19` permanece **HOLD / PASS_NOT_EMITTED**: o candidato exact-head está materializado e o Preview permanece READY, porém o E2E autenticado externo continua bloqueado porque a origem exact-head não está na allowlist do Neon Auth. `DIS-20 = NOT_STARTED`, `A3 = NOT_STARTED` e o Control Plane permanece não promovido.

## 27. Governança documental

A documentação oficial abrange a sequência `00–17`. O `AIO-DEC-016` — Documento 16 — Decisões — preserva escolhas, justificativas, impactos, responsáveis, aplicação, substituições e pendências. A `DEC-032 — AIO Native English Standard` integra formalmente esse registro. O Documento 17 funciona como Catálogo Oficial de Componentes, Funções & Inteligência do Ecossistema AIO.

O Documento 16 não substitui o Registro Mestre Documental: o Registro Mestre controla o acervo; o Documento 16 controla as decisões que orientam o produto e a documentação.

Regras:

- cada documento possui código permanente e cabeçalho universal;
- cada documento possui um único superior direto;
- dependências, relacionados e derivados são registrados separadamente;
- o `ADM-REG-001` é a fonte canônica do acervo;
- versões substituídas são preservadas no histórico;
- decisões relevantes devem ser materializadas nos documentos impactados;
- não se declara sincronização integral sem auditoria correspondente;
- aprovação documental não significa implementação técnica;
- nenhuma exclusão permanente ou avanço prematuro decorre apenas desta visão.

## 28. Governança bilíngue e AIO Native English Standard

A documentação PT-BR funciona como fonte de autoridade para preparação e atualização da versão inglesa.

Todo documento criado ou atualizado em português deverá ter paridade em inglês no prazo máximo de 24 horas, preservando código permanente, versão, status, estrutura, significado, decisões, dependências, datas, histórico, autoridade e hierarquia.

Termos estratégicos, técnicos, financeiros, fiscais, patrimoniais e operacionais deverão integrar terminologia bilíngue controlada. A versão inglesa deverá utilizar inglês técnico natural, sem tradução literal que altere o conceito.

Imagens com texto deverão ser efetivamente regeneradas em inglês. Tradução somente de título ou arquivo sem equivalência semântica não caracteriza sincronização completa.

### 28.1 AIO Native English Standard — DEC-032

Todo conteúdo oficial produzido em PT-BR deverá possuir uma versão inglesa semanticamente equivalente, redigida em **International Native English**, com base editorial **EN-US**, como se tivesse sido originalmente escrita em inglês.

A versão inglesa:

- não será uma tradução literal;
- utilizará inglês técnico natural e internacional;
- evitará estruturas artificiais e marcas evidentes de tradução;
- preservará integralmente significado, decisões, escopo, números, prioridades, limitações e hierarquia;
- evitará regionalismos que prejudiquem leitores internacionais;
- manterá consistência com a terminologia oficial do ecossistema AIO;
- não poderá adicionar, retirar ou modificar decisões do documento-fonte.

O padrão deverá ser compreensível e profissional para equipes dos Estados Unidos, Reino Unido, Europa, África, Ásia e demais regiões que utilizem o inglês como idioma comum de trabalho.

### 28.2 Processo obrigatório de produção inglesa

**Fonte PT-BR → Adaptação nativa → Terminologia controlada → Auditoria semântica → Revisão de naturalidade → Publicação EN**

A adaptação poderá reorganizar frases e escolher construções mais naturais, mas não poderá alterar a verdade documental aprovada em português.

### 28.3 Estados de controle

- `EN Translation Complete`;
- `EN Semantic Parity Verified`;
- `Native English Review Pending`;
- `Native English Approved`.

Nenhum documento poderá ser declarado `Native English Approved` sem revisão específica de naturalidade e equivalência. Materiais públicos, comerciais, jurídicos ou fiscais críticos poderão receber futuramente validação humana por profissional nativo especializado.

### 28.4 Regra central

> **Paridade não significa tradução literal. Paridade significa a mesma verdade documental, expressa naturalmente em cada idioma.**

## 29. Regra-mãe e critério de evolução

> **Não avançamos porque a próxima etapa é tecnicamente possível. Avançamos porque a etapa anterior foi construída, testada, documentada e, quando aplicável, validada.**

Fluxo oficial:

**Construir → Testar → Documentar → Validar**

Diretrizes:

- construir menos e com foco;
- testar mais;
- validar antes de expandir;
- desenvolver uma funcionalidade por vez;
- registrar decisões e evidências;
- preservar rastreabilidade;
- controlar o crescimento do escopo;
- separar claramente projeto, aprovação, implementação e validação.

## 30. Síntese oficial

O AIO Money deverá funcionar como uma infraestrutura pessoal e global de inteligência financeira multimercado, capaz de acompanhar o usuário desde o primeiro registro até uma organização financeira, operacional, patrimonial e fiscal estruturada.

A plataforma reunirá simplicidade de uso, confiança numérica, segurança, profundidade analítica, rastreabilidade contínua, aprendizagem governada e expansão progressiva. O **AIO Prop Intelligence** amplia o ecossistema com inteligência especializada para Prop Firms; o **AIO Trader / AIO Prop Trade Operation System** constitui uma trilha separada de execução, inicialmente privada, que poderá consumir essa inteligência sem transformar inteligência em autorização automática de ordem.

A separação estrutural passa a ser explícita:

- **AIO Money:** organização, consolidação e inteligência financeira;
- **AIO Prop Intelligence / Prop Web:** inteligência, evidência, regras, elegibilidade e apoio à decisão;
- **AIO Trade Core:** núcleo operacional reutilizável para sinais, estratégia, política, risco, portfólio, elegibilidade, roteamento, Kill Switch, execução, reconciliação e monitoramento;
- **AIO Trader / AIO Prop Trade Operation System:** produto/trilha de trading que utiliza o Trade Core, com Prop Capital como primeiro contexto operacional e Trader Capital como contexto complementar;
- **Jarvis:** interface conversacional de consulta, explicação, supervisão e governança; não é o decisor final nem requisito do caminho crítico de uma ordem.

**Situação documental:** Visão Detalhada **v1.12 — CURRENT nesta emissão**, com o conteúdo substantivo da v1.11 preservado e delta exclusivamente de reconciliação cross-view em 11/09/2026. A referência superior permanece **Macro v3.4**, a complementar passa a ser **Inventário v1.10** e o controle central permanece **ADM-REG-001 v1.24** até reconciliação posterior. Os gates documentais históricos permanecem preservados como evidência de seus respectivos baselines, mas **não são automaticamente reemitidos para v1.12**. A promoção do Control Plane continua em `PROMOTION_HOLD`; `DIS-19 = HOLD / PASS_NOT_EMITTED`, `DIS-20 = NOT_STARTED`, `A3 = NOT_STARTED` e `no_synthetic_evidence = true`.

## 31. Context Baseline Remediation — v1.10

### 31.1 Papéis e autoridade operacional

- **Jarvis v2.0** — interface estratégica, classificação, síntese e reutilização de inteligência; estado `PILOT / LIVE_VALIDATED`.
- **AIO Master Orchestrator** — autoridade estratégica/metodológica, responsável por priorização, roteamento, método e critérios de encerramento.
- **Hermes AIO** — executor operacional, responsável por continuidade, handoffs, pendências, readback e fechamento; não cria estratégia para justificar a própria execução.
- **Specialist Agent Mesh** — malha de agentes especializados acionada sob autoridade do Orchestrator/Hermes conforme domínio e ganho esperado.

### 31.2 Três planos

1. **Customer Plane:** superfícies orientadas ao usuário.
2. **Control Plane:** governança, configuração, execução interna e observabilidade; `PILOT/STAGING` até prova formal de promoção.
3. **Intelligence Operations Plane:** pesquisa, evidência, Base Oficial, PAER, agentes, métricas, scoring, gates e Decision Intelligence.

### 31.3 Base, runtime e contratos

A **Base Oficial do Protótipo v1** possui **141 abas** no readback da Context Baseline Remediation v2 e atua como base canônica operacional do AIO Prop Intelligence. O **AIO Decision Intelligence — Runtime v1** materializa **25 superfícies** no readback atual, incluindo Product Registry, Rule DNA, Rule Compatibility, Digital Twin, Decision Impact, Risk & Unknowns, Research Autopilot, Evidence Knowledge Graph, Decision API Contract, Scenario & Portfolio, Decision Pro, Outcome Feedback, Confidence Budget, Program Lifecycle, Counterfactual Engine, Decision SLA, Cohort Intelligence e Economics Simulator.

A **Decision Intelligence Suite v1** está `VALIDATED` por `DIS_V1_VALIDATED`: 89 testes, 89 PASS, 0 FAIL. Essa validação é de capacidade e invariantes testados; não torna automaticamente um programa `READY_NOW`, uma resposta `READY_TO_CONSIDER` ou o Control Plane `PRODUCTION`.

### 31.4 Independência dos gates

Evidence/Quality, Strict Resolution, Availability Gate, Decision Readiness, Answer Readiness, GQB e Triple Admission permanecem independentes e cumulativos quando aplicáveis. AGRC, RRBE, EUS, CM-RVS ou DIS isoladamente não autorizam recomendação final.

### 31.5 Baseline e dependências

Baseline: **ADM-ARQ-001 v1.1 → ADM-REG-001 v1.24 → DOC-16 v1.3 / DOC-17 v1.4 → Macro v3.4 → Detalhada v1.10 / Inventário v1.9**.

## 32. Current-State Refresh — 07/09/2026 — sem version-cascade

Esta atualização é um **refresh semântico do estado corrente**, sem cascata de versão e sem promoção de autoridade. O histórico de emissão da v1.10 permanece preservado em `99 — Arquivo & Histórico`.

### 32.1 Autoridade documental corrente

- **RMD:** `ADM-REG-001 v1.24` — autoridade central vigente.
- **DOC-16:** **v1.3 — CANONICAL / APPROVED_CURRENT**; a antiga disputa v1.2 × v1.3 está superada no baseline J3.
- **DOC-17:** **PT-BR v1.4 / Native English v1.4 — PARITY_PASS**.
- **Visões:** **Macro v3.4 / Detalhada v1.10 / Inventário v1.9 — CURRENT**.
- Cadeia de autoridade: **ADM-ARQ-001 → ADM-REG-001 v1.24 → DOC-00 / DOC-16 v1.3 / DOC-17 v1.4 → Macro v3.4 → Detalhada v1.10 / Inventário v1.9 → Base Oficial / Decision Intelligence Runtime / gates e evidências específicas**.

### 32.2 Fechamento documental

Os gates `DOCUMENT_VIEWS_SYNCED_J3`, `CURRENT_VIEWS_CROSS_READBACK_PASS`, `DOCUMENTATION_CORE_CLOSED` e `DOCUMENTATION_CORE_INTEGRITY_PASS` permanecem **PASS / EMITIDO** no âmbito documental. `PLANNED_FUTURE` e `OPEN_BY_NATURE` não são falsamente convertidos em closure.

### 32.3 Estado operacional incorporado

- **Base Oficial do Protótipo v1:** `CANONICAL / CURRENT_OPERATIONAL` — **141 abas** no baseline de autoridade corrente.
- **AIO Decision Intelligence — Runtime v1:** `IMPLEMENTED / OPERATIONAL_RUNTIME` — **25 superfícies**.
- **Capability Reconciliation:** 27 capacidades; **25 `M4_PRODUCTION_CANDIDATE`** e **2 `M1_SAMPLE_GATED`**. `M4_PRODUCTION_CANDIDATE` **não equivale a PRODUCTION**.
- **Jarvis v2.0:** baseline `PILOT / LIVE_VALIDATED`; o controle operacional mais recente preserva a governança composta `PILOT_GOVERNANCE / LIVE_PRODUCTION_VALIDATED / PROMOTION_HOLD`.
- **DIS × Prop Web:** `DIS_V1_VALIDATED` continua vinculado ao fingerprint efetivamente testado. Se o fingerprint canônico divergir, o estado é `VALIDATION_FINGERPRINT_DRIFT` até revalidação; 89/89 PASS não é herdado automaticamente.

### 32.4 Promotion Governance — Wave A

O estado corrente da trilha de promoção é `PRC_W1_CANDIDATE_PASS` + `D10_MATRIX_READBACK`, com `PROMOTION_HOLD`. Esse estado **não é Production-real closure**.

A promoção depende de:

1. Production SLO/canary real comprovado por fonte primária e readback;
2. Canonical Auth UX comprovado por browser E2E/readback aplicável;
3. `DIS-20 Billing Hardening` fechado como gate próprio;
4. `DIS-19 Decision API Resilience` fechado como gate próprio;
5. recálculo explícito da `Promotion Decision`;
6. ausência de evidência sintética (`no_synthetic_evidence = true`).

`A3` permanece `NOT_STARTED` nesta wave. Nenhuma afirmação desta visão autoriza merge ou promoção automática para produção.

## 33. AIO Trade Core, AIO Trader e AIO Prop Trade Operation System

### 33.1 Separação oficial de produto e responsabilidade

O **AIO Prop Trade Operation System**, também tratado na pesquisa/arquitetura como **AIO Automatic Trade**, é um projeto separado do SaaS informativo **AIO Prop Intelligence / Prop Web** e do núcleo financeiro do **AIO Money**. Seu uso inicial é privado. Uma eventual comercialização futura exige gates próprios de produto, segurança, risco, operação, compliance e validação.

A arquitetura aprovada adota o **AIO Trade Core** como núcleo operacional reutilizável e o **AIO Trader** como camada/produto de trading. O Trade Core pode servir diferentes contextos sem duplicar motores críticos.

### 33.2 Escopo inicial e contextos de capital

A primeira especialização operacional é **Forex**, com dois contextos de capital mantidos separados:

1. **Prop Strategy Portfolio / Prop Capital:** challenges, avaliações, fases funded e payout, sempre sujeito às regras externas da empresa, programa, fase e conta;
2. **Own Capital Strategy Portfolio / Trader Capital:** contas próprias, sem as restrições específicas de Prop Firms, mas ainda sujeitas aos limites internos de risco, política e capital do AIO.

A arquitetura deve permitir outros mercados no futuro sem misturar estado, risco, compatibilidade ou performance entre módulos.

### 33.3 Cadeia operacional determinística

A cadeia oficial é:

**Signal → Strategy → Policy Contract → Objective → Risk → Portfolio → Eligibility → Router → Kill Switch → Execution → Reconciliation → Monitoring**

Um sinal representa **intenção**, não ordem. Nenhuma origem — humana, Telegram, TradingView, MT4/MT5, EA, algoritmo, API, social/copy ou estratégia própria — pode bypassar Policy, Risk, Portfolio, Eligibility ou Kill Switch.

Jarvis permanece fora do caminho crítico. Ele pode explicar, consultar, supervisionar e governar; a decisão operacional final deve ser determinística/quantitativa e baseada em regras verificadas, scores, estado da conta e gates.

### 33.4 Modos de execução aprovados

O sistema reconhece cinco modos, escolhidos conforme compatibilidade real de cada empresa, programa, fase e conta:

1. **Native EA/Algo Execution — Execução Nativa por EA/Algoritmo**;
2. **API/Official Automation Execution — Execução por API/Automação Oficial**;
3. **External UI Automation Execution — Execução por Automação Externa de Interface**, somente quando compatível com regras e controles aplicáveis;
4. **Hybrid Execution — Execução Híbrida**, em que a automação prepara e a execução final permanece humana;
5. **Manual Assisted Execution — Execução Manual Assistida**, com decisão/risco/objetivo suportados pelo sistema e execução 100% manual.

A existência técnica de um modo não implica permissão. Quando EA, copy, API ou automação forem proibidos, o sistema deve restringir ou bloquear o modo correspondente em vez de contornar a regra.

### 33.5 Motores e componentes operacionais

A arquitetura aprovada inclui:

- **AIO Signal Hub:** ingestão, normalização e registro de sinais e provedores;
- **AIO Prop Policy Engine:** permissões/restrições por empresa, programa, fase e conta;
- **AIO Kill Switch:** gate fail-closed baseado em Account Status + Policy/Rules Status + Risk Status + Execution Permission;
- **AIO Strategy Intelligence Engine:** avaliação e seleção de estratégias por performance e risco;
- **AIO Portfolio Risk Orchestrator:** risco agregado, correlação, concentração, drawdown e orçamento de risco acima das contas individuais;
- **AIO Strategy Pool:** catálogo central de estratégias independentes da origem técnica de execução;
- **AIO Strategy Quality Score:** qualidade intrínseca com performance, drawdown, expectancy, profit factor, estabilidade, amostra, live vs backtest, tail risk, recovery e consistência;
- **AIO Strategy–Prop Compatibility Score:** encaixe estratégia × empresa × programa × fase × conta;
- **AIO Agile Autonomous Capital Allocation Engine:** decisão dinâmica de onde, quanto e quando alocar ou reter capital, subordinada aos demais gates;
- **Signal/Provider Registry:** trilha de origem, sinal bruto/normalizado, elegibilidade, decisões dos gates, execução/rejeição, modo e resultado observado;
- **Reconciliation & Monitoring:** reconciliação do executado versus pretendido e supervisão contínua de estado, telemetria e incidentes.

### 33.6 Estado operacional, proteção e autonomia

Contas e portfólios possuem estados explícitos **ACTIVE/OPERATING** e **PAUSED/PROTECTED**, com Reason Codes para mudança material de regra, regra stale/não verificada, violação ou limite crítico, incidente, revisão de estratégia, manutenção, Kill Switch, risco de portfólio ou falha de telemetria.

O **Kill Switch** bloqueia novas entradas em estado FAIL/RED. A automação deve reduzir decisões emocionais sem remover limites, governança ou responsabilidade. `FULL_AUTO` ou qualquer automação futura somente pode existir quando o modo for permitido, testado e autorizado; caso contrário prevalece modo híbrido/manual ou bloqueio.

### 33.7 Estado de maturidade desta trilha

Nesta emissão, a arquitetura do AIO Trade Core / AIO Trader / AIO Prop Trade Operation System é **APPROVED / PROJECTED**, com uso privado como direção operacional. Isso **não equivale** a sistema integralmente implementado, validado, production-ready ou comercializado.

Nenhum componente desta seção recebe `PRODUCTION` por documentação. Cada motor exige construção, testes, telemetria, segurança, compatibilidade e readback próprios antes de promoção.

## 34. Automation Compatibility Dataset e fronteira Intelligence → Execution

### 34.1 Dataset de compatibilidade de automação

O **Automation Compatibility Dataset** passa a integrar o AIO Prop Intelligence como dimensão de evidência. Deve registrar, quando suportado por fonte verificável:

- EA, bots, algoritmos e IA;
- copy trading e trade copiers;
- API e automação oficial;
- VPS, IP, device e regras de localização/acesso;
- múltiplas contas e limites de replicação;
- HFT, scalping, news trading, grid, martingale e outras restrições de estratégia;
- diferenças por empresa, programa, fase e tipo de conta;
- requisitos e restrições aplicáveis ao payout.

Cada campo deve preservar proveniência, freshness, estado epistemológico e regra de revalidação. **`UNKNOWN ≠ ALLOWED`** e ausência de proibição não pode ser convertida silenciosamente em permissão.

### 34.2 Automation Payout Safety

Compatibilidade não termina na abertura da ordem. O sistema deve considerar o ciclo completo até payout: regras de execução, consistência, copy/EA, identidade, dispositivos/IP, número de contas, restrições de estratégia, eligibility e qualquer condição material que possa invalidar ganhos ou saque.

### 34.3 Fronteira de autoridade

O **AIO Prop Intelligence** responde: *o que as regras e evidências permitem, restringem ou deixam desconhecido?* O **AIO Trade Core** responde: *dado esse contrato de política e o estado de risco, existe permissão operacional para executar agora?*

A passagem Intelligence → Execution é explícita e versionada. Inteligência nunca vira ordem por inferência; mudanças materiais de regra, evidência stale ou contradição aberta devem reduzir elegibilidade ou acionar proteção.

## 35. DIS-19 External Exact-Head Validation — estado em 11/09/2026

### 35.1 Candidato imutável e Preview

O PR #8 permanece `OPEN / DRAFT / UNMERGED`, com head **`12c5b534a5a15780a8590a24112b840038017110`**. O deployment Vercel exact-head **`dpl_noA9TuWSoUg6Kn1rckc583RaQ3TV`** permanece `READY` e vinculado a esse SHA.

O build/source readback do candidato foi aprovado anteriormente; entretanto o combined status GitHub/Vercel pode apresentar `build-rate-limit` em tentativas posteriores. A existência do deployment exact-head READY é preservada como evidência, mas não substitui os exit gates externos.

### 35.2 Rate-limit policy

A **DIS-19 Public API Rate-Limit Policy v1** está aprovada e implementada no backend compartilhado:

- agregado: **60 requests / 60 seconds** por subject autenticado;
- burst: **12 requests / 10 seconds**;
- máximo: **4 in-flight**;
- excesso: **429 + Retry-After**;
- backend do limiter indisponível antes da admissão: **503 fail-closed**;
- `OPTIONS` excluído da quota;
- sem multiplicação de quota por endpoint.

A persistência compartilhada e os boundaries do banco foram validados em ambiente isolado e Development. Isso prova o backend/policy, mas **não substitui** a validação HTTP autenticada externa do exact-head.

### 35.3 Blocker atual

O primeiro E2E externo autenticado chegou ao Preview, mas falhou antes de exercitar `/v1`: `/api/auth/sign-up/email` retornou **`403 INVALID_ORIGIN`**. A allowlist corrente do Neon Auth possui quatro origens e **não inclui** o hostname exact-head.

Consequências do stop rule:

- `11/11 external /v1 = NOT_RUN` no exact-head autenticado;
- `external rate-limit HTTP E2E = NOT_RUN`;
- `external PRC-W1-OPS-SLO-v1 = NOT_MEASURED`;
- `DIS-19 = HOLD / PASS_NOT_EMITTED`.

Não foi usado spoof de `Origin`, wildcard ou origem de outro SHA para fabricar evidência. A tentativa de adicionar temporariamente a origem exact-head pela ferramenta conectada foi bloqueada antes da mutação; a allowlist permaneceu em quatro entradas.

### 35.4 Gates preservados

`DIS-20 = NOT_STARTED`, `A3 = NOT_STARTED`, PR #8 não foi merged e o Control Plane não foi promovido. O fechamento de DIS-19 continua exigindo real auth, tenant isolation/RLS, provenance, version policy, Availability S0, Strict, `UNKNOWN ≠ negativo`, no-silent-reranking, Passport append-only, limiter externo e SLO no mesmo exact-head.

## 36. Current-State Refresh — 11/09/2026

### 36.1 O que esta v1.11 altera

A v1.11 incorpora quatro deltas substantivos sem reescrever o baseline histórico da v1.10:

1. separação oficial entre **AIO Money**, **AIO Prop Intelligence** e a trilha de execução **AIO Trader / AIO Prop Trade Operation System**;
2. formalização do **AIO Trade Core** e de seus motores de Signal, Strategy, Policy, Risk, Portfolio, Eligibility, Router, Kill Switch, Execution, Reconciliation e Monitoring;
3. incorporação do **Automation Compatibility Dataset** e da regra de fronteira Intelligence → Execution;
4. atualização do estado real de **DIS-19** para `HOLD / PASS_NOT_EMITTED` no exact-head vigente.

### 36.2 O que esta v1.11 não altera

Esta emissão **não**:

- promove AIO Money, AIO Trader, Prop Intelligence, Prop Web ou Control Plane para `PRODUCTION`;
- declara o sistema de trading integralmente implementado ou validado;
- altera a autoridade da Macro v3.4, Inventário v1.9 ou RMD v1.24;
- fecha DIS-19, DIS-20 ou A3;
- autoriza bypass de regras de Prop Firms;
- transforma arquitetura aprovada em evidência de operação real.

### 36.3 Reconciliação documental posterior

Como esta emissão promove a Visão Detalhada de **v1.10 para v1.11**, o RMD v1.24, a Visão Macro v3.4, a Visão de Inventário v1.9 e o derivado `VIS-DET-001` continuam registrando o baseline v1.10 até uma wave posterior de reconciliação. Esse delta deve ser tratado como **`CROSS_VIEW_RECONCILIATION_PENDING`**, e não como falha técnica do produto nem como motivo para version-cascade automático.

A cadeia de autoridade permanece: decisão oficialmente aprovada → arquitetura documental → RMD → documento canônico do tema → visões auxiliares/derivadas. A v1.11 não reemite automaticamente `DOCUMENT_VIEWS_SYNCED_J3` para o novo baseline.


### 36.4 Readback da emissão v1.11

O readback físico pós-write confirmou os quatro artefatos canônicos da Visão Detalhada v1.11 — PT-BR Markdown/HTML e Native English Markdown/HTML — com a nova versão, o delta 33–36 e a separação de estados preservados. O gate interno desta visão é **`PARITY_READBACK_PASS`**.

Esse gate comprova paridade e persistência desta Visão; **não** equivale a `DOCUMENT_VIEWS_SYNCED` do novo baseline. `CROSS_VIEW_RECONCILIATION_PENDING` permanece até RMD, Macro, Inventário e `VIS-DET-001` serem reconciliados e relidos em wave própria.

## 37. Cross-View Reconciliation — v1.12 — 11/09/2026

### 37.1 Gatilho documental

Após a emissão da Visão Detalhada v1.11, a **Visão de Inventário Atualizada — `AIO-VIS-INV-003`** foi promovida de **v1.9 para v1.10** em 11/09/2026, incorporando de forma estruturada o AIO Prop Trade Operation System / AIO Automatic Trade, o Automation Compatibility Dataset, Strategy Pool, Strategy Quality Score, Strategy–Prop Compatibility Score, Prop Policy Engine, Kill Switch, Portfolio Risk Orchestrator, Signal/Provider Registry, cinco modos de execução e o AIO Agile Autonomous Capital Allocation Engine.

A Visão Detalhada v1.11 já continha o conteúdo substantivo correspondente. Portanto, a v1.12 é uma **reconciliação cross-view de referência e baseline**, e não uma nova expansão funcional.

### 37.2 Baseline corrente desta emissão

- **Arquitetura Documental Mestre:** `ADM-ARQ-001 v1.1`;
- **Registro Mestre Documental:** `ADM-REG-001 v1.24` — permanece autoridade central até wave própria de reconciliação;
- **Visão Macro:** `AIO-VIS-MAC-001 v3.4`;
- **Visão Detalhada:** `AIO-VIS-DET-002 v1.12` — CURRENT nesta emissão;
- **Visão de Inventário:** `AIO-VIS-INV-003 v1.10`;
- **Derivado visual:** `VIS-DET-001` permanece auxiliar e não autoritativo até readback de wave específica.

### 37.3 Escopo da mudança

Esta v1.12 altera exclusivamente:

1. a referência complementar da Visão de Inventário de **v1.9 para v1.10**;
2. o baseline corrente da própria Visão Detalhada de **v1.11 para v1.12**;
3. o status de paridade Native English para **v1.12 pendente**, sem reutilizar indevidamente o `PARITY_READBACK_PASS` da v1.11;
4. o estado da reconciliação documental, que passa a reconhecer o Inventário v1.10 como CURRENT nesta visão.

Esta v1.12 **não** altera a arquitetura técnica, os motores do AIO Trade Core, os gates independentes, a política de execução, o estado do Control Plane, o estado de DIS-19/DIS-20/A3, nem autoriza qualquer promoção para Production.

### 37.4 Gates e reconciliação residual

A atualização da referência complementar para Inventário v1.10 **não reemite automaticamente** `DOCUMENT_VIEWS_SYNCED_J3`, `CURRENT_VIEWS_CROSS_READBACK_PASS` ou `CROSS_VIEW_BILINGUAL_SYNCED` para o novo baseline.

Permanece **`CROSS_VIEW_RECONCILIATION_PENDING`** até que, em wave própria e com readback físico:

- `ADM-REG-001` registre a Detalhada v1.12 e o Inventário v1.10 como vigentes;
- a Macro v3.4 seja reconciliada apenas se existir delta real de referência;
- `VIS-DET-001` seja reconciliado como derivado auxiliar;
- o espelho Native English v1.12 seja materializado e relido.

### 37.5 Readback esperado da emissão v1.12

O readback desta emissão deve comprovar, no mínimo:

- PT-BR Markdown e HTML com versão **1.12**;
- referência complementar **Inventário v1.10**;
- preservação do conteúdo substantivo e dos estados técnicos da v1.11;
- `DIS-19 = HOLD / PASS_NOT_EMITTED`;
- `DIS-20 = NOT_STARTED`;
- `A3 = NOT_STARTED`;
- `Control Plane = NOT PROMOTED`;
- `no_synthetic_evidence = true`;
- paridade EN v1.12 marcada como pendente até evidência física própria.


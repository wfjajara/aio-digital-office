# CONTROLE DO DOCUMENTO

- Projeto: AIO Money
- Código permanente: DOC-16 / AIO-DEC-016
- Documento: 16 — Documento de Decisões — AIO Money
- Status documental: Aprovado e vigente conforme autoridade aplicável no ADM-REG-001
- Autoridade: ADM-ARQ-001 → ADM-REG-001 v1.24 → documento específico
- Formato desta representação: Markdown
- Formato documental padrão do acervo: Markdown; HTML/PDF são representações derivadas quando necessários.
- Migração de governança: INC-024 — 07/09/2026; conteúdo substantivo preservado.

# 16 --- Documento de Decisões --- AIO Money

## Controle do documento

  -----------------------------------------------------------------------
  Campo                               Definição
  ----------------------------------- -----------------------------------
  **Código**                          `AIO-DEC-016`

  **Documento**                       16 --- Documento de Decisões

  **Tipo**                            Registro histórico de decisões
                                      aprovadas

  **Jurisdição**                      Global

  **Versão**                          1.3

  **Data-base**                       27 de agosto de 2026

  **Última revisão documental**       30 de agosto de 2026

  **Status conceitual**               Aprovado e vigente

  **Status de implementação**         Aplicação imediata e contínua

  **Abrangência**                     Todo o ecossistema AIO Money

  **Aplicação imediata**              Registro de decisões já tomadas na
                                      documentação 00 a 16

  **Aplicação futura**                Registro contínuo de novas decisões

  **Dependências**                    Documentos 00 a 15 e decisões
                                      aprovadas

  **Documento superior**              00 --- Índice Mestre

  **Responsável conceitual**          Projeto AIO Money

  **Autoridade de aprovação**         Criador do AIO Money

  **Fonte canônica**                  `16-decisoes.md`

  **Regra de proteção**               Decisões futuras exigem registro e
                                      aprovação explícita
  -----------------------------------------------------------------------

### Histórico de versões

**Versão 1.3 — 30/08/2026:** consolidação das decisões DEC-032 a DEC-047 sobre AIO Intelligence MVP, evolução de produto, AIO Academy, aprendizagem multimercado, monetização, governança, FinOps, Quality Gates e arquitetura internacional.

**Versão 1.2 — 29/08/2026:** aprovação das decisões DEC-026 a DEC-031; resolução da DEC-P01; definição de Golden Dataset, quarentena de importação, confiança numérica, baseline de segurança e radar regulatório.

  -----------------------------------------------------------------------
  Versão            Data              Alteração         Status
  ----------------- ----------------- ----------------- -----------------
  1.0               27/08/2026        Criação do        Substituída
                                      Documento de      
                                      Decisões com      
                                      registro inicial  

  1.1               27/08/2026        Atualização:      Vigente
                                      conclusão da      
                                      análise           
                                      documental        
                                      00--16, inclusão  
                                      de novas decisões 
                                      de governança e   
                                      atualização das   
                                      pendências,       
                                      mantendo a        
                                      Primeira Ação de  
                                      Valor como        
                                      decisão pendente  
  -----------------------------------------------------------------------

------------------------------------------------------------------------

## 1. Finalidade

O **Documento de Decisões** preserva o histórico oficial das escolhas
que definem o AIO Money.

Sua função é:

-   registrar decisões aprovadas;
-   documentar justificativas, alternativas e impactos;
-   preservar a rastreabilidade de mudanças estratégicas;
-   permitir consulta sobre por que algo foi decidido;
-   orientar decisões futuras com base no histórico;
-   impedir que escolhas sejam esquecidas ou reinterpretadas.

------------------------------------------------------------------------

## 2. Regras de registro

Toda decisão registrada deverá conter:

  Campo                       Obrigatório
  --------------------------- ------------------
  Identificador único         Sim
  Data                        Sim
  Categoria                   Sim
  Decisão                     Sim
  Justificativa               Sim
  Alternativas consideradas   Quando aplicável
  Impacto                     Sim
  Status                      Sim
  Documentos relacionados     Quando aplicável

### 2.1 Status de uma decisão

  Status        Significado
  ------------- -----------------------------------
  Proposta      Aguardando análise
  Aprovada      Decisão oficial vigente
  Substituída   Substituída por decisão posterior
  Revogada      Cancelada, sem substituta direta
  Em revisão    Sendo reavaliada

------------------------------------------------------------------------

## 3. Resumo executivo do estado atual

**Data:** 27 de agosto de 2026

  -----------------------------------------------------------------------
  Aspecto                             Situação
  ----------------------------------- -----------------------------------
  Documentação analisada              17 documentos (00 a 16)

  Documentos aprovados e vigentes     17

  Decisões registradas                31

  Decisões pendentes                  5

  Próxima ação recomendada            Definição operacional da Primeira
                                      Ação de Valor

  Próximo marco                       Construção da Fase 1 --- PWA
  -----------------------------------------------------------------------

------------------------------------------------------------------------

## 4. Decisões de Produto e Escopo

### DEC-001 --- Definição estratégica do AIO Money

  -----------------------------------------------------------------------
  Campo                               Registro
  ----------------------------------- -----------------------------------
  **Data**                            22/08/2026

  **Categoria**                       Produto

  **Decisão**                         O AIO Money é uma plataforma global
                                      de inteligência financeira
                                      multimercado que consolida capital,
                                      operações, performance e
                                      patrimônio, transforma dados em
                                      insights e mantém rastreabilidade
                                      suficiente para apoiar a
                                      organização fiscal do usuário de
                                      acordo com sua jurisdição.

  **Justificativa**                   Estabelecer a identidade central do
                                      produto e diferenciá-lo de um
                                      simples dashboard.

  **Alternativas**                    Versões mais restritivas
                                      ("ferramenta de trading") ou mais
                                      amplas ("plataforma financeira
                                      completa") foram consideradas e
                                      rejeitadas.

  **Impacto**                         Orienta todos os demais documentos,
                                      o posicionamento e a arquitetura do
                                      ecossistema.

  **Status**                          Aprovada

  **Documentos**                      03 --- Product Contract; 12 ---
                                      Definições Oficiais
  -----------------------------------------------------------------------

------------------------------------------------------------------------

### DEC-002 --- Fase 1: MVP como PWA funcional

  -----------------------------------------------------------------------
  Campo                               Registro
  ----------------------------------- -----------------------------------
  **Data**                            24/08/2026

  **Categoria**                       Produto

  **Decisão**                         O MVP da Fase 1 será uma
                                      Progressive Web App (PWA)
                                      funcional, orientada à validação do
                                      núcleo de valor, com cadastro,
                                      login, registro manual de
                                      operações, métricas essenciais
                                      (P&L, ROI, Taxa de Acerto) e painel
                                      consolidado.

  **Justificativa**                   Construir o menor produto capaz de
                                      testar a hipótese central com
                                      usuários reais. A PWA permite
                                      instalação sem lojas de
                                      aplicativos, reduzindo barreiras de
                                      entrada.

  **Alternativas**                    App nativo (exigiria mais
                                      investimento), website apenas (não
                                      seria instalável) e versão
                                      desktop-only (não atenderia
                                      mobilidade) foram consideradas.

  **Impacto**                         Define o escopo mínimo da Fase 1,
                                      os custos, o cronograma e as
                                      prioridades de desenvolvimento.

  **Status**                          Aprovada

  **Documentos**                      01 --- Hipótese; 04 --- Roadmap; 05
                                      --- Checklist do MVP
  -----------------------------------------------------------------------

------------------------------------------------------------------------

### DEC-003 --- Sete mercados oficiais

  -----------------------------------------------------------------------
  Campo                               Registro
  ----------------------------------- -----------------------------------
  **Data**                            22/08/2026

  **Categoria**                       Produto

  **Decisão**                         Os mercados oficiais do AIO Money
                                      são: Crypto, Forex, Futures,
                                      Options, Betting, Stocks e ETF.

  **Justificativa**                   Cobertura multimercado suficiente
                                      para validar a proposta de
                                      consolidação, sem excesso de
                                      verticalização na Fase 1.

  **Alternativas**                    Mais mercados (ex: commodities) ou
                                      menos mercados (apenas 3) foram
                                      considerados; 7 foi considerado o
                                      equilíbrio ideal.

  **Impacto**                         Orienta a arquitetura de dados, os
                                      formulários e a experiência do
                                      usuário.

  **Status**                          Aprovada

  **Documentos**                      01 --- Hipótese; 03 --- Product
                                      Contract; 12 --- Definições
                                      Oficiais
  -----------------------------------------------------------------------

------------------------------------------------------------------------

### DEC-004 --- Regra-Mãe do Projeto

  -----------------------------------------------------------------------
  Campo                               Registro
  ----------------------------------- -----------------------------------
  **Data**                            22/08/2026

  **Categoria**                       Produto e Governança

  **Decisão**                         "Não avançamos porque a próxima
                                      etapa é tecnicamente possível.
                                      Avançamos porque a etapa anterior
                                      foi construída, testada,
                                      documentada e, quando aplicável,
                                      validada."

  **Justificativa**                   Evitar expansão prematura,
                                      construção desordenada e confusão
                                      entre capacidade técnica e valor
                                      validado.

  **Alternativas**                    Não formalizar a regra (risco de
                                      avanço descontrolado) foi
                                      rejeitado.

  **Impacto**                         Orienta todas as decisões de
                                      escopo, construção e validação.

  **Status**                          Aprovada

  **Documentos**                      00 --- Índice Mestre; 03 ---
                                      Product Contract; 04 --- Roadmap;
                                      05 --- Checklist; 07 --- Prompt
                                      Final; 12 --- Definições Oficiais
  -----------------------------------------------------------------------

------------------------------------------------------------------------

### DEC-005 --- Posicionamento: ferramenta de controle, não de lucro

  -----------------------------------------------------------------------
  Campo                               Registro
  ----------------------------------- -----------------------------------
  **Data**                            22/08/2026

  **Categoria**                       Produto e Comunicação

  **Decisão**                         O AIO Money será apresentado como
                                      ferramenta de controle, gestão,
                                      análise, rastreabilidade e
                                      organização --- nunca como
                                      ferramenta para ganhar dinheiro
                                      fácil.

  **Justificativa**                   O posicionamento deve ser ético,
                                      responsável e compatível com os
                                      riscos dos mercados financeiros.

  **Alternativas**                    Posicionamento como "plataforma de
                                      trading inteligente" foi rejeitado
                                      por sugerir promessa de resultado.

  **Impacto**                         Orienta marketing, comunicação,
                                      interface, conteúdos e parcerias.

  **Status**                          Aprovada

  **Documentos**                      01 --- Hipótese; 03 --- Product
                                      Contract; 07 --- Prompt Final; 12
                                      --- Definições Oficiais
  -----------------------------------------------------------------------

------------------------------------------------------------------------

### DEC-006 --- Documentação completa da Fase 1 (00 a 16) está alinhada e aprovada

  -----------------------------------------------------------------------
  Campo                               Registro
  ----------------------------------- -----------------------------------
  **Data**                            27/08/2026

  **Categoria**                       Produto e Governança

  **Decisão**                         Os documentos 00 a 16 foram
                                      analisados, alinhados e estão
                                      aprovados e vigentes. A
                                      documentação fundamental da Fase 1
                                      está completa e consistente.

  **Justificativa**                   Todos os documentos estratégicos,
                                      técnicos, de design, fiscais,
                                      patrimoniais, de negócio e de
                                      governança foram revisados e
                                      confirmados como alinhados entre
                                      si.

  **Alternativas**                    Nenhuma --- o alinhamento foi
                                      confirmado progressivamente.

  **Impacto**                         O projeto está documentalmente
                                      pronto para a próxima etapa:
                                      definição operacional da Primeira
                                      Ação de Valor e início da
                                      construção.

  **Status**                          Aprovada

  **Documentos**                      00 a 16
  -----------------------------------------------------------------------

------------------------------------------------------------------------

## 5. Decisões Técnicas e de Arquitetura

### DEC-007 --- Stack tecnológica: Next.js + React + TypeScript + Tailwind

  -----------------------------------------------------------------------
  Campo                               Registro
  ----------------------------------- -----------------------------------
  **Data**                            24/08/2026

  **Categoria**                       Técnica

  **Decisão**                         Adoção de Next.js com React,
                                      TypeScript e Tailwind CSS para a
                                      aplicação.

  **Justificativa**                   Next.js oferece estrutura completa
                                      (frontend + API), React é
                                      amplamente suportado, TypeScript
                                      previne erros, Tailwind agiliza
                                      estilização.

  **Alternativas**                    Vue.js (menor adoção no
                                      ecossistema), Angular (mais
                                      pesado), Svelte (menos maduro)
                                      foram considerados.

  **Impacto**                         Define a base tecnológica para toda
                                      a aplicação, inclusive futuras
                                      fases.

  **Status**                          Aprovada

  **Documentos**                      10 --- Notas Técnicas do Protótipo
  -----------------------------------------------------------------------

------------------------------------------------------------------------

### DEC-008 --- Banco de dados: Supabase

  -----------------------------------------------------------------------
  Campo                               Registro
  ----------------------------------- -----------------------------------
  **Data**                            24/08/2026

  **Categoria**                       Técnica

  **Decisão**                         Adoção de Supabase como banco de
                                      dados PostgreSQL, com autenticação
                                      integrada e RLS.

  **Justificativa**                   Oferece banco relacional,
                                      autenticação, segurança e
                                      escalabilidade a baixo custo, com
                                      boa integração com Next.js.

  **Alternativas**                    Firebase (menos relacional),
                                      MongoDB (não relacional, menos
                                      adequado para rastreabilidade
                                      financeira), PostgreSQL puro (mais
                                      trabalho de infraestrutura) foram
                                      considerados.

  **Impacto**                         Define a camada de dados, a
                                      segurança e o isolamento por
                                      usuário.

  **Status**                          Aprovada

  **Documentos**                      05 --- Checklist do MVP; 10 ---
                                      Notas Técnicas do Protótipo
  -----------------------------------------------------------------------

------------------------------------------------------------------------

### DEC-009 --- Hospedagem: Vercel

  -----------------------------------------------------------------------
  Campo                               Registro
  ----------------------------------- -----------------------------------
  **Data**                            24/08/2026

  **Categoria**                       Técnica

  **Decisão**                         Adoção de Vercel como plataforma de
                                      hospedagem e deploy.

  **Justificativa**                   Integração nativa com Next.js,
                                      CI/CD simplificado, bom
                                      custo-benefício para o MVP.

  **Alternativas**                    AWS (mais complexo), Netlify (menos
                                      integrado com Next.js), Heroku
                                      (custo maior) foram considerados.

  **Impacto**                         Define o ambiente de publicação e o
                                      fluxo de deploy.

  **Status**                          Aprovada

  **Documentos**                      05 --- Checklist do MVP; 10 ---
                                      Notas Técnicas do Protótipo
  -----------------------------------------------------------------------

------------------------------------------------------------------------

### DEC-010 --- Separação patrimonial Prop: capital nominal não integra patrimônio próprio

  -----------------------------------------------------------------------
  Campo                               Registro
  ----------------------------------- -----------------------------------
  **Data**                            25/08/2026

  **Categoria**                       Dados e Finanças

  **Decisão**                         O capital nominal de challenge ou
                                      conta funded de Prop Firm não
                                      integra o patrimônio próprio do
                                      trader. Devem ser separados:
                                      custos, capital nominal, valores a
                                      receber, payouts efetivamente
                                      recebidos e valores incorporados.

  **Justificativa**                   Evitar patrimônio fictício, dupla
                                      contagem e relatórios incorretos. É
                                      um princípio inegociável do AIO
                                      Money.

  **Alternativas**                    Tratar capital nominal como
                                      patrimônio (rejeitado por distorcer
                                      a realidade financeira).

  **Impacto**                         Orienta modelo de dados, cálculos,
                                      interfaces e relatórios.

  **Status**                          Aprovada

  **Documentos**                      12 --- Definições Oficiais; 13 ---
                                      Caso-Piloto Brasil; 14 --- Visão
                                      Global Fiscal
  -----------------------------------------------------------------------

------------------------------------------------------------------------

### DEC-011 --- Fato Financeiro Universal vs. Interpretação Fiscal

  -----------------------------------------------------------------------
  Campo                               Registro
  ----------------------------------- -----------------------------------
  **Data**                            25/08/2026

  **Categoria**                       Dados e Fiscal

  **Decisão**                         O AIO Money registra o fato
                                      financeiro de forma universal. A
                                      interpretação fiscal é aplicada
                                      separadamente conforme a
                                      jurisdição, período e situação do
                                      usuário. O fato nunca é reescrito
                                      para se adaptar a uma regra
                                      tributária.

  **Justificativa**                   Preservar a integridade do
                                      histórico financeiro e permitir que
                                      diferentes jurisdições sejam
                                      aplicadas sem perda de dados.

  **Alternativas**                    Aplicar a regra fiscal diretamente
                                      sobre o fato (rejeitado por perder
                                      o histórico original).

  **Impacto**                         Orienta a arquitetura de dados,
                                      relatórios e o Motor Fiscal futuro.

  **Status**                          Aprovada

  **Documentos**                      12 --- Definições Oficiais; 13 ---
                                      Caso-Piloto Brasil; 14 --- Visão
                                      Global Fiscal
  -----------------------------------------------------------------------

------------------------------------------------------------------------

### DEC-012 --- Rastreabilidade Contínua

  -----------------------------------------------------------------------
  Campo                               Registro
  ----------------------------------- -----------------------------------
  **Data**                            25/08/2026

  **Categoria**                       Dados e Governança

  **Decisão**                         Todo fato financeiro relevante deve
                                      nascer rastreável, permanecer
                                      historicamente preservado e poder
                                      ser relacionado a documentos,
                                      contas, operações, patrimônio e
                                      tratamento fiscal.

  **Justificativa**                   O sistema deve ser capaz de
                                      explicar como chegou a cada
                                      resultado, sem depender de saldos
                                      ou resumos sem histórico.

  **Alternativas**                    Saldo como fonte única de verdade
                                      (rejeitado por não permitir
                                      auditoria).

  **Impacto**                         Orienta modelo de dados, logs,
                                      histórico de alterações e
                                      auditoria.

  **Status**                          Aprovada

  **Documentos**                      03 --- Product Contract; 12 ---
                                      Definições Oficiais; 14 --- Visão
                                      Global Fiscal
  -----------------------------------------------------------------------

------------------------------------------------------------------------

### DEC-013 --- Preservação monetária multimoeda

  -----------------------------------------------------------------------
  Campo                               Registro
  ----------------------------------- -----------------------------------
  **Data**                            26/08/2026

  **Categoria**                       Dados e Finanças

  **Decisão**                         Todo fato financeiro deve preservar
                                      valor, moeda ou ativo originais.
                                      Conversões são representações
                                      derivadas, vinculadas a taxa,
                                      fonte, data, finalidade e
                                      metodologia, nunca substituindo o
                                      fato original. Moeda fiscal, moeda
                                      de referência, moeda da conta,
                                      moeda do instrumento, moeda de
                                      pagamento, moeda de recebimento e
                                      moeda fiscal são dimensões
                                      independentes.

  **Justificativa**                   Preservar a integridade dos
                                      registros financeiros em um
                                      contexto global com múltiplas
                                      moedas, criptoativos e jurisdições.

  **Alternativas**                    Converter tudo para a moeda-base do
                                      usuário (rejeitado por perder o
                                      fato original).

  **Impacto**                         Orienta modelo de dados,
                                      conversões, relatórios e Motor
                                      Monetário.

  **Status**                          Aprovada

  **Documentos**                      12 --- Definições Oficiais; 13 ---
                                      Caso-Piloto Brasil; 14 --- Visão
                                      Global Fiscal
  -----------------------------------------------------------------------

------------------------------------------------------------------------

## 6. Decisões de Negócio e Monetização

### DEC-014 --- Modelo SaaS com AIO Flex e planos fixos

  -----------------------------------------------------------------------
  Campo                               Registro
  ----------------------------------- -----------------------------------
  **Data**                            26/08/2026

  **Categoria**                       Negócio

  **Decisão**                         O AIO Money será estruturado como
                                      SaaS por assinatura, com duas
                                      modalidades: AIO Flex (cobrança por
                                      escala real de uso, com piso,
                                      faixas e teto) e planos fixos
                                      (previsibilidade e uso ampliado).

  **Justificativa**                   Atender diferentes perfis: usuários
                                      iniciais (entrada acessível) e
                                      usuários avançados
                                      (previsibilidade). A cobrança por
                                      escala evita barreiras de entrada e
                                      alinha valor ao uso real.

  **Alternativas**                    Modelo único de preço fixo
                                      (excluiria usuários iniciais),
                                      modelo exclusivamente por uso
                                      (imprevisível para o usuário),
                                      modelo gratuito com publicidade
                                      (incompatível com posicionamento)
                                      foram considerados.

  **Impacto**                         Define a arquitetura comercial,
                                      precificação e estratégia de
                                      entrada do produto.

  **Status**                          Aprovada

  **Documentos**                      15 --- Modelo de Negócio
  -----------------------------------------------------------------------

------------------------------------------------------------------------

### DEC-015 --- AIO Experiência: 7 dias gratuitos sem cartão

  -----------------------------------------------------------------------
  Campo                               Registro
  ----------------------------------- -----------------------------------
  **Data**                            26/08/2026

  **Categoria**                       Negócio

  **Decisão**                         A entrada comercial inicial será
                                      uma experiência gratuita de 7 dias,
                                      sem exigência de cartão. Ao final,
                                      o usuário escolhe uma modalidade
                                      paga; não há conversão automática.

  **Justificativa**                   O usuário deve compreender o valor
                                      antes de assumir compromisso
                                      financeiro. A ausência de cartão
                                      reduz barreiras e constrói
                                      confiança.

  **Alternativas**                    Período gratuito com cartão (exige
                                      cancelamento, menos confiança),
                                      plano gratuito permanente (impacta
                                      sustentabilidade), sem teste
                                      gratuito (maior barreira de
                                      entrada) foram considerados.

  **Impacto**                         Define a jornada de aquisição e
                                      conversão do produto.

  **Status**                          Aprovada

  **Documentos**                      15 --- Modelo de Negócio
  -----------------------------------------------------------------------

------------------------------------------------------------------------

### DEC-016 --- Proibição de percentual sobre dinheiro do usuário

  -----------------------------------------------------------------------
  Campo                               Registro
  ----------------------------------- -----------------------------------
  **Data**                            26/08/2026

  **Categoria**                       Negócio e Ética

  **Decisão**                         O AIO Flex não será calculado como
                                      percentual sobre movimentação
                                      financeira, resultado líquido,
                                      lucro, patrimônio, saldo, capital
                                      nominal de Prop Firm ou valores a
                                      receber do usuário.

  **Justificativa**                   Manter neutralidade,
                                      previsibilidade e coerência com o
                                      posicionamento do AIO como
                                      ferramenta de controle e gestão,
                                      não como participante dos ganhos
                                      financeiros do usuário.

  **Alternativas**                    Cobrança percentual sobre resultado
                                      ou patrimônio (rejeitado por criar
                                      conflito de interesse e dependência
                                      do sucesso do usuário).

  **Impacto**                         Orienta precificação, comunicação
                                      comercial e confiança do usuário.

  **Status**                          Aprovada

  **Documentos**                      15 --- Modelo de Negócio
  -----------------------------------------------------------------------

------------------------------------------------------------------------

### DEC-017 --- Estratégia de Presença Local Progressiva

  -----------------------------------------------------------------------
  Campo                               Registro
  ----------------------------------- -----------------------------------
  **Data**                            26/08/2026

  **Categoria**                       Negócio e Internacionalização

  **Decisão**                         A internacionalização seguirá:
                                      localizar experiência → validar
                                      mercado → construir presença
                                      comercial → comprovar receita e
                                      retenção → constituir entidade
                                      jurídica local. A identidade do
                                      vendedor, operador, processador e
                                      responsáveis pelos dados deve ser
                                      transparente.

  **Justificativa**                   Expansão responsável, baseada em
                                      evidências, evitando custos e
                                      riscos de estruturas jurídicas sem
                                      validação de mercado.

  **Alternativas**                    Abrir entidade jurídica antes da
                                      validação de mercado (rejeitado por
                                      custo e risco), operar sem
                                      transparência local (rejeitado por
                                      dano à confiança).

  **Impacto**                         Orienta internacionalização,
                                      estruturação jurídica e comunicação
                                      regional.

  **Status**                          Aprovada

  **Documentos**                      15 --- Modelo de Negócio
  -----------------------------------------------------------------------

------------------------------------------------------------------------

### DEC-018 --- Catálogo Mestre de Receitas

  -----------------------------------------------------------------------
  Campo                               Registro
  ----------------------------------- -----------------------------------
  **Data**                            26/08/2026

  **Categoria**                       Negócio

  **Decisão**                         O AIO Money criará um Catálogo
                                      Mestre de Receitas para acompanhar
                                      cada fonte de receita com código,
                                      unidade responsável, público,
                                      proposta de valor, forma de
                                      cobrança, recorrência, fase
                                      prevista, custos, riscos,
                                      autoridade de aprovação, métricas,
                                      critério de suspensão/encerramento
                                      e status oficial.

  **Justificativa**                   Manter rastreabilidade e governança
                                      sobre a evolução da monetização,
                                      evitando crescimento desordenado de
                                      fontes de receita.

  **Alternativas**                    Não catalogar receitas (risco de
                                      perda de visibilidade) foi
                                      rejeitado.

  **Impacto**                         Orienta gestão financeira e
                                      comercial do ecossistema.

  **Status**                          Aprovada

  **Documentos**                      15 --- Modelo de Negócio
  -----------------------------------------------------------------------

------------------------------------------------------------------------

## 7. Decisões de Design e Experiência

### DEC-019 --- Iron Mountain Concept

  -----------------------------------------------------------------------
  Campo                               Registro
  ----------------------------------- -----------------------------------
  **Data**                            25/08/2026

  **Categoria**                       Design

  **Decisão**                         O conceito visual oficial é o Iron
                                      Mountain Concept --- Versão 1:
                                      força, estrutura, resistência,
                                      segurança, visão ampla, progresso,
                                      estabilidade, sofisticação. Fundo
                                      escuro, pontos de luz e camadas
                                      organizadas.

  **Justificativa**                   Transmitir inteligência, precisão,
                                      confiança e controle --- valores
                                      centrais do AIO Money.

  **Alternativas**                    Conceitos mais claros (menos
                                      sofisticados), mais coloridos
                                      (menos profissionais) foram
                                      considerados.

  **Impacto**                         Orienta paleta de cores,
                                      tipografia, atmosfera e identidade
                                      visual.

  **Status**                          Aprovada

  **Documentos**                      11 --- Referências de Design
  -----------------------------------------------------------------------

------------------------------------------------------------------------

### DEC-020 --- Complexidade Invisível

  -----------------------------------------------------------------------
  Campo                               Registro
  ----------------------------------- -----------------------------------
  **Data**                            25/08/2026

  **Categoria**                       Design e Experiência

  **Decisão**                         A complexidade técnica, financeira,
                                      fiscal e de relatórios deve
                                      permanecer nos bastidores. A
                                      experiência do usuário deve ser
                                      simples, progressiva e
                                      compreensível.

  **Justificativa**                   O usuário não precisa conhecer a
                                      arquitetura para usar o produto. A
                                      complexidade é organizada, não
                                      omitida.

  **Alternativas**                    Expor a complexidade ao usuário
                                      (rejeitado por criar barreira de
                                      uso).

  **Impacto**                         Orienta a interface, a navegação, a
                                      linguagem e o onboarding.

  **Status**                          Aprovada

  **Documentos**                      03 --- Product Contract; 11 ---
                                      Referências de Design; 12 ---
                                      Definições Oficiais
  -----------------------------------------------------------------------

------------------------------------------------------------------------

### DEC-021 --- Hierarquia de compreensão: Visão → Explicação → Evidência → Ação

  -----------------------------------------------------------------------
  Campo                               Registro
  ----------------------------------- -----------------------------------
  **Data**                            25/08/2026

  **Categoria**                       Design e Experiência

  **Decisão**                         A experiência do usuário conduzirá
                                      por quatro níveis: Visão Geral (o
                                      que está acontecendo?), Explicação
                                      (por que aconteceu?), Evidência
                                      (quais dados comprovam?), Ação (o
                                      que posso fazer?).

  **Justificativa**                   Proteger a simplicidade sem
                                      eliminar profundidade e
                                      rastreabilidade.

  **Alternativas**                    Interface plana com toda a
                                      informação visível (sobrecarga) foi
                                      rejeitada.

  **Impacto**                         Orienta organização de informações,
                                      detalhamento progressivo e
                                      navegação.

  **Status**                          Aprovada

  **Documentos**                      11 --- Referências de Design; 10
                                      --- Notas Técnicas do Protótipo
  -----------------------------------------------------------------------

------------------------------------------------------------------------

## 8. Decisões de Governança e Processo

### DEC-022 --- Hierarquia das fontes de verdade

  -----------------------------------------------------------------------
  Campo                               Registro
  ----------------------------------- -----------------------------------
  **Data**                            24/08/2026

  **Categoria**                       Governança

  **Decisão**                         Quando houver conflito, a ordem de
                                      autoridade é: 1) instrução do
                                      fundador; 2) decisões formalmente
                                      aprovadas; 3) Product Contract; 4)
                                      checklist da fase; 5) roadmap e
                                      critérios; 6) documentação técnica;
                                      7) código; 8) suposições da IA.

  **Justificativa**                   Evitar que o código ou suposições
                                      técnicas substituam decisões de
                                      produto.

  **Alternativas**                    Código como autoridade principal
                                      (rejeitado por colocar a tecnologia
                                      acima do produto).

  **Impacto**                         Orienta resolução de conflitos e
                                      tomada de decisão.

  **Status**                          Aprovada

  **Documentos**                      07 --- Prompt Completo Final
  -----------------------------------------------------------------------

------------------------------------------------------------------------

### DEC-023 --- Níveis de autonomia da IA

  -----------------------------------------------------------------------
  Campo                               Registro
  ----------------------------------- -----------------------------------
  **Data**                            24/08/2026

  **Categoria**                       Governança

  **Decisão**                         Nível 1 --- Autonomia operacional
                                      (ações seguras e já aprovadas).
                                      Nível 2 --- Consulta obrigatória
                                      (escopo, arquitetura, dados,
                                      segurança, prazo, custo). Nível 3
                                      --- Aprovação expressa (exclusão,
                                      migração, produção, serviço pago,
                                      mudança de fase).

  **Justificativa**                   Garantir que a IA apoie, mas não
                                      decida sozinha sobre questões
                                      sensíveis.

  **Alternativas**                    Autonomia total da IA (risco de
                                      decisões não supervisionadas) foi
                                      rejeitada.

  **Impacto**                         Orienta a interação entre fundador
                                      e IA.

  **Status**                          Aprovada

  **Documentos**                      07 --- Prompt Completo Final; 08
                                      --- Guia de Aprendizado
  -----------------------------------------------------------------------

------------------------------------------------------------------------

### DEC-024 --- Formato obrigatório de entrega da IA

  -----------------------------------------------------------------------
  Campo                               Registro
  ----------------------------------- -----------------------------------
  **Data**                            24/08/2026

  **Categoria**                       Governança

  **Decisão**                         Ao concluir um incremento, a IA
                                      deve responder: Resultado
                                      alcançado, Escopo atendido,
                                      Alterações realizadas, Decisões
                                      tomadas, Testes e evidências, Como
                                      o fundador pode testar, Pendências
                                      e riscos, Impacto em prazo e custo,
                                      Próximo passo recomendado.

  **Justificativa**                   Padronizar a comunicação e garantir
                                      que o fundador tenha todas as
                                      informações para aprovar ou
                                      corrigir.

  **Alternativas**                    Respostas livres (risco de omissão
                                      de informações importantes) foi
                                      rejeitado.

  **Impacto**                         Orienta a comunicação entre IA e
                                      fundador.

  **Status**                          Aprovada

  **Documentos**                      07 --- Prompt Completo Final
  -----------------------------------------------------------------------

------------------------------------------------------------------------

### DEC-025 --- Criação do Documento de Decisões (16)

  -----------------------------------------------------------------------
  Campo                               Registro
  ----------------------------------- -----------------------------------
  **Data**                            27/08/2026

  **Categoria**                       Governança

  **Decisão**                         Criação do Documento de Decisões
                                      como código 16, com estrutura
                                      oficial e registro das decisões já
                                      tomadas (DEC-001 a DEC-024), além
                                      do registro de decisões pendentes
                                      (DEC-P01 a DEC-P06).

  **Justificativa**                   O documento estava aprovado
                                      conceitualmente, mas pendente de
                                      materialização conforme a Lista
                                      Mestra. Sua criação formaliza o
                                      histórico de decisões do projeto.

  **Alternativas**                    Não criar o documento (risco de
                                      perda de rastreabilidade) foi
                                      rejeitado.

  **Impacto**                         O AIO Money passa a contar com um
                                      registro histórico formal de todas
                                      as decisões aprovadas.

  **Status**                          Aprovada

  **Documentos**                      00 --- Índice Mestre; Lista Mestra
                                      de Documentos
  -----------------------------------------------------------------------

------------------------------------------------------------------------


## 8.1. Decisões aprovadas na versão 1.2

### DEC-026 — Contrato da Primeira Ação de Valor

| Campo | Registro |
|---|---|
| **Data** | 29/08/2026 |
| **Categoria** | Produto, Validação e Experiência |
| **Decisão** | A Primeira Ação de Valor do MVP fica definida como o fluxo em que, em até cinco minutos, o usuário cadastra o capital inicial, registra uma operação e visualiza saldo, resultado líquido, custos e ROI por mercado e no consolidado. |
| **Critérios de conclusão** | Cálculo automático; taxas e custos separados; moeda original preservada; resultado compreensível; execução sem planilha externa. |
| **Justificativa** | Converter a visão do produto em um resultado operacional, observável e testável. |
| **Impacto** | Resolve a DEC-P01 e desbloqueia a definição dos indicadores iniciais da DEC-P02. |
| **Status** | Aprovada e vigente |
| **Documentos relacionados** | 01 — Hipótese do Produto; 03 — Product Contract; 04 — Roadmap; 05 — Checklist do MVP |

### DEC-027 — AIO Golden Dataset Multimercado

| Campo | Registro |
|---|---|
| **Data** | 29/08/2026 |
| **Categoria** | Qualidade, Dados e Testes |
| **Decisão** | Criar uma base oficial, versionada e permanente de cenários fictícios com entradas e resultados esperados para os sete mercados, múltiplas moedas, transferências, Prop Firms, taxas, duplicidades, dados incompletos e situações extremas. |
| **Regra mínima** | Manter pelo menos três cenários por mercado, além de cenários transversais multimoeda e patrimoniais. |
| **Justificativa** | Proteger fórmulas, detectar regressões e impedir que uma correção em um mercado produza erro em outro. |
| **Impacto** | Torna-se evidência obrigatória para alterações no núcleo matemático e financeiro. |
| **Status** | Aprovada — aplicação imediata na preparação do MVP |
| **Documentos relacionados** | 05 — Checklist do MVP; 09 — Dicionário Técnico; 10 — Notas Técnicas |

### DEC-028 — Área de Quarentena para Importações

| Campo | Registro |
|---|---|
| **Data** | 29/08/2026 |
| **Categoria** | Arquitetura de Dados e Integrações |
| **Decisão** | Toda importação futura seguirá o fluxo Importar → Pré-visualizar → Mapear → Validar → Detectar duplicidade → Confirmar. Nenhum arquivo ou integração poderá alterar saldos oficiais antes da confirmação. |
| **Justificativa** | Proteger o modelo interno contra formatos externos inconsistentes e preparar CSVs, APIs, corretoras e Open Finance. |
| **Impacto** | Entra na arquitetura do MVP; sua profundidade de interface permanece subordinada ao escopo validado. |
| **Status** | Aprovada — arquitetural para o MVP |
| **Documentos relacionados** | 03 — Product Contract; 05 — Checklist do MVP; 10 — Notas Técnicas |

### DEC-029 — Padrão AIO de Confiança dos Números

| Campo | Registro |
|---|---|
| **Data** | 29/08/2026 |
| **Categoria** | Produto, Dados e Acessibilidade |
| **Decisão** | Indicadores relevantes devem permitir rastrear valor e moeda originais, moeda de apresentação, fórmula, taxas, data e fonte da cotação, última atualização e condição do dado: confirmado, estimado, simulado ou incompleto. |
| **Acessibilidade** | Ganhos e perdas não poderão depender exclusivamente de verde e vermelho; devem utilizar sinais, ícones ou textos equivalentes, adotando WCAG 2.2 AA como meta. |
| **Justificativa** | Aumentar confiança, explicabilidade e acessibilidade sem transferir complexidade desnecessária ao usuário. |
| **Impacto** | Requisito do núcleo visual e matemático da Fase 1. |
| **Status** | Aprovada — aplicação no MVP |
| **Documentos relacionados** | 03 — Product Contract; 05 — Checklist do MVP; 10 — Notas Técnicas; 11 — Referências de Design |

### DEC-030 — Baseline de Segurança Financeira antes do Piloto

| Campo | Registro |
|---|---|
| **Data** | 29/08/2026 |
| **Categoria** | Segurança, Dados e Governança |
| **Decisão** | Antes dos primeiros usuários reais, o MVP deverá comprovar isolamento de dados por usuário, autorização por objeto, proteção de importações, limites de consumo, trilha de alterações sensíveis, proteção de credenciais e teste de tentativa de acesso cruzado entre usuários fictícios. |
| **Justificativa** | O produto manipula dados financeiros sensíveis e não pode validar valor sacrificando isolamento ou integridade. |
| **Impacto** | Cria gate obrigatório antes do piloto real. |
| **Status** | Aprovada — bloqueadora do piloto |
| **Documentos relacionados** | 04 — Roadmap; 05 — Checklist do MVP; 09 — Padrões Técnicos; 10 — Notas Técnicas |

### DEC-031 — Registro de Horizonte Regulatório

| Campo | Registro |
|---|---|
| **Data** | 29/08/2026 |
| **Categoria** | Fiscal, Regulatório e Internacionalização |
| **Decisão** | Criar um radar arquitetural versionado com jurisdição, norma ou padrão, fonte oficial, vigência, eventos afetados, campos que devem ser preservados, impacto futuro, status de análise e necessidade de validação profissional. |
| **Regra de escopo** | O registro não implementa o Motor Fiscal nem amplia o MVP; apenas antecipa requisitos de preservação e evita redesenho futuro. |
| **Justificativa** | Preparar progressivamente o produto para mudanças como o CARF e outras obrigações multijurisdicionais. |
| **Impacto** | Aplicação documental e arquitetural futura, sem execução fiscal na Fase 1. |
| **Status** | Aprovada — arquitetura futura |
| **Documentos relacionados** | 12 — Definições Oficiais; 13 — Caso-Piloto Brasil; 14 — Visão Global Fiscal; 15 — Modelo de Negócio |

## 9. Decisões Pendentes

> **Atualização v1.2:** a DEC-P01 foi resolvida pela DEC-026. Permanecem pendentes DEC-P02 a DEC-P06.

  --------------------------------------------------------------------------------
  ID             Decisão        Contexto           Status         Próxima ação
  -------------- -------------- ------------------ -------------- ----------------
  DEC-P02        Indicadores    Selecionar quais   Pendente       Imediata
                 iniciais do    indicadores entram                
                 MVP            no painel da Fase                 
                                1                                 

  DEC-P03        Metas não      Definir metas de   Pendente       Durante
                 funcionais     desempenho, tempo                 construção
                 numéricas      de resposta,                      
                                disponibilidade,                  
                                etc.                              

  DEC-P04        Inventário     Consolidar o mapa  Pendente       Durante
                 final das      completo de telas                 construção
                 telas          da Fase 1                         

  DEC-P05        Preços         Oficializar        Pendente       Pós-validação
                 definitivos    valores após                      
                                validação de                      
                                mercado                           

  DEC-P06        Política de    Definir regras de  Pendente       Pré-lançamento
                 reembolso      cancelamento e                    
                                reembolso                         
  --------------------------------------------------------------------------------

------------------------------------------------------------------------

## 10. Decisões Substituídas

*(Nenhuma decisão foi revogada. A DEC-P01 foi resolvida pela DEC-026.
A versão documental 1.1 foi substituída pela versão 1.2, preservando o
histórico das decisões anteriormente registradas.)*

------------------------------------------------------------------------

## 11. Histórico de aprovação da versão 1.1

  -----------------------------------------------------------------------
  Campo                               Registro
  ----------------------------------- -----------------------------------
  **Decisão**                         Criação e aprovação do Documento de
                                      Decisões (16) --- versão 1.1

  **Aprovador**                       Fundador do AIO Money

  **Data**                            27 de agosto de 2026

  **Versão**                          1.1

  **Status**                          Aprovado e vigente

  **Impacto**                         O AIO Money passa a contar com um
                                      registro histórico formal de todas
                                      as decisões aprovadas, com a
                                      primeira atualização consolidando a
                                      conclusão da análise documental
                                      00-16
  -----------------------------------------------------------------------

------------------------------------------------------------------------

## 12. Próxima ação recomendada

Com a Primeira Ação de Valor definida pela DEC-026, as próximas ações oficiais são:

1. especificar os indicadores iniciais do MVP — DEC-P02;
2. materializar o AIO Golden Dataset — DEC-027;
3. incorporar os critérios DEC-028 a DEC-030 ao Checklist e às Notas Técnicas sem ampliar o escopo funcional;
4. criar o Registro de Horizonte Regulatório como artefato arquitetural futuro — DEC-031.

## 13. Registro de aprovação da versão 1.2

| Campo | Registro |
|---|---|
| **Decisão** | Aprovação das decisões DEC-026 a DEC-031 e resolução da DEC-P01 |
| **Aprovador** | Fundador do AIO Money |
| **Data** | 29 de agosto de 2026 |
| **Versão** | 1.2 |
| **Status** | Aprovado e vigente |

---

## 14. Atualização consolidada — 30 de agosto de 2026

### DEC-032 — Especificações do AIO Intelligence MVP em 8 blocos
**Status:** Aprovado e vigente.

Fica oficializada a estrutura do AIO Intelligence MVP em oito blocos: Intelligence MVP Specification; Operational Database; Evidence Store / Provenance; Automated Intelligence Pipeline; Agent System; integração com AIO Market Knowledge Graph; AIO Intelligence Control Center; e Observability, Governance & Cost Control. A primeira implementação deve seguir abordagem **Prop-First**.

### DEC-033 — Oito entregáveis preparatórios anteriores ao código pesado
**Status:** Aprovado e vigente.

Ficam oficiais: AIO Intelligence Product Contract; MVP Definition; System Architecture; Data Model; Evidence & Provenance Standard; Agent Specification; Roadmap + MVP Checklist; Cost & Infrastructure Model.

### DEC-034 — Evolução oficial do produto AIO Intelligence
**Status:** Aprovado e vigente.

Linha oficial: **Nível 0 — Laboratório → Nível 1 — AIO Prop Intelligence Executable MVP → Nível 2 — AIO Intelligence Internal Control Center → Nível 3 — API + MCP → Nível 4 — AIO Prop Intelligence Web → Nível 5 — AIO Intelligence Platform.** Princípio associado: **motor primeiro, interface depois**.

### DEC-035 — Arquitetura Societária, Tributária e de IP Internacional do Ecossistema AIO
**Status:** Aprovado como frente futura.

Fica aprovada a frente de estudo e estruturação societária, tributária, contratual e de propriedade intelectual internacional, a ser ativada quando validação comercial justificar, com planejamento lícito e validação profissional nas jurisdições aplicáveis.

### DEC-036 — 9º Motor de Monetização: AIO Academy
**Status:** Aprovado e vigente.

A AIO Academy passa a integrar oficialmente a arquitetura de monetização com cursos, treinamentos, workshops, comunidade, mentorias, formação B2B e futura certificação, sem foco em cursos genéricos de trading ou promessas de lucro.

### DEC-037 — Posicionamento institucional da AIO Academy
**Status:** Aprovado e vigente.

Formulação oficial: **“AIO Academy — formação para evolução financeira, operacional e profissional no ecossistema multimercado.”**

### DEC-038 — AIO Continuous Multimarket Learning Principle
**Status:** Aprovado e vigente.

Princípio oficial: **“Aprendizado contínuo orientado à evolução multimercado.”** A educação deve acompanhar a complexidade real do usuário e não induzir complexidade desnecessária.

### DEC-039 — AIO Multimarket Maturity Model
**Status:** Aprovado conceitualmente; implementação futura.

Progressão-base: **Conhecer → Operar → Organizar → Integrar → Analisar → Gerenciar → Evoluir**, considerando maturidade multidimensional e não apenas classificações genéricas de trader iniciante/intermediário/avançado.

### DEC-040 — AIO Contextual Learning Layer
**Status:** Aprovado conceitualmente; fora do MVP inicial.

Fica aprovada a futura camada de aprendizado contextual integrada ao AIO Money/AIO Academy, oferecendo orientação educacional conforme o contexto real de evolução do usuário, por exemplo ao iniciar operações em um novo mercado.

### DEC-041 — AIO Knowledge-to-Product Pipeline
**Status:** Aprovado e vigente.

Fluxo oficial: **Descoberta → Evidência → Conhecimento → Aplicação → Validação → Metodologia → Conteúdo → Formação → Produto.** Conhecimento ainda imaturo não deve ser convertido prematuramente em curso, formação ou oferta comercial.

### DEC-042 — AIO Intelligence Quality Gate
**Status:** Aprovado e vigente.

A passagem entre níveis do AIO Intelligence depende de critérios objetivos mínimos de qualidade, confiabilidade, estabilidade, evidência e maturidade; “terminar” uma etapa não autoriza automaticamente avançar.

### DEC-043 — AIO Intelligence FinOps
**Status:** Aprovado e vigente.

Custos devem ser medidos desde o MVP por agente, modelo, ferramenta, consultas, chamadas, duração, resultado e qualidade, permitindo conhecer custo por operação, verificação e capacidade de inteligência.

### DEC-044 — Unit Economics por Motor de Monetização
**Status:** Aprovado e vigente.

Cada motor deverá ser avaliado por receita, custo variável, margem, CAC, retenção, escalabilidade, dependência humana, risco e capital necessário.

### DEC-045 — AIO Monetization Readiness Gates
**Status:** Aprovado e vigente.

Estados-base oficiais: **CONCEPT → RESEARCH → VALIDATED → READY → ACTIVE → SCALE.** Um motor identificado no mapa de monetização não é automaticamente considerado pronto para ativação comercial.

### DEC-046 — AIO Revenue Independence Matrix
**Status:** Aprovado e vigente.

Cada fonte de receita deverá registrar formalmente o que pode financiar e o que jamais pode influenciar. Nenhuma receita comercial pode comprar, alterar ou proteger score, evidência, metodologia, classificação de risco ou conclusão editorial.

### DEC-047 — AIO Portfolio Governance
**Status:** Aprovado e vigente.

Fica criada a camada central de governança do portfólio do Ecossistema AIO, com estados-base: **IDEA → RESEARCH → APPROVED CONCEPT → SPECIFIED → BUILDING → VALIDATING → OPERATIONAL → COMMERCIAL → SCALE → SUNSET.** Seu objetivo é separar riqueza conceitual de obrigação de construção imediata e orientar priorização, investimento e encerramento quando necessário.

## 15. Registro de aprovação da versão 1.3

| Campo | Registro |
|---|---|
| **Decisão** | Consolidação das decisões DEC-032 a DEC-047 |
| **Aprovador** | Fundador do AIO Money |
| **Data** | 30 de agosto de 2026 |
| **Versão** | 1.3 |
| **Status** | Aprovado e vigente |

---

**Fim do documento --- 16 --- Documento de Decisões --- AIO Money ---
Versão 1.3**

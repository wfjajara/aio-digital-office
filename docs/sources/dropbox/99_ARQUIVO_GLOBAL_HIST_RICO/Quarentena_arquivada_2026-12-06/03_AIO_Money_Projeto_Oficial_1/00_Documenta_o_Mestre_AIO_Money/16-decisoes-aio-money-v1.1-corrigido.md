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

  **Versão**                          1.1

  **Data-base**                       27 de agosto de 2026

  **Última revisão documental**       27 de agosto de 2026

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

  Decisões registradas                25

  Decisões pendentes                  6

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

## 9. Decisões Pendentes

  --------------------------------------------------------------------------------
  ID             Decisão        Contexto           Status         Próxima ação
  -------------- -------------- ------------------ -------------- ----------------
  DEC-P01        Primeira ação  Definir exatamente Pendente       Próximo
                 de valor       a primeira ação                   incremento
                 operacional    (dados mínimos,                   
                                fluxo, critérios)                 
                                para a Fase 1                     

  DEC-P02        Indicadores    Selecionar quais   Pendente       Após DEC-P01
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

*(Nenhuma decisão foi substituída ou revogada até o momento. A versão
documental 1.0 foi substituída pela versão 1.1, sem substituição das
decisões nela registradas.)*

------------------------------------------------------------------------

## 11. Registro de Aprovação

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

Com o Documento de Decisões criado e a documentação completa (00 a 16)
alinhada e aprovada, a próxima ação é:

**Definir operacionalmente a Primeira Ação de Valor** (DEC-P01) para
desbloquear o início da construção da Fase 1 --- PWA.

------------------------------------------------------------------------

**Fim do documento --- 16 --- Documento de Decisões --- AIO Money ---
Versão 1.1**

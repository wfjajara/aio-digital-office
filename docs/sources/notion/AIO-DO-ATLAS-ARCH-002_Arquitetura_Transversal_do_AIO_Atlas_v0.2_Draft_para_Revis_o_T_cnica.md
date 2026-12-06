# AIO-DO-ATLAS-ARCH-002 — Arquitetura Transversal do AIO Atlas — v0.2 — Draft para Revisão Técnica

**Document ID:** AIO-DO-ATLAS-ARCH-002
**Versão:** 0.2 — DRAFT CONSOLIDADO PARA REVISÃO TÉCNICA E DECISÃO DO CEO
**Data:** 2026-11-09
**Documento anterior:** AIO-DO-ATLAS-ARCH-001 v0.1
**Decisão-mãe:** AIO-DO-ADR-ATLAS-001
**Deliberação complementar:** AIO-DO-ATLAS-CEO-DECISION-001 — D-01 a D-10
**Estado:** PREPARED — DOCUMENTARY ONLY
**Natureza:** especificação funcional e arquitetura lógica de referência
**Implementação / testes / deploy:** não realizados e não autorizados por este documento

# 1. Objetivo e resultado desta versão

Consolidar a arquitetura funcional do **AIO Atlas — Camada Transversal de Inteligência Visual e Navegação**, incorporando as decisões D-01 a D-10 aprovadas pelo CEO e corrigindo as lacunas documentais identificadas na revisão da v0.1.

A v0.2:

- mantém o Atlas como capacidade transversal, fora dos 14 módulos oficiais;
- define o Portal como ponto de entrada e o AIO Digital Office como contexto funcional da experiência;
- reconhece ownership técnico do Hub apenas para serviços de plataforma que venham a ser necessários, sem declarar que esses serviços já existem;
- preserva a autoridade de cada módulo/projeto sobre suas fontes canônicas;
- define o índice de referências do Atlas como responsabilidade funcional do AIO Digital Office;
- estabelece default deny para metadados não classificados como divulgáveis;
- mantém o escopo inicial futuro limitado a navegação somente leitura, links e metadados autorizados;
- determina que o Atlas apenas visualize a fonte oficial do Module Maturity Index (MMI), sem cálculo paralelo;
- estabelece a ordem estratégica Global → Módulo → Projeto;
- exige data, versão e estado de consulta, deixando TTL/expiração para definição técnica por fonte;
- mantém exportação e compartilhamento fora do escopo inicial.
Esta é uma consolidação documental. Não constitui baseline técnica ratificada, especificação de API, esquema físico de dados ou autorização de implementação.

# 2. Autoridade, precedência e fontes

A especificação é subordinada às decisões e fontes seguintes:

1. AIO-DO-ADR-ATLAS-001 — Decisão de Posicionamento do AIO Atlas — 2026-11-09: autoridade primária para a classificação transversal e os três níveis.
1. AIO-DO-ATLAS-ARCH-001 — Arquitetura Transversal do AIO Atlas — v0.1 — Draft para Revisão do CEO: versão anterior preservada, incluindo a revisão documental e seu histórico.
1. ARQ-001 — Arquitetura Consolidada do AIO Digital Office — v1.0: sete níveis institucionais, 14 módulos oficiais e Module Maturity Index.
1. AIO-START-PORTAL-SPEC-001 — AIO Start & Unified Portal Functional Specification v0.1: fronteiras funcionais do Portal, dashboards, Office e Hub Console.
1. AIO-DO-HUB-ADR-002 — Ecosystem Portal, Office and Hub Domain Separation v0.1 — Draft for Technical Review: direção conceitual de separação de domínios, ainda DRAFT para revisão técnica; não é tratada como baseline técnica ratificada.
1. AIO Digital Office — Atlas Visual do Projeto — Escopo e Registro v1.0: escopo aprovado dos dez materiais visuais do AIO Digital Office.
1. Untitled: referência de instância de Atlas de Projeto, preservando a separação entre Atlas documental e menu funcional da aplicação.
Em caso de conflito, decisões explícitas do CEO e fontes canônicas vigentes prevalecem. Esta versão não altera nem ratifica os documentos de origem.

# 3. Definição e classificação institucional

**AIO Atlas** é uma capacidade transversal compartilhada de visualização, descoberta, contextualização e navegação de conhecimento documental e arquitetural.

Classificação:

- **Nível institucional:** componente/capacidade estratégica transversal.
- **Contexto funcional e ownership funcional:** AIO Digital Office.
- **Ponto de entrada:** Ecosystem Portal.
- **Ownership técnico de plataforma:** Hub, restrito aos serviços técnicos que venham a ser formalmente especificados e autorizados.
- **Natureza da experiência:** camada lógica de apresentação e referência.
- **Fonte de autoridade:** documentos e sistemas canônicos dos módulos e projetos.
O Atlas não é:

- um 15º módulo;
- um novo domínio de produto ou quarto plano de controle;
- um aplicativo independente;
- uma fonte oficial concorrente;
- um orquestrador, runtime, workflow engine ou mecanismo de enforcement;
- um substituto para CEO Global Dashboard, Office Dashboard, Hub Console ou Central Project Workspace.
# 4. Enquadramento nos sete níveis institucionais

ARQ-001 §25 define sete níveis conceituais e funcionais: **Ecossistema → Módulos → Componentes estratégicos → Redes → Recursos → Serviços → Processos**.

O Atlas é classificado como **componente estratégico/capacidade transversal** e atravessa os demais níveis como mecanismo de apresentação e navegação. Não cria uma unidade paralela em cada nível nem altera a hierarquia.

A lista oficial dos módulos deve ser mantida na fonte canônica ARQ-001. Para evitar divergência, esta versão registra os identificadores e nomes de referência:

A presença do termo Hub no nome de AIO-M01 não elimina a distinção institucional entre o módulo M01 e a plataforma técnica compartilhada Hub. A reconciliação detalhada dessa fronteira continua sujeita à revisão técnica própria.

# 5. Modelo de domínios e responsabilidades

## 5.1 Ecosystem Portal — entrada e navegação

Responsabilidades:

- apresentar o ponto de entrada do Atlas;
- encaminhar o usuário autenticado à experiência Atlas no contexto do AIO Digital Office;
- respeitar visibilidade e entitlement de navegação;
- não manter catálogo autoritativo de dados de negócio;
- não conceder autorização de acesso às fontes por mera exibição de um link.
O Portal é uma camada de acesso/navegação, não um quarto domínio operacional.

## 5.2 AIO Digital Office — experiência e ownership funcional

Responsabilidades aprovadas:

- ownership funcional institucional do AIO Atlas;
- definir finalidade, experiência, taxonomia de navegação e prioridades funcionais;
- manter o índice de referências do Atlas;
- apresentar as experiências Atlas Global, de Módulo e de Projeto;
- exibir estados, relações e indicadores recebidos de fontes autorizadas, com proveniência;
- preservar a distinção entre Atlas, CEO Global Dashboard, Office Dashboard e Central Project Workspace.
A designação de pessoa ou equipe específica não foi realizada por esta decisão.

## 5.3 Hub — ownership técnico de serviços de plataforma

Responsabilidade institucional aprovada em nível conceitual, limitada aos serviços técnicos que forem necessários e formalmente definidos.

Possíveis serviços candidatos, sujeitos a desenho e autorização:

- aplicação de políticas técnicas e autorização de recursos;
- propagação íntegra de identidade e contexto;
- telemetria e proveniência técnica;
- suporte a contratos técnicos de leitura, se futuramente autorizados;
- controles de isolamento, rastreabilidade e observabilidade.
Esta especificação não afirma que tais serviços estejam implementados, disponíveis ou conectados ao Atlas. O Hub não passa a ser owner funcional dos documentos, decisões ou dados de negócio apresentados.

## 5.4 Módulos e projetos — autoridade das fontes

Cada módulo e projeto:

- mantém sua fonte canônica, conteúdo, classificação, versão e regras de acesso;
- é responsável pela correção e validade de seus registros;
- determina, conforme governança aplicável, quais metadados são divulgáveis;
- não delega ao Atlas autoridade para editar ou substituir sua fonte.
O AIO Digital Office mantém um índice de referências, não uma cópia ou consolidação das fontes.

# 6. Níveis de utilização e prioridade

A prioridade estratégica aprovada é **Atlas Global → Atlas de Módulo → Atlas de Projeto**. A ordem não estabelece cronograma nem autoriza implementação.

## 6.1 Atlas Global — prioridade 1

Finalidade: contextualizar o ecossistema AIO e permitir navegação por arquitetura, módulos, componentes estratégicos, redes, recursos, serviços, processos e projetos autorizados.

Conteúdo candidato:

- mapa institucional dos sete níveis;
- 14 módulos e seus limites;
- componentes estratégicos e capacidades transversais;
- relações e dependências com proveniência;
- decisões, riscos e gates;
- indicadores oficiais, incluindo MMI, quando a fonte estiver autorizada e disponível.
**Não substitui o CEO Global Dashboard.** O dashboard é a superfície executiva de decisão e indicadores; o Atlas é a camada de navegação e contextualização visual. Pode haver links entre eles, sem duplicar ownership ou transformar o Atlas em painel executivo paralelo.

## 6.2 Atlas de Módulo — prioridade 2

Finalidade: explicar e navegar o contexto de um módulo.

Conteúdo candidato:

- missão, capacidades e fronteiras;
- processos, contratos e dependências;
- documentos e decisões;
- evidências e riscos;
- maturidade oficial, se disponível na fonte do MMI.
Não substitui a interface funcional, o dashboard ou a governança do módulo.

## 6.3 Atlas de Projeto — prioridade 3

Finalidade: organizar visualmente referências aos artefatos e ao estado documental de um projeto.

Conteúdo candidato:

- índice de fontes canônicas;
- decisões, requisitos e roadmap;
- evidências, proveniência e rastreabilidade;
- riscos, bloqueios, dependências e prontidão;
- links para documentos e repositórios originais.
O Atlas Visual do AIO Prop Intelligence é uma instância deste nível. Seu menu documental de dez posições permanece separado do menu funcional do Prop Web. O material complementar SMA Traceability Addendum continua aninhado à posição de origem, sem criar uma posição adicional.

# 7. Capacidades funcionais transversais

Exportação e compartilhamento não integram o escopo inicial.

# 8. Modelo lógico de informação — não físico

O modelo é conceitual e não aprova banco, schema, cache ou tecnologia.

Regras:

- Preservar identificadores nativos e URIs das fontes.
- Não criar chave concorrente que substitua a identificação da fonte.
- Não materializar cópia integral de conteúdo por padrão.
- Não armazenar credenciais ou segredos.
- Não expor atributos quando a classificação ou autorização for ausente.
- Dado desconhecido deve permanecer desconhecido.
- Relação inferida deve ser rotulada como proposta; somente relações com evidência adequada podem ser apresentadas como confirmadas.
- Não criar armazenamento persistente, cache, índice técnico automatizado ou sincronização nesta etapa.
# 9. Segurança, identidade, contexto e metadados

Princípios obrigatórios:

1. **Default deny:** ausência ou ambiguidade de classificação, identidade, escopo ou autorização resulta em não exposição.
1. **Autorização por recurso:** autenticação central e visibilidade no Portal não equivalem à autorização no Office, Hub ou sistema de origem.
1. **Contexto íntegro:** decisões de acesso devem considerar usuário/principal, office/tenant, aplicação, projeto, recurso, ação e finalidade, com proteção de integridade.
1. **Acesso direto:** eventual rota, URL ou API deve aplicar autorização equivalente à navegação; ocultar um link não é controle suficiente.
1. **Metadados restritos:** somente metadados explicitamente classificados como divulgáveis podem ser exibidos a quem não possui acesso ao conteúdo original.
1. **Isolamento:** não revelar relações, existência de documentos ou títulos entre offices/projetos quando isso não for autorizado.
1. **Falha fechada:** indisponibilidade do serviço de autorização, contexto incompleto ou resultado indeterminado não concede acesso.
A decisão D-05 é uma política de exposição do Atlas. Ela não substitui a política de acesso da fonte original. A autorização da fonte continua soberana.

A definição de identidade, tenancy, entitlement, token, sessão, ACL, threat model, logs e controles de runtime exige revisão técnica e Security & Risk. Nenhuma tecnologia ou fornecedor foi escolhido.

# 10. MMI — relação com a fonte oficial

ARQ-001 §28 define o Module Maturity Index e sua metodologia aprovada, incluindo sete dimensões ponderadas, critérios verificáveis e faixas de maturidade.

O AIO Atlas:

- pode apresentar a visão global e o drill-down do MMI quando a fonte oficial estiver disponível e autorizada;
- deve preservar o valor, data de avaliação, versão metodológica, cobertura e evidências de origem;
- deve distinguir valor oficial, estimativa, dado ausente e estado não consultado;
- não recalcula, altera pesos, cria scores derivados ou estabelece metodologia paralela;
- não atribui percentuais aos módulos por inferência;
- não declara que o MMI está tecnicamente disponível no runtime do Atlas.
O contrato de leitura, a localização técnica da fonte e a autorização para eventual conexão permanecem pendentes. Nesta etapa, a relação é documental.

# 11. Freshness, atualização e proveniência

A decisão D-09 exige apresentar data, versão e estado de consulta. A política específica de TTL/expiração permanece em aberto e deverá ser definida por fonte, considerando criticidade, frequência de mudança, risco e capacidade da fonte.

Estados mínimos de apresentação:

- **ATUAL NA CONSULTA:** fonte consultada com sucesso no timestamp exibido; não significa garantia de atualidade além daquele instante.
- **DESATUALIZADO:** fonte informa versão/data anterior ao limite aprovado para aquela fonte.
- **NÃO CONSULTADO:** não existe evidência de consulta no contexto apresentado.
- **ACESSO NEGADO:** a fonte ou política não autorizou leitura.
- **INDISPONÍVEL:** fonte ou serviço não respondeu; não presumir conteúdo atual.
- **NÃO VERIFICADO:** a informação foi apresentada sem readback ou confirmação suficiente.
- **CONFLITO DE VERSÃO:** fontes ou referências apresentam versões divergentes que exigem reconciliação.
A v0.2 não fixa valores de TTL, não autoriza cache persistente, polling, sincronização ou leitura automatizada. O timestamp deve identificar a observação; não converter uma observação antiga em status atual.

# 12. Busca, UX e relação com dashboards

## 12.1 Busca e descoberta

A busca deve:

- restringir resultados ao contexto de office/tenant/projeto autorizado;
- aplicar classificação e autorização antes de exibir conteúdo ou metadados;
- não revelar existência, título, relações ou contagem de itens protegidos;
- indicar fonte, data e estado de consulta dos resultados;
- diferenciar resultado oficial, referência, proposta e resultado não verificado.
## 12.2 Separação de superfícies

## 12.3 Acessibilidade e interação

Requisitos documentais:

- navegação por teclado e foco visível;
- hierarquia e rótulos acessíveis;
- contraste suficiente e informação não dependente apenas de cor;
- suporte a dispositivos móveis;
- breadcrumbs e contexto Global → Módulo → Projeto;
- estados claros para vazio, erro, acesso negado, fonte indisponível e conteúdo desatualizado;
- links com destino e origem identificáveis;
- idioma de interface PT-BR, preservando títulos originais quando necessário.
Estes requisitos ainda não foram testados.

# 13. Contratos e fronteiras técnicas futuras

Não há contrato de integração aprovado nesta versão. Caso leitura conectada venha a ser proposta, a especificação futura deverá definir no mínimo:

- produtor, consumidor e owners;
- identidade, contexto e escopo office/tenant/projeto;
- autorização por recurso e classificação de metadados;
- schema e versionamento;
- semântica de leitura e estado;
- idempotência, erros, timeout e retries, quando aplicáveis;
- correlation ID e trilha de auditoria;
- timestamp, versão e proveniência;
- retenção, freshness e expiração;
- readback e evidência de aceite;
- tratamento de revogação de acesso e falha da fonte.
A fronteira Portal → Office é um encaminhamento de experiência e identidade; não deve ser confundida com contratos Office ↔ Hub ou com acesso direto às fontes de projeto.

O conjunto de contratos lógicos citado em documentos do Hub é referência de partida, não prova de integração conectada nem de contrato ratificado para o Atlas.

# 14. Falhas, riscos e comportamento esperado

# 15. Ownership e governança operacional

Não foram nomeadas pessoas ou equipes. Não foi criado RACI detalhado. A responsabilidade técnica por serviços concretos depende de desenho posterior.

# 16. Gates e dependências remanescentes

Dependências:

- ratificação técnica do modelo Portal/Office/Hub;
- definição de identidade, contexto e autorização;
- catálogo e classificação de metadados;
- localização e contrato da fonte oficial do MMI;
- política de freshness por fonte;
- critérios de UX, acessibilidade e QA;
- estimativa de custo e ownership operacional antes de qualquer compromisso.
# 17. Matriz de lacunas residuais

# 18. Questões abertas para revisão técnica e do CEO

1. O desenho de autorização deve ser baseado em entitlement central com decisão local por domínio, ou outra composição compatível com default deny? Não escolher antes da revisão CTO/Security.
1. Quais metadados, por classe e por fonte, podem ser considerados divulgáveis?
1. Qual é a fonte técnica oficial do MMI e quem mantém seu ownership operacional?
1. Qual política de TTL/expiração é apropriada para cada tipo de fonte?
1. O índice do Atlas será mantido manualmente no início ou haverá proposta futura de leitura conectada? A decisão D-06 mantém a fase inicial sem leitura conectada.
1. Quais critérios de acessibilidade e UX serão obrigatórios para aceite?
1. Qual é a estrutura de suporte, continuidade e custo, antes de qualquer implementação?
As perguntas não suspendem as decisões D-01 a D-10; apenas preservam questões técnicas ainda não decididas.

# 19. Critérios de aceite documental da v0.2

- [x] Incorpora D-01 a D-10 com limites explícitos.
- [x] Preserva o posicionamento transversal e os 14 módulos.
- [x] Explicita os sete níveis institucionais.
- [x] Distingue Portal, Office, Hub e projetos.
- [x] Define ownership funcional, técnico conceitual e autoridade das fontes.
- [x] Define default deny e classificação de metadados.
- [x] Define o uso do MMI oficial sem cálculo paralelo.
- [x] Define estados de freshness sem fixar TTL.
- [x] Distingue Atlas de dashboards e workspaces existentes.
- [x] Registra modelo lógico sem aprovar esquema físico ou tecnologia.
- [x] Registra contratos futuros sem declarar integração.
- [x] Preserva exportação/compartilhamento bloqueados.
- [x] Registra gates e lacunas residuais.
- [ ] Revisão CTO concluída.
- [ ] Revisão Security & Risk concluída.
- [ ] Revisão Produto/UX e QA concluída.
- [ ] Aprovação do CEO da baseline técnica.
# 20. Histórico, status e limites

**Mudanças em relação à v0.1:**

- incorporadas as decisões D-01 a D-10 aprovadas pelo CEO;
- explicitada a classificação nos sete níveis;
- esclarecida a diferença entre Atlas Global e CEO Global Dashboard;
- formalizada a relação Portal → entrada / Office → experiência funcional / Hub → serviços técnicos;
- detalhados ownership do índice e autoridade das fontes;
- reforçada política default deny para metadados;
- adicionados contexto de office/tenant, entitlement/ACL e lineage ao modelo lógico conceitual;
- formalizada a relação com MMI oficial;
- especificados estados de freshness e falhas;
- detalhadas as fronteiras de UX e contratos futuros;
- atualizada a matriz de lacunas e gates.
Esta versão não autoriza alteração de código, repositórios, Base44, Dropbox, Box, Google Drive, bancos de dados, permissões, conectores, integrações, automações, serviços pagos, sincronização, testes técnicos, publicação ou deploy.

**Próxima ação:** revisão técnica independente por papel (CTO e Security & Risk), revisão de Produto/UX e QA, e posterior decisão do CEO sobre eventual baseline técnica. Nenhuma implementação deve começar sem autorização específica posterior.

# 21. Matriz explícita de rastreabilidade às decisões D-01 a D-10

**Status:** todas as decisões D-01 a D-10 permanecem APPROVED — CEO. Esta matriz é um crosswalk documental; não cria decisões novas nem amplia autorização de execução.

## 21.1 Readback da matriz

A matriz foi adicionada após a criação da v0.2 para tornar explícita a rastreabilidade individual de cada decisão aprovada. O conteúdo anterior permanece preservado.

## 22. Readback e verificação documental — 2026-11-09

- **Criação:** confirmada pelo retorno do Notion com o page_id desta nova versão.
- **Readback:** conteúdo recuperado após criação e após o adendo de rastreabilidade.
- **Conferência:** 12 verificações documentais passaram: identificação/versão; mapeamento D-01 a D-10; sete níveis; 14 módulos; separação Portal/Office/Hub; default deny; MMI oficial sem score paralelo; freshness/TTL; lacunas residuais; ausência de implementação, testes e deploy.
- **VERIFIED:** conteúdo e rastreabilidade documental confirmados por readback; não equivale a validação técnica independente.
- **Verificação nativa do Notion:** `unverified` nos metadados da página.
- **IMPLEMENTED / TESTED / SYNCED:** não declarados.
## Adendo arquitetural — direção de evolução para inteligência visual relacional — 2026-11-25

**Estado:** PROPOSTA ARQUITETURAL DERIVADA DE DIREÇÃO APROVADA PELO CEO
**Base:** decisão complementar aprovada em 2026-11-25, registrada no AIO-DO-ADR-ATLAS-001.
**Natureza:** consolidação documental para revisão técnica; não constitui baseline técnica.

### 1. Resultado arquitetural pretendido

Evoluir o AIO Atlas de uma camada predominantemente visual e navegacional para uma camada de inteligência visual relacional, capaz de contextualizar a estrutura do ecossistema, suas relações, dependências, bloqueios e estado documental/operacional observado das iniciativas.

A expressão “situação real” deverá sempre significar situação sustentada por fontes identificáveis, com timestamp, versão, escopo, proveniência e limitações. O Atlas não deve converter ausência de dados em estado saudável, nem confundir estado documental com operação real.

### 2. Capacidades a especificar

### 3. Modelo de relação e confiança

Cada relação representada deverá carregar, no mínimo, quando disponível:

- entidade de origem e entidade de destino;
- tipo de relação (depende de, pertence a, produz, consome, bloqueia, referencia, substitui ou impacta);
- fonte que sustenta a relação;
- estado da relação: PROPOSTA, DOCUMENTADA, VALIDADA ou CONFLITANTE;
- data/timestamp e versão da fonte;
- owner da fonte, quando conhecido;
- classificação e contexto de acesso.
Uma relação visual sem fonte suficiente deve ser explicitamente marcada como hipótese, nunca como dependência confirmada.

### 4. Regras para estado real das iniciativas

O Atlas deverá separar pelo menos:

- estado de acompanhamento: EM ANDAMENTO, AGUARDANDO TERCEIRO, AGUARDANDO DECISÃO, BLOQUEADO ou CONCLUÍDO, apenas quando sustentado por fonte;
- estado da decisão/execução: PROPOSTO, AGUARDANDO APROVAÇÃO, APROVADO, IMPLEMENTADO, TESTADO, VERIFICADO e SINCRONIZADO;
- estado da consulta: ATUAL NA CONSULTA, DESATUALIZADO, NÃO CONSULTADO, ACESSO NEGADO, INDISPONÍVEL, NÃO VERIFICADO ou CONFLITO DE VERSÃO.
Essas dimensões não podem ser fundidas em um único semáforo ou score. Não criar score global paralelo ao MMI oficial.

### 5. Camadas lógicas candidatas

Como hipótese para avaliação — sem escolha de tecnologia ou autorização de implementação:

1. Experiência e visualização.
1. Navegação contextual.
1. Modelo de conhecimento e relações (grafo lógico).
1. Índice de referências às fontes canônicas.
1. Adaptadores/contratos de leitura, se futuramente autorizados.
1. Proveniência, evidência e freshness.
1. Segurança, identidade, classificação e autorização.
1. Sistemas-fonte e seus owners.
O modelo lógico não aprova banco de dados, schema físico, cache, indexação automatizada, conectores ou runtime.

### 6. Riscos e controles

- **Relação falsa:** exigir proveniência e rotulagem de hipótese.
- **Estado desatualizado:** exibir timestamp e estado de consulta.
- **Falsa sensação de operação:** distinguir documentação, implementação, teste, verificação e operação comprovada.
- **Exposição indevida:** default deny, autorização por recurso e classificação de metadados.
- **Duplicação de autoridade:** fontes originais continuam soberanas; Atlas mantém somente índice e apresentação.
- **Acoplamento tecnológico:** preservar contratos independentes e possibilidade futura de substituição, sem selecionar fornecedores nesta fase.
- **Expansão de escopo:** manter fora do Atlas execução, orquestração, aprovação e mutação das fontes.
### 7. Revisões e gates ainda necessários

1. CTO/Arquitetura: validar modelo de entidades, relações, ownership, contratos e limites.
1. Security & Risk: validar identidade, tenancy, ACL, classificação, isolamento, ameaça e falhas.
1. Produto/UX: especificar navegação, visualizações, busca, acessibilidade e distinção entre estado e evidência.
1. QA: definir critérios verificáveis para relações, freshness, falhas, proveniência e exibição de estados.
1. CEO: decidir sobre baseline técnica somente após as revisões.
**Nenhum desses gates é declarado concluído por este adendo.**

### 8. Próxima ação documental

Executar auditoria de consistência entre a fonte canônica do Visual Atlas, a Skill de operação, a decisão ADR-001 e ARCH-002, incluindo a distinção entre ordem de navegação e ordem de produção dos dez materiais. Registrar divergências com fonte e impacto, sem renumerar, renomear ou substituir originais nesta etapa.

**Responsável pela preparação documental:** assistente, sob autoridade do CEO.
**Prazo:** não definido.
**Critério de conclusão:** adendo coerente, fontes reconciliadas, divergências explícitas e pacote de revisão técnica preparado.
**Implementação / testes / deploy:** não autorizados.

### 9. Registro de estado

- Direção de evolução relacional: APPROVED pelo CEO em 2026-11-25.
- Proposta técnica detalhada: DOCUMENTADA como hipótese para revisão.
- Baseline técnica: AGUARDANDO REVISÕES E DECISÃO DO CEO.
- Implementação, teste, verificação técnica e sincronização: não declarados.
## Resultado da auditoria documental inicial — 2026-11-25

**Escopo verificado:** comparação entre a fonte canônica do Visual Atlas (Escopo e Registro v1.0), a Skill AIO-DO-VISUAL-ATLAS-SK-001 v0.1, a decisão ADR-001 e a especificação ARCH-002 v0.2.

### 1. Reconciliação da sequência dos dez materiais

**Resultado: NÃO FOI CONFIRMADA DIVERGÊNCIA NA ORDEM DE NAVEGAÇÃO.**

A Skill operacional define explicitamente a sequência de navegação:

1. Mapa da Arquitetura Geral.
1. Organograma Institucional.
1. Roadmap Visual.
1. Mapa de Proveniência e Fluxo de Dados.
1. Mapa de Segurança, Governança e Riscos.
1. Dashboard Executivo do CEO.
1. Mapa de Processos Operacionais.
1. Ciclo de Vida de Projetos, Produtos e Escritórios.
1. Mapa de Integrações e Fronteiras.
1. Matriz Visual de Riscos, Dependências e Bloqueios.
Essa sequência coincide com os dez materiais do menu operacional apresentado. A seção “Sequência recomendada de produção” da fonte canônica apresenta uma ordem de produção/priorização diferente, explicitamente independente da navegação. Portanto, não se deve converter posição na fila de produção em número/ID de material.

**Correção de análise anterior:** a diferença entre a ordem de produção e a ordem de navegação foi inicialmente descrita como possível divergência de numeração. Essa conclusão não se sustenta após a comparação das fontes. A regra vigente é preservar os IDs e a ordem de navegação da Skill, mantendo a sequência de produção como trilha separada.

### 2. Lacunas e riscos confirmados nesta leitura

- **Experiência conversacional versus aplicação persistente:** o menu apresentado na conversa abre materiais por comandos/novos turnos. Isso não comprova uma aplicação persistente com estado, pesquisa integrada, breadcrumbs funcionais ou navegação interna sem nova mensagem.
- **Estado visual versus estado de fonte:** a interface precisa distinguir conteúdo recuperado, snapshot histórico, fonte consultada agora e estado não verificado.
- **Relações e dependências:** ARCH-002 já prevê relações, proveniência e rastreabilidade em nível conceitual, mas ainda não especifica um modelo de grafo validado nem critérios para confirmar relações.
- **Situação real das iniciativas:** a especificação precisa evitar misturar estado de acompanhamento, estado de decisão/execução e estado da consulta à fonte.
- **Impacto de mudanças:** ainda não há contrato ou método aprovado para análise de impacto; deve permanecer capacidade proposta, sem simular previsão ou causalidade comprovada.
- **Segurança e atualização:** classificação por fonte, autorização por recurso, política de freshness/TTL, ownership operacional e contratos de leitura continuam dependentes de revisão técnica e de Security & Risk.
### 3. Decisões de preservação

- Manter a ordem de navegação 01–10 conforme a Skill.
- Manter a ordem de produção como referência separada.
- Não renumerar, renomear, mover ou reordenar materiais.
- Não alterar a Skill operacional nesta etapa.
- Preservar a distinção entre Atlas, dashboards, workspaces, Hub Console e fontes canônicas.
- Tratar Knowledge Graph, Dependency Intelligence, Evidence Explorer e Impact Analysis como capacidades a especificar, não como funcionalidades existentes.
### 4. Próximo passo documental

Preparar uma matriz de rastreabilidade da evolução: capacidade → requisito → entidade/relação → fonte canônica → evidência → estado → gate/owner por papel. Em paralelo, preparar critérios de revisão CTO, Security & Risk, Produto/UX e QA.

**Estado da auditoria:** CONCLUÍDA nesta comparação documental inicial; não equivale a auditoria completa de todas as fontes do ecossistema, verificação técnica, teste funcional ou validação independente.

## Adendo de esclarecimento arquitetural — hierarquia AIO Atlas / Visual Atlas / Menu — 2026-11-25

**Registro:** AIO-DO-ATLAS-HIERARCHY-001
**Autoridade:** CEO — aprovação expressa em 2026-11-25
**Estado:** APPROVED — esclarecimento de posicionamento e nomenclatura
**Modo:** documental, append-only; preserva versões e decisões anteriores.

### 1. Decisão e terminologia obrigatória

Ficam separados três níveis, que não são produtos concorrentes nem três sistemas independentes:

1. **Capacidade transversal — Inteligência Visual e Navegação (referência histórica: “AIO Atlas”).** É a capacidade arquitetural compartilhada do AIO Digital Office, fora dos 14 módulos. O rótulo “AIO Atlas” é um identificador histórico/arquitetural dessa capacidade; não deve ser apresentado como produto, aplicativo, módulo, dashboard ou ambiente independente.
1. **Instância documental — AIO Digital Office — Visual Atlas.** É a instância concreta em uso nesta frente: conjunto de dez materiais visuais/documentais, com fontes canônicas, evidências, estados e navegação. É o nome que deve ser usado na experiência e na comunicação operacional com o CEO.
1. **Interface — Menu de Navegação do Visual Atlas.** É somente a interface de acesso aos dez materiais e aos controles Menu / Anterior / Próximo. Não é produto, instância separada, fonte de dados ou camada de autoridade.
### 2. Para que a capacidade transversal foi originalmente concebida

A decisão ADR-001 de 2026-11-09 criou a capacidade transversal para evitar que cada módulo ou projeto desenvolvesse seu próprio mecanismo duplicado de visualização, descoberta e navegação. O conceito previa três escalas reutilizáveis:

- Global: visão do ecossistema e das relações gerais.
- Módulo: visão contextual de um módulo, suas capacidades, processos e documentos.
- Projeto: visão documental e de evidências de um projeto.
A intenção era reutilizar uma capacidade comum, preservando as fontes canônicas e os limites de cada domínio. O registro ADR-001 citou o Atlas Visual do AIO Prop Intelligence como exemplo de aplicação no nível Projeto. Essa referência histórica não significa que exista hoje uma plataforma AIO Atlas independente, nem autoriza criar outras instâncias. Nesta frente, a instância concreta em uso é o **AIO Digital Office — Visual Atlas**.

### 3. Hierarquia oficial

```plain text
AIO DIGITAL OFFICE
└── Capacidade transversal: Inteligência Visual e Navegação
    └── Identificador arquitetural histórico: “AIO Atlas”
        └── Instância documental desta frente:
            AIO Digital Office — Visual Atlas
            ├── Material 01
            ├── Material 02
            ├── Material 03
            ├── Material 04
            ├── Material 05
            ├── Material 06
            ├── Material 07
            ├── Material 08
            ├── Material 09
            └── Material 10
                └── Interface: Menu de Navegação
                    ├── Abrir material
                    ├── Menu
                    ├── Anterior
                    └── Próximo
```

A interface é uma parte da experiência da instância, não um nível institucional adicional. Os dez materiais são conteúdos/destinos documentais; não são dez módulos.

### 4. Regras obrigatórias para todos os documentos e diagramas desta frente

- Mostrar a capacidade transversal como componente/capacidade estratégica transversal, fora da caixa/lista dos 14 módulos.
- Mostrar o **AIO Digital Office — Visual Atlas** como instância documental dessa capacidade no contexto do AIO Digital Office.
- Mostrar o menu como interface/índice de navegação subordinado ao Visual Atlas.
- Não desenhar “AIO Atlas” como produto independente, aplicativo autônomo, módulo M15, dashboard, sistema de registro ou quarto domínio.
- Não usar “AIO Atlas”, “Visual Atlas” e “Menu” como sinônimos.
- Em títulos de interface, menus e comunicação operacional, usar **Visual Atlas** ou **AIO Digital Office — Visual Atlas**. Reservar “AIO Atlas” para referências históricas/arquiteturais à capacidade transversal.
- Quando um diagrama exigir concisão, usar: **Capacidade transversal → Instância: Visual Atlas → Interface: Menu**.
- Preservar os nomes, IDs, destinos e conteúdo dos dez materiais; esta decisão não os renomeia nem os altera.
- A capacidade transversal é reutilizável em tese; qualquer nova instância Global, de Módulo ou de outro Projeto exige contexto, fonte canônica e autorização próprios. Não presumir que essas instâncias estejam implementadas.
### 5. Limites de autoridade e execução

A capacidade não possui fonte canônica concorrente, não altera dados de origem, não aprova decisões, não executa processos, não orquestra agentes e não substitui Portal, dashboards, Hub Console ou sistemas-fonte. Sua função é apresentar, contextualizar e navegar informações autorizadas, com proveniência e estado explícitos.

### 6. Estado

- Hierarquia conceitual e terminologia: **APPROVED** pelo CEO em 2026-11-25.
- Atualização documental: autorizada e registrada por adendos append-only.
- Diagramas gráficos existentes: não redesenhados nesta ação; regra de representação estabelecida para revisão/atualização documental subsequente.
- Implementação de produto/app/runtime: não autorizada.
- Testes e sincronização: não declarados.
**Critério de conclusão documental:** ADR, arquitetura, fonte do Visual Atlas, Skill operacional e Portal Spec devem convergir para esta hierarquia e não apresentar o AIO Atlas como produto independente.


# AIO-DO-ATLAS-ARCH-001 — Arquitetura Transversal do AIO Atlas — v0.1 — Draft para Revisão do CEO

**Document ID:** AIO-DO-ATLAS-ARCH-001
**Versão:** 0.1 — DRAFT PARA REVISÃO DO CEO
**Data:** 2026-11-09
**Decisão-mãe:** AIO-DO-ADR-ATLAS-001
**Estado:** PREPARED — DOCUMENTARY ONLY
**Natureza:** especificação funcional e arquitetura lógica de referência
**Implementação / testes / deploy:** não autorizados por este documento

# 1. Objetivo

Definir a arquitetura funcional e as fronteiras do **AIO Atlas — Camada Transversal de Inteligência Visual e Navegação**, para reutilização no AIO Digital Office nos níveis Global, Módulo e Projeto.

O Atlas deve ajudar usuários autorizados a compreender estruturas, navegar por fontes canônicas, relacionar artefatos e visualizar estado documental com proveniência. Não deve substituir sistemas de registro, documentos normativos, dashboards institucionais ou ferramentas de execução.

# 2. Autoridade, precedência e decisões de origem

Esta especificação deriva da decisão explícita do CEO:

- **AIO-DO-ADR-ATLAS-001:** posicionamento transversal, fora dos 14 módulos, e modelo conceitual de três níveis.
- **ARQ-001 — Arquitetura Consolidada do AIO Digital Office v1.0:** arquitetura lógica, Comando, Orquestrador, Segundo Cérebro, governança, evidências e princípio de que cada projeto conserva sua fonte oficial.
- **AIO-START-PORTAL-SPEC-001 v0.1:** Portal como experiência de acesso; Office e Hub com domínios separados; AIO Start como experiência transversal, não um 15º módulo.
- **AIO-DO-HUB-ADR-002 v0.1:** modelo-alvo de três domínios — Ecosystem Portal, AIO Digital Office e Hub — com fronteiras e contratos explícitos. O documento permanece draft para revisão técnica; suas definições não ratificadas são tratadas aqui como referência de desenho, não como baseline técnica aprovada.
- **AIO Digital Office — Atlas Visual do Projeto — Escopo e Registro v1.0:** escopo dos dez materiais visuais do Atlas do AIO Digital Office.
A especificação complementa esses documentos. Não substitui nem ratifica tecnicamente nenhum deles.

# 3. Declaração arquitetural

O AIO Atlas é uma **capacidade transversal compartilhada**, reutilizável por diferentes áreas e projetos do ecossistema. Não é módulo organizacional, aplicação independente, sistema de registro, orquestrador ou runtime.

Sua função primária é apresentar uma camada visual e navegável sobre informações e documentos cuja autoridade permanece nas fontes originais.

## 3.1 Posicionamento nos três domínios

- **Ecosystem Portal:** pode oferecer o ponto de entrada e a navegação para as experiências Atlas às quais o usuário tenha acesso. O Portal não se torna fonte de dados do Atlas nem de registros de negócio.
- **AIO Digital Office:** é o contexto organizacional da experiência Atlas Global e dos Atlas de Módulo, incluindo a apresentação executiva e institucional.
- **Hub:** pode prover capacidades técnicas compartilhadas quando futuramente especificadas e autorizadas, como identidade técnica, políticas, orquestração, workflow, telemetria e proveniência de execução. O Atlas não controla nem substitui o Hub.
- **Projetos:** mantêm seus sistemas, documentos, dados, permissões e fontes canônicas. O Atlas apresenta referências e visões autorizadas sem consolidar ou migrar essas fontes.
A alocação técnica definitiva de componentes e serviços permanece sujeita à revisão do CTO e de Security & Risk, conforme os gates já existentes.

# 4. Modelo de utilização

## 4.1 Atlas Global

**Finalidade:** oferecer uma visão visual e navegável do ecossistema AIO.

Conteúdo candidato:

- arquitetura geral, camadas e 14 módulos oficiais;
- escritórios, projetos e relações institucionais;
- capacidades compartilhadas e serviços;
- dependências, fronteiras e fluxos de referência;
- decisões, riscos, bloqueios e maturidade documental;
- links para fontes canônicas e registros de autoridade.
Limite: não agrega dados de projetos sem autorização e não transforma estados desconhecidos em indicadores calculados.

## 4.2 Atlas de Módulo

**Finalidade:** explicar e navegar o escopo de um módulo sem criar uma aplicação autônoma por módulo.

Conteúdo candidato:

- propósito, capacidades e limites;
- interfaces com outros módulos;
- processos e jornadas;
- documentos, decisões e contratos;
- dependências, riscos e evidências;
- estado de maturidade e lacunas, quando sustentados por registros.
Limite: não altera ownership nem redefine fronteiras dos 14 módulos.

## 4.3 Atlas de Projeto

**Finalidade:** fornecer uma visão navegável dos artefatos e do estado documental de um projeto.

Conteúdo candidato:

- índice e mapa de documentos;
- decisões, requisitos e roadmap;
- evidências, proveniência e rastreabilidade;
- riscos, bloqueios e dependências;
- prontidão e critérios de aceite;
- links para repositórios e fontes originais.
O Atlas Visual do AIO Prop Intelligence é uma instância deste nível. Seu menu documental de dez posições permanece distinto do menu funcional do Prop Web.

# 5. Capacidades funcionais transversais

# 6. Modelo lógico de informação

O Atlas deve operar sobre referências a entidades e fontes existentes. O modelo abaixo é conceitual; não representa esquema de banco aprovado.

Regras:

- O identificador nativo e a URI da fonte devem ser preservados.
- O Atlas não cria um identificador concorrente para substituir a chave da fonte.
- Dados desconhecidos devem permanecer explicitamente desconhecidos.
- Cada relação exibida deve ser rastreável à fonte ou identificada como proposta.
- Não criar banco de dados, cache persistente ou sincronização sem desenho técnico, análise de segurança e autorização própria.
# 7. Fronteiras e responsabilidades

## 7.1 O que o Atlas faz

- apresenta mapas, índices e visões navegáveis;
- contextualiza documentos e relações;
- expõe proveniência, datas e estados conhecidos;
- encaminha o usuário à fonte canônica;
- organiza visualmente informações de acordo com o nível Global, Módulo ou Projeto.
## 7.2 O que o Atlas não faz

- não é fonte oficial de dados ou documentos;
- não aprova decisões nem substitui autoridade humana;
- não executa workflows, agentes, automações ou operações de negócio;
- não faz enforcement de políticas técnicas;
- não substitui o Orquestrador nem o Hub Console;
- não substitui CEO Global Dashboard, Office Dashboard ou Hub Console;
- não migra, mescla, replica ou sincroniza bases de projetos;
- não presume integração apenas porque um link ou conector está listado;
- não representa protótipo, proposta ou documentação como runtime operacional.
## 7.3 Matriz de domínio

# 8. Segurança, acesso e confiança

Requisitos de desenho:

- herdar ou consultar controles de acesso das fontes e domínios responsáveis;
- não tratar autenticação central como autorização universal;
- respeitar contexto de usuário, escritório/tenant, projeto, recurso e ação;
- negar acesso quando identidade, escopo ou permissão forem ausentes ou ambíguos;
- evitar vazamento de títulos, metadados ou relações de fontes sem permissão;
- não armazenar credenciais ou segredos no Atlas;
- registrar proveniência e falhas de acesso sem expor dados protegidos;
- não gerar links compartilháveis ou acesso externo sem autorização.
A definição de identidade, autorização, tenancy, tokens, armazenamento, logging e controles de runtime depende de revisão técnica e Security & Risk. Não foi selecionada tecnologia ou provedor.

# 9. Experiência, navegação e acessibilidade

Princípios:

- uma navegação coerente nos três níveis;
- breadcrumb/contexto visível: Global → Módulo → Projeto;
- links claros para abrir a fonte original;
- rótulos textuais e ícones com significado, sem depender apenas de cor;
- estados vazios, indisponibilidade, acesso negado e fonte não verificada explícitos;
- responsividade para desktop e dispositivos móveis;
- acessibilidade por teclado, foco visível, contraste e nomes acessíveis;
- idioma padrão PT-BR, preservando o idioma original de documentos quando relevante;
- não duplicar menus funcionais das aplicações incorporadas.
Não há protótipo funcional ou teste de acessibilidade declarado por esta especificação.

# 10. Atualização, consistência e falhas

Princípio: **fonte canônica primeiro; Atlas como camada de leitura e apresentação**.

Quando uma fonte estiver indisponível:

- mostrar a última observação somente se sua data e origem forem conhecidas;
- marcar explicitamente conteúdo desatualizado ou indisponível;
- não apresentar cache como estado atual;
- oferecer link para a fonte, se disponível;
- não declarar SYNCED sem confirmação de leitura de retorno no destino.
Quando uma relação não puder ser confirmada:

- marcar como PROPOSTA ou NÃO VERIFICADA;
- não completar automaticamente a relação por inferência;
- preservar o conflito para revisão.
# 11. Observabilidade e qualidade — requisitos futuros

Critérios candidatos para eventual validação:

- links de origem válidos e associados ao artefato correto;
- ausência de duplicação de fontes canônicas;
- estados e datas com proveniência;
- autorização verificada por recurso, não apenas pela navegação;
- tratamento de fonte indisponível, permissão negada e dados desatualizados;
- navegação consistente entre níveis;
- acessibilidade e responsividade;
- rastreabilidade de decisões e evidências;
- nenhum efeito de escrita ou execução disparado por navegação somente de leitura.
Estes são critérios propostos; nenhum teste foi executado nesta preparação.

# 12. Dependências e gates

Dependências documentais/técnicas a reconciliar antes de qualquer implementação:

1. arquitetura ARQ-001 e suas revisões;
1. CC-SPEC-001 e AIO-START-PORTAL-SPEC-001;
1. domínio Portal/Office/Hub e AIO-DO-HUB-ADR-002, ainda draft para revisão técnica;
1. fonte canônica e modelo de permissões de cada projeto;
1. contratos de integração e proveniência, se houver leitura conectada;
1. identidade, tenancy, autorização e threat model;
1. critérios de QA e evidência reproduzível;
1. custos, infraestrutura e ownership operacional.
Gates:

- **G0 — Documentação:** especificação e fontes reconciliadas.
- **G1 — Revisão arquitetural:** CTO avalia fronteiras, contratos, dependências e modelo lógico.
- **G2 — Revisão Security & Risk:** acesso, isolamento, metadados, proveniência e ameaças.
- **G3 — Revisão de produto/UX:** fluxos, navegação, acessibilidade e aceitação.
- **G4 — Decisão do CEO:** aprovar ou rejeitar a baseline técnica e eventual escopo de implementação.
- **G5 — Autorização específica de implementação:** orçamento, ambiente, ferramentas, permissões e limites explícitos.
- **G6 — Testes e eventual operação:** plano de testes, evidências, revisão independente quando exigida e autorização separada para deploy.
Nenhum gate além da preparação documental é declarado concluído por este documento. A sequência e os owners humanos permanecem sujeitos às governanças vigentes; não são feitas nomeações nesta especificação.

# 13. Questões abertas para revisão do CEO e revisores

1. A experiência Atlas deve ser apresentada como seção do Portal, área do Office ou ambas, mantendo uma única capacidade lógica?
1. Qual autoridade define o catálogo de fontes e a visibilidade de cada Atlas: Office, projeto ou fonte de origem?
1. Quais metadados podem ser exibidos quando o usuário não tem acesso ao conteúdo original?
1. A primeira implementação futura deverá ser somente leitura e limitada a links/índices, antes de qualquer leitura conectada?
1. Quais dos dez materiais visuais do Atlas do AIO Digital Office são prioritários para a primeira entrega documental?
1. Qual é o modelo de ownership funcional e técnico para manter Atlas Global, de Módulo e de Projeto?
1. Quais critérios mínimos determinam atualização, expiração e indicação de conteúdo desatualizado?
Nenhuma resposta é presumida neste draft.

# 14. Critérios de aceite documental desta versão

- [x] Referencia a decisão aprovada AIO-DO-ADR-ATLAS-001.
- [x] Preserva os 14 módulos oficiais.
- [x] Define Global, Módulo e Projeto.
- [x] Separa Portal, Office, Hub, projetos e Atlas.
- [x] Define capacidades e não responsabilidades.
- [x] Define modelo lógico sem aprovar esquema físico ou tecnologia.
- [x] Registra segurança, proveniência, atualização e falhas como requisitos.
- [x] Expõe gates e questões abertas.
- [ ] Revisão técnica do CTO.
- [ ] Revisão de Security & Risk.
- [ ] Revisão de produto/UX e QA.
- [ ] Aprovação do CEO da baseline técnica.
# 15. Status e limites

Este documento não autoriza alterações em Base44, código, repositórios, arquivos HTML, fontes canônicas, bancos de dados, permissões, integrações, automações, serviços pagos, publicação ou deploy.

# 16. Fontes canônicas relacionadas

- AIO-DO-ADR-ATLAS-001 — Decisão de Posicionamento do AIO Atlas — 2026-11-09
- ARQ-001 — Arquitetura Consolidada do AIO Digital Office — v1.0
- AIO-START-PORTAL-SPEC-001 — AIO Start & Unified Portal Functional Specification v0.1
- AIO-DO-HUB-ADR-002 — Ecosystem Portal, Office and Hub Domain Separation v0.1 — Draft for Technical Review
- AIO Digital Office — Atlas Visual do Projeto — Escopo e Registro v1.0
- AIO-DOC-INDEX-001 — Índice Mestre do AIO Digital Office v1.1
**Próximo estado esperado:** revisão e decisão do CEO. Não avançar para implementação sem autorização específica.

# 17. Revisão arquitetural — matriz executiva para decisão do CEO — 2026-11-09

**Registro:** AIO-DO-ATLAS-REVIEW-001
**Objeto:** AIO-DO-ATLAS-ARCH-001 v0.1
**Tipo:** revisão documental comparativa; sem implementação
**Resultado:** ALINHAMENTO CONCEITUAL PARCIALMENTE CONFIRMADO — CORREÇÕES E DECISÕES PENDENTES
**Autoridade de decisão:** CEO

## 17.1 Síntese executiva

A versão v0.1 está alinhada à decisão AIO-DO-ADR-ATLAS-001 quanto à classificação transversal, aos três níveis e à preservação dos 14 módulos. Também respeita a regra de que cada projeto conserva sua fonte canônica.

A revisão identificou lacunas importantes antes de tratar o documento como baseline técnica: posicionamento preciso na arquitetura Portal/Office/Hub, ownership do serviço Atlas e do catálogo, política de metadados e autorização, relação com o Module Maturity Index (MMI), e critérios operacionais de atualização/proveniência.

A principal correção de arquitetura é evitar que a redação sugira que o Atlas seja uma superfície operacional própria do Hub ou um quarto domínio. O modelo-alvo do AIO-DO-HUB-ADR-002 separa Portal (entrada/navegação), Office (domínio organizacional) e Hub (plataforma técnica compartilhada). O ADR permanece draft técnico; portanto, essa separação é direção conceitual aprovada, mas ainda não baseline técnica ratificada.

## 17.2 Matriz de alinhamento

## 17.3 Conformidade com os 14 módulos e sete níveis

A revisão confirma que a classificação transversal do Atlas é compatível com ARQ-001 §25: capacidades estratégicas transversais não precisam virar módulos. O Atlas deve ser registrado como **capacidade/serviço transversal de navegação e visualização**, sem ser promovido a M15.

A especificação v0.1 menciona os 14 módulos, mas não explicita como o Atlas se relaciona aos sete níveis institucionais. Recomenda-se acrescentar um enquadramento: Ecossistema → Módulos → Componentes estratégicos → Redes → Recursos → Serviços → Processos. O Atlas pode atravessar esses níveis como capacidade de apresentação, mas não deve ser classificado como uma nova unidade em cada nível.

A lista nominal dos 14 módulos deve ser referenciada pela fonte canônica ARQ-001, seção vigente, evitando cópia divergente e preservando mudanças futuras controladas.

## 17.4 Modelo de domínio recomendado para revisão

- **Ecosystem Portal:** ponto de entrada e navegação para o Atlas, condicionado a entitlement; não é owner de dados nem de decisões.
- **AIO Digital Office:** owner funcional proposto do AIO Atlas como capacidade transversal; define finalidade, experiência, prioridades, taxonomia e critérios de negócio. A designação formal do responsável ainda está pendente.
- **Hub:** owner técnico proposto dos serviços de plataforma que venham a suportar leitura autorizada, contexto, política, telemetria e proveniência técnica. Não significa que o Atlas será um serviço do Hub nem que já existam esses serviços.
- **Projetos e módulos:** owners de suas fontes canônicas, classificação, conteúdo, permissões e validade. Atlas não altera nem substitui essas autoridades.
- **AIO Atlas:** camada lógica de experiência e apresentação; não possui autoridade de registro ou execução.
Este modelo é recomendação derivada dos documentos consultados, não uma nova decisão aprovada.

## 17.5 Lacunas críticas antes da baseline técnica

**GAP-01 — Posicionamento de experiência:** decidir se Atlas aparece como entrada no Portal e como experiência dentro do Office, mantendo uma única capacidade lógica. Recomendação: Portal apenas encaminha; Office hospeda o contexto funcional Global/Módulo/Projeto; Hub Console não hospeda a experiência de negócio do Atlas.

**GAP-02 — Ownership e catálogo:** designar owner funcional, owner técnico e autoridade do catálogo de fontes; definir quem pode registrar, corrigir ou retirar uma referência.

**GAP-03 — Segurança de metadados:** definir se título, existência, classificação, relações, timestamps e estado de documentos podem ser exibidos a usuários sem acesso ao conteúdo. Recomendação conservadora: negar por padrão; somente metadados explicitamente classificados como divulgáveis podem aparecer.

**GAP-04 — Autorização e contexto:** definir como o Atlas obtém contexto de usuário/office/tenant/projeto e como cada fonte aplica autorização própria. A presença de link ou menu não é prova de permissão.

**GAP-05 — MMI:** estabelecer se Atlas apenas visualiza resultados oficiais do MMI ou também oferece drill-down. Recomendação: consumir resultados e evidências da fonte oficial do MMI; não duplicar metodologia, pesos, cálculo ou registro.

**GAP-06 — Freshness e lineage:** definir data de consulta, versão, estado de acesso, expiração e política de cache por fonte. A tela deve distinguir atual, desatualizado, não consultado, inacessível e não verificado.

**GAP-07 — Contratos:** especificar contratos de leitura e proveniência antes de qualquer conexão técnica; nenhuma integração é autorizada por esta revisão.

**GAP-08 — UX e não duplicação:** separar Atlas de CEO Global Dashboard, Office Dashboard, Hub Console e menus funcionais dos projetos; definir navegação, breadcrumbs, estados de erro e acessibilidade.

## 17.6 Matriz de decisões reservadas ao CEO

## 17.7 Parecer da revisão

**Conclusão:** v0.1 é uma boa base conceitual, mas ainda não está pronta para ser promovida a baseline técnica.

- Alinhamento com decisão do CEO: CONFIRMADO.
- Preservação dos 14 módulos: CONFIRMADA.
- Separação Portal/Office/Hub: PARCIALMENTE ALINHADA; requer precisão e não pode tratar o ADR-002 como ratificado.
- Fronteiras com projetos/fontes canônicas: ALINHADAS.
- Segurança, ownership, MMI, metadados e contratos: LACUNAS A RESOLVER.
- Implementação, testes e deploy: NÃO REALIZADOS E NÃO AUTORIZADOS.
**Recomendação:** manter v0.1 como draft; preparar v0.2 incorporando somente correções de consistência documental que não antecipem decisões do CEO; manter as dez decisões acima explicitamente pendentes. Não iniciar implementação.

## 17.8 Estado e evidência

- **REVIEWED:** revisão documental executada por comparação com ARQ-001, AIO-START-PORTAL-SPEC-001, AIO-DO-HUB-ADR-002 e AIO-DO-ADR-ATLAS-001.
- **VERIFIED:** somente existência e conteúdo lido das fontes consultadas; não é verificação técnica de arquitetura implementada.
- **APPROVED:** somente as decisões já constantes em AIO-DO-ADR-ATLAS-001 e ARQ-001 permanecem aprovadas.
- **IMPLEMENTED / TESTED / SYNCED:** não declarados.
- **CEO DECISION:** pendente para D-01 a D-10.
**Próxima ação autorizada:** apresentar esta matriz ao CEO. Não atualizar v0.1, não criar v0.2, não alterar fontes e não implementar até decisão explícita do CEO.

# 18. Deliberação do CEO — decisões D-01 a D-10 — 2026-11-09

**Registro:** AIO-DO-ATLAS-CEO-DECISION-001
**Objeto:** matriz da seção 17.6 do AIO-DO-ATLAS-ARCH-001 v0.1
**Autoridade:** CEO
**Entrada de decisão:** mensagem explícita do CEO: “aprovado” após apresentação das dez recomendações D-01 a D-10.
**Resultado:** D-01 a D-10 APROVADAS conforme as recomendações apresentadas.
**Forma de registro:** adendo append-only; a matriz anterior permanece preservada como histórico da etapa de deliberação.

## 18.1 Decisões aprovadas

## 18.2 Efeito sobre a matriz de revisão

As dez deliberações resolvem o nível decisório das recomendações D-01 a D-10. A coluna “AGUARDANDO CEO” da seção 17.6 deve ser lida como estado histórico anterior à deliberação. Este adendo passa a ser o registro atual da decisão, sem apagar nem reescrever a matriz anterior.

## 18.3 O que foi aprovado e o que permanece pendente

**APPROVED**

- As dez decisões D-01 a D-10, nos limites acima.
- O posicionamento do Atlas no Portal/Office/Hub conforme as responsabilidades delimitadas.
- O princípio de autoridade das fontes canônicas dos módulos e projetos.
- O escopo inicial futuro de navegação somente leitura, sem leitura conectada.
- A prioridade estratégica Atlas Global → Atlas de Módulo → Atlas de Projeto.
**PENDENTE — não resolvido pela aprovação das dez decisões**

- Revisão técnica do CTO sobre arquitetura, contratos, contexto e ownership técnico de serviços específicos.
- Revisão de Security & Risk sobre identidade, tenancy, autorização por recurso, classificação de metadados e threat model.
- Definição técnica de TTL, expiração, cache permitido e estados de freshness por fonte.
- Especificação dos contratos de leitura do MMI e de outras fontes, caso venham a ser autorizados.
- Detalhamento de UX, acessibilidade, falhas e critérios de QA.
- Baseline técnica consolidada v0.2 ou posterior, sujeita a revisão e aprovação própria do CEO.
## 18.4 Status de execução e limites

A aprovação desta matriz não altera código, repositórios, Base44, Dropbox, Box, Google Drive, fontes canônicas, bancos de dados, permissões ou configurações. Não autoriza gastos, serviços pagos, conectores, integrações, sincronização, testes técnicos, publicação ou deploy.

## 18.5 Próxima ação autorizada

Preparar uma revisão documental v0.2 da arquitetura, incorporando as decisões D-01 a D-10 e corrigindo as lacunas documentais que possam ser resolvidas sem decisões adicionais. Manter abertas as dependências técnicas e de segurança; não escolher tecnologias, contratos finais, TTLs ou provedores. Apresentar a versão consolidada para revisão técnica e posterior decisão do CEO.

**Critério de conclusão:** v0.2 documental consistente com as decisões aprovadas, matriz de lacunas residuais, rastreabilidade às fontes canônicas e readback confirmado. Nenhuma implementação.

## 18.6 Adendo de readback — 2026-11-09

- **Gravação:** resposta de atualização confirmou o page_id do documento existente.
- **Readback do conteúdo:** concluído por nova recuperação da página após a gravação.
- **Conferência:** seção 18 localizada; D-01 a D-10, limites, pendências técnicas, restrições de execução e próxima ação documental estão presentes.
- **VERIFIED:** conteúdo do adendo verificado por readback, limitado à correspondência entre o texto recuperado e a deliberação registrada.
- **Verificação nativa do Notion:** permanece `unverified` nos metadados da página.
- **IMPLEMENTED / TESTED / SYNCED:** não declarados.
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


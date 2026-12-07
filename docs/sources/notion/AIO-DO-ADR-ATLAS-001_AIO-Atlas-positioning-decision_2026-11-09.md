# AIO-DO-ADR-ATLAS-001 — Decisão de Posicionamento do AIO Atlas — 2026-11-09

**Source:** Notion  
**Source ID:** `413fd84ad777811a9d1ed2db147bdb3e`  
**Source URL:** https://app.notion.com/p/413fd84ad777811a9d1ed2db147bdb3e  
**Observed:** 2026-12-06  
**Authority:** Original Notion page remains canonical. This is an additive snapshot for engineering reference.

---

**Registro:** AIO-DO-ADR-ATLAS-001
**Data:** 2026-11-09
**Autoridade:** CEO
**Estado da decisão:** APPROVED
**Natureza:** decisão conceitual/arquitetural e documental
**Implementação:** NÃO AUTORIZADA por esta decisão

## 1. Decisão aprovada

O **AIO Atlas** será uma **capacidade transversal do AIO Digital Office**, denominada:

**AIO Atlas — Camada Transversal de Inteligência Visual e Navegação.**

O Atlas **não será um novo módulo** e não altera a arquitetura oficial de **14 módulos** do AIO Digital Office.

## 2. Posicionamento

O AIO Atlas será uma capacidade compartilhada de visualização, navegação e contextualização do conhecimento documental do ecossistema. Sua experiência poderá ser apresentada por meio do AIO Ecosystem Portal e de superfícies institucionais do AIO, respeitando as fronteiras entre experiência organizacional e plataforma tecnológica/Hub.

Esta decisão define o posicionamento conceitual. Não fixa arquitetura técnica detalhada, componentes de runtime, tecnologia, integração ou distribuição de responsabilidades de implementação.

## 3. Níveis de utilização

1. **Atlas Global:** visão visual do ecossistema, arquitetura, módulos, projetos e relacionamentos.
2. **Atlas de Módulo:** navegação por arquitetura, capacidades, processos, decisões e documentação de um módulo.
3. **Atlas de Projeto:** navegação por documentos, evidências, indicadores, decisões, roadmap, riscos e prontidão de um projeto.

O Atlas Visual do AIO Prop Intelligence é uma instância do nível **Atlas de Projeto**, preservando sua fonte canônica, seus dez destinos documentais e a separação entre navegação do Atlas e menu funcional do Prop Web.

## 4. Limites e invariantes

- Preservar os **14 módulos oficiais**; não criar M15 nem converter o Atlas em módulo.
- Não criar aplicativo, produto ou dashboard independente para o Atlas.
- Não substituir nem duplicar os dashboards e consoles institucionais existentes.
- Não absorver ou substituir as fontes canônicas de AIO Money, AIO Prop Intelligence, AIO Prop Trade, HUMANOVA ou outros projetos.
- Preservar ownership, permissões, proveniência, histórico e links para as fontes originais.
- Materiais visuais são explicativos e não substituem documentos normativos ou registros de decisão.
- Exibir estados e evidências sem converter propostas em implementações ou operações comprovadas.

## 5. Racional

A classificação transversal permite reutilizar a mesma capacidade nos níveis global, de módulo e de projeto, evitando duplicação de módulos, aplicativos e mecanismos de navegação. Mantém também a distinção entre a arquitetura organizacional do AIO Digital Office e sua plataforma tecnológica central.

## 6. Status e alcance da aprovação

- **APPROVED:** posicionamento do AIO Atlas como capacidade transversal, fora dos 14 módulos.
- **APPROVED:** os três níveis de utilização — Global, Módulo e Projeto — como modelo conceitual.
- **IMPLEMENTED:** não declarado.
- **TESTED:** não declarado.
- **VERIFIED:** pendente de readback deste registro após criação.
- **SYNCED:** não declarado.

Esta decisão não autoriza alteração de código, implementação no Base44, criação de runtime, integração externa, sincronização, publicação ou deploy. Essas ações dependem de escopo e autorização próprios.

## 7. Relação com o registro existente

Este registro complementa, sem substituir, o documento **AIO Digital Office — Atlas Visual do Projeto — Escopo e Registro v1.0**, no qual permanece o escopo dos dez materiais visuais do AIO Digital Office.

Fonte relacionada: [AIO Digital Office — Atlas Visual do Projeto — Escopo e Registro v1.0](https://app.notion.com/p/413fd84ad77781e2bb52c18f03f24021).

Fonte arquitetural a preservar: [ARQ-001 — Arquitetura Consolidada do AIO Digital Office — v1.0](https://app.notion.com/p/408fd84ad77781cf8a33ed861dddfe98).

## 8. Adendo de readback — 2026-11-09

- **Readback do conteúdo:** concluído; a recuperação posterior à criação confirmou o título, a decisão, os limites, os três níveis e os vínculos às fontes.
- **VERIFIED (conteúdo/readback):** sim, limitado à correspondência do conteúdo salvo com a decisão aprovada nesta conversa.
- **Verificação nativa do Notion:** permanece `unverified`; o metadado de verificação da plataforma não foi alterado.
- **IMPLEMENTED / TESTED / SYNCED:** não declarados.

Este adendo esclarece o status sem substituir o registro original.

[
AIO-DO-ATLAS-ARCH-001 — Arquitetura Transversal do AIO Atlas — v0.1 — Draft para Revisão do CEO
](https://app.notion.com/p/413fd84ad777819181ead3d55440183d)

[
AIO-DO-ATLAS-ARCH-002 — Arquitetura Transversal do AIO Atlas — v0.2 — Draft para Revisão Técnica
](https://app.notion.com/p/413fd84ad7778113b0aaf6ff72c4e1ef)

## Adendo de decisão do CEO — evolução para inteligência visual relacional — 2026-11-25

**Autoridade:** CEO
**Estado da decisão:** APPROVED — direção conceitual e prioridade de evolução
**Origem:** aprovação explícita na conversa de 2026-11-25
**Escopo desta aprovação:** a hipótese arquitetural de evoluir o AIO Atlas para uma camada visual capaz de explicar a organização do AIO Digital Office e também as relações entre suas partes, dependências, bloqueios e situação real das iniciativas.
**Implementação / integração / testes / publicação:** não autorizados por este adendo.

### Decisão aprovada

O AIO Atlas deverá evoluir, como direção arquitetural, para uma camada visual de inteligência relacional do ecossistema. A experiência deverá permitir compreender:

1. Como o AIO Digital Office está organizado.
2. Como módulos, componentes, projetos, recursos e processos se relacionam.
3. Quais dependências existem entre iniciativas.
4. Onde estão bloqueios, gargalos e dependências não resolvidas.
5. Qual é a situação real de cada iniciativa, sempre sustentada por fontes e evidências identificáveis.
6. Quais impactos potenciais uma mudança pode produzir em outras partes do ecossistema.

### Limites e salvaguardas

- O Atlas permanece uma capacidade transversal, fora dos 14 módulos oficiais.
- A aprovação não cria um produto, módulo, dashboard ou autoridade institucional independente.
- O Atlas não passa a executar processos, orquestrar agentes, alterar fontes ou aprovar decisões.
- As fontes canônicas mantêm ownership e autoridade sobre seus conteúdos.
- Relações inferidas devem ser rotuladas como propostas; relações confirmadas exigem evidência rastreável.
- Estados de iniciativa não podem ser inferidos por aparência visual, ausência de atualização ou associação indireta.
- A visualização de dados permanece subordinada à classificação, autorização por recurso e isolamento entre offices/projetos.
- A aprovação desta direção não autoriza tecnologia, banco de dados, cache, conectores, sincronização, despesas, contratação, implementação ou deploy.

### Consequência arquitetural

A especificação ARCH-002 deverá receber uma proposta de evolução documental que avalie Knowledge Graph, Dependency Intelligence, Evidence Explorer, freshness/proveniência e análise de impacto, mantendo a arquitetura lógica e as fronteiras institucionais já registradas.

### Estado separado

- **DECISÃO:** APPROVED, limitada à direção conceitual descrita acima.
- **DOCUMENTAÇÃO:** atualização iniciada por adendo.
- **IMPLEMENTADO:** não declarado.
- **TESTADO:** não declarado.
- **VERIFICADO:** pendente de readback deste adendo.
- **SINCRONIZADO:** não declarado.

Este adendo complementa a decisão AIO-DO-ADR-ATLAS-001 sem substituir o registro original.

## Adendo de esclarecimento arquitetural — hierarquia AIO Atlas / Visual Atlas / Menu — 2026-11-25

**Registro:** AIO-DO-ATLAS-HIERARCHY-001
**Autoridade:** CEO — aprovação expressa em 2026-11-25
**Estado:** APPROVED — esclarecimento de posicionamento e nomenclatura
**Modo:** documental, append-only; preserva versões e decisões anteriores.

### 1. Decisão e terminologia obrigatória

Ficam separados três níveis, que não são produtos concorrentes nem três sistemas independentes:

1. **Capacidade transversal — Inteligência Visual e Navegação (referência histórica: “AIO Atlas”).** É a capacidade arquitetural compartilhada do AIO Digital Office, fora dos 14 módulos. O rótulo “AIO Atlas” é um identificador histórico/arquitetural dessa capacidade; não deve ser apresentado como produto, aplicativo, módulo, dashboard ou ambiente independente.
2. **Instância documental — AIO Digital Office — Visual Atlas.** É a instância concreta em uso nesta frente: conjunto de dez materiais visuais/documentais, com fontes canônicas, evidências, estados e navegação. É o nome que deve ser usado na experiência e na comunicação operacional com o CEO.
3. **Interface — Menu de Navegação do Visual Atlas.** É somente a interface de acesso aos dez materiais e aos controles Menu / Anterior / Próximo. Não é produto, instância separada, fonte de dados ou camada de autoridade.

### 2. Para que a capacidade transversal foi originalmente concebida

A decisão ADR-001 de 2026-11-09 criou a capacidade transversal para evitar que cada módulo ou projeto desenvolvesse seu próprio mecanismo duplicado de visualização, descoberta e navegação. O conceito previa três escalas reutilizáveis:

- Global: visão do ecossistema e das relações gerais.
- Módulo: visão contextual de um módulo, suas capacidades, processos e documentos.
- Projeto: visão documental e de evidências de um projeto.

A intenção era reutilizar uma capacidade comum, preservando as fontes canônicas e os limites de cada domínio. O registro ADR-001 citou o Atlas Visual do AIO Prop Intelligence como exemplo de aplicação no nível Projeto. Essa referência histórica não significa que exista hoje uma plataforma AIO Atlas independente, nem autoriza criar outras instâncias. Nesta frente, a instância concreta em uso é o **AIO Digital Office — Visual Atlas**.

### 3. Hierarquia oficial

```txt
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

## AIO-DO-VISUAL-ATLAS-EVOLUTION-001 — Direção de Evolução, Capacidades e Arquitetura Lógica — 2026-11-25

**Autoridade:** CEO — aprovação expressa nesta conversa em 2026-11-25.
**Escopo:** evolução conceitual e documental do AIO Digital Office — Visual Atlas.
**Prioridade:** IMPORTANTE.
**Modo:** manual/documental; sem implementação, integração, deploy, alteração de fontes ou ativação operacional.

### 1. Decisão central de posicionamento

O maior potencial do Visual Atlas não está em produzir dez imagens isoladas, mas em construir uma **interface de inteligência sobre o conhecimento do AIO Digital Office**: um mapa vivo da organização capaz de explicar estrutura, relações, dependências, fontes oficiais, decisões abertas, gargalos e impactos potenciais de mudanças.

O Atlas será responsável pela **experiência de navegação e pelo índice de referência**, não pela propriedade dos dados. As fontes originais e os sistemas de origem continuam soberanos sobre seus dados, documentos, registros, versões e permissões. O Atlas não cria uma fonte de verdade concorrente.

O Atlas poderá localizar, relacionar, contextualizar, analisar e explicar. Não poderá, por conta própria, executar alterações, aprovar decisões, alterar infraestrutura ou substituir a autoridade do CEO, dos módulos, dos owners ou das fontes originais.

### 2. Capacidades de evolução aprovadas

O CEO aprova as seguintes capacidades como direção de produto e trabalho de especificação:

1. **Mapa de Conhecimento:** representar entidades, conceitos, capacidades, módulos, projetos, ferramentas, documentos, decisões e suas relações, com proveniência e distinção entre relações confirmadas e inferidas.
2. **Navegação Inteligente por Contexto:** adaptar descoberta e navegação ao contexto autorizado — escritório, projeto, módulo, assunto, entidade ou documento — preservando a hierarquia e o acesso à fonte original.
3. **Dependency Intelligence:** identificar e explicar dependências entre projetos, ferramentas, módulos, contratos, recursos e entregas; destacar relações críticas, bloqueios e possíveis efeitos em cadeia, sempre com evidência e grau de confiança.
4. **Evidence Explorer:** explorar evidências, fontes, decisões, entregáveis, estados, versões e vínculos de comprovação; permitir rastrear por que uma afirmação ou status é apresentado.
5. **Análise de Arquitetura e Impacto:** antes de qualquer alteração proposta em infraestrutura, analisar quais módulos, projetos, ferramentas, contratos, interfaces, documentos, permissões e entregas poderão ser afetados. Produzir explicação de impacto, dependências, riscos, incertezas e opções — sem executar a mudança nem aprová-la.

Relações inferidas devem ser identificadas como inferidas/hipóteses; relações confirmadas exigem evidência rastreável. Ausência de evidência não equivale a inexistência de relação.

### 3. Arquitetura lógica futura — oito camadas

A arquitetura lógica recomendada e aprovada como direção conceitual é:

1. **Camada de Experiência:** interface executiva e contextual, visualizações, painéis, pesquisa e interação.
2. **Camada Atlas de Navegação:** navegação persistente, rotas, contexto, breadcrumbs, histórico e descoberta.
3. **Camada de Entidades e Relações:** catálogo lógico de entidades, relações, conexões, dependências e grafo de conhecimento.
4. **Camada de Catálogo e Referência das Fontes Canônicas:** índice de referência, Source IDs, escopo, autoridade, localização lógica e vínculo com fontes oficiais.
5. **Camada de Leitura Autorizada, Contratos e Proveniência:** leitura somente conforme autorização efetiva, contratos de acesso, linhagem, origem, transformação e evidência.
6. **Camada de Versões, Auditoria, Validade e Verificação:** histórico de versões, eventos auditáveis, freshness por fonte, estados de consulta, verificação e conflitos.
7. **Camada de Identidade, Permissões, Isolamento e Política:** identidade, escritório/tenant, projeto, classificação, autorização por recurso e atributo, segregação e política fail-closed.
8. **Camada de Sistemas de Origem (Source Systems):** Notion, Dropbox, GitHub e fontes próprias dos projetos, além de outros sistemas que venham a ser aprovados e conectados.

A representação em oito camadas é uma **arquitetura lógica proposta para o futuro produto**. Não é baseline técnico aprovado, arquitetura física, topologia de implantação, autorização de conectores ou decisão de tecnologia. Não determina banco de dados, stack, serviços, APIs, cache, indexadores ou infraestrutura.

### 4. Fronteiras de propriedade e autoridade dos dados

- O Atlas é dono da experiência de navegação e do índice de referência que vier a ser definido, não dos dados originais.
- Cada Source System mantém ownership, autoridade, política de acesso, ciclo de vida e versão de seus próprios dados.
- O índice do Atlas deve apontar para a fonte e registrar referência/proveniência; não deve substituir a fonte nem se tornar repositório soberano por cópia.
- Qualquer leitura depende de autorização vigente da fonte e das políticas do AIO Digital Office.
- Acesso ao índice, ao título, à existência, às relações e aos metadados também está sujeito às regras de segurança e proteção de existência já aprovadas.
- Cache, histórico, grafo, índice ou evidência previamente consultada nunca substituem autorização atual.
- A perda de conexão, falha de autorização ou incerteza deve operar em fail-closed, sem fallback permissivo.
- Nenhuma capacidade de análise concede permissão para escrever, alterar, publicar, executar ou aprovar.

### 5. Evolução do produto — cinco etapas próprias do Atlas

O CEO aprova a seguinte proposta de progressão do produto:

- **N1 — Atlas Documental:** conjunto documental organizado, catálogo canônico, materiais, proveniência básica e navegação inicial.
- **N2 — Atlas Reestruturado:** experiência integrada e consistente, navegação persistente, retorno ao contexto, busca e histórico conforme requisitos aprovados.
- **N3 — Atlas Inteligente:** mapa de conhecimento, navegação contextual e relações entre entidades, com distinção entre informação confirmada e inferida.
- **N4 — Atlas Evidence-Driven:** Evidence Explorer, rastreabilidade de afirmações e estados, evidências, versões, validade e Dependency Intelligence sustentados por fontes.
- **N5 — Atlas Integrado:** leitura autorizada e integração governada com Source Systems aprovados, análise de impacto e atualização conforme contratos e políticas específicos.

Esses níveis N1–N5 constituem uma **escala de evolução do produto Visual Atlas**. Não alteram, substituem nem se confundem com A1 ou qualquer escala institucional de maturidade do AIO Digital Office. Não representam estado atual atingido, nem aprovam automaticamente gates, conectores ou implementação de cada etapa.

### 6. Regras de qualidade e critérios para evolução

- Cada entidade e relação deverá ter identificador, tipo, origem, escopo, estado de confirmação, evidência e data/versão quando disponíveis.
- Distinguir fato de fonte, inferência, hipótese, recomendação e decisão aprovada.
- Cada resultado de análise deve indicar fontes consultadas, fontes não consultadas, limitações, validade e incerteza.
- A análise de impacto deverá listar elementos potencialmente afetados e explicar a relação causal ou a dependência que sustenta cada item.
- Não afirmar impacto confirmado quando houver apenas proximidade temática ou inferência não validada.
- Não classificar uma dependência como bloqueadora sem evidência ou regra explicitada.
- Nenhuma alteração deve ser aplicada pelo Atlas; a saída é informativa e consultiva para decisão humana.
- Respeitar as decisões já registradas sobre catálogo único, navegação, freshness, DEFAULT DENY, RBAC + ABAC + capability grants, isolamento entre escritórios/projetos e soberania das fontes.
- A aprovação desta direção não declara capacidades implementadas, testadas, verificadas tecnicamente ou sincronizadas.

### 7. Ação imediata autorizada

**AÇÃO IMEDIATA:** consolidar esta direção em um blueprint documental do Visual Atlas, incluindo mapa de capacidades, arquitetura lógica de oito camadas, fronteiras de ownership dos dados, dependências entre capacidades e roadmap N1–N5. Em seguida, reconciliar o blueprint com a fonte canônica, a decisão de posicionamento, ARCH-003, Skill operacional e Change Register.

**RESPONSÁVEL:** apoio de documentação/arquitetura do AIO Digital Office; autoridade e aprovação final: CEO. Owner técnico por camada: NÃO INFORMADO / A DEFINIR.

**CRITÉRIO DE CONCLUSÃO:** blueprint registrado e lido de volta nas fontes documentais pertinentes; cinco capacidades descritas; oito camadas e fronteiras de dados explícitas; N1–N5 separados da maturidade A1; dependências e critérios de evolução identificados; nenhum estado técnico indevidamente declarado.

**PRAZO:** não definido.

**DEPENDÊNCIAS:** inventário de entidades e fontes canônicas; identificação de owners e contratos; matriz de autorização por escritório/projeto/fonte; confirmação de quais Source Systems poderão ser consultados em fases futuras.

### 8. Limites de autorização

Esta aprovação autoriza a consolidação e reconciliação documental da direção de evolução. Não autoriza:

- implementação de software, protótipo executável, banco, grafo, indexador ou runtime;
- criação de conectores, credenciais, integrações, sincronização ou ingestão;
- leitura adicional de fontes fora das permissões já concedidas;
- escrita em sistemas de origem ou alteração de infraestrutura;
- contratação, gasto, serviço pago, publicação ou deploy;
- promoção automática de N1–N5 ou declaração de baseline técnico.

Cada fase futura deverá ter escopo, dependências, riscos, custos/entitlements, controles e autorização específica do CEO.

### 9. Estados

- **APPROVED:** direção de evolução, cinco capacidades, arquitetura lógica conceitual de oito camadas, princípio de ownership dos dados e escala N1–N5 aprovados pelo CEO em 2026-11-25.
- **DOCUMENTED:** registro append-only desta decisão.
- **IMPLEMENTED:** não implementado.
- **TESTED:** não testado tecnicamente.
- **VERIFIED:** readback pós-gravação confirmado em 2026-11-25; capacidades, oito camadas, N1–N5, distinção de A1 e fronteira de ownership recuperados nesta fonte.
- **SYNCED:** não realizado.

**Registro relacionado:** AIO-DO-VISUAL-ATLAS-NAV-001 — Experiência Integrada de Navegação — 2026-11-25.

---

## Snapshot integrity note

This is a dated export of the retrieved Notion page. It preserves the source's own decision and maturity statements and does not imply implementation, testing, independent verification or complete synchronization.

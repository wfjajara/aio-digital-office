# AIO-DO-VISUAL-ATLAS-TECH-001 — Arquitetura Técnica Mínima N2 e Comparação de Alternativas — v0.1

# Identificação

- ADR: AIO-DO-VISUAL-ATLAS-TECH-001
- Versão: v0.1 — proposta técnica mínima para N2
- Data: 2026-11-25
- Projeto: AIO Digital Office | Frente: Hub — Arquitetura e Entrega | Pasta: HUB — ARQUITETURA & ENTREGA
- Repositório: wfjajara/aio-visual-atlas
- Autoridade: CEO
- Estado: PROPOSTA DOCUMENTAL — NÃO RATIFICADA COMO STACK OU IMPLEMENTAÇÃO
- Escopo autorizado nesta etapa: preparar arquitetura mínima, comparar alternativas e documentar ADR.
- Implementação, testes, integração e deploy: não autorizados nem realizados por esta ADR.
# 1. Contexto

O repositório dedicado Visual Atlas foi criado e seu README inicial foi lido de volta. O baseline documental N1–N5, a arquitetura lógica ARCH-003, a fundação de entidades/relações/proveniência e o plano de validação N2–N5 já existem.

A maturidade permanece: N1 documental atingido; N2 parcial e não atingido; N3–N5 não atingidos. A criação do repositório não comprova aplicação, runtime, autenticação, persistência, integração ou operação.

O primeiro incremento técnico a considerar é N2: experiência integrada com menu dos dez materiais, navegação, retorno ao contexto, busca e histórico. O protótipo deve ser isolado, local, sem dados reais e sem conexão com Source Systems.

# 2. Decisão arquitetural proposta

**Proposta:** adotar uma arquitetura de protótipo cliente-estático, local-first e sem backend para validar a experiência N2. Manter framework e linguagem em aberto até que escopo de componentes, autoria de conteúdo e ambiente de execução sejam aprovados em decisão técnica própria.

A arquitetura separa quatro preocupações:

1. **Experiência e navegação:** shell da aplicação, menu 01–10, seletor Executivo/Detalhado, Menu/Anterior/Próximo, breadcrumbs, busca e retorno ao contexto.
1. **Catálogo editorial local:** manifesto versionado dos dez materiais, metadados mínimos, rótulos de estado, data de corte e links para fontes canônicas. É referência curada, não espelho integral nem fonte de verdade.
1. **Estado de navegação:** material, modo, consulta e trilha representados por URL/estado de interface; histórico nativo do navegador para retorno/avanço. Não armazenar credenciais, dados pessoais ou conteúdo sensível.
1. **Fronteira de adaptadores de fonte:** interfaces conceituais futuras, não implementadas em N2. Qualquer leitura futura dependerá de contratos, autorização atual na fonte, escopo, proveniência, freshness, auditoria e fail-closed, conforme N5.
# 3. Escopo funcional mínimo N2

## Incluído

- Um único shell de navegação para os dez materiais canônicos.
- Ordem fixa 01 → 02 → 03 → 04 → 05 → 06 → 07 → 08 → 09 → 10.
- Navegação circular: Anterior do 01 abre 10; Próximo do 10 abre 01.
- Menu, Anterior e Próximo como ações funcionais.
- Seletor Executivo/Detalhado que preserva o material atual.
- Breadcrumb/contexto com material e modo.
- Busca local no catálogo/metadados editoriais incluídos no protótipo.
- Retorno ao contexto e histórico por URL e histórico nativo do navegador.
- Estado explícito de fonte, data de corte e classificação: confirmado, declarado/histórico, inferido, divergente ou não verificado.
- Layout responsivo e acessibilidade básica: teclado, foco visível, nomes acessíveis, contraste e estrutura semântica.
- Dados demonstrativos sintéticos e não sensíveis, quando necessários.
## Fora de escopo

- Login, MFA, identidade, RBAC/ABAC, capability grants ou enforcement de autorização.
- Conectores, APIs, webhooks, sincronização, ingestão ou leitura ao vivo de Notion, Box, Dropbox, GitHub ou outros Source Systems.
- Banco de dados, grafo persistente, indexador, embeddings, busca semântica ou LLM.
- Evidence Explorer operacional, Dependency Intelligence runtime ou cálculo automático de impacto.
- Escrita em fontes originais, aprovação de decisões, execução de workflows ou orquestração de agentes.
- Telemetria, analytics, billing ou operação multi-tenant real.
- Hospedagem pública, publicação, deploy ou domínio.
- Dados reais, credenciais, tokens ou conteúdo classificado.
# 4. Arquitetura lógica mínima

Fluxo: Usuário → App Shell → Navigation Controller → Local Catalog → Material Renderer → Provenance Label.

A busca consulta somente o catálogo local. A abertura de um link de fonte leva o usuário à fonte original, onde a autorização é aplicada pelo sistema de origem. O protótipo não faz proxy nem contorna permissões.

# 5. Comparação de alternativas tecnológicas

A comparação avalia adequação ao N2 e compromisso arquitetural; não é benchmark nem decisão final de stack.

**Recomendação:** manter o desenho independente de framework. Quando houver autorização específica para codificar, escolher entre HTML/CSS/JS nativos (se a prova permanecer pequena) e Vite + React + TypeScript (se a experiência exigir componentes reutilizáveis, testes e evolução contínua). Next.js e plataformas hosted ficam fora da primeira decisão.

**Decisão de stack: ADIADA.** Nenhuma tecnologia foi escolhida ou aprovada por este documento.

# 6. Requisitos não funcionais e guardrails

- Portabilidade: artefato local e estático; sem dependência obrigatória de serviço pago ou fornecedor.
- Segurança: sem segredos, tokens, dados pessoais, dados reais de clientes ou conteúdo restrito.
- Privacidade: sem telemetria ou analytics na primeira versão.
- Isolamento: nenhum acesso a outros repositórios, sistemas ou pastas.
- Autoridade: o Atlas não autoriza acesso nem substitui o controle da fonte.
- Fail-closed futuro: qualquer integração deverá negar quando identidade, autorização, escopo, versão, freshness ou proveniência não puderem ser confirmados.
- Integridade editorial: conteúdo derivado aponta fonte, data de corte e estado; divergências não são apagadas.
- Acessibilidade: navegação por teclado, foco, semântica e responsividade com critérios verificáveis.
- Qualidade: testes de componentes e navegação definidos antes da implementação; E2E e revisão de segurança são gates posteriores.
# 7. Estratégia de conteúdo

- O catálogo local contém somente referências necessárias: ID editorial, número, título, resumo curto, modo disponível, URL da fonte, data de corte e estado.
- O conteúdo integral permanece nas fontes canônicas; não copiar automaticamente páginas privadas para o bundle.
- Os dez materiais não são dez aplicações independentes.
- Conteúdo demonstrativo deve ser sintético ou explicitamente autorizado.
- IDs locais não são IDs persistentes do Knowledge Graph e não equivalem a atlas_entity_id ou atlas_relation_id.
- A estrutura editorial poderá ser substituída por leitura autorizada futura sem reescrever a navegação; nenhum contrato de API está aprovado nesta ADR.
# 8. Plano de validação N2

Todos os casos estão **NOT RUN**. São critérios propostos, não resultados de teste.

N2 só poderá ser declarado atingido após implementação autorizada, testes aplicáveis, evidências, readback do artefato e aceite explícito segundo os gates definidos. Esta ADR não promove maturidade.

# 9. Decisões e gates ainda necessários

1. Ratificação da ADR técnica e decisão do CEO sobre arquitetura proposta/stack, quando as alternativas forem suficientes.
1. Autorização específica para criar arquivos e estrutura de aplicação no repositório.
1. Definição de execução local e navegadores/dispositivos de referência; sem deploy.
1. Confirmação dos resumos/metadados dos dez materiais que podem ser empacotados localmente.
1. Confirmação dos testes N2 e das evidências exigidas antes de promover maturidade.
Nenhum gate acima é presumido concluído.

# 10. Consequências

**Positivas:** reduz risco de escolher backend, banco ou hosting prematuramente; permite validar N2 isoladamente; preserva as fontes originais; facilita substituir a implementação sem alterar os contratos de navegação.

**Trade-offs:** busca limitada ao conteúdo local; sem estado sincronizado entre usuários/dispositivos; sem autenticação real; atualização editorial/manual; não comprova N3–N5.

# 11. Estado e conclusão

- Preparação da arquitetura mínima: IMPLEMENTED como documento.
- Comparação de alternativas: IMPLEMENTED como análise documental.
- Decisão de stack: DEFERRED / NÃO APROVADA.
- ADR: PROPOSTA DOCUMENTAL, aguardando ratificação do conteúdo técnico e decisão posterior de stack.
- Código de aplicação: não criado.
- TESTED: não realizado.
- VERIFIED: pendente de readback.
- SYNCED: não realizado.
**Próxima ação documental:** consolidar matriz de decisão da stack e contrato editorial do catálogo; depois submeter escolha técnica explícita. Nenhuma implementação técnica é iniciada por esta ADR.

# 12. Fontes de referência

- AIO Digital Office — Atlas Visual do Projeto — Escopo e Registro v1.0
- AIO-DO-ATLAS-ARCH-003 — Arquitetura Transversal do AIO Atlas — v0.3 — Draft para Revisão do CEO
- AIO-DO-ADR-ATLAS-001 — Decisão de Posicionamento do AIO Atlas — 2026-11-09
- AIO-DO-VISUAL-ATLAS-SK-001 — Visual Atlas Operation & Continuity v0.1
- AIO-START-PORTAL-SPEC-001 — AIO Start & Unified Portal Functional Specification v0.1
- AIO-DO-HUB — Change Register & Evidence Ledger 001
- GitHub — aio-visual-atlas
# 13. Matriz qualitativa de decisão de stack e contrato editorial do catálogo — adendo v0.1

## 13.1 Matriz de decisão sem pontuação artificial

**Regra de decisão:** não selecionar por popularidade ou preferência abstrata. A stack só será proposta quando um spike técnico autorizado demonstrar requisitos concretos, custos/dependências, acessibilidade, testes, portabilidade e manutenção. Qualquer custo, serviço pago ou hosting externo interrompe o fluxo e exige aprovação específica.

## 13.2 Contrato editorial do catálogo local — proposta

O catálogo N2 é um pacote editorial local e versionado. Não é banco de dados, Knowledge Graph, índice de busca global, fonte de verdade ou sincronizador.

**Restrições:**

- Não incluir corpo integral de páginas privadas por padrão.
- Não incluir dados pessoais, segredos, tokens, credenciais, conteúdo SENSITIVE ou UNKNOWN.
- Não incluir título, resumo, contagem ou relação protegidos sem autorização; metadados também podem revelar informação.
- Não tratar source_version ou source_cutoff_date ausentes como atuais.
- material_id e slug identificam apenas entradas do catálogo N2; não são IDs persistentes do grafo N3.
- O catálogo é atualizado manualmente; não há sincronização automática.
- A abertura da fonte original transfere a navegação ao sistema de origem, que mantém autenticação e autorização.
- Campo desconhecido permanece null/UNKNOWN; não inventar preenchimento.
## 13.3 Validação editorial do catálogo

Antes de qualquer inclusão:

1. Confirmar fonte canônica e URL.
1. Confirmar se título e resumo podem ser exibidos no pacote local.
1. Confirmar classificação e autorização de divulgação pelo owner competente; se desconhecido, não incluir.
1. Registrar versão e data de corte apenas quando sustentadas.
1. Validar unicidade de navigation_number e material_id.
1. Confirmar que os dez itens seguem a ordem oficial e que navegação circular não depende da ordem de produção.
1. Executar validação de schema e revisão manual antes de empacotar.
**Estado:** contrato editorial PROPOSTO; catálogo ainda não criado; nenhuma classificação ou autorização de conteúdo presumida.

## 13.4 Gate para seleção da stack

A decisão futura deverá registrar requisitos N2 cobertos por cada alternativa, spike e resultados reproduzíveis, dependências/licenças, build e execução local, acessibilidade, testes automatizados, portabilidade, manutenção, custos e dependências externas, além da decisão explícita do CEO.

Até esse gate, stack DEFERRED; sem instalação de dependências, criação de scaffold ou código de aplicação.

# 14. Especificação editorial dos dez materiais — blueprint N2 v0.1

## 14.1 Princípios de publicação

Este blueprint define o que a experiência N2 deverá apresentar e como organizar o conteúdo, mas **não autoriza a cópia automática dos documentos-fonte para o repositório**. A página canônica e suas fontes continuam soberanas. O catálogo poderá inicialmente conter apenas identificadores locais, número, título, rota e link para a fonte, desde que a exibição desses metadados seja permitida.

Para cada material, a interface deverá distinguir:

- **Resumo Executivo:** finalidade, estado/documento de referência, decisão ou informação principal, alertas e próxima ação, quando comprovados.
- **Visão Detalhada:** escopo, componentes, relações, decisões, fontes, evidências, dependências, riscos, lacunas e histórico pertinente.
- **Referência de origem:** link para a fonte canônica e data/versão somente quando confirmadas.
- **Classificação:** PUBLIC, INTERNAL, RESTRICTED, SENSITIVE ou UNKNOWN. UNKNOWN não é publicável no pacote local.
- **Proveniência:** CONFIRMED, DECLARED_HISTORICAL, INFERRED, DIVERGENT ou UNVERIFIED. A classificação não é inferida por aparência ou por presença no Notion.
## 14.2 Blueprint por material

## 14.3 Estrutura de página de material

Cada material deverá seguir a mesma estrutura de interface, com seções omitidas quando não aplicáveis, nunca preenchidas por suposição:

1. Identificação: número, título, slug local, data de corte.
1. Propósito e escopo.
1. Resumo Executivo.
1. Visualização/síntese principal (apenas se houver conteúdo autorizado e evidência).
1. Estado atual: APROVADO, PROPOSTO, IMPLEMENTADO, TESTADO, VERIFICADO, SINCRONIZADO, conforme cada objeto e sem equivalência entre estados.
1. Componentes/entidades e relações.
1. Decisões e autoridade.
1. Fontes e proveniência.
1. Evidências, validade e divergências.
1. Dependências, riscos e bloqueios.
1. Pendências e próxima ação.
1. Histórico de alterações.
1. Limitações e itens não verificados.
1. Links de retorno e navegação Menu/Anterior/Próximo.
## 14.4 Conteúdo mínimo seguro do catálogo

Até a classificação e autorização de publicação serem verificadas, o catálogo local fica limitado ao seguinte modelo editorial, ainda não materializado em arquivo:

- catalog_schema_version
- catalog_revision
- material_id local
- navigation_number
- slug
- title, somente após confirmação de que o título pode ser exibido localmente
- canonical_source_url, somente se o link puder ser compartilhado no contexto do app
- provenance_state
- display_classification
- reviewed_at
Resumo, palavras-chave, modos disponíveis, versão da fonte, data de corte e referências de conteúdo somente poderão ser adicionados após validação de fonte, atualidade e autorização. Se a classificação ou permissão for UNKNOWN, o campo/registro não entra no bundle; a interface pode apresentar uma mensagem neutra de indisponibilidade sem revelar a existência de metadado restrito.

## 14.5 Critérios editoriais de aceite

- Os dez materiais seguem a ordem canônica numérica, independente da ordem de produção.
- Cada título corresponde exatamente ao nome oficial validado.
- Resumos não criam decisões, autoridades, estados ou métricas ausentes nas fontes.
- Toda afirmação variável aponta para fonte e data/versão quando disponíveis.
- Propostas, declarações históricas, inferências, divergências e fatos confirmados são visualmente distinguíveis.
- Links não contornam autenticação nem expõem metadados protegidos.
- O modo Executivo resume o Detalhado sem contradizê-lo nem apagar ressalvas.
- O modo Detalhado mantém histórico, fontes, evidências e incerteza.
- Navegação circular e retorno não alteram conteúdo ou autoridade das fontes.
- Nenhum conteúdo UNKNOWN/SENSITIVE ou sem autorização é empacotado.
# 15. Protocolo de seleção da stack — decisão baseada em evidências v0.1

## 15.1 Requisitos eliminatórios

Uma alternativa será excluída se:

- exigir serviço pago, trial, contrato, hospedagem ou integração externa para o protótipo N2;
- exigir backend, banco, autenticação ou credenciais sem necessidade demonstrada;
- impedir execução local e build reproduzível;
- introduzir lock-in incompatível com a portabilidade exigida;
- não permitir testes observáveis dos fluxos essenciais;
- exigir incluir dados reais ou metadados protegidos para demonstrar a experiência.
## 15.2 Critérios de comparação e evidência exigida

## 15.3 Regras condicionais de escolha

- **HTML/CSS/JS nativos** será a opção preferida se menu, rotas simples, histórico nativo, busca local e modos puderem ser implementados de forma clara, testável e acessível sem framework e sem complexidade manual excessiva.
- **Vite + React + TypeScript** será a opção preferida se a prova técnica mostrar necessidade real de componentes reutilizáveis, estado mais complexo, rotas estruturadas e testes de componentes que compensem o custo de toolchain e dependências.
- **Next.js** só volta à avaliação se surgir requisito server-side aprovado e demonstrado, que não possa ser atendido por alternativa mais simples. Não é necessário para o protótipo local N2 proposto.
- **Low-code/hosted** só volta à avaliação se houver requisito de produtividade demonstrável, portabilidade e exportação verificadas, sem lock-in impeditivo e sem custo/integração não aprovados.
## 15.4 Gate de decisão e registro

A seleção deverá ser registrada em nova revisão da ADR, contendo:

1. requisito concreto que motivou a escolha;
1. alternativas eliminadas e razões;
1. prova técnica autorizada e resultado reproduzível;
1. versões de runtime/toolchain/dependências e licenças;
1. execução local, build e teste;
1. evidência de acessibilidade, portabilidade, privacidade e ausência de chamadas externas;
1. custos confirmados;
1. riscos e estratégia de substituição;
1. decisão explícita do CEO.
**Estado do protocolo:** DOCUMENTADO. **Spike:** não executado. **Stack:** DEFERRED. Nenhuma dependência foi instalada e nenhum código foi criado.

# 16. Parecer de seleção tecnológica e catálogo de referência — 2026-11-25

## 16.1 Resultado da avaliação documental

Com base no escopo N2 atualmente documentado — experiência estática/local, dez materiais, menu e navegação circular, alternância Executivo/Detalhado, breadcrumbs, busca local, URL/histórico, proveniência e acessibilidade básica — a alternativa com melhor aderência inicial é **HTML + CSS + JavaScript nativos, sem framework e sem dependências externas**.

**Justificativa:**

- O protótipo N2 não possui requisito server-side, autenticação própria, persistência remota ou integração.
- A navegação pode utilizar URLs/hash e APIs nativas do navegador; o catálogo pode ser um módulo local versionado.
- A experiência é delimitada e predominantemente de leitura/navegação; não há evidência atual de complexidade de estado que exija React.
- A opção reduz toolchain, dependências, superfície de atualização e lock-in.
- A portabilidade é alta e o artefato pode ser servido localmente como arquivos estáticos.
- Vite + React + TypeScript permanece alternativa válida caso um spike autorizado demonstre que componentização, estado, roteamento ou testes justificam a toolchain adicional.
**Limite da conclusão:** trata-se de parecer documental comparativo, não de resultado de spike. Nenhuma execução, build, teste, verificação de compatibilidade em navegador ou validação de acessibilidade foi realizada. Portanto, a recomendação não equivale a seleção final nem a stack APPROVED.

## 16.2 Recomendação submetida ao CEO

**PROPOSTA:** adotar HTML/CSS/JavaScript nativos como stack inicial do protótipo isolado N2, sem dependências, backend, dados reais, conectores, autenticação, hosting externo ou deploy. Antes de qualquer código, realizar um spike local mínimo e reversível, após a seleção explícita da stack pelo CEO.

Alternativa de contingência: se a prova técnica revelar limitações objetivas para os requisitos de componentes, estado ou testes, interromper o spike e submeter comparação atualizada com Vite + React + TypeScript. Não migrar nem adicionar dependências automaticamente.

**Decisão do CEO:** AGUARDANDO RATIFICAÇÃO ESPECÍFICA DA STACK. A aprovação desta etapa documental não será interpretada como autorização para escrever código, instalar dependências ou executar o spike.

## 16.3 Registro de referência dos dez materiais — não é catálogo publicável

Para rastreabilidade editorial, o mapa abaixo identifica os dez itens e suas seções de origem na página canônica. É um índice interno de planejamento documental; **não deve ser copiado para o bundle do aplicativo** enquanto classificação e autorização de exposição dos metadados não forem confirmadas.

**Nota de reconciliação:** IDs editoriais históricos não devem ser tratados como IDs persistentes do Knowledge Graph nem como chaves finais do catálogo local. A navegação numérica acima é a sequência canônica atual; versões históricas podem ter numeração de produção diferente.

## 16.4 Classificação e autorização de conteúdo — resultado

A fonte canônica confirma que os materiais são documentação do AIO Digital Office, mas a leitura realizada nesta etapa não estabelece uma classificação explícita e uniforme de publicação local para título, resumo, contagem, metadados ou conteúdo de cada um dos dez materiais. Também não foi identificada, nesta verificação, uma autorização específica de exposição desses metadados em um bundle independente.

Consequentemente:

- classificação por material/campo: UNKNOWN / NÃO CONFIRMADA;
- autorização de exposição local: NÃO CONFIRMADA;
- cópia de títulos, resumos, termos de busca, metadados ou corpos para o bundle: BLOQUEADA até validação;
- conteúdo real no protótipo: não permitido nesta etapa;
- fixtures sintéticas: podem ser consideradas em spike futuro autorizado, sem reproduzir conteúdo privado.
**Resultado:** o índice interno de referência foi documentado, mas nenhum catálogo publicável foi criado e nenhum dado foi adicionado ao repositório.

## 16.5 Estado e próximo gate

- Parecer documental de stack: IMPLEMENTED.
- Recomendação HTML/CSS/JavaScript nativos: PROPOSED.
- Stack final: AGUARDANDO RATIFICAÇÃO DO CEO.
- Spike: NÃO AUTORIZADO / NÃO EXECUTADO.
- Catálogo publicável: BLOQUEADO por classificação/autorização não confirmadas.
- Código/dependências: nenhum criado/instalado.
- Testes/build: NOT RUN.
- Próximos gates independentes: (1) ratificação específica da stack; (2) autorização de spike local; (3) validação de classificação e autorização dos metadados antes de qualquer empacotamento.
# 17. Ratificação da stack inicial N2 — 2026-11-25

**Decisão do CEO:** APROVADO — HTML + CSS + JavaScript nativos, sem framework e sem dependências externas, como stack inicial proposta para o protótipo local do Visual Atlas N2.

**Escopo da ratificação:** escolha tecnológica inicial e orientação arquitetural para protótipo estático/local. A decisão não autoriza, por si só, instalação de ferramentas/dependências, criação de código, execução de spike, uso de dados reais, empacotamento de metadados privados, serviços pagos, hosting, integração ou deploy.

**Condições preservadas:**

- execução local e artefato estático;
- catálogo desacoplado da interface;
- conteúdo sintético apenas em eventual spike, até que classificação e autorização de conteúdo real sejam confirmadas;
- nenhuma chamada externa, telemetria ou integração;
- portabilidade e substituibilidade;
- se a prova técnica revelar limitação material, interromper e submeter nova decisão antes de introduzir framework ou dependências.
**Estados:** stack APPROVED; implementação NÃO INICIADA; spike AGUARDANDO AUTORIZAÇÃO ESPECÍFICA; TESTED não realizado; VERIFIED não aplicável à execução; SYNCED não realizado.

**Próximo gate:** autorização específica para executar spike local mínimo e reversível, sem dependências externas, usando somente fixtures sintéticas e sem publicar/deployar.

# 18. Spike local N2 — primeiro artefato estático — 2026-11-25

**Execução autorizada:** spike mínimo em HTML + CSS + JavaScript nativos, sem framework/dependências externas, usando fixtures sintéticas. O trabalho foi isolado em branch privada `spike/n2-static-prototype-2026-11-25` do repositório `wfjajara/aio-visual-atlas`; a branch `main` não foi alterada.

**Artefatos:**

- `spike/n2/index.html` — shell semântico e acessível, com links locais para os assets.
- `spike/n2/styles.css` — layout responsivo e estilos nativos.
- `spike/n2/app.js` — dez fixtures sintéticas, menu, busca local, alternância Executivo/Detalhado, breadcrumbs e navegação circular Anterior/Próximo.
**Validações executadas:**

- Leitura de retorno dos três arquivos no GitHub: concluída.
- Sintaxe JavaScript com `node --check`: PASS.
- Contagem de fixtures: 10.
- Verificação estática de referências DOM usadas pelo JS: nenhum ID ausente.
- Verificação de dependências externas no JS: nenhuma importação/requisição de biblioteca identificada.
**Limites:** não houve execução em navegador, teste funcional E2E, teste de acessibilidade automatizado, validação visual em dispositivos, build, teste de integração ou deploy. O spike não implementa autenticação, autorização, persistência, histórico real, conectores, grafo, Evidence Explorer, Dependency Intelligence ou sync. Não contém metadados nem conteúdo dos dez materiais canônicos.

**Estados:** spike IMPLEMENTED na branch isolada; validações estáticas TESTED (escopo acima); funcionamento em navegador NÃO TESTADO; VERIFIED funcionalmente não; SYNCED não. Merge em `main` e qualquer evolução além do spike não autorizados por este registro.

**Evidência Git:** commit final da branch `92e1a09f834217e37eff2df4cfb73351778d321e`. Readback dos arquivos confirmou os conteúdos publicados na branch privada.


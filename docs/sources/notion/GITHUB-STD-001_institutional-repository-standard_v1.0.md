# GITHUB-STD-001 — Institutional Repository Standard v1.0

**Source:** Notion  
**Source ID:** `40efd84ad77781c9885be187713d620b`  
**Source URL:** https://app.notion.com/p/40efd84ad77781c9885be187713d620b  
**Observed from source:** 2026-12-06T02  
**Decision / document state:** DOCUMENTADO — baseline institucional; validação final de owners e nomes pendente  
**Snapshot date:** 2026-12-06  
**Authority:** Original Notion page remains the source of truth. This file is an additive snapshot for engineering/documentation consumption.

---

**ID:** GITHUB-STD-001
**Estado:** DOCUMENTADO — baseline institucional; validação final de owners e nomes pendente
**Escopo:** repositório institucional, 14 módulos centrais, serviços compartilhados e produtos/ventures
**Autoridade:** CEO; este padrão não autoriza criação/migração/configuração externa.

## 1. Princípios

1. Um módulo tecnicamente autônomo possui um repositório canônico próprio, após validação do seu limite funcional.
2. O repositório institucional `aio-digital-office` mantém arquitetura global, catálogo, padrões, ADRs, contratos, dependências, ownership e evidências; não absorve todo o código dos módulos.
3. Produtos e ventures mantêm repositórios separados dos módulos centrais.
4. Single source of truth por artefato; cópias e espelhos são identificados.
5. Integrações somente por contratos explícitos, com dados, permissões, compatibilidade e owners definidos.
6. Evidence-first: nenhum status de implementação, teste, segurança, release ou operação sem evidência verificável.
7. Preservar histórico, commits, branches, tags, issues, releases e proveniência.
8. Universal Tool Freedom: o padrão não impõe fornecedor, framework, cloud ou stack não aprovada.
9. Segurança por padrão: least privilege, proteção de segredos, revisão de dependências, isolamento e trilha de auditoria.
10. Não criar arquivos vazios para aparentar conformidade.

## 2. Classes de repositório

- **INSTITUTIONAL:** arquitetura e governança global do AIO Digital Office.
- **CORE\_MODULE:** um dos 14 módulos oficiais, com responsabilidade funcional autônoma.
- **SHARED\_SERVICE:** capacidade compartilhada que não é um dos 14 módulos; deve ter owner, contrato e justificativa próprios.
- **PRODUCT\_VENTURE:** produto, empresa ou venture com identidade/ciclo de vida próprios.
- **EXPERIMENT:** protótipo ou prova de conceito, com escopo e prazo/critério de promoção.
- **LEGACY\_ARCHIVE:** ativo histórico mantido para rastreabilidade, sem inferência de prontidão operacional.

Não classificar um repositório como módulo apenas pelo nome ou por conter código.

## 3. Identidade e convenção de nomes

- Institucional: `aio-digital-office` (nome-alvo; ainda não localizado na conta/organizações consultadas).
- Módulos: `aio-<module-slug>`, nomes-alvo da matriz de arquitetura.
- Produtos/ventures: nome próprio do produto/venture, sem prefixo obrigatório.
- Shared services: nome funcional claro, com prefixo AIO somente quando necessário para evitar colisão.
- Não renomear nem criar repositórios até checar colisões, disponibilidade, ownership, escopo e aprovação específica.

## 4. Estrutura documental mínima

Aplicar conforme a natureza do repositório; não criar placeholders vazios.

```txt
/
  README.md
  CHANGELOG.md                 # quando houver releases/versionamento
  LICENSE                      # somente após decisão de licenciamento
  CODEOWNERS                   # quando owners estiverem formalmente definidos
  .github/
    ISSUE_TEMPLATE/
    PULL_REQUEST_TEMPLATE.md
    workflows/
  docs/
    architecture/
    decisions/
    security/
    operations/
    testing/
    releases/
  src/                         # se houver código executável
  tests/                       # se houver código testável
  schemas/                     # se houver contratos/esquemas
```

README obrigatório: finalidade, classe, limites, status real, fonte canônica, owners por função, setup, comandos disponíveis, dependências, segurança, testes e links de evidência. Não listar pessoas/agentes como owners ativos sem designação/ativação verificável.

## 5. Documentos e contratos

- `README.md`: cartão de identidade e status.
- `ARCHITECTURE.md` ou `docs/architecture/`: limites, componentes, fluxos, dados e trust boundaries.
- `docs/decisions/ADR-*.md`: decisão, estado (proposta/aprovada/ratificada), owner, contexto, opções, consequências, evidência e data.
- `docs/security/`: classificação de dados, threat model, controles, segredos e riscos.
- `docs/operations/`: execução, observabilidade, backup, recuperação, incidentes e runbooks.
- `docs/testing/`: estratégia, comandos, ambiente, fixtures, resultados e limitações.
- Contratos de API/eventos/dados: versão, owner produtor/consumidor, autenticação/autorização, compatibilidade, erros, idempotência, limites e critérios de readback.

## 6. Branches, PRs e releases

- Branch principal declarada; branches de trabalho com finalidade e ciclo de vida claros.
- Alterações relevantes via PR revisável; não assumir merge automático.
- Proteção de branch e regras de revisão proporcionais ao risco; configurar somente após aprovação específica.
- CI deve executar build, lint/typecheck quando aplicável, testes, segurança/dependências e validação de contratos.
- Releases devem identificar tag imutável, commit SHA, changelog, artefatos, testes, riscos e rollback.
- Não usar "release" para um commit sem pacote e critérios de release definidos.

## 7. Segurança e configuração

- Nunca versionar tokens, chaves, credenciais, dados pessoais ou datasets operacionais.
- Usar secret stores aprovados; documentar somente nomes de variáveis, nunca valores.
- Revisar permissões, workflows, dependências, actions pinning, exposição de endpoints, CORS, autenticação, rate limiting e artefatos.
- Não conectar Neon; referências existentes a Neon devem ser tratadas como achado de conformidade e bloqueio de execução, não como autorização para conexão.
- Não modificar visibilidade, colaboradores, secrets, environment variables ou regras de proteção sem autorização específica.

## 8. Ownership e governança

Cada repositório registra: owner funcional, owner técnico, Security/Risk reviewer, QA reviewer, autoridade de aprovação, dependências e consumidores. Papéis digitais são funções propostas até que agentes/pessoas sejam efetivamente designados e verificados. CEO permanece autoridade final para decisões reservadas.

## 9. Versionamento e preservação

- Versionar contratos e APIs; mudanças incompatíveis exigem ADR, plano de migração, compatibilidade e rollback.
- Preservar commits e histórico durante qualquer migração.
- Nunca sobrescrever silenciosamente fonte canônica; usar branches, PRs e registros aditivos.
- Toda migração exige inventário de origem/destino, hash, contagem, mapeamento, plano de reversão e readback independente.

## 10. Estados normativos

`PROPOSED`, `APPROVED`, `DOCUMENTED`, `IMPLEMENTED`, `TESTED`, `VERIFIED`, `BLOCKED`, `NOT_EVALUABLE`, `NOT_STARTED`. Aprovação/documentação não prova implementação; CI verde não prova prontidão de produção.

## 11. Gates

Criação, renomeação, transferência, mudança de visibilidade/permissões, migração, secrets, workflows privilegiados, merge, publicação, deploy e produção exigem autorização específica quando aplicável. Esta v1.0 é um padrão documental proposto para revisão/ratificação; não executa nenhuma dessas ações.

## 12. Critérios de adoção

Inventário completo; owner e classe definidos; padrão aplicado em template validado; contratos e dependências rastreáveis; segurança/QA documentados; CI testada; readback independente; catálogo institucional atualizado.

## Governance reconciliation addendum — 2026-11-03

This standard is subordinate to the CEO-approved **AIO Digital Office — Master Architecture & Repository Governance v1.0** (Dropbox Paper ID `id:R0dSpLSZfuUAAAAAAAACnw`, revision 2), including `DEC-AIO-REPO-2026-11-03-001`. The approved source is the governing repository-architecture baseline; this document translates it into an engineering standard and does not supersede it.

- Default: one technically autonomous module, one canonical repository.
- Exception: modules may be grouped or split after documented evaluation of boundaries, dependencies, ownership and maturity, with a recorded decision. The current 14-module count does not mechanically authorize 14 new repositories.
- The nine historical target names in the approved governance source remain target names, not proof of repository existence or implementation. `aio-sma` is a shared architecture/core-services candidate, not an additional central module.
- Candidate slugs for modules 9–14 in GITHUB-AUDIT-001 remain proposals pending ownership, collision, boundary and CEO validation.
- `aio-digital-office` remains the proposed institutional master repository; it was not found in the connected owner/org listing and was not created.

**Status:** this standard is DOCUMENTED as a derived draft baseline; final technical validation and CEO ratification of its detailed engineering rules remain pending. All creation, migration, rename, visibility, permission, merge and deployment gates in the approved governance source remain unchanged.

## Ratificação CEO — arquitetura multi-repositório com governança centralizada — 2026-11-26

**Status:** APPROVED — decisão explícita do CEO nesta conversa. Esta ratificação adota a direção arquitetural recomendada e orienta a evolução do padrão; não equivale a IMPLEMENTED, TESTED, VERIFIED ou SYNCED nos repositórios GitHub.

**Decisão arquitetural:** adotar **Multi-Repository Architecture com Governança Centralizada**. Não adotar um monorepositório único para todos os negócios e não criar automaticamente 14 repositórios por causa da existência de 14 módulos.

### 1. Taxonomia de organização do ecossistema

A arquitetura global manterá um catálogo central e classificará cada ativo conforme sua responsabilidade real:

- **GLOBAL\_ARCHITECTURE / INSTITUTIONAL:** arquitetura global, governança, catálogo de repositórios, padrões, ADRs, contratos, dependências e evidências. O repositório institucional aio-digital-office é o destino lógico desta classe; seu conteúdo atual e sua autonomia técnica serão avaliados antes de qualquer expansão.
- **TRANSVERSAL\_CAPABILITY / SHARED\_SERVICE:** capacidade reutilizável que atende mais de um módulo ou produto, sem ser automaticamente um dos 14 módulos.
- **FUNCTIONAL\_MODULE / CORE\_MODULE:** módulo funcional da arquitetura AIO. Só recebe repositório próprio quando sua autonomia técnica, fronteiras, dependências, ownership e ciclo de desenvolvimento justificarem.
- **INDEPENDENT\_PRODUCT:** produto com identidade, código-fonte e ciclo de vida próprios.
- **VENTURE\_COMPANY / PRODUCT\_VENTURE:** negócio ou empresa do portfólio com governança, ativos e ciclo de vida próprios; pode conter um ou mais produtos e repositórios, sem exigir correspondência um-para-um.
- **TEMPORARY\_EXPERIMENT / EXPERIMENT:** protótipo ou prova de conceito com hipótese, escopo, responsável, critério de avaliação e decisão de promoção, integração ou encerramento. Preservar evidências e histórico.

As categorias descrevem responsabilidades e ciclo de vida; não implicam que cada categoria ou módulo exija um repositório separado. A decisão de criar, agrupar ou separar repositórios será baseada em autonomia técnica, dependências, ciclo de desenvolvimento/entrega, limites de segurança, ownership e custo de manutenção.

### 2. Regra de decisão para repositórios

Manter um repositório próprio quando houver combinação suficiente de: fonte canônica distinta; build/teste/release independente; fronteira técnica e de dados clara; dependências e contratos controláveis; ciclo de evolução próprio; e responsabilidade identificável.

Agrupar quando os componentes forem fortemente acoplados, compartilharem ownership e cadência de release, e mudanças atômicas entre eles forem frequentes e mais seguras do que a separação.

Separar quando a autonomia, segurança, escala, ciclo de release ou governança justificarem a fronteira. Toda exceção será documentada em ADR e catálogo.

### 3. Princípios obrigatórios

- aio-digital-office mantém governança e arquitetura global; não absorve indiscriminadamente o código dos produtos.
- Um único source of truth por artefato, com referências explícitas entre repositórios.
- Nenhum repositório novo apenas para preencher a lista dos 14 módulos.
- Preservação integral de histórico, commits, branches, tags, issues, PRs e proveniência em futuras migrações.
- Contratos explícitos entre capacidades, módulos, produtos e ventures.
- Segurança por padrão, least privilege e evidências antes de declarar prontidão.
- Nenhuma criação, renomeação, transferência, migração, mudança de visibilidade/permissões, alteração de secrets/workflows, merge, publicação ou deploy é autorizada por esta decisão geral; cada ação permanece sujeita aos gates específicos e às regras do Agent Operating Guide.

### 4. Critério de conclusão da arquitetura

Catálogo de todos os repositórios e ativos conhecidos; classe e escopo atribuídos; fonte canônica identificada ou marcada como não reconciliada; dependências e fronteiras mapeadas; exceções e riscos registrados; padrão de criação/README/ADR definido; e plano de mudança por repositório preparado antes de qualquer alteração externa.

**Responsável:** assistente — coordenação técnica, arquitetura, inventário, reconciliação, padronização, plano e verificação. CEO — decisões institucionais e aprovações reservadas.

**Fonte:** decisão explícita do CEO nesta conversa, 2026-11-26: adoção da arquitetura multi-repositório com governança centralizada e delegação da coordenação técnica ao assistente.

## Taxonomia de portfólio — esclarecimento aprovado pelo CEO — 2026-11-26

Esta taxonomia complementa as classes técnicas de repositório da seção 2. A classificação do ativo de portfólio e a classe técnica do repositório são campos relacionados, mas não equivalentes.

| Categoria do ecossistema | Significado | Classe técnica possível |
| --- | --- | --- |
| GLOBAL\_ARCHITECTURE | Arquitetura, governança e catálogo global do AIO Digital Office | INSTITUTIONAL |
| TRANSVERSAL\_CAPABILITY | Capacidade compartilhada entre módulos/produtos, sem identidade de negócio autônoma | SHARED\_SERVICE; excepcionalmente CORE\_MODULE se o registro oficial assim definir |
| FUNCTIONAL\_MODULE | Um dos 14 módulos funcionais, com fronteiras e mandato próprios | CORE\_MODULE quando houver autonomia técnica suficiente; pode compartilhar repositório se houver acoplamento justificado |
| INDEPENDENT\_PRODUCT | Produto com usuário/proposta de valor, fonte de código e ciclo de evolução próprios | PRODUCT\_VENTURE |
| VENTURE\_COMPANY | Empresa/venture com identidade e ciclo de vida empresarial próprios; pode possuir vários produtos | PRODUCT\_VENTURE para código da empresa/produtos, ou múltiplos repositórios quando os produtos tiverem autonomia |
| TEMPORARY\_EXPERIMENT | Spike, protótipo ou prova de conceito com hipótese, escopo e critério de promoção/encerramento | EXPERIMENT |

Regras:

1. As seis categorias são a taxonomia oficial de organização do ecossistema aprovada pelo CEO; não determinam automaticamente quantidade de repositórios.
2. Um ativo pode ser classificado como produto ou venture sem ainda possuir repositório GitHub, desde que a fonte canônica e o estado sejam registrados.
3. Um repositório pode hospedar temporariamente mais de uma superfície em reconciliação; isso não legitima acoplamento permanente. A separação será decidida após mapear autonomia, dependências, ciclo de release, segurança e ownership.
4. Um spike pode viver em branch isolada ou em repositório de experimento; sua localização não altera a classificação do ativo principal nem comprova promoção.
5. Nenhum dos 14 módulos gera repositório por simples correspondência numérica.
6. A criação, transferência, renomeação, migração, alteração de visibilidade/permissões, merge, deploy ou ativação continua sujeita a autorização específica e aos gates do Agent Operating Guide.

**Estado:** taxonomia APPROVED e DOCUMENTED. Aplicação repo a repo ainda em reconciliação; não declarada IMPLEMENTED, TESTED, VERIFIED ou SYNCED nos repositórios GitHub.

**Fonte:** decisão explícita do CEO nesta conversa em 2026-11-26.

## Aplicação da arquitetura ratificada — correção do inventário e das regras históricas — 2026-11-26

**Autoridade:** ratificação explícita do CEO em 2026-11-26. Este aditivo prevalece sobre afirmações históricas incompatíveis da v1.0 e dos aditivos anteriores, preservando seu histórico.

### Correções obrigatórias de precedência

1. O repositório aio-digital-office **existe** em wfjajara/aio-digital-office, é privado, tem main como branch padrão e contém bootstrap institucional. A afirmação histórica “not found” no aditivo de 2026-11-03 está SUPERSEDED.
2. A regra “um módulo = um repositório” deve ser lida como opção somente quando a autonomia técnica justificar. A regra vigente não cria 14 repositórios automaticamente.
3. A arquitetura de portfólio tem seis categorias aprovadas: GLOBAL\_ARCHITECTURE, TRANSVERSAL\_CAPABILITY, FUNCTIONAL\_MODULE, INDEPENDENT\_PRODUCT, VENTURE\_COMPANY e TEMPORARY\_EXPERIMENT. A classe técnica do repositório é um campo separado.
4. AIO Hub não é M01 nem o dispatcher operacional. AIO Hub é autoridade institucional transversal; M01 é Catálogo Funcional e Coordenação de Módulos; Paperclip é o control plane/dispatcher operacional escolhido; Portal é experiência/navegação; Digital Ops é domínio operacional próprio.
5. Nomes históricos de repositórios candidatos (por exemplo, aio-second-brain, aio-sma, aio-digitalops e outros) permanecem apenas candidatos. Nenhum deles deve ser criado sem demonstração de autonomia, contrato, owner e ciclo de release.
6. O repositório institucional aio-digital-office é o destino lógico da arquitetura global, catálogo, standards, ADRs e contratos globais. Não deve absorver implementações de produtos/ventures nem código de módulos sem justificativa.
7. AIO Money permanece produto/venture com repositório próprio; AIO Prop permanece produto independente, mas seu Control Plane atual continua como aplicação integrada até que a separação técnica seja justificada; Visual Atlas é capacidade transversal; HUMANOVA é venture sem repositório técnico canônico confirmado.

### Regra de decisão consolidada

Criar ou manter repositório independente quando houver fonte canônica distinta, build/test/release independente, fronteira técnica/dados clara, dependências controláveis, ownership identificável e ciclo de evolução próprio.

Agrupar quando os componentes forem fortemente acoplados, compartilharem ownership e cadência, e mudanças atômicas forem mais seguras. Separar quando autonomia, segurança, escala, release ou governança justificarem.

### Inventário GitHub atual observado

| Repositório | Visibilidade | Classe recomendada | Estado |
| --- | --- | --- | --- |
| aio-digital-office | Private | INSTITUTIONAL / GLOBAL\_ARCHITECTURE | bootstrap em main; branch de arquitetura global pendente de reconciliação |
| aio-hub | Private | TRANSVERSAL\_CAPABILITY / institucional AIO Hub, com legado técnico misto | 15 branches, 7 PRs abertos; fronteiras históricas divergentes |
| aio-visual-atlas | Private | TRANSVERSAL\_CAPABILITY | spike N3 isolado; não promovido a main |
| aio-prop-control-plane-dev | Private | aplicação/serviço de desenvolvimento do produto AIO Prop | 17 branches, 7 PRs abertos; PRs e superfícies sobrepostos |
| aiomoney | Private | PRODUCT\_VENTURE / INDEPENDENT\_PRODUCT | main README-only; pacote PWA v1.1 no Box é candidato de código |

HUMANOVA: venture independente no catálogo, sem repositório GitHub canônico confirmado.

### Aplicação e limites

Este padrão passa a ser a referência documental aprovada para a coordenação da reconciliação e para a preparação dos padrões de README/ADR/PR/CI. A aplicação nos repositórios ainda não foi implementada. Nenhuma criação, renomeação, transferência, migração, merge, proteção de branch, alteração de secrets, integração ou deploy foi executado.

**Estados:** arquitetura e taxonomia APPROVED; padrão DOCUMENTED; leitura do inventário e readback Notion VERIFIED; alterações GitHub IMPLEMENTED = nenhuma; testes GitHub novos = nenhum; SYNCED = não.

**Fonte:** decisão do CEO em 2026-11-26, inventário GitHub e auditoria GITHUB-AUDIT-001.

## Retificação de precedência e aplicação institucional — 2026-11-26

**Autoridade:** decisão expressa do CEO nesta data. Este adendo corrige a interpretação de passagens históricas da v1.0 e de seu adendo de 2026-11-03 sem reescrever ou apagar o histórico.

### 1. Estado do padrão

A direção de **Multi-Repository Architecture com Governança Centralizada** e a taxonomia de seis categorias do ecossistema estão APPROVED pelo CEO. Este padrão é a referência documental aprovada para classificar e preparar a organização dos repositórios. A aplicação repo a repo continua em reconciliação; aprovação do padrão não equivale a implementação técnica.

### 2. Correções de inventário e precedência

- `wfjajara/aio-digital-office` existe, é PRIVATE e tem `main` como branch padrão. A afirmação histórica de que não foi localizado está SUPERSEDED.
- `aio-digital-office` é o repositório institucional global. Sua `main` consultada é apenas bootstrap; a branch global de 29 commits ainda não foi mesclada.
- Não há regra de um repositório por módulo. A fronteira depende de autonomia técnica, fonte canônica, ownership, dependências, segurança e ciclo de desenvolvimento/release.
- AIO Hub não é M01 nem dispatcher. M01 é Catálogo Funcional e Coordenação de Módulos; Paperclip é o control plane/dispatcher operacional escolhido; Portal é experiência/navegação.
- Os slugs históricos de repositórios de módulos continuam propostas, não instruções de provisioning.
- A taxonomia de portfólio (seis categorias) é distinta da classe técnica de repositório (INSTITUTIONAL, CORE\_MODULE, SHARED\_SERVICE, PRODUCT\_VENTURE, EXPERIMENT, LEGACY\_ARCHIVE). Um ativo pode existir sem repositório e um repositório pode temporariamente conter componentes em reconciliação.

### 3. Critério de separação

Manter repositório independente quando houver fonte canônica distinta, build/test/release independente, fronteira técnica/dados clara, dependências controláveis, ownership identificável e ciclo de evolução próprio.

Agrupar componentes fortemente acoplados quando compartilharem ownership, cadência e mudanças atômicas. Separar quando autonomia, segurança, escala, ciclo de release ou governança justificarem. Documentar a decisão em ADR e no catálogo global.

### 4. Inventário observado em 2026-11-26

| Repositório | Classe técnica recomendada | Papel atual observado |
| --- | --- | --- |
| `aio-digital-office` | INSTITUTIONAL | arquitetura e governança global; main bootstrap; branch global em reconciliação |
| `aio-hub` | SHARED\_SERVICE / TRANSVERSAL\_CAPABILITY com legado técnico misto | autoridade institucional AIO Hub; PRs/branches contêm runtime e dispatcher legados em reconciliação |
| `aio-visual-atlas` | SHARED\_SERVICE / TRANSVERSAL\_CAPABILITY | capacidade transversal de navegação/inteligência visual; spike preservado |
| `aio-prop-control-plane-dev` | PRODUCT\_VENTURE / implementação integrada de AIO Prop | Control Plane e superfícies Prop em uma aplicação enquanto autonomia de release não for comprovada |
| `aiomoney` | PRODUCT\_VENTURE / INDEPENDENT\_PRODUCT | produto independente; main contém apenas README; pacote PWA candidato ainda sem proveniência canônica fechada |

HUMANOVA permanece venture independente no catálogo, sem repositório GitHub canônico confirmado nesta conexão.

### 5. Correção da política de armazenamento citada em registros antigos

A regra do Agent Operating Guide aprovada em 2026-11-17 estabelece Dropbox como repositório principal, Box como repositório complementar funcional e Notion como registro de governança/memória. Qualquer trecho histórico desta auditoria ou padrão que diga “Box como destino padrão e Dropbox somente leitura” está SUPERSEDED. A seleção entre Dropbox e Box é orientada por tarefa e capacidade; não há sincronização automática presumida.

### 6. Gates preservados

Esta aprovação não autoriza criação, renomeação, transferência, migração, mudança de visibilidade/permissões, secrets, workflows privilegiados, merge, publicação, deploy ou ativação. Essas ações continuam sujeitas a escopo e autorização específicos. Nenhuma ação GitHub foi executada por esta retificação.

**Estados:** arquitetura/taxonomia APPROVED; padrão DOCUMENTED; inventário e fontes VERIFIED por leitura; implementação GitHub = não; testes novos = não; SYNCED = não.

**Fontes:** Agent Operating Guide v0.0.6; ARQ-001 ADENDO 039; inventário GitHub consultado em 2026-11-26.

## CEO Decision Addendum — Notion as knowledge authority and GitHub as development-visible source — 2026-12-05

**Origem:** decisão expressa do CEO nesta conversa, após constatar que o Explorer do Orca Dev, conectado ao repositório institucional AIO Digital Office, apresenta somente `README.md`.

### Diretriz aprovada

O acervo do AIO Digital Office deve permanecer organizado em seu destino adequado, sem duplicação indiscriminada:

1. **Notion — memória institucional e governança documental:** decisões, aprovações, histórico, inventários, conhecimento, documentos de referência, links e registros que não precisem ser consumidos diretamente pelo ambiente de desenvolvimento.
2. **GitHub — fonte técnica versionada e visível ao desenvolvimento:** código, configurações, estrutura de projeto, contratos, especificações, instruções, documentação técnica e evidências que sejam necessárias para o Orca Dev, agentes ou processos de engenharia executarem seu trabalho.
3. **Orca Dev — ambiente de engenharia:** trabalha sobre o conteúdo disponível nos repositórios/branches efetivamente conectados. Uma URL para uma página do Notion não equivale a disponibilizar seu conteúdo ao workspace; quando o conteúdo for dependência de desenvolvimento, deverá existir no repositório uma cópia técnica controlada ou artefato derivado, com referência à fonte canônica e versão/proveniência.

### Regras de materialização e sincronização

- Classificar cada artefato antes de movê-lo ou copiá-lo: NOTION\_ONLY, GITHUB\_REQUIRED, LINK\_REFERENCE, GENERATED\_ARTIFACT ou LOCAL\_RUNTIME.
- Manter uma única fonte canônica por artefato; cópias no GitHub devem ser identificadas como espelho/derivado quando o Notion for a fonte canônica.
- Sincronizar para GitHub somente o que for necessário ao desenvolvimento, execução, revisão, teste, build ou continuidade técnica.
- Não copiar indiscriminadamente todo o Notion para GitHub e não presumir que todos os arquivos do ecossistema pertencem ao repositório institucional; respeitar a arquitetura multi-repositório e o padrão de ownership.
- Incluir links e proveniência no README/índices técnicos, mas não tratar link isolado como substituto do conteúdo que Orca/agentes precisam ler.
- Proteger segredos, credenciais, dados pessoais e conteúdo restrito; nunca sincronizá-los para GitHub sem classificação e controles adequados.
- Toda sincronização deve ser rastreável: origem, destino, branch, commit, versão/hash quando aplicável, responsável, data, validação e readback.
- Preservar originais e histórico. Não sobrescrever, mover, excluir, publicar ou alterar permissões sem autorização específica.

### Escopo e estado

- **DECISÃO:** APROVADA pelo CEO para orientar a organização e a reconciliação documental/técnica.
- **DOCUMENTAÇÃO:** registrada neste adendo ao GITHUB-STD-001.
- **IMPLEMENTAÇÃO:** NÃO INICIADA por este registro.
- **TESTE / VERIFICAÇÃO:** NÃO REALIZADOS.
- **SINCRONIZAÇÃO:** NÃO REALIZADA.
- **Repositório afetado para diagnóstico:** `wfjajara/aio-digital-office`; estado observado pelo CEO no Orca Dev: somente `README.md` visível no Explorer.
- **Limite:** esta decisão não autoriza por si só migração em massa, sobrescrita, exclusão, mudança de branch/permissões, publicação ou deploy.

### Próxima ação aprovada — inventário e classificação antes de sincronizar

Construir uma matriz de reconciliação artefato a artefato, identificando fonte canônica, localização atual, destino correto, necessidade de leitura pelo Orca Dev, classificação, versão, dependências, sensibilidade e evidência. Só depois preparar lotes de materialização por repositório. A aplicação de cada lote deve preservar originais e histórico e respeitar as autorizações específicas exigidas pelo padrão institucional.

---

## Snapshot integrity and limits

This file preserves the retrieved Notion page content as a dated GitHub snapshot. It does not change the source page, upgrade its approval state, or imply implementation, testing, independent verification, or full synchronization.

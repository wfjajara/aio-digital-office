# AIO Digital Office — Maturity Assessment 001 — 15 Dimensions

**Padrão:** AIO MATURITY STANDARD v1.0
**Data:** 31/10/2026
**Nível geral provisório:** N3 — Aprovado para implementação
**Estado:** auditoria documental e técnica parcial; não é certificação final.

## Fundamentação do nível

Há arquitetura lógica consolidada, especificações institucionais, aprovação de escopo e critérios de aceitação aprovados. Entretanto, a própria evidência do repositório wfjajara/aio-hub define o estado como scaffold documental: backend, autenticação, persistência, fila, workers, dispatcher, fencing, CI/test harness, deployment e runtime não foram estabelecidos. AUD9-01 e AUD9-02 permanecem abertos. Assim, o projeto não passa o gate N4 de implementação integral.

## Checklist das 15 dimensões

## Achados técnicos do repositório

Repositório privado: wfjajara/aio-hub, branch principal main. A raiz contém README, docs, schemas e tests. Foram examinados README, mapa documental, inventário técnico, matriz AUD9-01, critérios DIGITAL-CTO-01, ADR de fencing, pacote de evidências de infraestrutura e arquitetura de coordenação/dispatch.

Achados verificáveis:

- Repositório declara explicitamente que o commit inicial estabelece identidade e estrutura documental, não backend, serviço de reservas, fencing, dispatcher, autenticação, banco, CI ou deployment.
- Inventário técnico classifica a base inspecionada como GREENFIELD.
- AUD9-01 permanece OPEN/BLOCKER; testes unitários e de concorrência NOT RUN; rejeição de worker obsoleto NOT PROVEN; crash/failover/restore NOT RUN.
- AUD9-02 permanece aberto, sem DestinationContracts concretos e owners de destino identificados.
- ADR-001 de coordenação/reservation/fencing permanece DRAFT, CTO review required, not ratified.
- Testes/README confirma que nenhum teste foi executado pelo scaffold.
- Nenhuma infraestrutura, serviço pago, banco ou fornecedor foi selecionado ou provisionado.
## Critério para avançar ao N4

1. Resolver os bloqueadores de arquitetura e autoridade conforme gates aprovados.
1. Ratificar decisões técnicas e contratos de destino com owners identificados.
1. Implementar os componentes autorizados no ambiente aprovado.
1. Registrar evidência de código, configuração, versão e readback.
1. Não declarar N5 até executar e registrar testes reproduzíveis em ambiente autorizado.
## Próximas ações

- Completar inventário dos artefatos e relações canônicas do AIO Digital Office.
- Consolidar o pacote técnico de AUD9-01 e AUD9-02 sem presumir resolução.
- Identificar owners reais de destinos e ambiente apenas por fontes autorizadas.
- Preparar matriz de evidências e critérios de aceite para implementação, sem provisionar recursos, conectar serviços, gastar, migrar ou fazer deploy.
- Reavaliar N3/N4 somente quando os critérios correspondentes estiverem comprovados.
## Conclusão

AIO Digital Office permanece provisoriamente no **N3 — Aprovado para implementação**. Possui maturidade documental e de governança significativa, mas não há evidência suficiente de implementação funcional do runtime, testes integrados ou operação. A maior lacuna está entre arquitetura aprovada e implementação técnica verificável.

Fontes: ARQ-001 — Arquitetura Consolidada; AIO Digital Office Phase 1–2 Inventory; GitHub wfjajara/aio-hub README; docs/inventory/technical-inventory-001.md; docs/audit/AUD9-01-completion-evidence-matrix.md; docs/audit/DIGITAL-CTO-01-acceptance-criteria.md; docs/decisions/ADR-001-coordination-reservation-fencing.md; docs/operations e docs/architecture.

## Adendo de auditoria profunda — rodada 2 (31/10/2026)

**Escopo executado:** readback direto do repositório privado `wfjajara/aio-hub`, branch `main`, metadados, README, mapa documental, três artefatos de governança e histórico recente de commits. Esta rodada amplia a evidência documental; não executa código, testes, deploy ou provisionamento.

### Evidências novas confirmadas

- Repositório confirmado como privado, não arquivado, branch padrão `main`; permissões da conexão GitHub incluem leitura e escrita administrativa. Isso comprova acesso ao repositório, não implementação de produto.
- README atual reafirma que runtime, backend, autenticação, persistência, integrações e produção não foram estabelecidos pelo commit de inicialização. Também declara que o repositório não autoriza deploy, gastos, conexões ou operações reais.
- `docs/README.md` registra GI-GOV-001 v1.0, GI-GOV-PACK-001 v1.0 e AIO-DO-GOV-INTEGRATION-001 v1.0. O mapa explicita que a integração da matriz de autoridade é documental e permanece tecnicamente NÃO IMPLEMENTADA / NÃO HOMOLOGADA.
- GI-GOV-001 v1.0 registra APROVADO documentalmente, mas NÃO IMPLEMENTADO / NÃO HOMOLOGADO. Limites monetários, percentuais e alçadas concretas ainda precisam ser propostos e aprovados.
- AIO-DO-GOV-INTEGRATION-001 preserva GI-GOV-001 como fonte normativa e declara que a matriz detalhada por agente, enforcement, integração do painel e testes de autorização continuam pendentes. O organograma reconstruído permanece proposta não ratificada.
- GI-GOV-PACK-001 consolida regras aprovadas, mas declara estado técnico NÃO IMPLEMENTADO / NÃO HOMOLOGADO; inventário real do registry, permissões individualizadas, parametrização financeira e validação em runtime permanecem pendentes.
- Histórico recente confirma commits documentais em 31/10/2026, incluindo formalização e indexação dos documentos de governança. Esses commits comprovam atualização documental, não execução técnica.
### Limitações da verificação desta rodada

- Busca de código no GitHub não retornou resultados; o índice de busca do repositório não foi confirmado como disponível. Portanto, ausência de resultados de busca não prova ausência de arquivos.
- Foram testados caminhos diretos para `package.json`, `.github/workflows/ci.yml`, `AUDIT.md` e documentos específicos AUD9-01/AUD9-02; esses caminhos retornaram 404. Não concluir que diretórios inteiros estejam vazios.
- Ainda não foi obtida listagem integral e verificável da árvore do repositório nem execução de workflow/testes. Não foi realizada inspeção exaustiva de todos os documentos e commits.
### Impacto na maturidade

**Nível permanece N3 — Aprovado para implementação (provisório).** A nova evidência reforça maturidade documental e governança aprovada, mas confirma explicitamente que os controles integrados não estão homologados tecnicamente. Não há base para promover a N4. N5 e N6 continuam sem comprovação.

### Próximo bloco de trabalho

1. Obter inventário completo da árvore do repositório e localizar as fontes canônicas de AUD9-01, AUD9-02, inventário técnico, ADRs, testes e workflows.
1. Fazer readback dos artefatos de implementação e evidências de CI/testes; registrar hash/commit e estado de cada item.
1. Reconciliar o pacote de governança com a matriz de autoridade e o registry real, sem nomear agentes por inferência.
1. Atualizar o nível somente após evidência que satisfaça os gates N4/N5/N6.
**Classificação desta rodada:** AUDITADO DOCUMENTALMENTE EM ESCOPO PARCIAL; READBACK EXECUTADO; TESTES NÃO EXECUTADOS; HOMOLOGAÇÃO NÃO REALIZADA; OPERAÇÃO NÃO CERTIFICADA.

Fontes: repositório AIO Hub, README, mapa documental, GI-GOV-001, AIO-DO-GOV-INTEGRATION-001, GI-GOV-PACK-001, commit de indexação.

## Adendo de atualização — auditoria da branch de implementação e CI (31/10/2026)

**Correção de cobertura:** a rodada anterior examinou a branch `main` e não localizou a implementação porque ela estava isolada na branch `feat/aio-hub-durable-vertical-slice-001`, em um PR Draft aberto. A conclusão anterior de que não havia código/testes no repositório inteiro foi ampla demais. O `main` continua documental; a branch de feature contém implementação e testes executáveis. Esta distinção passa a ser obrigatória nos relatórios.

### Inventário e implementação identificados na branch

- PR #4: “AIO Hub — Durable Vertical Slice 001 and Office/Hub/Portal contracts”; estado OPEN, Draft, NÃO MERGED. Head `458e9cb9fcc101a864b155d6ac3e2206840d34e0`; base `main` em `c969ca31d7a8ef70fc57eb51ff4f41061fdd60c9`.
- Árvore recursiva do head da branch recuperada sem truncamento: 112 entradas. Inclui `package.json`, três workflows GitHub Actions, quatro migrations SQL, funções API, código `src/p0`, testes `tests/p0` e `tests/runtime`, além de documentação de implementação.
- Implementação candidata: adapter de coordenação PostgreSQL, reservation/command/outbox, validação local de autoridade, dispatch-attempt lifecycle, contratos de destino, recuperação, sandbox de destino e simulador de fencing. Quatro migrations SQL estão presentes.
- Runtime Foundation 0.1.0 documentada como implementada na branch: landing/dashboard estático, endpoint de health e endpoint de status não operacional. A própria especificação limita o escopo: sem autenticação, contas, banco persistente do produto, execução de agentes, mutações de orquestração ou integrações ativas.
- `package.json` define Node 22.x e scripts `test:p0`, `test:runtime` e `test:all`.
### CI confirmado no mesmo commit

Head `458e9cb9fcc101a864b155d6ac3e2206840d34e0` teve três workflows concluídos com `success` em 31/10/2026:

- PostgreSQL 18 Integration — run `41209920781`; job `postgres18-integration`; setup do serviço PostgreSQL, instalação do cliente `pg` e etapa “Verify PostgreSQL 18 integration and concurrency” concluídos com sucesso.
- Runtime Tests — run `41209920779`; job `runtime-tests`; etapa “Run runtime tests” concluída com sucesso.
- P0 Contract Tests — run `41209920827`; job `p0-contract-tests`; etapa “Run P0 contract tests” concluída com sucesso.
Esses resultados são evidência de testes automatizados executados pela GitHub Actions no snapshot exato da branch. Não foram extraídos nesta rodada os logs integrais/quantidade de casos dos três runs mais recentes; não extrapolar os resultados além dos escopos e etapas identificados.

### Estado de integração e bloqueadores

- PR #4 permanece Draft, aberto e não integrado ao `main`. O `main` consultado tem árvore de 33 entradas, essencialmente documental; a branch de feature tem o código candidato. Não confundir código presente na branch com release incorporada ao baseline canônico.
- A matriz AUD9-01 na branch ainda registra OPEN/BLOCKER e inclui critérios não comprovados: destino com fencing nativo, readback autenticado, recuperação de crash, restore/epoch rotation e ratificação técnica/CEO aplicável.
- AUD9-02 permanece OPEN/P0: contratos e owners reais por destino/operação, enforcement do lado do destino e readback autenticado ainda não estão demonstrados.
- O rebaseline da branch registra que não foi criado/provisionado banco gerenciado, provedor/região, credencial de produção, integração externa, deploy ou piloto. O deploy Vercel permanece desabilitado conforme documento da branch; a leitura independente das configurações do projeto ainda é pendente.
- A presença de testes PostgreSQL 18 em serviço efêmero de CI não equivale a banco persistente de produção, homologação operacional, destino externo real ou autorização de dispatch.
### Reavaliação de maturidade

**AIO Digital Office — N3 geral provisório, com subcomponente N4 (implementação candidata) e evidência N5 parcial de testes automatizados da branch.** O sistema completo ainda não satisfaz o gate de N4 porque a entrega está em PR Draft não incorporado e faltam integração/homologação de componentes essenciais, fechamento dos bloqueadores P0 e comprovação de runtime integrado. Não atribuir N5 ao projeto inteiro: os testes cobrem escopos definidos na branch, não a operação integrada e os destinos reais.

### Próximas ações de validação

1. Recuperar logs e sumários de testes dos três workflows do head atual, registrando quantidade de casos, versão do Node/PostgreSQL, comando, SHA e artefatos.
1. Inspecionar integralmente migrations, adapter PostgreSQL, contratos, testes de concorrência, restore e runtime, confrontando cada critério AUD9-01/02.
1. Verificar de forma independente o estado das proteções do Vercel private staging; não habilitar deployment.
1. Reconciliar a documentação canônica de `main` com o PR Draft, sem merge automático nem alteração de branch.
1. Obter evidência para os itens remanescentes de fencing nativo, readback autenticado, crash/restore e ownership de destinos.
**Classificação:** CÓDIGO PRESENTE EM FEATURE BRANCH; CI AUTOMATIZADO PASSOU NO HEAD EXAMINADO; PR NÃO MERGED; AUD9-01/02 ABERTOS; PRODUÇÃO NÃO AUTORIZADA; N3 GERAL MANTIDO PROVISORIAMENTE.

Fontes: PR #4, árvore do head, PostgreSQL 18 run, Runtime Tests run, P0 Contract Tests run, AUD9-01 matrix, execution rebaseline, runtime foundation.

## Adendo — validação aprofundada dos logs de CI e dos bloqueadores (31/10/2026)

### Evidência de execução recuperada dos logs integrais

Os logs dos jobs do commit `458e9cb9fcc101a864b155d6ac3e2206840d34e0` foram recuperados diretamente do GitHub Actions e os resumos de teste foram lidos:

- **PostgreSQL 18 Integration — run 41209920781 / job 124562564691:** PostgreSQL 18.6 iniciado no serviço efêmero do runner; migration, integração, concorrência e readback executados. Resultado Node test: 135 testes, 135 pass, 0 fail, 0 skipped. Duração do conjunto: aproximadamente 1,26 s.
- **Runtime Tests — run 41209920779 / job 124562564648:** 2 testes, 2 pass, 0 fail, 0 skipped. Cobertura observada: payload do health e resposta JSON no-store.
- **P0 Contract Tests — run 41209920827 / job 124562565212:** 124 testes, 123 pass, 0 fail, 1 skipped. O teste PostgreSQL 18 foi explicitamente skipped por `P0_DATABASE_URL not configured`; portanto, este job não é evidência de integração real com PostgreSQL. A integração real está comprovada separadamente pelo workflow dedicado acima.
Não somar os números como se fossem testes únicos: os conjuntos têm sobreposição. Os três resultados pertencem a workflows independentes executados no mesmo SHA.

### Limitações técnicas confirmadas nos documentos da branch

- O plano N4 External Destination Conformance é um plano de execução aprovado, não autorização de produção. Não existe provider de destino de escrita escolhido/ratificado, adapter autenticado, credenciais, fencing atômico nativo, readback autenticado ou prova real de crash/restore.
- O simulador local de fencing é explicitamente in-process e não é emulador DynamoDB. Não prova serialização real do provedor, concorrência cross-process, durabilidade de crash, throttling ou consistência de leituras reais.
- DynamoDB aparece apenas como candidato de desenho/fake adapter. Nenhuma conta, tabela, IAM, credencial ou chamada AWS foi usada.
- O plano AUD9-02 identifica lacuna concreta: o adapter PostgreSQL ainda não carrega/valida contrato aprovado persistido nem vincula o dispatch à versão do DestinationContract dentro da mesma fronteira durável. O gate de dispatch por contrato durável permanece incompleto.
- Hosting discovery registra que não há projeto Vercel AIO Hub confirmado no contexto retornado, domínio HTTPS/callback confirmado ou hosting ratificado. Nenhum deployment, projeto, domínio ou OAuth foi criado.
- PR #4 continua Draft e não merged; não há reviews de PR retornadas nesta leitura. Não tratar CI verde como aprovação de merge ou homologação independente.
### Reclassificação de evidência

- Implementação de código em branch: **CONFIRMADA** para o escopo da vertical slice/runtime shell.
- Testes automatizados: **CONFIRMADOS** nos três escopos, com a ressalva explícita de 1 skip no job P0 Contract Tests.
- N4 do projeto completo: **NÃO CERTIFICADO**; o PR não foi integrado ao baseline e há controles essenciais sem implementação/homologação externa.
- N5 do projeto completo: **NÃO CERTIFICADO**; existe evidência de CI parcial e reproduzível, não validação ponta a ponta independente.
- N6: **NÃO DEMONSTRADO**.
- Maturidade geral do AIO Digital Office permanece **N3 provisório**, com componente de implementação em branch e componente de testes automatizados validados. Não confundir subcomponente N4 com o projeto completo.
### Próximos gates técnicos

1. Fechar a integração durável de DestinationContract no mesmo limite transacional do dispatch (AUD9-02).
1. Definir, com aprovação específica, um destino externo de baixo risco e a operação de teste; não usar Google Drive metadata-only como destino protegido de escrita.
1. Implementar adapter real com autenticação segura, fencing no limite do efeito e readback autoritativo autenticado.
1. Executar testes adversariais de concorrência no provedor real, perda de resposta, crash/restart, restore e epoch rotation, em ambiente isolado autorizado.
1. Completar revisão independente de segurança/operações e atualizar a matriz AUD9-01/02 com evidência reproduzível.
1. Manter PR Draft até revisão e decisão explícita; não fazer merge/deploy por inferência.
**Estado desta rodada:** LOGS INTEGRAIS LIDOS; 135/135 PostgreSQL integration pass; 2/2 runtime pass; P0 contract 123 pass / 1 skip / 0 fail; PR NÃO MERGED; AUD9-01 e AUD9-02 OPEN/P0; N3 geral mantido.

Fontes: PostgreSQL 18 run, Runtime Tests run, P0 Contract Tests run, PR #4, N4 External Destination plan, AUD9-02 plan, DynamoDB local simulator, hosting discovery.

## Correção de auditoria e execução imediata — AUD9-02 (31/10/2026)

### Correção de informação anterior

A revisão direta do snapshot atual da branch `feat/aio-hub-durable-vertical-slice-001` mostrou que a integração durável de DestinationContract já estava implementada: `lockDispatchForContract()` carrega e bloqueia o contrato persistido, confere estado APPROVED, versão, digest, destino/operação, claim do worker, autoridade/lease e registra `dispatch_attempts` na transação. O método legado `lockDispatchForAuthority()` já falha fechado com `DISPATCH_CONTRACT_GATE_REQUIRED`. Portanto, a afirmação do adendo anterior de que a integração durável ainda não existia estava desatualizada e fica formalmente corrigida. A implementação, entretanto, continua limitada ao controle interno PostgreSQL; não é um adapter de destino externo.

### Defeito adicional encontrado e corrigido

A auditoria encontrou que `lockDispatchForContract()` validava uma `scopeId` fornecida pelo chamador, mas não comparava essa identificação com o `scope_id` e a autoridade persistidos no comando/outbox. Uma segunda scope com owner, epoch e geração coincidentes poderia ser usada como contexto incorreto para a verificação.

Correção aplicada na branch existente:

- `src/p0/postgres-coordination-adapter.mjs`: a consulta agora recupera o scope, owner, reservation, fencing generation e authority epoch do comando; o gate rejeita divergência com `DISPATCH_COMMAND_AUTHORITY_BINDING_MISMATCH`; a linha de coordenação também precisa apontar para a reservation exata do comando.
- `tests/p0/postgres18.integration.test.mjs`: adicionado cenário adversarial que cria uma segunda scope com owner/epoch/geração correspondentes, tenta usá-la para autorizar o comando original e confirma rejeição e zero linhas em `dispatch_attempts`.
Commits da branch: `4d4a02682f29a443cb13f88b3cb6325e15c2d425` (adapter) e `ce6ae5ad133e3da06ccad54dc07f6f8097335c59` (teste e head atual). Readback confirmou os dois arquivos atualizados no head `ce6ae5ad133e3da06ccad54dc07f6f8097335c59`.

### CI executado no head corrigido

- PostgreSQL 18 Integration — run 41230800982: **135 pass, 0 fail, 0 skipped**. Inclui o teste de scope substitution no conjunto de integração PostgreSQL 18.
- Runtime Tests — run 41230800875: **2 pass, 0 fail, 0 skipped**.
- P0 Contract Tests — run 41230800755: **123 pass, 0 fail, 1 skipped**; o teste PostgreSQL deste workflow separado foi skipped porque `P0_DATABASE_URL` não estava configurado. A integração PostgreSQL efetiva está no workflow dedicado acima.
- Todos os três workflows terminaram SUCCESS no mesmo head `ce6ae5ad133e3da06ccad54dc07f6f8097335c59`.
### Estado real após a correção

- AUD9-02: **IMPLEMENTAÇÃO INTERNA PARCIALMENTE CONCLUÍDA E TESTADA** no PostgreSQL 18 isolado; não declarar o controle fechado. Continuam faltando destino externo concreto aprovado, adapter real, enforcement de fencing no destino, readback autenticado/proveniência, teste de efeitos remotos e revisão independente.
- AUD9-01: **OPEN/P0** — continuam pendentes crash/restart real, backup restore real, rotação independente de epoch e rejeição de tokens antigos no destino protegido.
- PR #4 permanece OPEN/DRAFT/não merged. Nenhum merge, deploy, serviço pago, credencial, OAuth, integração externa ou mutação externa foi realizado.
- AIO Digital Office permanece **N3 geral provisório**. O componente interno tem evidência de implementação em branch e testes CI; isso não certifica o projeto completo em N4/N5/N6.
Próxima etapa: auditar o caminho entre `lockDispatchForContract()` e qualquer adapter/worker de destino; no snapshot atual não foi identificado dispatcher/provider externo conectado. Em seguida, preparar uma matriz de escolha de destino e requisitos de segurança para decisão específica do CEO, sem conectar ou provisionar nada.

## TURBO 3 — lote técnico concluído (31/10/2026)

Padrão aplicado: máximo de três frentes independentes no lote, execução imediata, sem repetir itens concluídos, com testes/readbacks e bloqueios explícitos.

**Frente 1 — destino e hosting:** revisado o Provider Decision Brief. DynamoDB é a recomendação técnica para um único registro estruturado de teste, mas permanece CANDIDATO NÃO RATIFICADO. A proposta exige fencing monotônico por escrita condicional/transactional no destino, receipt e readback fortemente consistente. S3 é alternativa para objetos; Dropbox é candidato posterior para documentos; Google Drive permanece metadata-only READ_ONLY e não serve como destino protegido de escrita. Nenhum provider/conta/região/custo foi aprovado ou provisionado. O levantamento de hosting confirma ausência de projeto Vercel AIO Hub, domínio/callback HTTPS e deployment confirmados; nenhuma alteração foi feita.

**Frente 2 — AUD9-01 / recuperação:** revisada a matriz e o simulador local. A branch contém coordenação durável de recuperação/lease no PostgreSQL e testes isolados de takeover, geração superior, autoridade, expiração e histórico. Isso não comprova crash real de processo em todas as janelas, backup restore, epoch independente ou fencing no destino. A revisão adversarial anterior estava desatualizada: F-01 (JSON canônico estrito), F-02 (epoch de restore vinculado) e F-03 (UNKNOWN bloqueia replay até reconciliação) estão corrigidos no código e cobertos por regressões. Adendo de reconciliação foi gravado em `docs/audit/N4-LOCAL-SIMULATOR-ADVERSARIAL-REVIEW-001.md`, commit `3680b7cb9bbaa337ef65f3b06561adaa5d6097d9`. Limitação residual: provas de autoridade no simulador ainda são booleanos fornecidos pelo chamador; não são autenticação independente.

**Frente 3 — adapter/efeito protegido/runtime:** confirmada a existência apenas de interface provider-neutral e sandbox in-memory. O runtime HTTP serve apenas health/status e declara módulos operacionais desabilitados. Não há provider real, rede autenticada, credenciais, readback autenticado nem enforcement externo de fencing.

**CI de referência no head de código **`ce6ae5ad133e3da06ccad54dc07f6f8097335c59`**:** PostgreSQL 18 Integration 135/135; Runtime 2/2; P0 Contract 123 pass, 0 fail, 1 skip. Todos SUCCESS. O commit documental posterior `3680b7c...` atualiza somente a revisão; não altera o código testado.

**Estado:** AUD9-01 OPEN/P0; AUD9-02 OPEN/P0; PR #4 Draft/não merged; AIO Digital Office N3 geral provisório. Sem merge, deploy, AWS access, OAuth, serviço pago, provisionamento ou mutação externa.

**Próxima decisão reservada ao CEO:** ratificar ou não DynamoDB apenas como candidato para o piloto isolado; qualquer conta, região, orçamento, credenciais, IAM ou provisionamento exigirá aprovação separada e específica.

## TURBO 5 — auditoria técnica ampliada (31/10/2026)

**Lote:** cinco frentes concluídas sequencialmente; escopo limitado ao repositório/branch existente e aos registros documentais. Nenhuma alteração operacional externa.

### 1. Inventário do runtime e executáveis

- Snapshot auditado: `feat/aio-hub-durable-vertical-slice-001`, HEAD `3680b7cb9bbaa337ef65f3b06561adaa5d6097d9`.
- `api/index.mjs` expõe somente JSON de health/status e declara módulos operacionais desabilitados.
- `package.json` contém apenas scripts de testes; Node 22.x; nenhuma dependência de provider em runtime.
- README mantém runtime, backend, autenticação, persistência, integrações e deployment como não estabelecidos.
- Árvore examinada não apresenta worker/dispatcher executável nem implementação concreta de provider.
### 2. Rastreamento do fluxo de dispatch

Fluxo documentado/implementado na branch: `acceptAndReserve()` persiste comando e outbox em transação → `claimNext()` reivindica item com lease → `lockDispatchForContract()` valida autoridade, claim, scope, fencing e DestinationContract e grava `dispatch_attempts` → ponto de integração do provider → readback autoritativo → verificação e finalização/reconciliação.

**Limite crítico:** as três primeiras etapas possuem implementação PostgreSQL e testes de integração isolados. A etapa provider não tem callsite/worker/runtime consumidor verificado: o adapter port apenas valida interface/capacidades; não executa network I/O, autenticação, credenciais, `execute()`, `readback()` ou `verifyEvidence()` em provider real. Portanto o fluxo termina no gate de autorização/registro de tentativa; nenhum efeito externo é demonstrado.

### 3. AUD9-01 — recuperação/fencing

- PostgreSQL 18 CI testa reserva concorrente, idempotência, expiração/takeover de lease, rejeição de fencing antigo, reclaim do outbox e restore lock/epoch em banco efêmero.
- A revisão do simulador local contém regressões para JSON canônico estrito, epoch de restore e UNKNOWN que bloqueia replay até reconciliação.
- Não há prova de processo real crashado em cada fronteira, backup restore operacional, autoridade independente autenticada ou fencing nativo em destino remoto.
- AUD9-01 permanece OPEN/P0.
### 4. Matriz de destino e hosting

- DynamoDB continua o melhor candidato técnico para piloto estruturado isolado, sujeito a escrita condicional/transactional, receipt e readback fortemente consistente. Não é emulator nem adapter implementado; conta, região, orçamento e permissões não foram verificados/aprovados.
- S3 é candidato para objetos/artefatos condicionais, mas ETag sozinho não equivale a fencing monotônico.
- Dropbox é candidato posterior para documentos; a revisão de API não comprova fencing monotônico no limite do efeito.
- Google Drive permanece metadata-only READ_ONLY e não pode ser usado como destino de escrita protegido; respeitar DISABLED_BY_ADMIN.
- Vercel é somente candidato de hosting: não existe projeto AIO Hub confirmado, domínio/callback HTTPS nem deployment.
- Nenhuma seleção ou provisionamento ocorreu. AUD9-02 permanece OPEN/P0.
### 5. CI, PR e readback documental

No HEAD documental `3680b7cb9bbaa337ef65f3b06561adaa5d6097d9`, os três workflows terminaram SUCCESS:

- P0 Contract Tests — run `41231192787`.
- PostgreSQL 18 Integration — run `41231192877`.
- Runtime Tests — run `41231193087`.
As contagens detalhadas lidas na execução anterior do mesmo código-fonte (`ce6ae5ad133e3da06ccad54dc07f6f8097335c59`) foram PostgreSQL 135/135, Runtime 2/2, P0 123 pass, 0 fail, 1 skipped. O HEAD `3680b7c` contém atualização documental; as fontes de código testadas não foram alteradas por esse commit. O readback dos jobs no HEAD atual confirmou sucesso em todos os passos.

PR #4 permanece OPEN / DRAFT / NOT MERGED, base `main`. AIO Digital Office permanece N3 provisório. AUD9-01 e AUD9-02 continuam OPEN/P0. Sem merge, deploy, conexão, credenciais, OAuth, gasto, provisionamento ou efeito externo.

**Próximo gate reservado ao CEO:** ratificação específica de candidato, destino, operação, recurso de teste, região, permissões e limite de custo antes de qualquer teste vivo. A autorização documental/isolada existente não substitui esse gate.

## TURBO 10 — próxima etapa técnica e reconciliação (31/10/2026)

Lote de dez frentes concluído: permissões do repositório, estado do PR, inventário de 72 arquivos, reviews, CI do HEAD anterior, package/runtime, README, endpoint HTTP, mapa de componentes P0 e patch do PR.

**Achados confirmados**

- PR #4 continua OPEN / DRAFT / NOT MERGED; branch `feat/aio-hub-durable-vertical-slice-001`.
- HEAD anterior auditado: `3680b7cb9bbaa337ef65f3b06561adaa5d6097d9`.
- Três workflows nesse HEAD: P0 Contract Tests, PostgreSQL 18 Integration e Runtime Tests — SUCCESS.
- Nenhuma review submetida foi retornada pela listagem.
- Runtime HTTP segue health/status apenas; módulos operacionais permanecem desabilitados.
- Não foi comprovado worker/provider runtime consumidor do port, efeito externo, destino com fencing nativo ou readback remoto autenticado.
**Artefato aditivo criado e verificado**

- `docs/implementation/TURBO-10-NEXT-EXECUTION-BLUEPRINT-001.md`
- Commit: `1127ffce464a1db8dea2049e55527a082f814411`.
- Readback: blob `620f51feb493021f6aed15458ac53a2d57a76877`; conteúdo e gate CEO confirmados.
- PR #4 atualizado para HEAD `1127ffce464a1db8dea2049e55527a082f814411`, 73 arquivos, ainda OPEN/DRAFT/não merged.
- Nenhum workflow foi disparado para o commit documental, pois os filtros atuais de CI não incluem `docs/**`. Nenhum teste novo é reivindicado para esse commit.
**Próximo incremento seguro:** worker provider-neutral contra fake adapter determinístico e harness PostgreSQL isolado. A implementação não foi realizada neste lote. Qualquer teste vivo continua bloqueado até autorização CEO específica de provider, recurso, região, operação, permissões e limite de custo.

**Estado:** AUD9-01 OPEN/P0; AUD9-02 OPEN/P0. Sem merge, deploy, provisionamento, credenciais, OAuth, serviço pago ou efeito externo.

## Ação imediata — Worker Provider-Neutral (31/10/2026)

**Implementação no branch existente**

- Criado `src/p0/provider-neutral-worker.mjs` e `tests/p0/provider-neutral-worker.test.mjs`.
- Worker valida claim/owner, autoridade, contrato e destino; chama o gate durável PostgreSQL antes do adapter; exige correspondência entre enforcement mode do adapter e fencing mode persistido; trata resposta/erro de execução como ambíguo até readback; exige evidência verificada antes da finalização; mantém UNKNOWN/RECONCILING sem retry inseguro.
- Adapter usado nos testes é fake/determinístico. Não há SDK de provedor, rede, credenciais ou integração externa. O worker não foi ligado ao runtime HTTP nem a um serviço de worker ativo.
**CI no HEAD de código **`1aba5ad4d2acca564c94c58b0bec572867be9a33`

- P0 Contract Tests 41232051141: SUCCESS — 131 testes, 130 pass, 0 fail, 1 skip.
- PostgreSQL 18 Integration 41232051096: SUCCESS — 142 pass, 0 fail, 0 skip.
- Runtime Tests 41232007610: SUCCESS — 2 pass, 0 fail, 0 skip.
- Após o registro documental, novo CI no HEAD `3cb5140520e452240448bd6eca36445ea4798b34` repetiu com SUCCESS: P0 (130/131, 1 skip), PostgreSQL 18 (142/142) e Runtime (2/2).
- Primeira tentativa de P0 detectou fixture incompleto do fake gate; proteção bloqueou corretamente. Fixture foi corrigido para fornecer `NATIVE_FENCING`; teste negativo de incompatibilidade foi mantido. A versão final acima passou.
**Documento aditivo no GitHub**

- `docs/implementation/PROVIDER-NEUTRAL-WORKER-IMPLEMENTATION-EVIDENCE-001.md`
- Commit `3cb5140520e452240448bd6eca36445ea4798b34`; blob `e7dbd4dcf7e94f8c26ee1205f46441b662ddbf8e`; readback confirmou os resultados e a observação Vercel.
- PR #4 continua OPEN / DRAFT / NOT MERGED; 76 arquivos no PR.
**Observação importante — Vercel**

- Após os commits no branch, a integração já conectada publicou automaticamente o check `Vercel Preview Comments` e apresentou URL de preview: https://aio-hub-git-feat-aio-hub-durable-7e3363-wfjajara-2123s-projects.vercel.app
- Não foi solicitada nem executada ação manual de deploy pela execução. O preview foi acionado automaticamente pela integração existente; não é produção nem prova de prontidão operacional. Nenhuma ação adicional na Vercel foi tomada.
**Limites e estado**

- O worker é código de orquestração provider-neutral e não está em runtime ativo; adapter fake apenas.
- Sem prova de destino externo, fencing nativo, readback remoto autenticado ou crash/restore real.
- AUD9-01 OPEN/P0; AUD9-02 OPEN/P0. Sem merge, provider ratificado, credenciais, OAuth, recurso pago ou dispatch externo.
## Atualização de execução — Worker com Durable Recovery Ownership (31/10/2026)

Foi implementada uma evolução do worker provider-neutral na branch `feat/aio-hub-durable-vertical-slice-001`:

- Worker atualizado para persistir UNKNOWN após resposta/erro ambíguo e adquirir posse de recuperação durável antes de iniciar readback.
- Finalização vinculada a recovery ID, identidade do reconciliador, geração monotônica e authority epoch.
- O adaptador PostgreSQL revalida a posse de recuperação no momento da finalização; falha de aquisição ou perda/supersessão do lease mantém UNKNOWN e retry bloqueado.
- Testes adicionados para aquisição de posse, falha de autorização/posse, lease perdido/supersedido e identidade divergente.
- Commit de implementação: `ba214984f67ed4625ef4d5d9e858507e1b0f62d4`.
- Commit dos testes: `6e9aa288e82f76c7aef7e5e868618bd8bc96ffcd`.
- CI no commit de testes: P0 Contract Tests 41232482497 — SUCCESS; Runtime Tests 41232482556 — SUCCESS; PostgreSQL 18 Integration 41232482467 — SUCCESS.
- Evidência documental criada e lida de volta: `docs/implementation/DURABLE-RECOVERY-WORKER-INTEGRATION-EVIDENCE-001.md`, commit `010a67fd697c556863337f25132afb9c6d2ff2fe`, blob `d9d7ab92660f33e6375cd8e3235110f2de2ca422`.
Limites: adapter de destino continua fake; não há provider SDK, credenciais, OAuth, escrita externa, prova de fencing nativo, readback autenticado de provedor ou crash/restore real. A suite PostgreSQL 18 passou, mas não transforma o fake adapter em integração externa homologada. PR #4 segue OPEN/DRAFT/NOT MERGED; AUD9-01 e AUD9-02 seguem OPEN/P0. Nível global do AIO Digital Office permanece N3 provisório; não há certificação N4/N5/N6 do projeto completo.

## Atualização — testes integrados do worker com PostgreSQL 18 (31/10/2026)

Foi acrescentada ao arquivo `tests/p0/postgres18.integration.test.mjs` uma cobertura de integração do próprio `dispatchClaimedOutboxItem()` com `PostgresCoordinationAdapter`:

- Disputa concorrente de dois workers por um único item de outbox, exigindo exatamente um claim vencedor.
- Fluxo positivo completo com gate de contrato/autoridade PostgreSQL, persistência de UNKNOWN, aquisição de recovery ownership, readback fake, verificação e finalização durável.
- Expiração forçada do lease durante readback, takeover por outro reconciliador, rejeição da finalização pelo proprietário antigo e finalização pelo novo proprietário.
- Commit: `2d07fc38d586f87dccd04aa9a7ee60c4804237ae`.
- Readback do arquivo de teste: blob `ef3512a8cfd09367e25caea7fa1bcefb3c863a72`.
**Estado correto:** código e casos de teste foram adicionados e lidos de volta. A execução desses novos casos ainda NÃO está verificada: não foi localizado workflow GitHub Actions associado ao commit nesta leitura. O único check visível no commit foi o check automático Vercel Preview, concluído com sucesso; isso não executa nem substitui os testes PostgreSQL. Não declarar os novos casos como PASS.

Limites: PostgreSQL 18 do workflow é o alvo de teste, mas até a execução CI os resultados permanecem pendentes. O adapter de destino é fake; não há escrita externa, credenciais, OAuth, fencing nativo de provedor ou produção. PR #4 segue OPEN/DRAFT/NOT MERGED; AUD9-01 e AUD9-02 seguem OPEN/P0.

## Resultado verificado — Worker + PostgreSQL 18 (31/10/2026)

A integração foi corrigida e validada no commit final `1f9d69c56667769afa7f0b037f3d59aa4e8490e5`.

**Casos integrados aprovados no PostgreSQL 18:**

- Disputa concorrente de claims: apenas um dos dois workers recebe o item; worker executa fluxo de ponta a ponta e a finalização durável registra COMMITTED.
- Takeover: o lease do reconciliador inicial expira durante o readback; o segundo reconciliador assume com geração 2; a finalização do worker antigo permanece bloqueada; o novo proprietário conclui e libera a posse.
- Ambos os casos aparecem como `ok` nos logs do workflow.
**CI no commit final:**

- PostgreSQL 18 Integration — run 41233771322: SUCCESS, **147 pass, 0 fail, 0 cancelled, 0 skipped**.
- P0 Contract Tests — run 41233771344: SUCCESS, **133 pass, 0 fail, 0 cancelled, 1 skipped**.
- Runtime Tests — run 41233771312: SUCCESS, **2 pass, 0 fail, 0 cancelled, 0 skipped**.
Os totais entre workflows não devem ser somados como casos únicos, pois há sobreposição de suites. A primeira tentativa do novo teste foi cancelada por um problema de escopo do contexto de subtestes; o contexto foi corrigido e a execução final acima passou integralmente no workflow PostgreSQL 18.

**Estado:** implementação, testes integrados e CI VERIFICADOS para o ambiente de teste PostgreSQL 18 com adapter fake. Não comprova integração com provedor real, fencing nativo externo, credenciais, readback autenticado, deploy ou operação de produção.

PR #4 permanece OPEN / DRAFT / NOT MERGED, head `1f9d69c56667769afa7f0b037f3d59aa4e8490e5`, 77 arquivos alterados. AUD9-01 e AUD9-02 permanecem OPEN / P0. A maturidade global do AIO Digital Office permanece N3 provisória; não promover o projeto completo para N4/N5/N6 com base apenas nesta fatia técnica.

## Evidence update — Recovery Worker independente — 31/10/2026

- Implementado no branch `feat/aio-hub-durable-vertical-slice-001`, commit `f076b0867ae61bc46362b8a6c706e6f5aac72290`.
- Criado `src/p0/provider-neutral-recovery-worker.mjs`: recuperação de tentativas persistidas `UNKNOWN` por um novo reconciliador, sem depender do claim/worker original.
- Criado `getDispatchAttemptForRecovery()` no adaptador PostgreSQL para carregar a tentativa e o payload persistido, validando estado, epoch e autoridade operacional.
- Criados cinco testes unitários: recuperação readback-only, readback inconclusivo, perda de lease, epoch divergente e evidência inválida.
- Integração PostgreSQL 18: novo cenário comprova que um reconciliador novo recupera uma tentativa `UNKNOWN` após o processo original deixar de existir; o contador de chamadas de `execute()` permanece zero.
- PostgreSQL 18 Integration run 41234519028: SUCCESS — 153 passed, 0 failed, 0 skipped. O subteste de recuperação independente consta como `ok`.
- P0 Contract Tests run 41234520023: SUCCESS — 138 passed, 0 failed, 1 skipped.
- Runtime Tests run 41234518900: SUCCESS — 2 passed, 0 failed.
- Houve uma primeira execução de CI com falha de sintaxe na inserção do teste de integração; o bloco foi corrigido e a nova execução dos três workflows passou. A falha inicial permanece registrada no histórico do CI.
- Escopo comprovado: PostgreSQL 18 de CI + fake provider determinístico. Não comprova provider real, autenticação externa, readback remoto autêntico, fencing nativo de destino ou efeitos externos exactly-once.
- PR #4 permanece OPEN / DRAFT / NOT MERGED. AUD9-01 e AUD9-02 permanecem OPEN/P0. Maturidade permanece N3 provisória. Nenhum deploy de produção ou integração real foi autorizado.
## Evidence update — Recovery Supervisor — 31/10/2026

- Implementado no branch `feat/aio-hub-durable-vertical-slice-001`, commit final `51eb767937d98a251f856076026ddc642f07222f`.
- Criado `src/p0/provider-neutral-recovery-supervisor.mjs`: descoberta/orquestração bounded de tentativas `UNKNOWN` e `RECONCILING`, resolução de adapter por destino, isolamento de falhas por item, concorrência configurável limitada (1–10) e resumo por estado.
- Criado `listRecoverableDispatchAttempts()` no adaptador PostgreSQL: consulta read-only, limitada (máximo 100), ordenação determinística, somente epoch atual e sistema ACTIVE; não concede ownership. Cada tentativa ainda exige aquisição transacional de recovery lease e validação de autoridade pelo Recovery Worker.
- Criados quatro testes unitários do supervisor: descoberta/limite/ordem; isolamento de falha; rejeição de epoch diferente; limite de concorrência.
- Adicionado teste real PostgreSQL 18 para a consulta de descoberta, comprovando retorno de tentativa UNKNOWN da epoch atual.
- P0 Contract Tests run 41234946639: SUCCESS — 143 testes, 142 pass, 0 fail, 1 skipped.
- Runtime Tests run 41234946674: SUCCESS — 2 pass, 0 fail.
- PostgreSQL 18 Integration run 41234946715: SUCCESS — 158 pass, 0 fail, 0 skipped. Inclui teste de descoberta SQL.
- Uma execução anterior de P0 falhou por fixture de teste que declarava epoch atual no candidato estrangeiro; fixture foi corrigida e a execução final passou. Falha inicial preservada no histórico do CI.
- Limites: supervisor é biblioteca/orquestrador invocável, não serviço daemon/cron implantado; adapters de destino continuam fake/testes, sem credenciais ou provider real. Não prova readback externo, fencing nativo do destino ou exactly-once externo.
- PR #4 permanece OPEN / DRAFT / NOT MERGED. AUD9-01 e AUD9-02 permanecem OPEN/P0. Maturidade N3 provisória. Nenhum deploy, merge ou integração real autorizado.
## Recovery Operations Monitor — implementação e verificação (31/10/2026)

**Estado:** IMPLEMENTADO NA BRANCH / TESTADO / READBACK VERIFICADO. Não habilitado em produção e ainda sem fonte de dados autenticada conectada ao runtime.

- PR #4 permanece como trilha de implementação; branch `feat/aio-hub-durable-vertical-slice-001`.
- Commit final desta entrega: `ff2afe5966882e3a6e33cb719e0c7a7be6ef5518`.
- O adapter PostgreSQL recebeu `getRecoveryOperationsSnapshot({limit})`: consulta somente leitura, limitada a 1–100 itens, restrita à época de autoridade atual; retorna UNKNOWN/RECONCILING, leases ativos/expirados, maior geração, falhas/conflitos, fila de revisão humana, duração média e metadados recentes.
- Novo endpoint `api/recovery-operations.mjs`: somente GET; responde 503 fail-closed quando o provedor não está configurado ou falha; não expõe detalhes internos de erro.
- Dashboard em `public/index.html`: oito indicadores e fila de recuperação; exibe indisponibilidade em vez de métricas simuladas quando não há fonte operacional conectada.
- Testes adicionados em `tests/p0/recovery-operations-monitor.test.mjs`, `tests/runtime/recovery-operations.test.mjs` e integração PostgreSQL 18 em `tests/p0/postgres18.integration.test.mjs`.
**CI no commit final:**

- PostgreSQL 18 Integration — run 41235425948: SUCCESS, 159 pass, 0 fail, 0 skipped. Inclui execução real da consulta do monitor no PostgreSQL 18 efêmero.
- Runtime Tests — run 41235425970: SUCCESS, 6 pass, 0 fail, 0 skipped.
- P0 Contract Tests — run 41235425950: SUCCESS, 143 pass, 0 fail, 1 skipped.
**Limites e bloqueios preservados:** endpoint ainda não recebe pool/provedor autenticado; nenhuma conexão externa foi habilitada; nenhum dado operacional real é exibido no dashboard até wiring autenticado e revisão de segurança. Nenhum worker/daemon/cron foi iniciado. PR #4 deve permanecer Draft, OPEN e NOT MERGED. AUD9-01 e AUD9-02 continuam OPEN/P0. Nenhum deploy de produção foi realizado.

## Recovery Monitor Data Source Readiness 001 — 31/10/2026

**Estado:** auditoria e preparação de segurança IMPLEMENTADAS; testes CI PASSARAM; integração real BLOQUEADA por ausência de provedor PostgreSQL físico aprovado e autenticador confiável configurado.

- Commit: `afac092b8e23cf32a8d1de28aef757a80216bfc2` — PR #4 permanece OPEN / DRAFT / NOT MERGED.
- Auditoria runtime: `api/index.mjs` é shell; endpoint `api/recovery-operations.mjs` permanece 503 por padrão; adapter PostgreSQL recebe pool injetado, mas não há pool factory/runtime wiring comprovado; package Node 22.x não declara driver PostgreSQL; migrations 001–004 são schema de referência, não banco provisionado.
- Banco: PostgreSQL 18 permanece somente como alvo lógico/schema. Nenhum provedor, projeto, região, endpoint ou network path físico foi aprovado. Neon explicitamente excluído. Nenhuma conexão ou migration executada.
- Segurança: query de snapshot agora usa `BEGIN READ ONLY` / `COMMIT`, com `ROLLBACK` e liberação da conexão. Endpoint exige authenticator server-side injetado e principal verificado com issuer, audience, subject e scope `aiohub:recovery-monitor:read`; handler padrão continua desconectado e fail-closed.
- Arquitetura especifica autenticador com verificação criptográfica/JWKS, database role SELECT-only, TLS verificado, rede restrita, pool/timeouts, projeção mínima e secrets apenas em secret manager/configuração server-side aprovada. Nenhuma credencial ou segredo foi solicitado, gerado ou armazenado.
- Documento criado: `docs/security/RECOVERY-MONITOR-DATA-SOURCE-READINESS-001.md`.
**CI no commit final:**

- Runtime Tests run 41235851814: SUCCESS — 8 pass, 0 fail, 0 skipped.
- PostgreSQL 18 Integration run 41235851760: SUCCESS — 160 pass, 0 fail, 0 skipped.
- P0 Contract Tests run 41235851719: SUCCESS — 144 pass, 0 fail, 1 skipped.
**Readback:** documentação, endpoint, adapter e testes recuperados do commit final e conferidos. PR #4: 85 arquivos alterados; OPEN / DRAFT / NOT MERGED. Sem deploy, merge, provisioning, OAuth, secrets, integração externa ou produção.

**Próximos bloqueios obrigatórios:** escolha e aprovação do provedor PostgreSQL não produtivo; provisão somente após autorização separada; criação e readback de grants SELECT-only; escolha/configuração do issuer/JWKS e audience; rede/TLS/pool/timeouts; wiring autenticado; testes end-to-end e parecer independente Security & Risk; gate final do CEO.

## Recovery Database Provider Selection 001 — 31/10/2026

**Estado:** comparação concluída; recomendação preparada; NENHUM provedor selecionado ou autorizado. Nenhum provisionamento, segredo, conexão, migration, deploy ou produção.

**Recomendação para decisão do CEO:** Crunchy Bridge Standard-4 em AWS São Paulo (sa-east-1), como candidato a POC não produtivo, sujeito a cotação regional exata e decisão de rede/custo Vercel. A escolha é recomendação, não aprovação.

### Evidência do ambiente atual (somente leitura)

- Vercel team/projeto aio-hub: plano Hobby; saída padrão tem IP dinâmico. Static IPs exigem Pro/Enterprise; Secure Compute/rede privada exige Enterprise.
- Supabase account/org: plano Free. Projeto existente está INACTIVE, região us-west-2, PostgreSQL 17.6.1.155. Não é base AIO aprovada, não satisfaz a meta PG18 e não deve ser reativado/reutilizado sem decisão separada.
- Neon permanece explicitamente excluído.
### Comparação

- Crunchy Bridge: PG18 documentado; AWS sa-east-1 listado; Standard-4 inclui PgBouncer/suporte; documentação descreve daily/WAL backups, PITR e private networking. Preço público de referência AWS East Standard-4: USD 70/mês + USD 0.10/GB de storage; preço exato São Paulo varia e precisa de cotação. Hobby-0/1 não recomendados para ledger durável (sem HA standby, sem PgBouncer, suporte best-effort, sem SLA).
- Amazon RDS PostgreSQL: PG18 disponível em São Paulo; IAM DB authentication e Multi-AZ disponíveis. Maior controle AWS-native, porém exige configuração de VPC/SG, pooling (RDS Proxy opcional), backups, logs, secrets/network e cálculo completo de custos.
- Supabase Pro: melhor documentação de integração Vercel/serverless e região São Paulo; Pro começa em USD 25/mês, 8 GB DB e 250 GB egress, USD 10 compute credits; backups diários 7 dias; PITR 7 dias cerca de USD 100/mês. Entretanto, disponibilidade de PostgreSQL 18 não foi confirmada no material oficial consultado e o projeto existente está em PG17; não passa no gate PG18 até confirmação formal/POC.
### Segurança mínima

- Usuário dedicado somente leitura, sem ownership/superuser/DDL; SELECT apenas em view de metadados mínima; nenhum acesso a payloads, credenciais ou evidence blobs.
- Transação BEGIN READ ONLY como segunda barreira; TLS com verificação de certificado/hostname; pool/timeout/limites; autenticação da aplicação com issuer/audience/expiry/scope verificados.
- Não abrir database ingress para 0.0.0.0/0. Vercel Hobby não oferece IP estático; Pro oferece Static IPs e Enterprise Secure Compute permite rede privada dedicada.
- Definir RPO/RTO, executar restore drill isolado e confirmar que restore do banco não prova exactly-once de entregas externas.
Documento criado e readback confirmado: docs/architecture/RECOVERY-DATABASE-PROVIDER-SELECTION-001.md. Commit: 86083406e6e3b2d4bb09032882169e7907508257. PR #4 permanece OPEN / DRAFT / NOT MERGED.

### Gate de CEO pendente

1. Aprovar/rejeitar Crunchy Bridge Standard-4 sa-east-1 como candidato a POC não produtivo.
1. Definir teto mensal USD após cotação exata incluindo storage, HA, backups, rede e tributos.
1. Decidir Vercel Hobby → Pro para Static IPs, Enterprise Secure Compute ou rejeitar arquitetura.
1. Aprovar escopo e dados sintéticos do POC não produtivo.
1. Autorizar provisionamento apenas em comando posterior explícito.
**Sem autorização:** não foi iniciado trial billable, criado recurso, configurado ambiente, criado segredo, feita conexão, executada migration, alterado plano, feito deploy ou produção.


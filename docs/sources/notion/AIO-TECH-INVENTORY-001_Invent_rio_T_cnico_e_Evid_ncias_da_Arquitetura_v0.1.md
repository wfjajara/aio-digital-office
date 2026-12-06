# AIO-TECH-INVENTORY-001 — Inventário Técnico e Evidências da Arquitetura v0.1

Identificador: AIO-TECH-INVENTORY-001
Projeto: AIO Digital Office / AIO-TECH-CONTRACT-001
Versão: 0.1 — INVENTÁRIO DOCUMENTAL INICIAL
Data: 2026-10-30
Estado: DRAFT — EVIDÊNCIA DOCUMENTAL PARCIAL — NÃO É INVENTÁRIO DE RUNTIME.

# 1. Objetivo

Consolidar o que está documentado sobre a arquitetura e separar fatos documentais, requisitos propostos e elementos técnicos ainda não identificados. Este inventário é a base factual para o ADR-CTO-001 e para a resolução dos bloqueadores AUD9-01 e AUD9-02.

# 2. Método e limites

Foram considerados os artefatos documentais referenciados abaixo. Esta revisão não acessou repositórios de código, ambientes cloud, bancos, filas, configurações, logs, deploys, credenciais ou sistemas de destino. Portanto, “não identificado” significa que a evidência não aparece nas fontes examinadas; não significa que o recurso inexista.

Classificações:

- CONFIRMADO DOCUMENTALMENTE: consta explicitamente em artefato examinado.
- REQUISITO/PROPOSTA: arquitetura desejada ou regra proposta, ainda não comprovada em execução.
- NÃO IDENTIFICADO: falta evidência documental suficiente.
- NÃO VERIFICADO: existe menção, mas não foi possível confirmar configuração ou funcionamento.
# 3. Inventário consolidado

# 4. Fontes documentais examinadas

1. ARQ-001 — organograma/arquitetura do AIO Digital Office: define papéis e responsabilidades, mas não comprova runtime ou stack implantada.
1. AIO-LCM-DATA-001 — governança de dados e fontes: leitura antes de escrita, proveniência e autorização específica.
1. AIO-CTO-DEC-001 — decisão de escopo do CTO: permite auditoria, reconciliação, especificação, desenho e planejamento; não presume implementação ou infraestrutura paga.
1. AIO-OPS-CONTRACT-001 v0.1 — contratos operacionais integrados: rascunho de interfaces, permissões, eventos e critérios de encerramento.
1. AIO-TECH-CONTRACT-001 v0.2.9-draft — requisitos propostos para reserva, fencing, dispatch e DestinationContract.
1. AIO-TECH-AUDIT-009 — mantém AUD9-01 e AUD9-02 como bloqueadores.
1. ADR-CTO-001 v0.1 — alternativas para coordenação e fencing; decisão de stack não tomada.
# 5. Evidência técnica ainda necessária

Para converter este inventário documental em inventário técnico verificado, CTO/Engenharia devem anexar, quando disponíveis e com acesso autorizado:

- URLs/IDs dos repositórios, branch/commit e componentes responsáveis.
- Nome do projeto cloud, ambiente, região e deployment ativo.
- Banco/engine/versão, schema relevante e configuração de transações (sem expor segredos).
- Filas, outbox, workers, agendadores e suas versões/configurações.
- Modelo de identidade de serviço e permissões efetivas.
- Runbooks de backup/restore, retenção, RPO/RTO e evidências de recuperação.
- Logs/trace/metrics e política de retenção.
- Lista de destinos, operações, owners e capacidades de readback/deduplicação.
- Custos atuais e limites aprovados; não contratar nem habilitar serviço pago como parte deste inventário.
Não anexar tokens, senhas, chaves privadas, segredos, dados pessoais ou dumps sensíveis. Usar referências seguras e redigidas.

# 6. Registro de validação

# 7. Próximas ações e gates

1. CTO/Engenharia: preencher evidências técnicas de INV-03 a INV-09 ou declarar formalmente “não existe/não identificado”.
1. OPS/Orquestrador: revisar autoridade, ownership, retomada e fronteiras operacionais.
1. Segurança/Risk: revisar identidade, segregação, fencing, exposição de dados e fail-closed.
1. Owners de destino: identificar operações reais e fornecer DestinationContracts.
1. Atualizar ADR-CTO-001 apenas com decisões apoiadas por evidências.
1. Solicitar nova auditoria independente somente após anexar evidências suficientes.
Nenhuma dessas atribuições presume aceite dos respectivos owners. A coleta deve ser read-only; qualquer alteração, conexão, contratação, mudança de permissão ou execução de teste exige autorização específica.

# 8. Estado e limites

- Inventário documental inicial: CONSOLIDADO.
- Inventário técnico de runtime: INCOMPLETO / NÃO VERIFICADO.
- Stack canônica: NÃO IDENTIFICADA.
- ADR-CTO-001: decisão não tomada.
- AUD9-01 e AUD9-02: BLOQUEADORES ABERTOS.
- Schema, fixtures, testes, runtime, persistência, migração, integração, enforcement, deploy e produção: NÃO EXECUTADOS/NÃO AUTORIZADOS.
Conclusão: DOCUMENTARY_INVENTORY_CREATED / RUNTIME_INVENTORY_PENDING / BLOCKERS_OPEN / SCHEMA_FREEZE_BLOCKED.

# 9. Proveniência

- ARQ-001: ARQ-001 — Arquitetura Consolidada do AIO Digital Office — v1.0
- AIO-LCM-DATA-001: AIO-LCM-DATA-001 — Contrato de Dados e Integração v1.0
- AIO-CTO-DEC-001: AIO-CTO-DEC-001 — Aprovação das Cinco Frentes de Evolução Tecnológica — 2026-10-30
- AIO-OPS-CONTRACT-001: AIO-OPS-CONTRACT-001 — Contratos Operacionais Integrados v0.1 (Rascunho)
- AIO-TECH-CONTRACT-001 v0.2.9: AIO-TECH-CONTRACT-001 — Reconciliação v0.2.9-draft
- AIO-TECH-AUDIT-009: AIO-TECH-AUDIT-009 — Auditoria Independente da v0.2.9
- ADR-CTO-001 v0.1: ADR-CTO-001 — Decisão de Stack e Protocolo de Coordenação v0.1 — DRAFT
Documento novo e independente; não altera nem substitui fontes anteriores.

# 10. Evidências read-only de GitHub e Vercel — adendo 0.2 (2026-10-30)

Esta seção complementa o inventário inicial sem substituir o conteúdo anterior. A inspeção foi limitada aos conectores GitHub, Vercel e Notion. **Neon foi explicitamente excluído por instrução do CEO e não foi consultado.** Nenhuma variável de ambiente ou segredo foi lido.

## 10.1 GitHub — repositórios visíveis na conta consultada

Arquivos consultados no control-plane: README.md e package.json na branch padrão. O README documenta endpoint GET /api/sync-status e leitura da Base Oficial do AIO Prop por service account Google com papel Viewer; variáveis obrigatórias são nomeadas, mas seus valores não foram consultados. Isto demonstra documentação de uma integração de leitura do AIO Prop, não um mecanismo de coordenação transacional ou fencing.

## 10.2 Vercel — projeto e deployments

- Projeto localizado: `aio-prop-control-plane-dev`.
- Framework reportado: Next.js; Node.js configurado como 24.x.
- SSO protection: habilitada para deployments, com exceção de custom domains conforme configuração retornada. Password protection e trusted IPs aparecem desabilitados.
- Domínios associados: `aio-prop-control-plane-dev.vercel.app` e dois domínios de projeto/branch listados pela Vercel.
- LatestDeployment reportado como READY, mas `target=null`; portanto não classificar como produção sem evidência adicional.
- A listagem de 10 deployments retornou 9 READY e 1 CANCELED. Os registros recentes apontam para o repositório `wfjajara/aio-prop-control-plane-dev`, com branches/refs como `pqb-v2-answer-surface-closure-v1` e SHAs específicos. Isso confirma vínculo Git/Vercel e deployments de preview/target não identificado; não comprova promoção para produção.
## 10.3 O que ficou confirmado e o que continua em aberto

## 10.4 Restrição expressa — Neon

Neon está excluído desta investigação. Nenhuma chamada, consulta, listagem ou inspeção foi feita ao Neon. Não inferir ausência ou existência de recursos Neon; o estado é FORA DO ESCOPO POR INSTRUÇÃO DO CEO.

## 10.5 Reclassificação e gates

- INV-03 (stack canônica de coordenação): permanece NÃO IDENTIFICADA. A stack do Control Plane de desenvolvimento foi identificada, mas não sua autoridade no contrato de execução.
- INV-04 (banco/engine/isolamento): permanece NÃO IDENTIFICADO; Neon não foi consultado e nenhuma outra fonte de banco foi comprovada nesta etapa.
- INV-05 (outbox/fila/workers): permanece NÃO IDENTIFICADO.
- INV-06 (fencing validado no destino): permanece NÃO VERIFICADO.
- INV-07 (destinos e DestinationContracts reais): permanece NÃO IDENTIFICADO.
- Deploy do Control Plane: evidência parcial adicionada; não equivale a deploy do coordenador nem validação de produção.
Próximo gate: inspeção read-only do código e configuração não secreta do repositório Control Plane para mapear rotas, persistência e dependências, seguida da identificação de um destino/operação-piloto reversível. Qualquer teste de execução, alteração de ambiente, leitura de valores secretos, conexão adicional ou mudança de infraestrutura requer autorização específica.

Conclusão atualizada: GITHUB_REPO_FOUND / VERCEL_PROJECT_AND_DEPLOYMENTS_FOUND / CONTROL_PLANE_STACK_IDENTIFIED / COORDINATOR_AUTHORITY_UNPROVEN / NEON_EXCLUDED / BLOCKERS_OPEN / SCHEMA_FREEZE_BLOCKED.

# 11. Inspeção estática do código — adendo 0.3 (2026-10-30)

Escopo: leitura de arquivos do repositório `wfjajara/aio-prop-control-plane-dev`, no commit associado ao deployment Vercel consultado (`a0624730eb1a694a19e10f502fe812cb671abf93`). Nenhum endpoint foi chamado, nenhuma aplicação foi executada e nenhuma conexão a serviços externos foi realizada. Não foram lidos valores de variáveis de ambiente, tokens, chaves ou segredos.

## 11.1 Arquivos e evidências

## 11.2 Restrição Neon — reforço e achado de código

O código estático da rota `wave2-auth-closure` contém endpoints literais associados ao Neon. Esta descoberta é registro de conteúdo do repositório, **não** resultado de conexão, consulta ou validação do serviço. A determinação do CEO permanece: Neon EXCLUÍDO. Não acessar, testar, validar, inspecionar, consultar, conectar ou executar qualquer caminho que alcance esses endpoints. Não copiar endpoints completos nem identificadores de tenant para relatórios externos.

## 11.3 Risco de execução acidental — bloqueio recomendado

A rota é descrita no próprio código como Preview-only, mas a condição observada permite prosseguir quando `VERCEL_ENV` está ausente; ela só retorna 404 quando a variável existe e é diferente de `preview`. Além disso, a página principal invoca o handler com o parâmetro `wave2=auth-closure`. Assim, uma chamada à página pode disparar criação de usuários de teste e mutações remotas se executada em ambiente que satisfaça a condição. Este comportamento foi inferido por leitura do código; não foi executado.

**Controle imediato recomendado:** tratar `wave2-auth-closure` como rota de teste com efeitos colaterais e BLOQUEADA PARA EXECUÇÃO. Não abrir a URL com o parâmetro, não chamar a API, não executar E2E/CI que a invoque e não realizar smoke test até decisão formal e redesenho do teste sem Neon, com destino explicitamente autorizado e isolamento demonstrado. A simples condição Preview-only não é evidência suficiente de segurança.

## 11.4 Consequências para o contrato técnico

- O repositório contém lógica de produto, endpoints de leitura da Base Oficial e uma rota de teste que executa mutações em serviços remotos.
- Não foi identificado, nos arquivos examinados, um mecanismo de reserva de execução, lease, fencing monotônico, outbox transacional, fila ou worker de coordenação correspondente ao AIO-TECH-CONTRACT-001.
- A presença de RPCs e operações versionadas em serviço externo de dados não prova que exista fencing de execução no destino nem que a autoridade de coordenação esteja definida.
- O projeto deve ser classificado como Control Plane de desenvolvimento / aplicação AIO Prop; sua autoridade como coordenador geral do AIO Digital Office permanece NÃO COMPROVADA.
- A ausência de ORM/driver/fila no package.json não prova ausência de dependências indiretas ou de serviços remotos; requer inspeção completa do lockfile, dos imports e da configuração, ainda não realizada.
## 11.5 Estado atualizado e decisões necessárias

- Inspeção estática parcial do código: CONCLUÍDA para os arquivos listados.
- Runtime, variáveis de ambiente e segredos: NÃO INSPECIONADOS.
- Neon: EXCLUÍDO POR INSTRUÇÃO DO CEO; nenhuma conexão ou chamada realizada.
- Rota `wave2-auth-closure`: EFEITO COLATERAL ESTÁTICO IDENTIFICADO; NÃO EXECUTAR.
- Canonical Manifest / PQB: lógica de leitura e composição documentada; runtime NÃO TESTADO.
- Reserva, lease, fencing, outbox, filas e workers do coordenador: NÃO IDENTIFICADOS nos arquivos examinados.
- AUD9-01 e AUD9-02: permanecem ABERTOS.
- Schema freeze: BLOQUEADO.
- Nenhum código, configuração, ambiente, dado ou serviço foi alterado.
Próximo gate documental: mapear imports e rotas restantes sem executar código, localizar workflows CI que possam invocar a rota de teste e verificar se a rota está referenciada em documentação ou scripts. Qualquer modificação para bloquear/remover a rota, alterar workflows, desabilitar deployments ou testar correção exige autorização específica do CEO.

# 12. Auditoria estática de entry points e CI/CD — adendo 0.4 (2026-10-30)

## 12.1 Entry point web confirmado

No commit `a0624730eb1a694a19e10f502fe812cb671abf93`, o arquivo `app/page.js` (blob SHA `6077d73149bf1a09ae2b6f81b07a287b204e8dc6`) importa diretamente o handler `GET` de `app/api/wave2-auth-closure/route.js`. Quando o parâmetro de busca `wave2=auth-closure` está presente, a página executa esse handler no servidor e devolve seu resultado no HTML. Não foi observada, nesse caminho do componente, uma verificação de autenticação/autorização de usuário antes da chamada ao handler. Isto é uma constatação estática limitada aos arquivos examinados, não uma avaliação completa de controles de acesso da plataforma.

O próprio handler `GET` da rota (blob SHA `6c93e759f6642bfbdb3ede1a9aeaf6658b749306`) tenta criar duas sessões reais, fazer bind de tenants e executar RPCs de escrita, além de leituras remotas. A condição Preview-only só rejeita quando `VERCEL_ENV` existe e é diferente de `preview`; se estiver ausente, a condição não bloqueia. A rota contém referências literais a serviços Neon. Por decisão expressa do CEO, nenhum desses endpoints será acessado ou testado.

**Classificação:** ENTRY_POINT_CONFIRMED / REMOTE_MUTATION_PATH_CONFIRMED_BY_STATIC_CODE / AUTHORIZATION_GUARD_NOT_OBSERVED_IN_INSPECTED_PAGE_PATH / DO_NOT_INVOKE.

## 12.2 Outros entry points verificados

- `app/api/prop-web/pqb-answer/route.js`: handler de leitura/composição de resposta PQB; a página também o chama em processo quando recebe parâmetro `pqb`. Não foi executado.
- `app/api/prop-web/manifest/route.js`: handler de leitura de ranges por bridge Google Apps Script; não foi executado.
- `app/api/sync-status/route.js`: handler de leitura da Execution_Trace_Log via Google Sheets API; não foi executado.
- `app/api/health/live/route.js`: resposta estática de liveness; não comprova saúde de dependências externas.
A inspeção acima é parcial e não substitui enumeração integral de rotas, middleware, configurações ou políticas de autenticação da plataforma.

## 12.3 CI/CD e automações de repositório — limite de evidência

Foram tentadas buscas de código por `wave2-auth-closure`, `wave2=auth-closure`, termos de Playwright e workflows. A busca de código não retornou resultados utilizáveis. Tentativas de leitura direta de nomes convencionais de workflow/configuração (por exemplo, `.github/workflows/ci.yml`, `test.yml`, `deploy.yml`, `preview.yml`, `production.yml`, `pqb-regression.yml`) retornaram NOT_FOUND para esses caminhos específicos. Também não foram localizados arquivos convencionais `playwright.config.*`, `vitest.config.js` ou `jest.config.js` nesses caminhos específicos.

**Limitação importante:** a integração GitHub disponível nesta inspeção não expôs uma operação de listagem recursiva da árvore de arquivos nem uma listagem completa de workflows. Portanto, NÃO é possível afirmar que não existam workflows, scripts, testes ou outros caminhos automatizados. O resultado é CI_CD_INVENTORY_INCOMPLETE / AUTOMATED_INVOCATION_NOT_VERIFIED. Não se inferiu ausência de automação a partir de buscas vazias ou caminhos convencionais não encontrados.

O package.json consultado declara somente scripts `dev`, `build` e `start`; isso não prova que não existam scripts externos, configurações de plataforma ou automações em outros arquivos.

## 12.4 Controles e decisões

1. Manter `wave2-auth-closure` e o caminho `/?wave2=auth-closure` como NÃO EXECUTAR.
1. Não abrir, chamar, smoke-testar, executar E2E, disparar CI, nem testar qualquer fluxo que possa atingir endpoints Neon.
1. Não ler variáveis secretas, credenciais ou valores de ambiente.
1. Não alterar código, workflows, deployment settings ou infraestrutura sem autorização específica.
1. Para concluir o inventário CI/CD, será necessário acesso read-only a uma listagem completa de árvore/arquivos e workflows, ou que o usuário forneça um snapshot/export da árvore do repositório. Essa inspeção futura deve continuar excluindo Neon.
## 12.5 Estado consolidado

- Entry point de invocação indireta da rota de mutação: CONFIRMADO ESTATICAMENTE.
- Guarda de autorização no caminho inspecionado da página: NÃO OBSERVADA; revisão de segurança necessária.
- Workflows CI/CD: NÃO INVENTARIADOS COMPLETAMENTE.
- Invocação automatizada da rota: NÃO VERIFICADA.
- Neon: EXCLUÍDO POR DETERMINAÇÃO DO CEO; nenhuma conexão ou chamada realizada.
- Rota de teste: NÃO EXECUTAR.
- Nenhum código, configuração, workflow, deployment, dado ou serviço foi alterado.
- AUD9-01/AUD9-02: ABERTOS; schema freeze BLOQUEADO.
# 13. Verificação complementar de configuração e referências — adendo 0.5 (2026-10-30)

## 13.1 Configuração de aplicação consultada

No commit `a0624730eb1a694a19e10f502fe812cb671abf93`:

- `next.config.mjs` (blob SHA `1797bef58708d246e504fb25ec78309f64725f86`) contém apenas a configuração `poweredByHeader: false`. Não foi identificada ali regra de middleware, autenticação ou bloqueio da rota de teste.
- `package.json` (blob SHA `48663ec00d156688ca37cf417a73fa6e91fe1ae2`) mantém somente scripts `dev`, `build` e `start`, sem scripts declarados de teste/E2E.
- Tentativas de leitura de `package-lock.json`, `pnpm-lock.yaml`, `yarn.lock`, `middleware.js`, `middleware.ts`, `proxy.js`, `proxy.ts`, `instrumentation.js`, `instrumentation.ts`, `vercel.json` e `.vercel/project.json` retornaram NOT_FOUND para esses caminhos específicos no ref consultado. Isso não prova ausência de arquivos equivalentes em subpastas ou de configurações mantidas fora do repositório.
## 13.2 CI/CD e histórico de execução

A consulta disponível de runs associados ao commit examinado retornou zero registros. Como essa operação cobre somente runs disparados por pull request e a primeira página, o resultado não permite concluir que não existam workflows ou execuções por outros eventos. A busca de código do conector não retornou correspondências utilizáveis para os termos da rota e dos testes.

Não foi possível obter listagem completa de árvore de arquivos, workflows ativos, schedules, eventos, ambientes ou configurações de deployment por meio das operações GitHub disponíveis nesta sessão. Nenhum workflow foi disparado ou reexecutado; nenhum log de job foi consultado.

## 13.3 Conclusão incremental

- Nenhuma configuração de middleware/proxy foi encontrada nos caminhos convencionais de raiz consultados; cobertura incompleta.
- Nenhum script de teste/E2E está declarado no package.json consultado; cobertura incompleta.
- CI/CD continua NÃO INVENTARIADO COMPLETAMENTE.
- Invocação automatizada da rota continua NÃO VERIFICADA.
- O caminho web indireto identificado no adendo 0.4 continua confirmado estaticamente e deve permanecer bloqueado para execução.
- Não houve chamada a endpoints Neon, execução de código, execução de workflow, leitura de secrets, alteração de código, configuração, deployment ou serviço.
- AUD9-01/AUD9-02 permanecem ABERTOS; schema freeze BLOQUEADO.
## 13.4 Próximo requisito de evidência

Para encerrar a auditoria CI/CD sem ampliar permissões, obter uma exportação read-only da árvore completa do commit e da listagem de workflows/configurações GitHub Actions (incluindo eventos e schedules), além da configuração de deployment relevante sem valores secretos. A revisão deverá apenas localizar referências à rota e seus caminhos de execução; qualquer teste ou correção permanece fora do escopo até autorização específica do CEO.

# 14. Auditoria integral da árvore e workflows — adendo 0.6 (2026-10-30)

## 14.1 Árvore Git confirmada

Foi obtida a árvore Git recursiva do commit `a0624730eb1a694a19e10f502fe812cb671abf93` no repositório `wfjajara/aio-prop-control-plane-dev`. A resposta indicou `truncated=false`, portanto a listagem da árvore desse commit foi integral. Foram identificados, entre outros, quatro workflows sob `.github/workflows/`, três scripts E2E/diagnóstico sob `scripts/`, a rota `app/api/wave2-auth-closure/route.js` e o entry point `app/page.js`. A árvore contém ainda `ops/prop-web-credential-closure-redeploy.txt` e dois arquivos de instrução de trigger Wave2; estes são referências documentais, não prova de execução.

## 14.2 Workflows encontrados e revisão estática

### A. `wave2-auth-e2e.yml`

- Eventos: `workflow_dispatch` e `push` para a branch `pc-wave2-frontend-cutover-v1`, com filtro de paths incluindo a rota `app/api/wave2-auth-closure/**`, rotas auth/A2, `app/page.js` e `package.json`.
- Define `VERCEL_ENV=preview` no job.
- Inicia a aplicação localmente e executa `curl` em `/api/wave2-auth-closure`.
- O próprio handler da rota contém chamadas remotas de criação de sessões e mutações via RPC em serviço Neon. Assim, esse workflow é um caminho automatizado explícito para invocar a rota de mutação e alcançar Neon quando disparado em ambiente com conectividade/configuração compatíveis.
- **Classificação: AUTOMATED_MUTATION_PATH_CONFIRMED_STATICALLY / DO_NOT_RUN.** O workflow não foi disparado nem executado nesta auditoria.
### B. `wave2-auth-diagnose.yml`

- Eventos: `push` na branch `pc-wave2-frontend-cutover-v1` e `workflow_dispatch`.
- Inicia aplicação local com `VERCEL_ENV=preview` e executa `scripts/wave2-auth-diagnose.mjs`.
- O script cria identidades de teste via `/api/auth/sign-up/email`, tenta obter token e executa bind via `/api/a2/preview_test_bind_tenant`. São operações com potencial de efeitos colaterais remotos; a cadeia de proxy/configuração do destino não foi executada nem verificada nesta auditoria.
- **Classificação: AUTH_DIAGNOSTIC_WITH_REMOTE_MUTATION_POTENTIAL / DO_NOT_RUN_UNTIL_DESTINATION_AND_NO-NEON SAFETY ARE PROVEN.**
### C. `wave2-browser-e2e.yml`

- Eventos: `push` na branch `pc-wave2-frontend-cutover-v1` e `workflow_dispatch`.
- Inicia aplicação local com `VERCEL_ENV=preview` e executa `scripts/wave2-browser-e2e.mjs`.
- O script cria duas identidades de teste, usa endpoints auth/A2, executa bind de tenants, grava e lê perfis, tenta mutações append-only, verifica isolamento e consulta entitlements. São operações remotas com efeitos colaterais. A cadeia de proxy e o destino não foram executados nem validados.
- **Classificação: BROWSER_E2E_WITH_REMOTE_MUTATION_POTENTIAL / DO_NOT_RUN.**
### D. `prc-wave1-browser-e2e.yml`

- Eventos: `pull_request` para `main`, `push` para `main` e `workflow_dispatch`.
- Para PR, inicia servidor local com `VERCEL_ENV=production` e executa browser E2E; para push, aguarda e consulta endpoint de canary em URL de produção e executa browser E2E contra a URL de produção.
- O script cria duas identidades via endpoint auth e consulta sessão/contexto e canary. Não foi executado; revisão de destino e autorização permanece fora do escopo.
- **Classificação: PRODUCTION-TARGETING-E2E-AND-CANARY / DO_NOT_RUN AS PART OF THIS AUDIT.** A presença do workflow não demonstra que ele tenha sido executado no commit auditado.
## 14.3 Referências adicionais

- `wave2-auth-closure-trigger.txt` e `wave2-auth-closure-trigger-2.txt` mencionam explicitamente refresh/associação com serviços Neon e estado A3 NOT_STARTED. Não são workflows nem evidência de execução.
- `package.json` não declara comandos de teste, mas a árvore revela scripts chamados diretamente por workflows; portanto a leitura anterior isolada do package.json não era suficiente para concluir sobre automação.
- A listagem de árvore é completa para o commit fixado; a revisão dos quatro workflows e dos três scripts identificados foi estática. Configurações externas do GitHub/Vercel, segredos, environments, branch protection, deployment hooks e workflows em outras branches não foram auditados integralmente.
## 14.4 Estado e controles obrigatórios

1. Não executar, reexecutar, disparar manualmente ou testar `wave2-auth-e2e.yml`, `wave2-auth-diagnose.yml` ou `wave2-browser-e2e.yml` enquanto suas cadeias de destino possam alcançar Neon.
1. Não disparar o workflow PRC Wave1 durante esta auditoria; seu caminho de push inclui destino de produção.
1. Não chamar URLs das rotas, não executar scripts, não abrir preview/produção para teste e não consultar endpoints de serviço.
1. Neon permanece EXCLUÍDO por determinação do CEO. Não foram feitas chamadas, conexões ou validações a Neon.
1. Nenhum workflow foi iniciado, nenhum teste foi executado, nenhum secret foi lido e nenhum código/configuração/deployment foi alterado.
1. O risco de execução acidental deixa de ser apenas uma hipótese de CI: o workflow `wave2-auth-e2e.yml` contém uma invocação explícita da rota de mutação. A rota e o workflow devem permanecer bloqueados até redesenho seguro e autorização específica do CEO.
## 14.5 Reclassificação da auditoria

- Árvore do commit: ENUMERADA COMPLETAMENTE (`truncated=false`).
- Workflows no commit: 4 IDENTIFICADOS E LIDOS.
- Scripts Wave2/PRC: 3 IDENTIFICADOS E LIDOS ESTATICAMENTE.
- Invocação automatizada da rota Wave2: CONFIRMADA NO WORKFLOW `wave2-auth-e2e.yml`.
- Potencial de mutações remotas em outros dois workflows Wave2: IDENTIFICADO ESTATICAMENTE.
- Execução real dos workflows: NÃO VERIFICADA; nenhum workflow executado nesta auditoria.
- Configurações/segredos externos: NÃO INSPECIONADOS.
- AUD9-01/AUD9-02: ABERTOS; schema freeze BLOQUEADO.
## 14.6 Próximo gate recomendado

A prioridade não é ampliar testes: é uma remediação de segurança documental e uma proposta de isolamento. CTO deve apresentar desenho que remova o caminho de mutação de Neon, impeça invocação não autorizada da rota na página e substitua os E2E por destino explicitamente autorizado, isolado e descartável. A proposta deve incluir owners, impacto em workflows, critério de rollback e evidência de que nenhum teste alcança Neon. Nenhuma alteração deve ser feita até autorização específica do CEO.

# 15. Plano documental de remediação de segurança — AIO-TECH-REMEDIATION-010 v0.1 (2026-10-30)

**Status:** PROPOSTA DOCUMENTAL APROVADA PELO CEO PARA ELABORAÇÃO. Não equivale a autorização de implementação, alteração de código, configuração, workflow, deployment, infraestrutura, dados ou serviços externos.

**Escopo:** reduzir o risco identificado na rota `wave2-auth-closure` e nos workflows Wave2, mantendo Neon totalmente excluído por determinação do CEO.

## 15.1 Objetivo e princípio de segurança

Estabelecer um caminho de testes seguro, isolado, auditável e reversível, sem possibilidade de alcançar Neon ou qualquer serviço/dado real não autorizado. Até que esse desenho seja aprovado e comprovado, a rota e os workflows com potencial de mutação remota permanecem bloqueados para execução manual ou automatizada.

## 15.2 Workstreams propostos

### WS-A — Contenção e superfície de invocação

Owner proposto: CTO, com revisão de Segurança/Risk.

- Inventariar todos os entry points da rota, incluindo invocação indireta por `app/page.js`, chamadas HTTP, importações internas e referências em workflows/scripts.
- Propor remoção do caminho de invocação da página pública; a rota de diagnóstico não deve ser acessível por navegação pública nem por parâmetro de URL.
- Propor controle de autorização server-side explícito, deny-by-default e independente de `VERCEL_ENV` isoladamente.
- Propor desativação/isolamento dos gatilhos automatizados perigosos como medida de contenção, sem executá-la nesta fase.
- Definir comportamento fail-closed: configuração ausente, destino desconhecido, credencial inesperada ou ambiente não identificado resultam em bloqueio sem tentativa de escrita.
### WS-B — Remoção da dependência Neon e isolamento do destino

Owner proposto: CTO; Segurança/Risk revisa; CEO autoriza qualquer destino alternativo.

- Nenhum endpoint, SDK, credencial, JWKS, variável, proxy ou operação Neon pode ser usado, consultado ou testado.
- Identificar estaticamente todas as referências Neon nos arquivos e fluxos envolvidos, sem ler valores de secrets e sem chamar endpoints.
- Propor um destino substituto somente após escolha explícita e aprovação do CEO; não presumir banco ou stack.
- O destino de teste deverá ser dedicado, descartável, sem dados reais e sem rota de rede/credenciais que permitam alcançar produção ou Neon.
- Demonstrar por configuração e teste controlado negativo que tentativas de acesso a Neon são bloqueadas antes de qualquer conexão. Esse teste só poderá ocorrer após autorização específica, em ambiente comprovadamente isolado e sem usar Neon.
### WS-C — Redesenho dos workflows e testes

Owner proposto: CTO/DevOps; Segurança/Risk revisa; owners de produto validam os critérios.

- Revisar os quatro workflows identificados: `wave2-auth-e2e.yml`, `wave2-auth-diagnose.yml`, `wave2-browser-e2e.yml` e `prc-wave1-browser-e2e.yml`.
- Remover chamadas de teste que criem identidades ou executem mutações em destinos não explicitamente autorizados.
- Separar build/lint/testes estáticos de testes de integração com efeitos colaterais.
- Exigir destino de teste explicitamente permitido por allowlist, com bloqueio para produção e para Neon; não confiar apenas em nomes de ambiente ou flags como `VERCEL_ENV`.
- Proibir disparo manual por padrão para workflows de mutação; exigir aprovação e condições de execução documentadas.
- Garantir que PR, push, dispatch, schedules e chamadas indiretas respeitem os mesmos gates.
- Artefatos de teste não podem conter tokens, credenciais, dados pessoais ou payloads sensíveis.
### WS-D — Evidência, rollback e governança

Owner proposto: CTO prepara; Segurança/Risk audita; CEO aprova.

- Produzir matriz de risco por rota, workflow, trigger, destino, operação e efeito colateral.
- Definir plano de rollback por arquivo/configuração, com commit-alvo e responsável identificado.
- Registrar evidências de revisão estática, configurações efetivas não secretas, isolamento de rede/destino e logs redigidos.
- Criar critérios objetivos de aceite e trilha de aprovação por owner.
- Não considerar build verde ou teste unitário como prova suficiente de isolamento, ausência de efeitos colaterais ou fencing.
## 15.3 Gates obrigatórios antes de qualquer execução futura

**Regra:** nenhum gate é considerado aprovado por inferência. A aprovação deste plano não libera qualquer workflow, rota, teste ou conexão.

## 15.4 Critérios de aceite da remediação

1. A rota de teste não pode ser invocada por navegação pública, query parameter ou chamada não autenticada/autorizada.
1. Ausência de configuração ou destino resulta em bloqueio sem efeitos colaterais.
1. Nenhum caminho de teste tem acesso de rede, credenciais ou fallback para Neon ou produção.
1. Todos os workflows e triggers foram inventariados e demonstrados como sujeitos aos mesmos controles.
1. Testes de integração usam somente destino isolado, descartável e aprovado pelo CEO.
1. Existe rollback documentado, owner nomeado e evidência de readback após cada alteração autorizada.
1. O relatório final separa implementado, testado, verificado e não verificado; não declara sucesso por build isolado.
## 15.5 Sequência de execução proposta (ainda não autorizada)

1. CTO entrega ADR de remediação com desenho técnico, opções de destino e análise de risco, sem implementar.
1. Segurança/Risk revisa o desenho e a matriz de ameaças.
1. Owners dos workflows/serviços ratificam impactos e responsabilidades.
1. CEO decide o destino de teste e autoriza ou rejeita o plano de implementação.
1. Somente após autorização específica, executar mudanças em branch isolada, com diff, revisão, rollback e evidência.
1. Somente após prova de isolamento e autorização adicional, executar testes controlados.
1. Atualizar o contrato técnico e reavaliar AUD9-01/AUD9-02 com evidência real; schema freeze continua bloqueado até parecer independente favorável.
## 15.6 Decisões e limites

- **Aprovado:** elaboração deste plano documental e sua inclusão no inventário.
- **Não aprovado por este registro:** qualquer implementação, commit, merge, alteração de workflow, configuração de GitHub/Vercel, desativação de deployment, mudança de secret, criação de banco, conexão externa ou execução de teste.
- **Neon:** EXCLUÍDO; nenhuma consulta, conexão, teste ou operação autorizada.
- **Estado atual:** remediação NÃO IMPLEMENTADA; nenhum teste executado; nenhum gate técnico fechado; AUD9-01/AUD9-02 ABERTOS; schema freeze BLOQUEADO.
## 15.7 Próxima entrega documental

O CTO deverá produzir `ADR-CTO-002 — Remediação da Rota Wave2 e Isolamento de Testes v0.1`, contendo arquitetura proposta, mapa de fluxos, controles de autorização, estratégia de isolamento sem Neon, matriz de workflows/triggers, plano de rollback, owners e critérios de aceite. O documento deve permanecer em DRAFT até ratificação técnica e aprovação específica do CEO para implementação.


# ADR-CTO-002 — Remediação da Rota Wave2 e Isolamento de Testes v0.1

**Identificador:** ADR-CTO-002
**Versão:** 0.1
**Data:** 2026-10-30
**Status:** DRAFT — proposta técnica para revisão; decisão de implementação NÃO TOMADA.
**Documento pai:** AIO-TECH-INVENTORY-001
**Origem:** AIO-TECH-REMEDIATION-010 v0.1; AIO-TECH-AUDIT-009; ADR-CTO-001; auditoria estática dos adendos 0.3–0.6.

# 1. Objetivo

Propor uma remediação segura para a rota `wave2-auth-closure` e os workflows de teste associados, sem executar código, alterar repositório, modificar configurações, disparar workflows ou acessar serviços externos.

A restrição do CEO permanece absoluta: **Neon está excluído.** Não consultar, conectar, testar, validar ou usar endpoints, SDKs, credenciais, JWKS, variáveis ou serviços Neon. Nenhuma arquitetura alternativa será presumida ou conectada sem decisão expressa do CEO.

# 2. Evidências de entrada

A análise baseia-se em leitura estática do commit `a0624730eb1a694a19e10f502fe812cb671abf93` do repositório `wfjajara/aio-prop-control-plane-dev`.

- `app/page.js` contém caminho que invoca o handler de `wave2-auth-closure` quando recebe o parâmetro `wave2=auth-closure`.
- `app/api/wave2-auth-closure/route.js` contém criação de sessões de teste, associação de tenants e operações RPC de escrita em serviço externo.
- `wave2-auth-e2e.yml` possui gatilhos `workflow_dispatch` e `push` e chama explicitamente a rota.
- `wave2-auth-diagnose.yml` e `wave2-browser-e2e.yml` executam scripts com operações de autenticação e potencial de mutação remota.
- `prc-wave1-browser-e2e.yml` contém caminho E2E direcionado a canary/produção.
- A árvore do commit foi enumerada com `truncated=false`; a revisão foi estática. Configurações externas, secrets, environments e workflows de outras branches não foram integralmente inspecionados.
**Limite probatório:** esses achados confirmam caminhos e operações no código revisado, não comprovam que workflows tenham sido executados, que serviços estejam acessíveis, nem que um ambiente específico tenha sido alterado.

# 3. Decisão proposta (ainda não ratificada)

Adotar uma arquitetura de testes com separação rígida entre:

1. **Build e análise estática:** sem credenciais de integração e sem acesso de rede a serviços de dados.
1. **Testes unitários:** dependências simuladas, sem endpoints externos, identidades reais ou persistência remota.
1. **Testes de integração:** apenas em destino dedicado, descartável e explicitamente aprovado pelo CEO, com credenciais de privilégio mínimo e isolamento de rede.
1. **Testes de produção/canary:** workflow separado, não acionável por automação genérica de PR/push; qualquer execução exige autorização específica, escopo, janela, owner e rollback.
Até que a decisão seja ratificada e implementada sob autorização específica, os workflows Wave2 identificados e a rota de mutação permanecem **DO NOT RUN**. O workflow PRC direcionado a produção também permanece fora de qualquer execução desta auditoria.

# 4. Controles técnicos requeridos

## 4.1 Rota e superfície web

- Remover a invocação do handler de mutação de `app/page.js`; uma página pública nunca deve disparar operação de diagnóstico com efeitos colaterais por query parameter.
- Não tratar a rota de teste como endpoint de produto. Preferir removê-la do artefato de produção ou mantê-la exclusivamente em harness de teste isolado, conforme decisão posterior.
- Se algum endpoint administrativo for mantido, exigir autenticação server-side e autorização explícita por ação, ambiente e destino; negar por padrão.
- Não confiar em `VERCEL_ENV`, nome de branch, hostname, query parameter ou flag controlada pelo cliente como controle de segurança suficiente.
- Falha de autenticação, autorização, configuração, resolução de destino ou allowlist deve encerrar a operação antes de qualquer escrita ou chamada externa.
## 4.2 Destino e isolamento

- Não selecionar banco, fila, provedor de auth ou stack nesta ADR: o inventário atual não comprova uma stack de coordenação canônica e Neon está proibido.
- O CEO deverá aprovar explicitamente o destino alternativo antes de qualquer provisionamento ou conexão.
- O ambiente de teste deve ser descartável, sem dados reais, sem credenciais compartilhadas e sem rota de rede para produção ou Neon.
- Usar allowlist positiva de destino e negar destinos desconhecidos; não usar fallback automático para serviços reais.
- Credenciais devem ser exclusivas do ambiente, de privilégio mínimo, com rotação e armazenamento fora do código. Esta ADR não autoriza leitura ou alteração de secrets.
- Provar isolamento por revisão de configuração e controles de rede; não tentar “provar” exclusão de Neon chamando qualquer endpoint Neon.
## 4.3 Workflows e triggers

- Inventariar todos os eventos: `push`, `pull_request`, `workflow_dispatch`, schedules, chamadas reutilizáveis, dependências e triggers externos.
- Build/lint/testes estáticos não devem herdar secrets de integração.
- Testes com efeitos colaterais não devem executar automaticamente em PRs de forks ou em eventos sem autorização.
- Gatilhos manuais não são autorização por si só; o workflow deve verificar contexto, destino aprovado e aprovação operacional antes de prosseguir.
- Nenhum workflow deve conter fallback silencioso para preview/produção ou destino não identificado.
## 4.4 Observabilidade e segurança

- Registrar início, identidade técnica do job, commit, workflow, ambiente lógico, destino aprovado, ação pretendida, resultado e correlação.
- Redigir tokens, cookies, credenciais, dados pessoais e payloads sensíveis.
- Falhas de autorização e bloqueios de destino devem gerar evidência sem revelar secrets.
- Definir retenção e acesso aos logs antes de habilitar testes de integração.
# 5. Alternativas consideradas

# 6. Sequência de remediação proposta

1. **Contenção documental imediata:** manter a instrução DO NOT RUN para rota e workflows de risco. Não executar comandos nem alterar estado remoto.
1. **Revisão estática complementar:** completar o mapa de imports, proxies, variáveis referenciadas (nomes apenas), scripts, triggers, workflows reutilizáveis e superfícies de deployment. Não ler valores secretos.
1. **Proposta de alteração:** CTO apresenta diff conceitual por arquivo, com remoção da invocação em `app/page.js`, isolamento/remover rota e redesenho de cada workflow.
1. **Revisão independente:** Segurança/Risk analisa ameaça, caminhos de rede, bypasses, autorização e rollback.
1. **Ratificação dos owners:** responsáveis de aplicação, CI/CD e destino confirmam impacto e ownership.
1. **Decisão CEO:** aprovar ou rejeitar o destino alternativo, escopo e plano de implementação. Esta ADR não substitui essa decisão.
1. **Implementação autorizada:** somente em branch isolada, com diff revisável, backup/rollback e autorização específica.
1. **Validação autorizada:** somente depois de demonstrado o isolamento e emitida autorização separada para testes controlados.
# 7. Rollback

Antes de qualquer alteração futura, o plano de rollback deverá indicar:

- commit-base e commit de remediação;
- arquivos e workflows alterados;
- responsável pela reversão;
- procedimento de restauração sem reativar rota ou workflow perigoso;
- critérios de abortar e evidência de readback;
- confirmação de que rollback não reintroduz referência operacional a Neon nem ativa deploy de produção.
Rollback não poderá significar reativar automaticamente a rota de mutação ou workflows Wave2.

# 8. Critérios de aceite

- [ ] Nenhuma página pública ou query parameter dispara operação com efeitos colaterais.
- [ ] Rota de teste removida do artefato de produção ou isolada em harness não implantado em produção.
- [ ] Autorização server-side explícita, deny-by-default e independente de flags isoladas.
- [ ] Nenhum caminho de teste tem credenciais, rota de rede ou fallback para Neon/produção.
- [ ] Destino alternativo nomeado, documentado e aprovado pelo CEO antes de qualquer conexão.
- [ ] Todos os workflows, eventos, schedules e chamadas reutilizáveis inventariados.
- [ ] Workflows de CI comum não executam mutações ou testes de integração.
- [ ] Testes de integração limitados ao destino descartável aprovado.
- [ ] Plano de rollback revisado e owner identificado.
- [ ] Evidência pós-implementação separa implementado, testado e verificado.
# 9. Responsabilidades propostas

Nenhum owner é considerado ratificado apenas por aparecer nesta tabela.

# 10. Relação com auditoria e contrato

- AUD9-01: permanece ABERTO. Esta ADR não escolhe nem prova protocolo de reserva, lease ou fencing.
- AUD9-02: permanece ABERTO. Não há destino real autorizado e validado nesta proposta.
- AUD9-03 a AUD9-08: permanecem no estado registrado pela auditoria; esta ADR não encerra esses itens.
- AIO-TECH-CONTRACT-001: sem schema freeze e sem alteração de contrato nesta etapa.
- AIO-TECH-REMEDIATION-010: detalha a proposta documental; sua aprovação não libera execução.
# 11. Decisão solicitada ao CTO e gates de aprovação

O CTO deve revisar esta proposta e devolver:

1. concordância, objeções e correções técnicas;
1. mapa completo de fluxo e dependências;
1. diff conceitual por arquivo/workflow;
1. desenho do isolamento sem Neon;
1. plano de rollback e owners;
1. riscos residuais e evidências necessárias.
Segurança/Risk deve emitir parecer independente. Após essas revisões, o CEO decidirá se autoriza implementação, destino e testes, em aprovações separadas.

**Decisão desta versão:** NÃO TOMADA.
**Implementação:** NÃO AUTORIZADA.
**Testes:** NÃO AUTORIZADOS.
**Neon:** EXCLUÍDO.
**Workflows Wave2:** DO NOT RUN.
**Schema freeze:** BLOQUEADO.

# 12. Parecer documental CTO + Segurança/Risk — revisão preliminar v0.1

**Data:** 2026-10-30
**Natureza:** análise documental assistida, baseada exclusivamente nas evidências estáticas já registradas. Não constitui assinatura ou ratificação de um responsável humano, nem auditoria independente de infraestrutura.

## 12.1 Parecer executivo

**Resultado: APROVÁVEL COMO DIREÇÃO DE REMEDIAÇÃO, COM CONDIÇÕES; NÃO APROVÁVEL PARA IMPLEMENTAÇÃO OU TESTES NESTE ESTADO.**

A ADR identifica corretamente a superfície de invocação pública, os caminhos de mutação nos workflows e a necessidade de separar CI estático, testes unitários e integração. Também preserva a proibição de Neon e não presume um destino substituto.

A proposta ainda não é executável com segurança: não há destino de integração aprovado, mapa integral de egress/imports e chamadas indiretas, evidência de controles reais de plataforma, owners ratificados, nem diffs concretos revisados. A instrução DO NOT RUN é uma medida de governança/documentação; não equivale a desativação técnica dos gatilhos ou da rota.

## 12.2 Parecer CTO — arquitetura e engenharia

**Pontos tecnicamente corretos**

- Retirar a invocação acionada por query parameter da página pública.
- Não confiar isoladamente em `VERCEL_ENV`, branch, hostname ou parâmetro controlado pelo cliente.
- Separar testes sem efeitos colaterais de testes de integração.
- Bloquear fallback para destino desconhecido e exigir autorização explícita antes de integração.
- Exigir rollback por arquivo/workflow e evidência pós-alteração.
**Condições adicionais obrigatórias antes de implementação**

1. Produzir um grafo de chamadas completo: página, route handlers, imports, helpers, scripts, chamadas HTTP/RPC, proxies, actions, workflows reutilizáveis e destinos indiretos. Registrar apenas nomes de variáveis/configuração; não ler valores secretos.
1. Definir o comportamento seguro da rota durante a transição: a contenção documental não impede chamadas. A proposta de diff deve especificar remoção do entry point público e retirada/isolamento do handler, sem deixar endpoint órfão acessível.
1. Exigir bloqueio de egress no nível de plataforma/rede para o ambiente de testes, não apenas validação de URL na aplicação. Allowlist de aplicação é defesa adicional, não prova isolada de isolamento.
1. Definir permissões mínimas de cada workflow, incluindo token permissions, acesso a environments/secrets, persistência de artefatos, cache, reusable workflows e identidade OIDC quando aplicável. Não inspecionar valores de secrets.
1. Definir matriz de gatilhos completa para cada workflow e dependência: push, pull_request (incluindo forks), workflow_dispatch, schedule, workflow_call, repository_dispatch e automações externas aplicáveis. Gatilhos manuais também devem permanecer bloqueados até autorização específica.
1. Criar critérios negativos verificáveis: destino ausente/desconhecido, autorização ausente, credencial ausente, tentativa de produção e qualquer tentativa de Neon devem falhar antes da primeira chamada de rede ou escrita. A prova de exclusão de Neon será por inspeção estática e controles de egress, nunca por conexão.
1. Separar o teste do próprio mecanismo de bloqueio: testes unitários com mocks, testes de política/configuração sem rede e, somente após aprovação do CEO, teste de integração em destino descartável aprovado.
**Conclusão CTO:** direção arquitetural aceita com condições. Diff por arquivo, mapa integral, controles de plataforma e plano de transição continuam pendentes. Não há base para declarar remediação implementada.

## 12.3 Parecer Segurança/Risk — ameaça e controle

**Riscos prioritários**

- **Crítico — execução acidental:** rota e workflows possuem caminhos de mutação estática; DO NOT RUN não bloqueia tecnicamente a execução.
- **Alto — exposição por entry point:** invocação a partir da página por query parameter aumenta a superfície e pode tornar a ação alcançável sem intenção administrativa explícita.
- **Alto — destino incorreto:** variável ausente, fallback, configuração herdada ou endpoint indireto pode redirecionar testes para ambiente não autorizado.
- **Alto — privilégios de CI:** permissões e disponibilidade de secrets por evento/environment ainda não foram verificadas.
- **Alto — egress não comprovado:** não há evidência de isolamento de rede que demonstre impossibilidade de alcançar produção ou Neon.
- **Médio/alto — vazamento de dados:** logs, artefatos, cache e outputs podem expor tokens, cookies, identidades ou dados pessoais se não houver redaction e controle de acesso.
- **Médio — rollback inseguro:** rollback mal definido pode reativar rota ou workflow perigoso.
**Controles mínimos exigidos**

- Remover ou tornar inalcançável o caminho público de mutação antes de qualquer teste.
- Deny-by-default em aplicação e workflow; sem destino válido, não iniciar processo.
- Permissões mínimas e secrets indisponíveis para jobs estáticos e eventos não confiáveis.
- Egress deny-by-default no ambiente descartável, com allowlist explícita do destino aprovado; Neon e produção fora da allowlist.
- Logs sem segredos, com acesso/retention definidos e trilha de auditoria.
- Revisão por duas funções distintas antes de integração: owner técnico e Segurança/Risk; aprovação final do CEO para destino e execução.
**Conclusão Segurança/Risk:** risco residual não aceitável para execução ou integração. Contenção operacional efetiva ainda não demonstrada. Parecer condicionado à evidência de bloqueio técnico e isolamento.

## 12.4 Matriz de gates atualizada

## 12.5 Próximas entregas documentais

1. CTO: matriz de fluxo por arquivo e chamadas indiretas, sem executar código ou ler secrets.
1. CTO: diff conceitual por arquivo/workflow e plano de contenção, sem aplicar alterações.
1. Segurança/Risk: threat model com cenários de abuso, controles preventivos/detectivos e risco residual.
1. Owners de aplicação e CI/CD: confirmar responsabilidades e impacto; ainda não ratificados.
1. CEO: decidir separadamente se aprova um destino alternativo e, em outro ato, se autoriza implementação/testes.
## 12.6 Registro de decisão

- Revisão documental: CONCLUÍDA nesta resposta, com limitações declaradas.
- Direção da ADR: APROVÁVEL COM CONDIÇÕES.
- Parecer humano formal de CTO: PENDENTE.
- Parecer humano independente de Segurança/Risk: PENDENTE.
- Implementação, commits, merges, alterações de workflows/configuração, deploy e testes: NÃO EXECUTADOS / NÃO AUTORIZADOS.
- Neon: EXCLUÍDO POR DECISÃO DO CEO.
- Workflows Wave2 e caminho PRC de produção: DO NOT RUN até contenção técnica comprovada e autorização específica.
- AUD9-01/AUD9-02 e schema freeze: permanecem ABERTOS/BLOQUEADOS.
# 13. Matriz de fluxo por arquivo e diff conceitual — v0.1

**Escopo:** detalhamento documental autorizado pelo CEO. Base: commit estático `a0624730eb1a694a19e10f502fe812cb671abf93` e achados registrados nos adendos 0.3–0.6. Esta seção não altera o repositório e não confirma o estado atual da branch, deployment, secrets ou configurações externas.

## 13.1 Matriz de fluxo e tratamento por arquivo

**Nota de caminho:** os nomes dos workflows foram inspecionados na árvore `.github/workflows/`; os scripts estão em `scripts/`. A matriz lista somente arquivos efetivamente identificados na auditoria. Não afirma que estes sejam todos os pontos de entrada do repositório ou da plataforma.

## 13.2 Diff conceitual proposto — não é patch

## 13.3 Regras de precedência e invariantes

1. A proibição de Neon prevalece sobre qualquer script, variável, workflow, documento ou configuração histórica.
1. Nenhum destino substituto será escolhido por inferência, fallback, variável herdada ou conveniência técnica.
1. A ausência de destino aprovado deve interromper o fluxo antes de inicializar cliente, abrir socket, emitir request ou realizar escrita.
1. A rota pública e os workflows com potencial de mutação continuam DO NOT RUN até contenção técnica comprovada.
1. Testes unitários não devem validar conectividade real; devem detectar e falhar diante de tentativa de rede não simulada.
1. Um diff aprovado documentalmente não equivale a autorização para commit, merge, deploy ou execução.
1. Toda futura evidência deve distinguir: proposto, implementado, testado, verificado e aprovado.
## 13.4 Lacunas que impedem converter o diff em patch

- Mapa completo de imports e chamadas transitivas ainda não produzido.
- Estado atual de branch e arquivos após o commit auditado não confirmado nesta etapa.
- Configuração de GitHub Actions, branch protection, environments, secrets (nomes e escopos apenas), permissões e regras externas não integralmente auditada.
- Configuração de deployment e controles de egress da plataforma não comprovados.
- Owner técnico e owner CI/CD ainda não ratificados.
- Destino de integração alternativo não selecionado nem aprovado pelo CEO.
- Diff real, testes, rollback executável e plano de release não produzidos.
## 13.5 Estado após esta entrega

- Matriz por arquivo: DOCUMENTADA, baseada no snapshot estático indicado.
- Diff conceitual: DOCUMENTADO, não é patch nem alteração de código.
- Revisão CTO/Security: parecer preliminar documental; ratificação humana independente pendente.
- Implementação, commit, merge, workflow, configuração e deploy: NÃO EXECUTADOS / NÃO AUTORIZADOS.
- Testes: NÃO EXECUTADOS / NÃO AUTORIZADOS.
- Neon: EXCLUÍDO POR DECISÃO DO CEO.
- Workflows Wave2 e PRC de produção: DO NOT RUN.
- Próxima entrega documental possível: grafo completo de imports/chamadas e threat model por cenário, ainda sem executar código ou acessar serviços.
# 14. Grafo de dependências e threat model — v0.2 (snapshot estático)

**Escopo:** análise documental do commit `a0624730eb1a694a19e10f502fe812cb671abf93`, usando árvore completa não truncada e leitura estática dos arquivos-fonte identificados. Nenhum programa, workflow, endpoint ou teste foi executado. Nenhuma conexão foi feita com Neon ou qualquer outro destino. A análise não lê valores de secrets nem variáveis de ambiente.

## 14.1 Achado crítico ampliado: dependência Neon transversal

A análise adicional mostra que a referência a Neon não está restrita à rota Wave2. Existem endpoints Neon codificados como constantes/fallbacks em rotas centrais de autenticação e acesso a dados:

- `app/api/auth/[...path]/route.js`: proxy de métodos GET/POST/PUT/PATCH/DELETE para o endpoint Neon Auth.
- `app/api/a2-session/[resource]/route.js`: busca sessão/JWT no Neon Auth e encaminha operações ao Neon Data API; fallback de URL também aponta para Neon.
- `app/api/a2/[resource]/route.js`: encaminha requests autenticados ao Neon Data API; fallback de URL aponta para Neon.
- `app/api/a2/status/route.js`: consulta endpoint de ping do Neon Data API e JWKS do Neon Auth.
- `app/api/wave2-auth-closure/route.js`: chama Neon Auth para signup/session e Neon Data API para RPCs/leitura.
Isso amplia materialmente o escopo: desabilitar apenas a rota Wave2 não remove o caminho de dependência Neon do aplicativo. Esta constatação é baseada em código estático e **não significa que houve conexão, request, autenticação ou escrita**.

## 14.2 Grafo estático de chamadas e dependências

**Limite do grafo:** foram mapeados os caminhos explícitos encontrados nos arquivos do snapshot. O grafo não prova a configuração efetiva de DNS, rede, egress, secrets, environment variables, Vercel, GitHub Actions, nem todos os chamadores externos possíveis. O inventário não inspecionou valores secretos.

## 14.3 Threat model — cenários e controles necessários

## 14.4 Contenção documental recomendada — prioridade revisada

1. Tratar como um **problema de dependência Neon transversal**, não somente Wave2.
1. Manter todos os caminhos de autenticação/dados que apontam para Neon sob estado DO NOT RUN; não testar health/status porque esses handlers fazem requests externos.
1. Não executar rotas `/api/auth/*`, `/api/a2/*`, `/api/a2-session/*`, `/api/a2/status`, `/api/ops/canary`, `/api/prop-web/pqb-canary` ou os workflows identificados durante a auditoria.
1. Preparar inventário estático de todos os endpoints/strings/SDKs/variáveis com referência Neon e de todos os consumidores browser/server.
1. Só depois da decisão do CEO sobre arquitetura/destino, desenhar remoção ou isolamento; nenhum banco/serviço substituto está autorizado por esta análise.
1. A implementação futura deve eliminar fallback e failar antes de qualquer request quando destino não estiver explicitamente autorizado.
## 14.5 Decisões e estado

- Grafo de dependências: DOCUMENTADO PARCIALMENTE para o snapshot indicado; cobertura externa ainda incompleta.
- Threat model: DOCUMENTADO; não é auditoria independente certificada.
- Neon: EXCLUÍDO POR DECISÃO DO CEO. Nenhuma conexão, request ou teste foi realizado nesta análise.
- Aplicação e workflows com referência direta/indireta a Neon: DO NOT RUN até contenção comprovada e autorização específica.
- Código, workflows, secrets, variáveis, configurações GitHub/Vercel e deployments: NÃO ALTERADOS.
- Testes, builds, health checks, canaries e endpoints: NÃO EXECUTADOS.
- Implementação e testes continuam NÃO AUTORIZADOS.
- Próxima decisão necessária do CEO: selecionar se a arquitetura deve remover definitivamente esses caminhos ou mantê-los isolados/desativados até decisão futura. Não escolher destino substituto por inferência.
# 15. Decisão arquitetural do CEO — alternativa A: remoção definitiva das dependências Neon v0.1

**Decisão registrada:** o CEO aprovou a alternativa A como direção arquitetural: remover definitivamente as dependências Neon dos caminhos ativos do aplicativo e dos fluxos operacionais. Esta aprovação é uma decisão de arquitetura e de planejamento documental. **Não constitui autorização para editar código, workflows, configurações, secrets, deployments, executar testes ou realizar qualquer conexão.**

## 15.1 Escopo da direção aprovada

A remoção futura deverá abranger, no mínimo, os caminhos identificados no snapshot auditado:

- Proxy de autenticação: `app/api/auth/[...path]/route.js`.
- Proxy de sessão e dados: `app/api/a2-session/[resource]/route.js`.
- Proxy A2: `app/api/a2/[resource]/route.js`.
- Probe de status/JWKS: `app/api/a2/status/route.js`.
- Handler de fechamento Wave2: `app/api/wave2-auth-closure/route.js`.
- Entrada web Wave2 em `app/page.js`.
- Clientes browser `public/aio-prop-a2-client-v1.js` e `public/aio-prop-auth-bridge-client-v1.js`, bridge `app/auth-bridge/page.js` e quaisquer consumidores que dependam dos proxies.
- Workflows `wave2-auth-e2e.yml`, `wave2-auth-diagnose.yml`, `wave2-browser-e2e.yml` e `prc-wave1-browser-e2e.yml`, além dos scripts E2E associados.
- URLs, fallbacks, SDKs, variáveis e referências residuais a Neon em arquivos adicionais, dependências e configuração que venham a ser encontrados na varredura estática completa.
A remoção será dos caminhos ativos e executáveis. O histórico Git e os documentos de auditoria deverão ser preservados como registro, sem apagar evidências históricas.

## 15.2 Regras obrigatórias

1. Neon permanece proibido: não conectar, consultar, testar, verificar disponibilidade, executar health check, canary, workflow ou endpoint.
1. Não criar nem selecionar banco, serviço, auth provider ou destino substituto por inferência. A arquitetura de destino permanece pendente de decisão específica do CEO.
1. Nenhum fallback para Neon ou outro serviço poderá permanecer nos caminhos ativos após a implementação futura.
1. Se um recurso depender hoje dos proxies removidos, ele deverá falhar de forma explícita e segura ou permanecer desativado até que uma arquitetura substituta seja aprovada.
1. Preservar os fluxos independentes, como leitura do manifest via Apps Script e leitura de trace via Google Sheets, sem presumir que sejam substitutos de auth/dados; não alterar esses fluxos sem análise e autorização próprias.
1. Remover chamadas indiretas dos clientes, bridge, canaries, health/status e workflows; a análise deve cobrir imports, chamadas HTTP, SDKs, variáveis, build hooks e gatilhos externos conhecidos.
1. Manter a aplicação fail-closed: destino não aprovado, configuração ausente ou dependência não resolvida deve bloquear o recurso antes de inicializar cliente ou emitir request.
1. Preservar histórico, evidências, rastreabilidade por commit e plano de rollback que não reative rotas ou workflows perigosos automaticamente.
## 15.3 Plano documental antes de qualquer patch

- D1 — Inventário completo de referências: URLs/domínios Neon, SDKs/pacotes, variáveis (nomes apenas), fallbacks, rotas, clientes, scripts, workflows e consumidores indiretos.
- D2 — Matriz de impacto funcional: telas, autenticação, sessão, tenant context, recursos A2, manifest, canary, health/status e E2E; classificar manter, remover, desativar ou bloquear.
- D3 — Proposta de remoção por arquivo: diff conceitual detalhado, dependências e impacto esperado, preservando os arquivos históricos no Git.
- D4 — Critérios de segurança e regressão: busca estática sem referências executáveis Neon; ausência de fallback; testes unitários/mockados sem rede; bloqueio de rotas antigas; nenhuma chamada a produção.
- D5 — Plano de rollback seguro e evidências exigidas, sem reativação automática de caminhos Neon.
- D6 — Apresentação ao CEO para aprovação separada do patch/implementação. Qualquer teste de integração, novo destino, deploy ou alteração externa exigirá autorização própria.
## 15.4 Estado de autorização

**Próxima entrega:** D1 + D2, inventário estático completo de referências e matriz de impacto funcional, sem executar código, workflows, builds, testes ou requests. A aprovação da direção A não será interpretada como aprovação de implementação.

# 16. D1 + D2 — Inventário estático de dependências e matriz de impacto funcional v0.1

**Base de evidência:** árvore Git recursiva não truncada e arquivos lidos estaticamente no commit a0624730eb1a694a19e10f502fe812cb671abf93 do repositório wfjajara/aio-prop-control-plane-dev. A árvore identifica o snapshot daquele commit; não confirma que branch, Preview, produção ou configurações externas estejam iguais hoje. Nenhum código, workflow, endpoint, health check, canary, build ou teste foi executado. Nenhum valor de secret foi lido. Nenhuma conexão/requisição foi feita a Neon ou a qualquer destino.

## 16.1 D1 — Inventário de referências e dependências

### A. Referências diretas a Neon identificadas

### B. Dependências indiretas e consumidores identificados

### C. Integrações e arquivos adjacentes que não devem ser confundidos com substitutos

**Limite de completude:** a árvore do commit é completa e não truncada; a inspeção textual cobriu rotas, clientes, scripts, workflows e arquivos auxiliares identificados acima. Ainda não houve varredura automatizada autorizada, análise de histórico inteiro, dependências transitivas de pacotes, GitHub Actions externos/reutilizáveis, hooks, configurações de ambiente ou integrações externas. Portanto, este D1 é um inventário estático abrangente do snapshot e dos caminhos identificados, não uma certificação de ausência total de Neon em todos os ambientes.

## 16.2 D2 — Matriz de impacto funcional

## 16.3 Ordem de remoção proposta — sem execução

1. Mapear e remover entradas públicas e acionamentos automáticos (query Wave2 e workflows) no mesmo pacote de mudança futura, para evitar janela de exposição.
1. Remover proxies e defaults Neon das rotas auth, A2-session, A2 e status; não substituir endpoints por destino presumido.
1. Remover/desativar clientes browser e bridge que chamam essas rotas; explicitar indisponibilidade de auth/tenant/dados.
1. Remover canary que propaga chamadas para A2 status; manter liveness local separado.
1. Retirar scripts E2E mutáveis e workflows associados dos caminhos executáveis; preservar histórico Git e evidências.
1. Fazer busca estática pós-diff por domínios Neon, strings neon, SDKs, variáveis, fallbacks, imports, URLs e referências transitivas; revisar falsos positivos/documentação sem apagar histórico.
1. Só depois executar testes unitários/mockados sem rede, caso haja autorização específica. Não executar integração, health, canary, Preview ou produção nesta decisão.
## 16.4 Estado de D1/D2 e gates

**Próxima etapa recomendada:** D3 — proposta de remoção por arquivo, com diff conceitual mais preciso e mapa de dependências/impactos de interface. D3 continuará documental; ao final será apresentada ao CEO para aprovação separada antes de qualquer patch.

# 17. D3 + D4 + D5 — Plano de resolução documental das pendências v0.1

**Natureza:** planejamento técnico/documental. Não é patch, não é autorização de execução e não altera o snapshot de código. Base: commit estático a0624730eb1a694a19e10f502fe812cb671abf93. Direção A do CEO mantida: remover Neon dos caminhos ativos. Nenhum destino substituto foi escolhido.

## 17.1 D3 — Plano conceitual de alteração por arquivo

**Sequência de patch recomendada, se futuramente aprovada:** (1) preparar inventário de consumidores e checks obrigatórios; (2) remover entradas públicas e triggers de workflow no mesmo change set; (3) remover rotas/proxies e referências; (4) remover inicialização de clientes e bridge; (5) retirar canary acoplado; (6) ajustar UI para estado explicitamente indisponível; (7) varredura estática de todo o tree e revisão manual de resultados; (8) testes locais mockados sem rede, somente sob autorização específica.

**Regra de interface:** nenhuma tela pode apresentar usuário autenticado, tenant selecionado, entitlement válido, gravação persistida ou canary saudável sem prova do serviço aprovado. Estado desconhecido deve ser UNKNOWN/NOT_CONFIGURED/BLOCKED, nunca sucesso presumido. Não criar mock que simule identidade, tenant ou persistência real.

## 17.2 D4 — Critérios de segurança, regressão e aceitação

### Gatilhos de bloqueio (qualquer um reprova a entrega)

- Qualquer chamada, URL ativa, fallback, SDK, import, variável operacional ou workflow capaz de conectar a Neon.
- Qualquer caminho de execução para signup, sessão, tenant bind, RPC, CRUD, status, JWKS ou canary Neon.
- Qualquer fluxo que, diante de auth/dados ausentes, escreva em localStorage e retorne sucesso funcional como se a operação tivesse sido concluída.
- Qualquer uso de query string, hostname, branch name ou VERCEL_ENV como única barreira de autorização.
- Qualquer teste com rede, secrets, identidade real, escrita remota, ambiente Preview/Production ou destino não aprovado.
- Qualquer log/artifact que exponha cookie, JWT, senha, secret, private key, payload sensível ou dados pessoais.
- Qualquer alteração em Apps Script/Sheets apresentada como substituição de auth, sessão ou persistência A2.
### Critérios estáticos obrigatórios para um futuro patch

1. Busca no código ativo por domínios e hosts Neon, nomes de SDK/pacote, NEON_* variables, defaults/fallbacks, strings de endpoint, imports e chamadas fetch indiretas: zero referências executáveis. Referências em histórico/documentação podem permanecer, identificadas como não executáveis.
1. Inventário de imports, script tags, dynamic imports, routes, rewrites, client initialization e referências externas atualizado; nenhuma chamada para rotas removidas.
1. Workflows revisados por eventos pull_request, push, workflow_dispatch, schedule, repository_dispatch, workflow_call, reusable workflows e referências a produção; nenhuma execução mutável remanescente.
1. Nenhum script de CI acessa URLs implantadas, serviços externos, auth, banco, canary ou endpoints. Sem secrets nos jobs de testes unitários.
1. Clientes desativados não devem criar gravações locais que pareçam persistidas. Falha deve ser explícita e não destrutiva.
1. Manifest Google Apps Script, Sync Status Google Sheets e PQB devem ser avaliados como superfícies separadas; sua preservação não pode ampliar permissões nem ocultar ausência de auth/dados.
1. Liveness local deve responder sem chamadas externas; readiness de integrações ausentes deve permanecer não configurada/bloqueada.
1. SSRF do PQB canary permanece gate independente: origem fixa/allowlist, redirects controlados, bloqueio de IPs privados/loopback/link-local e ausência de URL arbitrária controlada pelo usuário antes de liberar.
1. Logs e artifacts devem ser redigidos, com retenção mínima, sem tokens/cookies/segredos.
1. Diff revisado por owner técnico e Security/Risk; evidência e commit SHA registrados; aprovação CEO antes de merge/deploy.
### Plano de testes futuro — todos pendentes de autorização

- Testes unitários puros com mocks de fetch que falham se qualquer rede for tentada.
- Testes de contrato de UI: login/tenant/entitlement/persistência exibem BLOCKED/NOT_CONFIGURED sem backend aprovado.
- Testes negativos para todas as rotas removidas: nenhuma rota ativa deve encaminhar ou resolver para Neon.
- Testes estáticos de CI para proibir host Neon, variáveis NEON_*, fetch externo, production URL e workflow trigger não aprovado nos diretórios sob escopo.
- Testes de regressão isolados para PQB/manifest/sync-status com fixtures locais, sem credenciais e sem requests.
- Nenhum teste de integração/Preview/produção, nem health/canary de terceiros, neste pacote sem nova autorização explícita.
## 17.3 D5 — Rollback seguro e preservação de evidências

### Antes da mudança futura

- Registrar SHA base, SHA do patch, arquivos alterados, autor, revisores, diff, checks e decisão do CEO.
- Preservar o snapshot anterior no histórico Git; não apagar branches/tags/artefatos históricos sem aprovação.
- Registrar dependências funcionais desativadas e estado de cada módulo.
- Capturar apenas metadados necessários; nunca exportar secrets, cookies, JWTs ou dados pessoais.
- Definir janela, owner de rollback, critérios de abortar e comunicação ao CEO antes de merge/deploy.
### Critérios de abortar

- Descoberta de consumidor crítico não mapeado.
- Qualquer referência executável Neon após patch.
- Tentativa de chamada externa durante teste mockado.
- Falha de build/teste local autorizado ou regressão de módulo independente.
- Necessidade de alterar secret/env, integração, domínio, destino, banco, auth provider, branch protection ou configuração de produção não aprovada.
- Impossibilidade de demonstrar que os workflows antigos deixaram de ser acionáveis.
- Falha de redaction ou risco de exposição de credenciais/dados.
### Reversão permitida no futuro

- Preferir revert seletivo do patch, restaurando apenas componentes independentes cuja necessidade tenha sido comprovada e cuja restauração não reative caminhos proibidos.
- Não fazer rollback cego do commit inteiro se isso restaurar rotas Neon, clientes, canaries, scripts ou workflows mutáveis.
- Nunca reativar endpoints Neon, defaults, fallback, secrets, workflows ou canary como mecanismo de recuperação.
- Se uma funcionalidade depender de auth/dados sem destino aprovado, manter a funcionalidade explicitamente bloqueada e comunicar indisponibilidade; não inventar substituto.
- Qualquer restauração de auth/dados exige nova arquitetura aprovada pelo CEO, revisão de segurança e autorização de implementação separada.
### Evidência de fechamento exigida

- Diff completo e commit SHA final.
- Relatório de busca estática com escopo, comandos, arquivos examinados, falsos positivos e zero referências executáveis Neon.
- Matriz de consumidores e funcionalidades atualizada.
- Lista de workflows e eventos ativos após mudança, com readback das configurações efetivas GitHub/Vercel quando autorizadas.
- Resultados dos testes unitários/mockados sem rede, logs redigidos e prova de que não houve chamada externa.
- Revisão independente CTO e Security/Risk; aprovação do CEO para merge/deploy em decisão separada.
- Pós-deploy, se futuramente autorizado: readback de commit e configuração, observabilidade sem probes Neon e verificação de regressão dentro de janela autorizada.
## 17.4 Pendências consolidadas e decisão necessária

**Resultado:** o pacote documental D1–D5 está preparado. Isso resolve as pendências documentais dentro da autorização atual, mas não significa que o código esteja corrigido, que workflows estejam desativados ou que o ambiente esteja seguro em runtime. A remediação operacional permanece bloqueada até decisão expressa de implementação e definição dos responsáveis/destino de auth e dados.


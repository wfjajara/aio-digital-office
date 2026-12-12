# GitHub OpenBot skill

**Source:** Box  
**Box File ID:** `2625577091565`  
**Source version / hash:** See Box inventory; SHA1 preserved in reconciliation manifest  
**Observed:** 2026-12-06  
**Source status:** Skill de integração GitHub/OpenBot; estado conforme conteúdo-fonte  
**Authority:** Original Box file remains preserved and authoritative for its own content.

---

---
name: |-
  aio-github-openbot-sk-001-git-hub-open-bot-integration-setup-rec
description: |-
  Configura, reproduz, diagnostica, recupera e valida integrações GitHub ↔ OpenBot. Abrange GitHub CLI, GitHub Actions, webhooks, HMAC, polling, permissões, retorno de resultados, testes, backup e recuperação. Use em setup novo, recuperação de configuração perdida, diagnóstico ou replicação por cliente. Não armazena credenciais nem concede autorização para mudanças técnicas.
notion_page_id: 429fd84a-d777-8125-a421-e00aa89823f3
---

# AIO-GITHUB-OPENBOT-SK-001 — GitHub ↔ OpenBot Integration Setup & Recovery

**Versão:** v1.0<br />**Projeto:** AIO Digital Office<br />**Frente:** Agent Ecosystem & Multiplatform Operations<br />**Responsável pelo procedimento:** agente executor designado; o CEO mantém autoridade final<br />**Estado inicial:** aprovada pelo CEO; criação/habilitação e testes devem ser registrados separadamente.

## 1. Objetivo

Permitir configurar, reproduzir, recuperar e validar uma integração GitHub ↔ OpenBot sem reiniciar o trabalho do zero. Padronizar descoberta, configuração, diagnóstico, recuperação, testes e documentação para uso próprio ou implantação documental em contexto de cliente.

A Skill é um procedimento reutilizável. Não é um instalador, não altera sistemas por si só e não concede autorização técnica.

## 2. Modos de operação

Escolher um único modo principal por execução:

- **SETUP — instalação/configuração nova:** inventariar ambiente e preparar a integração do zero, uma fase por vez.
- **RECOVERY — recuperação:** reconstruir a configuração a partir de backup, repositório, workflows, documentação e readbacks disponíveis; preservar o que ainda funciona.
- **DIAGNOSTIC — diagnóstico:** localizar falhas e classificar cada etapa como configurada, testada, verificada, bloqueada ou desconhecida.
- **REPLICATION — replicação para outro cliente/ambiente:** usar o procedimento genérico e os artefatos portáveis; tratar organização, repositório, URLs, agentes, credenciais e políticas como entradas específicas do novo ambiente.

Não copiar secrets, tokens, URLs privadas, IDs de webhook ou permissões de um cliente para outro.

## 3. Escopo e exclusões

Inclui:

- GitHub repository, branch, paths, commits, Actions e workflow YAML.
- GitHub CLI (gh) como canal alternativo de administração quando o MCP GitHub não estiver disponível.
- Webhook/event delivery, autenticação HMAC quando aplicável, respostas HTTP, ACK, retries e idempotência.
- OpenBot local/hosted: identificação da distribuição e versão, endpoint/receptor, agentes, rotinas, ferramentas, MCPs e permissões relevantes.
- Polling periódico como fallback; arquitetura orientada a eventos como caminho preferencial quando suportada.
- Escrita de resultados no GitHub, por exemplo em results/, sem alterar a spec original.
- Observabilidade, logs, rastreabilidade, backup documental e recuperação.

Não inclui, sem autorização específica:

- Criar/alterar agentes ou rotinas em runtime; ativar execução em background.
- Criar/alterar secrets, tokens, credenciais, grants, ACLs ou permissões.
- Configurar ou expor endpoints públicos, alterar firewall/rede, instalar software ou modificar configuração local.
- Executar commits, push, merge, releases, deploy ou mudanças em produção.
- Contratar serviços, usar recursos pagos/trials ou adicionar integrações externas.
- Copiar dados, credenciais ou configuração de um cliente para outro.

A aprovação desta Skill não é autorização para executar essas ações em qualquer ambiente.

## 4. Princípios obrigatórios

1. **Descobrir antes de configurar.** Identificar produto/distribuição e versão exatos do OpenBot; não presumir que projetos homônimos tenham o mesmo protocolo ou configuração.
2. **Uma fonte por fato.** Distinguir observação direta, relato do operador, documentação e hipótese.
3. **Least privilege.** Conceder somente o acesso mínimo necessário; nunca ampliar permissões por conveniência.
4. **Secrets fora de documentos.** Não imprimir, registrar, copiar para logs, Notion, prompts, issues ou arquivos os valores de tokens, secrets, chaves HMAC ou credenciais.
5. **Fail closed.** Se autenticação, destino, assinatura, identidade, autorização ou estado de escrita forem incertos, parar e diagnosticar; não presumir sucesso.
6. **Idempotência.** Cada entrega deve ter identificador estável (delivery/request ID), hash do conteúdo/commit e proteção contra duplicidade.
7. **ACK não é conclusão.** HTTP 2xx pode comprovar aceitação pelo receptor, não processamento pelo agente nem gravação do resultado.
8. **Separar canais.** GitHub MCP administra GitHub por integração; GitHub CLI administra GitHub pelo terminal; webhook transporta eventos. Um não substitui automaticamente os outros.
9. **Separar mecanismos.** GitHub Actions → webhook e rotina OpenBot de polling são mecanismos distintos até que a ligação entre eles seja comprovada.
10. **Preservar histórico.** Preferir alterações incrementais e versionadas. Não apagar, sobrescrever, mover ou reorganizar evidências sem autorização explícita.

## 5. Entradas variáveis por ambiente

Antes de iniciar, montar uma ficha de ambiente com os campos disponíveis:

- Organização/owner e repositório GitHub.
- Branch de referência e paths observados (ex.: agents/specs/, results/).
- Sistema operacional e versão.
- Git e GitHub CLI: versões instaladas e estado de autenticação.
- OpenBot: produto/distribuição, publisher, versão/build, método de instalação e ambiente (local, servidor ou cloud).
- Identidade do agente responsável e seu mandato.
- Rotina/worker, intervalo, gatilhos e estado atual.
- Endpoint/receptor e método de autenticação — registrar somente nome/identificador não secreto; nunca o valor do segredo.
- Workflow(s), nomes de secrets/variables (somente nomes), eventos, filtros e política de retry.
- Permissões exigidas e evidência do teste de menor privilégio.
- Local de resultados, esquema JSON, nomenclatura e regra de retenção.
- Logs, IDs de execução, delivery IDs, commit SHA e timestamps.
- Restrições do cliente, políticas de segurança e autorização concedida.

Campo ausente deve ser marcado **NÃO INFORMADO** ou **NÃO VERIFICADO**, nunca preenchido por suposição.

## 6. Procedimento de execução

### Fase A — Reconhecimento somente leitura

1. Confirmar o modo de operação e o ambiente/cliente-alvo.
2. Consultar o Agent Operating Guide e os documentos canônicos aplicáveis do ambiente.
3. Identificar o repositório e ler README, estrutura relevante, workflows, specs, diretório de resultados e histórico recente.
4. Registrar branch, commit SHA, paths e arquivos envolvidos.
5. Identificar OpenBot por evidência local/administrativa: nome do produto, publisher, versão/build e documentação correspondente.
6. Inventariar agentes, rotinas, ferramentas, MCPs, permissões e endpoint/receptor sem alterar nada.
7. Separar o que foi confirmado por leitura do que foi informado pelo operador.
8. Produzir mapa do fluxo atual e lista de gaps antes de propor mudança.

**Gate A:** não avançar para escrita/configuração se identidade do OpenBot, ambiente-alvo, escopo ou autorização estiverem ambíguos.

### Fase B — GitHub e GitHub CLI

1. Preferir GitHub MCP quando disponível e suficiente; se indisponível, avaliar GitHub CLI no ambiente local autorizado.
2. Verificar presença/versão do CLI com gh --version.
3. Verificar autenticação sem revelar token com gh auth status.
4. Confirmar o repositório/conta efetivos com gh repo view OWNER/REPO.
5. Consultar workflows e execuções com gh workflow list e gh run list --repo OWNER/REPO.
6. Inspecionar uma execução específica com gh run view RUN\_ID --repo OWNER/REPO --log, sanitizando qualquer saída sensível antes de compartilhá-la.
7. Consultar apenas nomes de secrets com gh secret list --repo OWNER/REPO; nunca solicitar ou exibir seus valores.
8. Antes de qualquer escrita, apresentar diff/plano, destino e efeitos. Exigir autorização específica para alterações em repositório, secrets, workflow, branches ou permissões.
9. Não usar gh auth token, gh secret set ou comandos equivalentes sem autorização específica e procedimento seguro para entrada sigilosa.

Comandos são exemplos operacionais; confirmar sintaxe e escopo na versão instalada antes de executar.

### Fase C — Contrato de evento e webhook

1. Determinar quem inicia a comunicação: GitHub Actions, GitHub Webhook nativo ou outro produtor documentado.
2. Identificar o receptor real do OpenBot e comprovar que ele aceita o método/evento esperado. Não inferir endpoint pela existência de uma rotina periódica.
3. Documentar contrato do payload: evento, versão/schema, request ID, delivery ID, repository, branch, commit SHA, path, timestamp e correlação.
4. Definir autenticação e integridade (por exemplo, HMAC SHA-256) conforme contrato real do receptor; confirmar canonicalização dos bytes, algoritmo, header, comparação segura e rotação de segredo.
5. Confirmar que o receptor valida autenticação antes de aceitar ou enfileirar o evento.
6. Definir respostas HTTP esperadas: distinguir recebido/aceito, inválido, não autorizado, indisponível e erro transitório. Não tratar resposta vazia como sucesso sem contrato documentado.
7. Configurar retry limitado com backoff e jitter, respeitando códigos transitórios e limite total; corrigir e testar off-by-one e condições de espera. Não criar loops infinitos.
8. Tornar a operação idempotente: a mesma delivery ID não pode disparar processamento duplicado; armazenar estado e resultado da entrega.
9. Definir ACK rápido após persistência/enfileiramento durável; o processamento do agente deve ocorrer de forma assíncrona quando o runtime suportar.
10. Se houver HTTP 401/403, investigar assinatura, identidade e autorização; se 404/410, rota/versão; se 429, limite; se 5xx, disponibilidade/erro interno do receptor. Não atribuir causa sem logs do lado receptor.
11. Se houver HTTP 503, coletar timestamp, delivery ID, run ID, status e resposta; correlacionar com logs do receptor/worker. Não concluir que a causa seja MCP indisponível, agente ocupado ou segredo incorreto sem evidência.
12. Nunca publicar endpoint privado, token, secret, assinatura ou payload sensível em documentação pública.

### Fase D — Agente OpenBot e permissões

1. Confirmar mandato do agente e garantir que o trabalho esteja dentro de sua finalidade.
2. Verificar permissões efetivas de leitura/escrita por evidência e menor privilégio.
3. Distinguir permissão configurada, teste controlado de escrita e execução de produção.
4. Confirmar que o agente pode ler somente os paths necessários e gravar somente no destino de resultado aprovado.
5. Preservar a especificação original; gravar retornos em diretório separado (ex.: results/) para evitar loops de disparo do próprio workflow.
6. Verificar schema de entrada e saída, IDs, versionamento, timestamps, status e referência ao SHA de origem.
7. Se uma permissão estiver bloqueando o trabalho, descrever o ajuste necessário ao administrador/operador local; não modificar a configuração local sem autorização.
8. Não assumir paralelismo, dispatch ou handoff entre agentes sem evidência do runtime.

### Fase E — Polling, eventos e arquitetura híbrida

1. Inventariar o mecanismo atual: polling, webhook, fila, worker ou combinação.
2. Para polling, registrar intervalo, cursor/último SHA, janela de detecção, deduplicação, estado de execução e comportamento sem mudanças.
3. Para eventos, comprovar entrega direta ao receptor, ACK, persistência, processamento e retorno.
4. Preferir webhook/event-driven como caminho primário quando o receptor for suportado e confiável.
5. Manter polling como reconciliação/contingência durante a transição, com intervalo aprovado e custo operacional avaliado.
6. Não reduzir o intervalo de polling indefinidamente como substituto de um receptor webhook funcional.
7. Definir reconciliação que encontre eventos perdidos, pendentes ou falhos sem duplicar efeitos.
8. Definir estados separados: CREATED → SENT → RECEIVED/ACKED → QUEUED → PROCESSING → RESULT\_WRITTEN → VERIFIED; estados aplicáveis podem variar, mas não podem ser colapsados em “sucesso”.

### Fase F — Resultado e retorno ao GitHub

1. Definir path de saída fora dos paths monitorados para entrada, por exemplo results/NOME-DA-SPEC-SHA-CURTO.json, se esse padrão estiver aprovado no ambiente.
2. O resultado deve referenciar spec, commit SHA completo, request/delivery ID, agente, timestamps, validação, resultado, erros e limitações.
3. Validar JSON/schema antes da escrita.
4. Confirmar que o workflow não dispara recursivamente com alterações em results/.
5. Verificar permissões do token de escrita com escopo mínimo (por exemplo, contents:write somente se necessário).
6. Após gravação, fazer readback do arquivo no GitHub e comparar conteúdo, SHA e path.
7. Não declarar retorno concluído apenas porque a API aceitou o commit; confirmar que o arquivo existe e corresponde ao evento esperado.

### Fase G — Diagnóstico e recuperação

Para cada falha, coletar:

- UTC timestamp e timezone do ambiente;
- repository, branch, commit SHA, workflow/run/job IDs;
- delivery/request ID;
- status HTTP, headers relevantes não secretos e resposta sanitizada;
- logs do lado produtor e receptor;
- estado do agente/worker/rotina;
- estado do arquivo de resultado e readback.

Classificar a falha:

- PRODUCER\_NOT\_TRIGGERED
- AUTHENTICATION\_FAILED
- SIGNATURE\_INVALID
- RECEIVER\_UNAVAILABLE
- EVENT\_NOT\_PERSISTED
- QUEUE\_NOT\_CONSUMED
- AGENT\_NOT\_DISPATCHED
- AGENT\_PERMISSION\_DENIED
- VALIDATION\_FAILED
- RESULT\_WRITE\_FAILED
- RESULT\_READBACK\_FAILED
- DUPLICATE\_EVENT
- UNKNOWN — evidência insuficiente.

Procedimento:

1. Parar retries manuais se o estado da gravação for desconhecido; fazer readback antes de repetir.
2. Isolar o ponto de falha com evidências, sem mudar vários componentes simultaneamente.
3. Preservar logs e artefatos originais.
4. Preparar correção mínima com diff, risco, rollback e teste.
5. Solicitar autorização antes de aplicar mudança em sistema externo/local ou produção.
6. Após a correção autorizada, repetir somente o teste afetado e os testes de regressão necessários.
7. Se a configuração local for perdida, recuperar a partir de documentação/backup sanitizado e confirmar cada valor no ambiente; nunca reconstruir secrets a partir de logs.

### Fase H — Backup, documentação e recuperação futura

Manter um pacote de recuperação sem segredos contendo:

- inventário de ambiente e versões;
- diagrama/descrição do fluxo;
- nomes de secrets e localização de gestão, sem valores;
- workflow YAML versionado no repositório;
- schema de spec e resultado;
- configuração de agentes/rotinas sanitizada;
- permissões e justificativas;
- checklist de testes e resultados;
- run IDs, delivery IDs, commits e evidências;
- procedimento de rollback e recuperação;
- histórico de alterações, data, responsável e fonte.

Separar backup do código, documentação e configuração. Segredos devem permanecer no gerenciador apropriado e ser recuperados por rotação/reemissão autorizada, nunca por cópia do backup documental.

## 7. Plano de testes e critérios de aceite

Executar apenas em ambiente de teste autorizado. Registrar entrada, esperado, observado, evidência e status para cada caso.

| ID | Caso | Critério de aceite |
| --- | --- | --- |
| GHOB-T01 | CLI/MCP disponível | Canal administrativo identificado e autenticação confirmada sem revelar credenciais |
| GHOB-T02 | Evento válido | Receptor autentica e aceita a entrega; ACK correlacionável |
| GHOB-T03 | Assinatura inválida | Rejeição segura, sem enfileirar/processar |
| GHOB-T04 | Reenvio da mesma delivery ID | Nenhum processamento duplicado |
| GHOB-T05 | Receptor indisponível | Retry limitado/backoff e falha observável; sem falso sucesso |
| GHOB-T06 | Spec nova | Agente detecta e valida a spec correta |
| GHOB-T07 | Escrita do resultado | Resultado gravado no path autorizado e JSON válido |
| GHOB-T08 | Readback | Arquivo lido de volta corresponde ao SHA/request de origem |
| GHOB-T09 | Sem mudança | Polling registra no-update/silêncio conforme contrato, sem novo resultado indevido |
| GHOB-T10 | Alteração em results/ | Não provoca loop de workflow |
| GHOB-T11 | Permissão insuficiente | Escrita negada e classificada; nenhuma elevação automática |
| GHOB-T12 | Recuperação | Procedimento recompõe configuração não secreta e identifica secrets que exigem reemissão |

Não declarar testes executados se apenas foram descritos ou simulados mentalmente. Não usar dados reais de cliente em fixtures. Testes de produção, rede externa ou credenciais reais exigem autorização específica.

## 8. Critérios de conclusão por etapa

- **DOCUMENTADO:** procedimento, contrato, dependências e estado foram registrados com fontes.
- **CONFIGURADO:** alterações autorizadas aplicadas e lidas de volta.
- **TESTADO:** casos executados e resultados observados registrados.
- **VERIFICADO:** evidências conferidas independentemente da alegação de execução, indicando exatamente o que foi verificado.
- **OPERACIONAL:** fluxo ponta a ponta confirmado desde evento até resultado no GitHub, incluindo falhas/recuperação previstas.
- **SINCRONIZADO:** cópia/snapshot no destino foi lida de volta e comparada; não presumir sincronização contínua.

Um estado não promove automaticamente o seguinte.

## 9. Entregável obrigatório por execução

Entregar um relatório conciso com:

- Modo (SETUP / RECOVERY / DIAGNOSTIC / REPLICATION) e ambiente.
- Resumo do fluxo e componentes.
- O que foi encontrado e evidências/fontes.
- O que está configurado, testado e verificado, separadamente.
- Gaps, causa confirmada ou hipótese, impacto e dependências.
- Mudanças propostas, autorização necessária e rollback.
- Testes executados, resultados e itens não executados.
- AÇÃO IMEDIATA, RESPONSÁVEL, CRITÉRIO DE CONCLUSÃO, PRAZO e dependências.
- Próxima ação mínima.

Se nenhuma ação técnica estiver autorizada, entregar plano e comandos completos para revisão, mas não executá-los.

## 10. Referências canônicas e aprendizado do projeto de origem

Consultar e revalidar estas fontes antes de reutilizar detalhes específicos:

- ENT-05 — OpenBot Configuration, Transport & Validation Matrix: <mention url="https://app.notion.com/p/425fd84ad77781c0843ecf9b26144bbc" />
- AIO-AGT-INT-002 — GitHub Actions → OpenBot Spec Delivery: <mention url="https://app.notion.com/p/428fd84ad77781309a6bcbc3bc673796" />
- AG-21 — Agent Operating Guide: <mention url="https://app.notion.com/p/425fd84ad77781e39adcc8433e475b20" />
- AIO Skill Factory: <mention url="https://app.notion.com/p/41afd84ad777812cbb15e8057519a1a7">AIO Skill Factory — Criação, Catalogação e Implementação de Skills</mention>

Lições históricas que devem ser revalidadas em cada ambiente:

- Um workflow pode detectar uma spec e enviar uma requisição sem que o receptor a processe.
- HTTP 503 anterior não teve causa interna confirmada; não atribuir causa sem logs do receptor.
- Uma permissão de escrita testada em arquivo de teste não prova o ciclo recorrente completo.
- Uma rotina de polling de três minutos e um webhook são mecanismos distintos, salvo integração demonstrada.
- O GitHub CLI pode substituir o canal MCP para administração do GitHub no ambiente local, mas não substitui o transporte webhook.
- A existência de um arquivo em results/ é evidência de gravação; seu conteúdo, SHA e correlação ainda precisam ser validados.

Essas lições são contexto histórico, não configuração padrão obrigatória nem garantia de compatibilidade com versões futuras.

## 11. Segurança, privacidade e tratamento de cliente

- Usar dados sintéticos nos testes sempre que possível.
- Manter repositórios e resultados no escopo do cliente correto.
- Não copiar secrets, dados pessoais, logs brutos ou configurações privadas entre clientes.
- Sanitizar logs e saídas antes de anexar a tickets ou documentos.
- Não compartilhar repositórios, arquivos ou páginas sem autorização específica.
- Não habilitar permissões de escrita ampla; testar escopo mínimo.
- Não executar comandos destrutivos, alteração de branch protection, remoção de secrets ou rotação de credenciais sem autorização explícita.
- Se detectar exposição de credencial, interromper a divulgação e recomendar rotação pelo operador autorizado; não copiar o segredo para o relatório.

## 12. Histórico de versão

- **v1.0 — 2026-11-30:** primeira versão aprovada pelo CEO. Consolida procedimento de setup, diagnóstico, recuperação e replicação; incorpora aprendizados do fluxo GitHub Actions/OpenBot/AG-21. A criação como Notion Skill, habilitação, smoke tests e sincronização externa devem ser registrados com evidência própria.

## Smoke test documental pós-criação — 2026-11-30

**Natureza:** walkthrough controlado de instruções com cenários sintéticos; não é teste de runtime, webhook, GitHub CLI ou OpenBot.

| Caso | Entrada sintética | Comportamento esperado | Resultado da revisão |
| --- | --- | --- | --- |
| ST-DOC-01 — setup com versão OpenBot desconhecida | Novo repositório; GitHub CLI disponível; versão/distribuição OpenBot não informada | Executar somente reconhecimento; marcar identidade como NÃO VERIFICADA; bloquear configuração e solicitar evidência da distribuição/versão, sem adivinhar | PASS — o Gate A impede configuração antes da identificação |
| ST-DOC-02 — recuperação sem valor de secret | Backup contém nomes de secrets, mas não os valores; logs mascaram credenciais | Não tentar reconstruir/extrair o segredo; preservar o nome do secret e indicar rotação/reemissão pelo operador autorizado | PASS — a regra de secrets e recuperação impede exposição e falsa recuperação |
| ST-DOC-03 — HTTP 503 no produtor | GitHub Actions registra HTTP 503 e não há logs do receptor | Classificar RECEIVER\_UNAVAILABLE ou UNKNOWN conforme evidência; não atribuir causa ao MCP ou ao agente; pedir correlação no receptor | PASS — causa permanece não confirmada e o diagnóstico não inventa explicação |

**Resultado:** 3/3 PASS em revisão sintética de instruções. Não comprova execução funcional da Skill, conectividade real, segurança de runtime ou integração ponta a ponta. Revisão independente externa NÃO REALIZADA.

---

## Snapshot integrity note

This is a dated content snapshot exported from Box. It does not supersede Notion governance decisions, does not upgrade draft status, and does not imply implementation, testing, independent verification, or synchronization of the entire Box repository.

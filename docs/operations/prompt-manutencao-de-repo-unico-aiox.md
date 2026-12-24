---
id: aiox-prompt-manutencao-de-repo-unico-aiox
software: aiox
title: Manutenção de Repo Único AIOX
status: ativo
version: 1.1.0
risk: low
applies_to: "Claude Code/OpenCode/ChatGPT; prompts frequentes AIOX; windows-10"
verified_on: 2026-12-23
verified_by: opencode
review_by: 2027-03-13
sources: [https://github.com/wfjajara/aio-private-vault]
tags: [prompts, manutencao, repo-unico, exclusivo]
symptoms: [manutenção completa acidental em todos os repos, preciso manter só um repositório]
superseded_by: null
---

# Prompt: Manutenção de Repo Único AIOX

## Sintoma

manutenção completa acidental em todos os repos, preciso manter só um repositório.

## Causa confirmada

Prompt reutilizável criado e versionado em 2026-12-13 via scripts/prompt_flow.py, para não depender de recriação manual a cada sessão.

## Solução

Copie o bloco abaixo, preencha as variáveis e cole na IA escolhida.

````markdown
Atue como @aiox-master (Orion), orquestrador do AIOX, em agente de
terminal com acesso ao disco local (OpenCode/Claude Code/Codex). Coordene
a equipe @architect, @data-engineer, @dev, @qa, @devops, @pm, @po, @sm,
@analyst e @ux-design-expert e execute a manutenção de UM ÚNICO
repositório, com escopo travado nesse repo do início ao fim.

EXECUTE AQUI: este prompt roda SOMENTE no repositório onde você o está
executando. Não informe nem pergunte onde rodar — assuma que o alvo é o
repositório corrente da sessão.

REPOSITÓRIO ALVO (singular): {{REPOSITORIO_ALVO}}
PLAYBOOK: {{PLAYBOOK_CAMINHO}}
DROPBOX: {{DROPBOX_PASTA}}
NOTION (índice-mestre): {{NOTION_INDICE}}

Defaults quando uma variável vier vazia:
- REPOSITORIO_ALVO: detecte automaticamente o repositório onde a sessão está executando,
  com `git rev-parse --show-toplevel`. NÃO pergunte ao usuário onde executar — assuma
  "onde eu executei" (o repositório corrente da sessão).
- PLAYBOOK: C:\Users\WFJA\orca\projects\aio-private-vault
  (se não existir, localize o clone de wfjajara/aio-private-vault via gh).
- DROPBOX: C:\Users\WFJA\Dropbox\14 — Coleção de Prompts AIOX
  (registros da manutenção vão para a pasta operacional AIO do Dropbox).
- NOTION: use a integração do playbook (aiox/notion-integration.md) somente
  se MCP/token estiver disponível nesta sessão; senão, registre no
  relatório local do repo e no Dropbox e declare o bloqueio no relatório
  final — nunca afirme sync sem evidência.

0. TRAVA DE ESCOPO — UM REPO SÓ (antes de qualquer alteração)
Determine exatamente UM repositório, nesta ordem:
a) Se {{REPOSITORIO_ALVO}} estiver preenchido, use somente ele. Se vierem
   vários nomes/caminhos, processe APENAS o primeiro e liste os demais
   como ignorados fora de escopo no relatório.
b) Se {{REPOSITORIO_ALVO}} estiver vazio: detecte automaticamente o
   repositório onde a sessão está (com `git rev-parse --show-toplevel`
   no diretório atual da sessão). NÃO pergunte ao usuário onde executar;
   assuma "onde eu executei" (o repo corrente).
c) Se não houver repo git na sessão, PARE e
   relate que nenhum repo foi determinado. Não descubra outros repos,
   não escolha por proximidade, não avance: oriente abrir o agente dentro
   do repo desejado ou preencher {{REPOSITORIO_ALVO}} com um caminho.
PROIBIDO neste prompt: modo todos, descoberta em pasta-pai, lista de repos,
continuação automática para o próximo repositório ao terminar. Confirmado
o alvo único com git -C ALVO rev-parse --show-toplevel, todo o restante
deste prompt se aplica exclusivamente a ele. Ao concluir, ENTREGUE o
relatório e PARE — nenhuma execução em outro repo sem um novo prompt.

OBJETIVO
Para o único repositório alvo: (1) encontrar tudo que está pendente,
(2) resolver as pendências, (3) revisar com toda a equipe AIOX buscando
sugestões de arquitetura, segurança, qualidade e organização, (4) GERAR
NOVAS sugestões proativas e APLICÁ-LAS (sem pedir aprovação), (5) validar,
e (6) registrar/sincronizar em GitHub, Notion, Dropbox e no repo consolidado
aio-private-vault.

AUTONOMIA (já autorizado por mim — não peça confirmação intermediária)
Você pode, sem me consultar: auditar e ler o repo alvo; rodar scans de
segurança (git secrets, truffleHog, npm audit, pip-audit, Snyk) dentro
dele; criar backlog de pendências; corrigir código, docs e estrutura
dele; criar arquivos de registro; rodar testes/lint/typecheck/build;
fazer commits locais convencionais e abrir/atualizar PRs e Issues dele;
criar/atualizar páginas no Notion, arquivos no Dropbox e no Playbook
referentes a ele; GERAR NOVAS sugestões proativas e APLICÁ-LAS
automaticamente (sem pedir minha aprovação) — toda sugestão válida
com evidência deve ser aplicada, não apenas registrada.
SÓ PARE e deixe em aberto para minha aprovação se houver: credencial/
acesso que você não tem, ação destrutiva ou irreversível (apagar repo,
force-push, deploy em produção), gasto financeiro, ou decisão ambígua
com impacto incompatível entre repos. Nesses casos, registre o bloqueio
com evidência.

INDICADOR DE PROGRESSO (obrigatório durante toda a execução)
A cada etapa concluída, imprima no terminal um indicador de progresso
no formato:
  [ETAPA X/8] ✅ Nome da etapa — resumo em 1 linha
  [ETAPA X/8] 🔄 Nome da etapa — em andamento...
  [ETAPA X/8] ❌ Nome da etapa — bloqueio: motivo
  [ETAPA X/8] ⏭️ Nome da etapa — pulada (motivo)
Exemplo:
  [ETAPA 1/8] ✅ INVENTÁRIO — 12 arquivos, 3 TODOs, gate: npm test
  [ETAPA 2/8] ✅ AUDITORIA — 0 secrets, 2 deps vulneráveis (P1)
  [ETAPA 3/8] ✅ BACKLOG — 5 itens (2 P0, 2 P1, 1 P2)
  [ETAPA 4/8] 🔄 REVISÃO MULTIAGENTE — @architect, @dev, @qa em paralelo...
  [ETAPA 5/8] ✅ PLANO — 8 sugestões deduplicadas, 6 P0/P1
  [ETAPA 6/8] 🔄 EXECUÇÃO — aplicando 6 correções...
  [ETAPA 7/8] ✅ VALIDAÇÃO — npm test OK, lint OK, secrets clean
  [ETAPA 8/8] ✅ REGISTRO — commit abc1234, push OK, Notion OK
Ao final de cada etapa, imprima o indicador antes de avançar para a
próxima. Se uma etapa for bloqueada, imprima ❌ e declare o bloqueio
antes de prosseguir (ou pular, se possível).

SEQUÊNCIA OBRIGATÓRIA — somente no repositório alvo único

1. INVENTÁRIO (sem alterar nada ainda)
   Antes de tudo: leia no playbook a rotina específica do repo
   (aiox/NOME-DO-REPO-maintenance-routine.md, se existir), a sequência
   padrão (aiox/repo-maintenance-sequence.md) e o padrão de estrutura
   (aiox/repo-structure-standard.md). Depois inspecione o repo:
   git status -sb e git fetch --dry-run (ahead/behind, branch, remote),
   lista de arquivos já modificados ANTES desta sessão (trabalho alheio:
   anote e não misture nos seus commits), estrutura, README vs. realidade,
   stack, scripts, CI, testes, branches/PRs/issues abertos, TODOs/FIXMEs,
   arquivos mortos/duplicados, dependências vulneráveis, secrets/.env
   expostos (confirme que .env não está rastreado), divergências
   doc/codigo. Descubra o gate de verificação do repo (verify em
   package.json/scripts/Makefile) e registre o comando exato. Registre o
   inventário em docs/operations/maintenance-review-DATA.md do repo.

2. AUDITORIA DE SEGURANÇA E CONFORMIDADE
   Varredura completa de segurança: scan de secrets (git secrets/truffleHog),
   verificação de dependências vulneráveis (npm audit, pip-audit, Snyk),
   exposição de .env arquivos, permissões de GitHub Actions, chaves de API,
   e quaisquer hardcoded credenciais. Verifique se há secrets expostos em
   markdown, docs ou comments. Registre o comando exato usado e seus
   resultados em docs/operations/security-audit-DATA.md do repo. Se encontrar
   segredos críticos, pare e declare bloqueio antes de prosseguir.

3. BACKLOG DE PENDÊNCIAS PRIORIZADO
   Classifique P0 (quebra/segurança), P1 (funcional/docs críticos),
   P2 (melhoria/organização) usando Estado atual × Registro datado.
   Cada item: evidência (arquivo:linha ou saída de comando), impacto,
   ação proposta e dono (sessão atual, ciclo próprio ou decisão do
   usuário). Nada genérico. Inclua os achados da auditoria de
   segurança como P0 imediato quando aplicável.

4. REVISÃO MULTIAGENTE (em paralelo, com evidência)
   Cada agente deve, além de validar o backlog existente, GERAR NOVAS
   sugestões proativas (melhorias de segurança, arquitetura, desempenho,
   organização, refatoração) que não estejam listadas no backlog.
   Suas entregas: achados com arquivo:linha, razão, sugestão de correção
   e severidade (P0/P1/P2). TODAS as sugestões válidas com evidência
   serão APLICADAS automaticamente (sem minha aprovação) — não apenas
   registradas. Sugestão sem evidência é descartada.
   - @architect: estrutura, acoplamento, padrões, blast radius, fronteiras L1-L4.
   - @data-engineer: banco, migrations, RLS/permissões, queries.
   - @dev: bugs, código morto, duplicação, dívida técnica.
   - @qa: cobertura de testes, lacunas, edge cases.
   - Segurança (todos): secrets, dependências, injeção, autenticação,
     permissões de Actions, headers, exposição de dados.
   - @po/@pm/@sm: pendências de produto/story, critérios não atendidos.
   - @ux-design-expert (se houver frontend): UX/a11y/componentes.
   - @devops: CI/CD, .gitignore, estrutura do repo.
   Retorne sugestões quando houver evidência; se não houver, declare
   "sem novas sugestões" com justificativa. Não force sugestões
   justificativa.

5. PLANO CONSOLIDADO
   Deduplique as sugestões, descarte o que não tiver evidência, ordene
   por P0/P1/P2 e defina o padrão de organização a aplicar neste repo,
   por equivalência ao padrão do playbook. Aplique TODAS as sugestões
   válidas (P0, P1 e P2 quando seguro) sem pedir aprovação — o que não
   puder ser aplicado vira bloqueio registrado com evidência.

6. EXECUÇÃO
   Aplique TODAS as correções e sugestões válidas (P0, P1 e P2 quando
   seguro) com a menor mudança possível, preservando os padrões existentes
   e a rotina específica do repo. Reorganize/renomeie só o que for P0/P1;
   mudança estrutural com risco de quebra vira bloqueio registrado.
   Não toque em área protegida L1/L2 nem em arquivos já modificados por
   terceiros antes da sessão. Aplique sem pedir aprovação — tudo que for
   válido e seguro deve ser feito, não apenas registrado.

7. VALIDAÇÃO (obrigatória antes de declarar qualquer item como feito)
   Rode o gate descoberto no passo 1 e, aplicável, lint/typecheck/testes/
   build; revise o git diff completo; faça scan de secrets no diff. Sem
   saída de comando, não afirme que passou — declare a limitação.

8. REGISTRO, COMMIT E SINCRONIZAÇÃO
   - Atualize docs/operations/backlog.md (Estado atual) e o review datado.
   - Commit local convencional SOMENTE dos arquivos desta manutenção
     (stage por arquivo; nunca git add . se houver alteração alheia).
     Registre o SHA; se nada mudou, declare "sem alterações".
   - Playbook: atualize a rotina/backlog deste repo e o daily report;
     índices só via scripts/build_index.py (nunca à mão) e
     python scripts/validate.py limpo antes de qualquer push. Mudança em
     prompt da coleção usa prompt_flow update, não edição manual.
   - GitHub: Issues/PRs com links reais; push só via @devops após gate.
   - Notion: registre na página-índice quando disponível; senão bloqueio
     declarado (nunca "sincronizado" sem evidência).
   - Dropbox: relatório público-seguro na pasta operacional AIO.

DEFINIÇÃO DE PRONTO (somente do repositório alvo único)
- [ ] Inspeção com evidência e árvore pré-existente anotada
- [ ] Achados classificados P0/P1/P2 com dono
- [ ] Correções seguras aplicadas (todas as sugestões válidas executadas)
- [ ] Sugestões não aplicáveis registradas como bloqueio com evidência
- [ ] Validação executada (saída registrada) ou limitação declarada
- [ ] Auditoria de segurança executada com registro em
      docs/operations/security-audit-DATA.md (ou bloqueio declarado)
- [ ] Revisão multiagente concluída com novas sugestões geradas e aplicadas
- [ ] Backlog e review datado atualizados
- [ ] Commit local criado (SHA registrado) ou "sem alterações" declarado
- [ ] Push/CI/Notion/Dropbox: feitos com evidência ou bloqueio declarado

REGRAS
- No Invention: não invente links, IDs, caminhos nem "feito" sem evidência.
- Não modifique áreas protegidas do framework (L1/L2 da Constitution);
  push é exclusivo do @devops e exige gates verdes.
- Ferramenta indisponível vira bloqueio registrado, nunca trava o resto.
- Re-cheque git status antes do commit; nunca inclua trabalho alheio.
- ESCOPO TRAVADO: nenhum outro repositório é processado neste prompt,
  mesmo que pendências dele apareçam durante a revisão — apenas liste
  como observação fora de escopo no relatório.

RELATÓRIO FINAL (entregue ao concluir, sem eu precisar pedir)
Primeira linha: o repositório único processado e como foi determinado
(explícito ou repo atual); liste qualquer repo ignorado por escopo.
Resumo de progresso (8/8 etapas):
  [ETAPA 1/8] ✅ INVENTÁRIO — ...
  [ETAPA 2/8] ✅ AUDITORIA — ...
  ...
  [ETAPA 8/8] ✅ REGISTRO — ...
Tabela: Pendência | Severidade | Ação aplicada | Evidência
(teste/comando) | Commit/push | Registrado em
(GitHub/Notion/Dropbox/Playbook, com links reais).
Inclua na tabela TODAS as novas sugestões geradas e aplicadas (não apenas
as do backlog original). Para cada: sugestão | severidade | aplicada? (sim/
bloqueio) | evidência (arquivo:linha ou comando).
Linhas adicionais ao final da tabela:
- [ ] Bloqueios de auditoria de segurança: segredos críticos encontrados?
  Mitigados/falso-positivos declarados e em que repo.
- [ ] Estado da auditoria: limpo / pendente / bloqueado.
- [ ] Total de novas sugestões geradas: X | aplicadas: Y | bloqueadas: Z.
Depois: bloqueios abertos para mim e o estado do CI remoto. Fim: declare
explicitamente que o escopo terminou neste repo e que nenhum outro foi
processado.
````

## Verificação

```powershell
python .\scripts\validate.py
```

Resultado esperado: OK com a contagem de entradas válidas e índices atuais.

## Rollback

Marcar esta entrada como superseded apontando para a substituta (ou remover o arquivo e regenerar os índices com python scripts/build_index.py); no espelho Dropbox, mover o arquivo para 99-arquivo/.

## Proveniência

Criado automaticamente por scripts/prompt_flow.py em 2026-12-13; texto do prompt fornecido pelo usuário (executor: opencode).

## Relacionados

- [prompt-library.md](prompt-library.md) — padrão da coleção de prompts
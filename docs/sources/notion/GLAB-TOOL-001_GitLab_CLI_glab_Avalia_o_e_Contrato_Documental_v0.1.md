# GLAB-TOOL-001 — GitLab CLI (glab) — Avaliação e Contrato Documental v0.1

**Identificador:** GLAB-TOOL-001
**Versão:** 0.1
**Data:** 2026-11-22
**Projeto:** AIO Digital Office / AIO Hub
**Módulo:** M08 — Integration & Tool Center
**Categoria:** Desenvolvimento / Repositório / CLI
**Ferramenta:** GitLab CLI (glab)
**Repositório oficial:** https://gitlab.com/gitlab-org/cli
**Documentação oficial:** https://docs.gitlab.com/cli/
**Estado do registro:** EVALUATING — candidato em avaliação documental
**Modo:** manual/documental; sem implementação, instalação, autenticação ou integração
**Autoridade:** CEO; avaliação técnica documental sob responsabilidade arquitetural do CTO

## 1. Objetivo

Registrar e avaliar o GitLab CLI (glab) como ferramenta candidata do catálogo AIO-TOOL-CATALOG-001, para interação controlada com projetos e recursos GitLab a partir de terminal.

Este registro é subordinado ao Tool & Integration Management Center e à arquitetura consolidada do AIO Digital Office. Não cria um novo módulo, serviço independente, adaptador implementado ou autorização de execução.

## 2. Resumo executivo

O glab é uma ferramenta de linha de comando open source mantida no repositório oficial gitlab-org/cli. A documentação do GitLab descreve suporte a GitLab.com, GitLab Self-Managed e GitLab Dedicated, com recursos para projetos/repositórios, Issues, Merge Requests, pipelines CI/CD, changelogs e releases.

**Parecer preliminar:** aderência funcional alta como ferramenta de interface operacional para capacidades relacionadas a repositórios GitLab. A adoção como ferramenta do ecossistema AIO permanece candidata e depende de revisão de segurança, permissões, compatibilidade, custo e critérios de aceite.

Fontes oficiais consultadas em 2026-11-22:

- https://docs.gitlab.com/cli/
- https://docs.gitlab.com/cli/authentication/
- https://gitlab.com/gitlab-org/cli/
## 3. Enquadramento no AIO

- **Catálogo:** AIO-TOOL-CATALOG-001 — Tool & Integration Management Center.
- **Módulo responsável:** M08 — Integration & Tool Center.
- **Orquestração:** AIO Hub / M01, respeitando a separação entre coordenação institucional e runtime técnico.
- **Consumidores potenciais:** agentes de engenharia e desenvolvimento, mediante grants próprios e autorização explícita.
- **Tipo de interface observado:** CLI / shell; a ferramenta também pode interagir com a API GitLab.
- **Papel proposto:** ferramenta/adaptador de fornecedor para capacidades GitLab; não é agente, orquestrador, catálogo, runtime de policy ou servidor MCP por definição.
O registro no catálogo não concede acesso, credenciais, permissões, orçamento ou autorização de execução.

## 4. Capacidades candidatas

As capacidades acima são classificação proposta para avaliação AIO, não declaração de que foram testadas ou homologadas. A CLI oferece comandos de leitura e comandos capazes de produzir efeitos persistentes; a autorização deve ser definida por operação, não apenas pelo nome da ferramenta.

## 5. Interfaces e dependências

**Interfaces observadas**

- Terminal / shell.
- Repositório Git local e remotes GitLab.
- API GitLab por comandos próprios e pelo comando `glab api`.
- Autenticação via OAuth, Personal Access Token e CI Job Token, conforme documentação oficial.
**Dependências a verificar antes de qualquer teste**

- Sistema operacional e arquitetura da máquina.
- Versão do glab e compatibilidade com a instância GitLab.
- Git instalado e configuração de remotes, quando aplicável.
- Conectividade de rede e política de proxy.
- Método de autenticação e escopos efetivamente necessários.
- Disponibilidade de keyring/gerenciador de credenciais.
- Política de execução de shell e isolamento para agentes.
Nenhuma dessas dependências foi verificada no ambiente do usuário nesta avaliação.

## 6. Segurança, identidade e permissões

1. Não embutir tokens, senhas ou segredos em prompts, scripts, arquivos de repositório, logs ou documentação.
1. Não compartilhar credenciais entre agentes, projetos ou ambientes.
1. Não presumir que uma credencial de leitura limitada seja suficiente para todos os comandos do glab. A documentação de autenticação deve ser revisada por método e endpoint antes de selecionar escopos.
1. A documentação do GitLab informa que credenciais podem ser armazenadas no keyring do sistema operacional; sem keyring disponível, em certos cenários, podem ser gravadas em texto simples no arquivo de configuração. Esse comportamento precisa ser considerado na avaliação.
1. Variáveis de ambiente como GITLAB_TOKEN, GITLAB_ACCESS_TOKEN e OAUTH_TOKEN podem ter precedência sobre credenciais armazenadas; revisar ambiente e precedência antes de qualquer execução autenticada.
1. CI_JOB_TOKEN possui contexto e permissões próprias; não o tratar como token universal.
1. O adaptador futuro, se aprovado, deverá aplicar allowlist de comandos e argumentos, identidade do ator, projeto, ambiente, finalidade, limites e trilha de auditoria.
1. Operações mutáveis, privilegiadas ou externas devem permanecer bloqueadas por padrão até autorização específica e evidência do gate.
1. Não permitir que um agente contorne o Policy & Permission Gate chamando diretamente o shell ou a API.
1. Nenhuma credencial ou grant é criado por este documento.
**Atenção específica:** a documentação de autenticação do glab descreve escopos e armazenamento que podem conceder capacidade de escrita. Não está comprovado nesta avaliação que exista um perfil de autenticação adequado a todas as operações de leitura pretendidas com privilégio mínimo. Isso é um ponto de verificação obrigatório, não uma suposição favorável.

## 7. Matriz inicial de operações

Esta matriz é uma proposta de controle para avaliação e não representa permissões atualmente configuradas.

## 8. Riscos e controles requeridos

## 9. Modelo de adaptador futuro — não implementado

Se houver aprovação posterior, o adaptador deverá:

- expor operações tipadas, não shell irrestrito;
- mapear cada operação a uma CapabilityContract;
- validar identidade, projeto, dados, finalidade, ambiente e grant;
- validar comandos e argumentos contra allowlist;
- separar leitura, escrita, publicação e administração;
- proteger credenciais e filtrar dados sensíveis de logs;
- registrar ferramenta, versão, agente, tarefa, operação, autorização, resultado e destino;
- classificar SUCCEEDED, PARTIAL, BLOCKED, FAILED e OUTCOME_UNKNOWN;
- realizar readback quando houver efeito persistente;
- impedir retry automático de operações não idempotentes;
- permitir desativação/revogação sem afetar o núcleo do AIO Hub.
O glab não é, por si só, um servidor MCP. Qualquer exposição a agentes por MCP ou outro protocolo exigiria um adaptador separado, análise própria e aprovação específica.

## 10. Critérios de homologação documental e técnica futura

**Gate A — documental**

- [ ] Confirmar capacidades e limites na documentação oficial vigente.
- [ ] Mapear comandos de leitura e escrita individualmente.
- [ ] Documentar escopos OAuth/PAT/CI Job Token e limites reais.
- [ ] Definir sistema operacional, versões e requisitos.
- [ ] Aprovar matriz de riscos e controles.
- [ ] Definir CapabilityContracts e critérios de aceite.
**Gate B — teste isolado, sujeito a aprovação separada**

- [ ] Utilizar projeto de teste ou dados públicos/sintéticos.
- [ ] Não usar repositórios de produção nem credenciais privilegiadas.
- [ ] Validar apenas operações de leitura inicialmente.
- [ ] Confirmar que comandos mutáveis ficam bloqueados.
- [ ] Inspecionar armazenamento e exposição de credenciais.
- [ ] Registrar logs, resultados e evidências.
- [ ] Executar readback independente.
- [ ] Documentar falhas, limitações e resultado.
**Gate C — eventual integração**

- [ ] Aprovação explícita do CEO para integração e escopo.
- [ ] Aprovação técnica de segurança e arquitetura.
- [ ] Grant por agente/projeto/operação/ambiente.
- [ ] Adaptador controlado e isolado.
- [ ] Testes positivos, negativos, revogação e falhas.
- [ ] Readback e evidências verificáveis.
- [ ] Nenhuma promoção para produção sem autorização própria.
## 11. Custos e licenciamento

O projeto é publicado como open source. Isso não prova custo total zero de operação: GitLab, runners, infraestrutura, recursos de instância, armazenamento e serviços associados podem ter limites ou custos próprios. A avaliação deve permanecer Free-first e interromper qualquer etapa que exija pagamento, trial, upgrade ou compromisso financeiro sem aprovação do CEO.

Não foi realizada análise jurídica de licença nem auditoria de dependências do código-fonte nesta etapa.

## 12. Decisão recomendada e limites

**Recomendação técnica:** manter o GitLab CLI como candidato em avaliação (EVALUATING) no catálogo AIO-TOOL-CATALOG-001, devido à aderência funcional às necessidades potenciais de engenharia e gestão de repositórios.

**Não decidido por este documento:**

- adoção definitiva ou seleção como ferramenta padrão;
- instalação ou autenticação;
- criação de token, credencial ou grant;
- implementação de adaptador ou servidor MCP;
- integração com agentes ou AIO Hub;
- execução em repositórios reais;
- autorização de escrita, merge, release, pipeline ou deploy;
- gasto, upgrade ou contratação.
## 13. Estado e próxima ação

**Ação imediata:** revisão documental pelo CTO e segurança, com foco no menor privilégio, armazenamento de credenciais e separação de operações de leitura/escrita. Após essa revisão, apresentar ao CEO as decisões que dependem de aprovação.

**Critério de conclusão desta etapa:** página individual criada sob o catálogo existente e conteúdo relido na fonte. Readback do Notion confirma persistência do documento, não implementação ou validação técnica do glab.

## 14. Registro de execução e readback — 2026-11-22

- **Registro no Notion:** CRIADO — página individual GLAB-TOOL-001.
- **Readback:** REALIZADO — a página foi recuperada após a criação; identificador, título, seções de segurança, critérios de homologação e limites de implementação foram confirmados no conteúdo retornado.
- **Pesquisa documental:** REALIZADA com documentação oficial GitLab e repositório oficial.
- **Aprovação definitiva da ferramenta:** PENDENTE — a classificação EVALUATING permanece.
- **Implementação / instalação / autenticação / testes de runtime / integração / homologação:** NÃO REALIZADOS.
- **Observação de consistência:** a tabela da seção 13 registra o estado anterior à gravação; este aditivo prevalece quanto ao estado de persistência e readback desta operação.
O readback confirma que o documento está presente no Notion. Não certifica integridade técnica do software, permissões, conexão, segurança operacional ou execução no ambiente do usuário.

## 15. Continuidade — seleção da etapa de instalação e teste — 2026-11-22

O CEO selecionou a opção **2 — instalar e testar no Windows** para dar continuidade à avaliação do GitLab CLI. A execução será passo a passo, começando por pré-verificação local somente de leitura. A instalação via WinGet (`winget install glab.glab`) é a opção indicada na documentação do projeto para Windows, mas só será executada após confirmar disponibilidade do WinGet e estado atual do glab.

**Limites mantidos:** não executar `glab auth login`, não criar ou inserir tokens, não conectar a conta GitLab, não modificar repositórios, Issues, Merge Requests, pipelines ou releases. Primeiro teste após instalação: somente `glab --version` e `glab --help`.

**Estado nesta atualização:** opção de continuidade selecionada; pré-verificação local ainda não executada; instalação NÃO REALIZADA; autenticação NÃO REALIZADA; testes de runtime PENDENTES. A seleção autoriza preparar e conduzir o fluxo local de instalação/teste, mas não autoriza operações de escrita ou conexão autenticada com GitLab.


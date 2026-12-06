# ARQ-002 — AIO Universal Accelerator — v2.2 CANDIDATE

**Tipo:** evolução documental incremental da especificação v2.1
**Data:** 2026-11-17
**Estado da decisão:** APPROVED — preparação da evolução e do modelo de gestão em três níveis, conforme deliberação explícita do CEO.
**Estado do artefato:** DRAFT CANDIDATE — sujeito à revisão e ratificação final do CEO.
**Implementação técnica:** NÃO REALIZADA / NÃO AUTORIZADA.
**Testes:** nenhum teste de runtime ou de dashboard executado.
**Verificação:** pendente de readback após gravação.
**Sincronização:** não realizada.

**Documento predecessor:** ARQ-002 — AIO Universal Accelerator — v2.0.
**Checkpoint de descoberta existente:** Untitled.

## 1. Objetivo da evolução

Evoluir o AIO Universal Accelerator de um método transversal de descoberta, recuperação, reconciliação e consolidação para um modelo de gestão em três níveis, com uma visão executiva centralizada para o CEO, sem fundir projetos, pastas, frentes, históricos ou autoridades.

A evolução responde à necessidade de reduzir a fragmentação, diminuir a recuperação manual repetitiva e apresentar em uma única sessão as decisões, pendências, bloqueios, dependências e próximas ações que estejam sustentadas por fontes recuperadas.

A v2.2 complementa a v2.1; não apaga, substitui silenciosamente ou invalida suas regras, gates, limites de autoridade, evidência-first, append-only e execução autorizada.

## 2. Modelo de gestão em três níveis — aprovado pelo CEO

### Nível 1 — Pastas e projetos: continuidade local

Cada pasta/projeto mantém seu próprio contexto e sua fonte canônica. Deve preservar, quando disponíveis:

- identificação do projeto, frente e pasta;
- objetivo e escopo;
- origem e histórico cronológico;
- conversas e documentos relevantes;
- decisões e respectivas autoridades;
- ações realizadas e evidências;
- pendências, bloqueios e dependências;
- responsáveis e prazos somente quando informados/evidenciados;
- último checkpoint e próxima ação autorizada.
A pasta é localização organizacional; não prova, isoladamente, que existe um projeto independente. Uma pasta pode conter várias frentes, e uma frente pode ter artefatos em mais de uma localização. Não fundir contextos por semelhança de nomes.

### Nível 2 — AIO Universal Accelerator: camada transversal

O UAA recupera, compara, reconcilia e consolida informações entre diferentes pastas, projetos e frentes, respeitando:

- limites de acesso e permissões;
- cobertura real das fontes consultadas;
- autoridade e regras próprias de cada domínio;
- identidades, IDs e proveniência de origem;
- histórico, versões e decisões anteriores;
- dependências compartilhadas sem duplicação;
- limites de execução e aprovações específicas.
O UAA mantém um inventário transversal de referências e estados. Esse inventário não substitui os registros canônicos dos projetos nem se torna automaticamente sistema de registro autoritativo.

### Nível 3 — Painel Executivo do CEO: visão única de decisão

O Painel Executivo do CEO é a visão consolidada prioritária da evolução. Deve permitir abrir uma única sessão e visualizar, no mínimo:

1. decisões aguardando aprovação do CEO;
1. pendências documentais que podem avançar sem nova decisão;
1. itens aguardando terceiros;
1. bloqueios técnicos ou de evidência;
1. projetos/frentes que precisam de recuperação histórica;
1. dependências compartilhadas que afetam mais de uma frente;
1. próximas ações autorizadas;
1. itens recentemente concluídos, com evidência e readback.
A visão executiva agrupa itens por categoria e prioridade, mas cada item mantém seu ID, projeto, frente, fonte, estado, responsável, prazo, dependências e critério de conclusão. A tela única não significa uma única fonte de verdade nem aprovação em lote implícita.

**Os números de exemplos apresentados pelo CEO (como 5 decisões, 8 pendências, 3 itens aguardando terceiros, 2 bloqueios e 4 projetos) são exemplos de formato, não dados reais. Não devem ser gravados como contagens atuais.**

## 3. Inventário de cobertura — requisito obrigatório

Toda rodada de descoberta transversal deve manter um Coverage Register com uma linha por pasta, projeto ou frente identificada, preservando relações entre eles.

Campos mínimos:

- Coverage Item ID ou ID de origem;
- nome original e aliases;
- tipo: PROJECT, WORKSTREAM, FOLDER, TOPIC ou UNKNOWN;
- projeto-pai e frentes relacionadas, quando comprovados;
- localização/fonte e link;
- evidência de existência;
- evidência de invocação do UAA;
- estado de processamento;
- data da última execução comprovada ou declarada;
- fontes consultadas;
- fontes inacessíveis/não consultadas;
- escopo e período cobertos;
- último checkpoint recuperado;
- resultado da reconciliação;
- lacunas e pendências de recuperação;
- confiança/cobertura qualitativa;
- próxima ação e autorização necessária.
Estados de processamento:

- NOT IDENTIFIED — não localizado nas fontes consultadas;
- IDENTIFIED — existência identificada, sem evidência suficiente de processamento;
- INVOCATION REPORTED — CEO/usuário relata ter executado o comando, ainda sem log por pasta ou confirmação independente;
- INVOCATION EVIDENCED — execução documentada em fonte rastreável;
- PARTIALLY RECOVERED — parte do contexto recuperada;
- RECOVERED — checkpoint e fontes pertinentes recuperados dentro do escopo declarado;
- RECONCILED — fontes, versões, conflitos e dependências comparados;
- CONSOLIDATED — resultado incorporado à visão executiva com referências de origem;
- COVERAGE LIMITED — resultado sujeito a fontes inacessíveis ou universo não enumerado.
Não converter INVOCATION REPORTED em INVOCATION EVIDENCED sem fonte. Não converter NOT IDENTIFIED em inexistente ou não processado em definitivo. Não declarar cobertura completa se o universo de pastas/chats não tiver sido enumerado.

## 4. Protocolo de auditoria de cobertura

A auditoria deve ocorrer em etapas documentais:

1. **Enumerar fontes disponíveis:** Notion, índices de projetos, registros canônicos, arquivos acessíveis e contexto de conversas/projetos disponibilizado pela plataforma.
1. **Descobrir o universo conhecido:** identificar pastas, projetos, frentes, aliases e possíveis contextos não classificados.
1. **Reconhecer invocações:** distinguir relato do CEO, comando observado, log de execução, checkpoint e readback.
1. **Recuperar checkpoints:** localizar o último estado verificável por frente, sem presumir que um registro antigo continua atual.
1. **Reconciliar:** comparar IDs, versões, status, decisões, duplicidades candidatas, conflitos e dependências.
1. **Classificar lacunas:** histórico não acessível, fonte não localizada, fonte não consultada, conflito, falta de evidência ou falta de autorização.
1. **Consolidar:** preparar a pauta executiva por categoria e projeto, mantendo links para as fontes.
1. **Reportar cobertura:** declarar universo conhecido, fontes consultadas, exclusões, limitações e itens ainda não avaliados.
A auditoria não deve depender exclusivamente do Notion se o pedido tratar de pastas/conversas do ChatGPT. Quando a plataforma não expuser uma listagem completa das pastas ou conversas, registrar a limitação e pedir apenas a entrada mínima necessária para completar a enumeração. Não alegar que o Notion representa todas as pastas do ChatGPT.

## 5. Regras de cálculo do Painel Executivo

- Contagens devem ser derivadas dos registros individuais recuperados na rodada indicada.
- Cada contagem deve apresentar data/hora de referência, universo consultado e cobertura.
- Um item só pode aparecer uma vez na mesma categoria principal; dependências compartilhadas podem ser referenciadas em outras frentes sem duplicar a contagem global.
- Decisões aguardando aprovação exigem status explícito AGUARDANDO MINHA DECISÃO / APPROVAL PENDING.
- Pendências documentais acionáveis devem ter ação possível dentro da autorização vigente e sem dependência impeditiva.
- AGUARDANDO TERCEIRO exige terceiro ou fonte externa identificada; não inferir responsável.
- BLOQUEIO TÉCNICO exige evidência de bloqueio técnico; falta de documento deve ser classificada como EVIDENCE PENDING, salvo se o registro canônico classificar de outra forma.
- Projetos que precisam de recuperação histórica são os que têm lacuna de checkpoint, origem ou sequência documental material.
- Quando o universo for parcial, exibir “pelo menos N identificados nesta cobertura”, e não uma contagem total do portfólio.
- Quando não houver dados suficientes, exibir NÃO QUANTIFICADO / COBERTURA INSUFICIENTE, em vez de inventar números.
## 6. Modelo mínimo do item executivo

Cada cartão/linha do Painel Executivo deve conter:

- ID do item e título;
- projeto e frente;
- categoria executiva;
- status de acompanhamento;
- estado de decisão/execução;
- prioridade (ou NÃO INFORMADA);
- resumo do problema;
- recomendação e alternativas, quando necessárias;
- fonte(s), data e versão;
- evidência e estado de verificação;
- dependências/bloqueios;
- responsável (ou NÃO INFORMADO);
- prazo (ou NÃO DEFINIDO);
- ação imediata;
- critério objetivo de conclusão;
- decisão/autoridade requerida;
- link para o registro canônico.
## 7. Prevenção de duplicidade e preservação de fronteiras

- A mesma pendência compartilhada deve ter um registro principal no contexto competente e referências cruzadas nas demais frentes.
- Não criar uma segunda pendência apenas porque aparece em outra pasta ou conversa.
- Similaridade semântica não prova identidade.
- Preservar IDs de origem e versões históricas.
- Não mover, renomear, excluir, compartilhar ou reorganizar pastas/documentos como parte da auditoria.
- Não transformar o Painel Executivo em um novo SoR operacional.
- Registrar conflitos sem escolher silenciosamente uma fonte vencedora; escalar ao CEO ou autoridade competente quando necessário.
## 8. Tratamento de erros de infraestrutura e gravação

Quando uma ação documental falhar com erro de infraestrutura:

1. não afirmar que houve gravação;
1. não repetir imediatamente uma criação que possa gerar duplicidade;
1. consultar o destino para verificar se houve gravação parcial;
1. se não houver registro, manter o conteúdo como NÃO SALVO e reportar a falha;
1. preservar o checkpoint e a próxima ação para retomada;
1. tentar novamente somente após a verificação do destino e se a ferramenta estiver disponível.
O erro de uma etapa não invalida automaticamente o trabalho independente já documentado nem autoriza alterar escopos.

## 9. Formato da sessão executiva única

A sessão deve iniciar com:

- data/hora de referência;
- escopo e universo conhecido;
- cobertura (COMPLETA, PARCIAL ou LIMITADA, com fundamento);
- número de projetos/frentes/pastas identificados dentro da cobertura;
- número de itens em cada categoria, somente se calculável;
- mudanças desde o último checkpoint;
- principais decisões requeridas ao CEO.
Em seguida, apresentar seções separadas:

A. DECISÕES AGUARDANDO CEO
B. PENDÊNCIAS DOCUMENTAIS ACIONÁVEIS
C. AGUARDANDO TERCEIROS
D. BLOQUEIOS TÉCNICOS / EVIDÊNCIA
E. RECUPERAÇÃO HISTÓRICA NECESSÁRIA
F. DEPENDÊNCIAS COMPARTILHADAS
G. PRÓXIMAS AÇÕES AUTORIZADAS
H. CONCLUÍDOS COM EVIDÊNCIA

Cada projeto conserva sua identidade e links de origem. A pauta deve permitir decisão individual por item: APROVAR, APROVAR COM CONDIÇÃO, REJEITAR, DEVOLVER PARA EVIDÊNCIA, ADIAR ou NÃO APLICÁVEL.

## 10. Limites e não objetivos

Esta versão não implementa um dashboard em software, não cria banco operacional, não habilita agente autônomo, não agenda varreduras, não cria integração e não altera pastas do ChatGPT. O Painel Executivo é, nesta fase, uma especificação documental e uma sessão consolidada manual.

Continuam vigentes os limites da v2.1: manual/documental por padrão; nenhuma execução não autorizada; sem custos, trials, upgrades, contratos, integrações, credenciais, grants, deploy, produção ou sincronização externa; Neon excluído; preservação append-only e readback após gravações.

## 11. Critérios de qualidade e aceite

A evolução v2.2 estará pronta para ratificação quando:

- os três níveis estiverem definidos sem sobreposição de autoridade;
- o Coverage Register distinguir existência, invocação relatada, invocação evidenciada e processamento;
- a sessão executiva apresentar apenas itens rastreáveis a fontes;
- as contagens forem reproduzíveis e limitadas ao universo declarado;
- projetos e frentes permanecerem separados;
- dependências compartilhadas não forem duplicadas;
- itens sem evidência ou autorização permanecerem abertos;
- o tratamento de erro de infraestrutura evitar gravação duplicada e falsa conclusão;
- o protótipo documental do Painel Executivo puder ser preenchido a partir de registros reais sem inventar dados.
## 12. Plano de evolução

- **Etapa 1 — Especificação v2.2:** preparada documentalmente nesta página; aguarda revisão/ratificação do CEO.
- **Etapa 2 — Auditoria de cobertura:** inventário documental inicial separado, com limitações explícitas.
- **Etapa 3 — Pauta executiva piloto:** produzir uma primeira sessão a partir de itens reais e recuperados, sem implementação de software.
- **Etapa 4 — Revisão e ratificação:** ajustar com base no piloto e submeter ao CEO.
- **Etapa 5 — Implementação futura:** fora do escopo atual; dependerá de arquitetura, ferramentas, custos, segurança e autorização específica.
## 13. Registro da decisão e próxima ação

**Decisão do CEO — 2026-11-17:** aprovado o modelo de gestão em três níveis, a prioridade do Painel Executivo do CEO e a auditoria documental de cobertura antes de repetir comandos em todas as pastas.

**Ação imediata:** completar o inventário de cobertura documental dentro das fontes realmente acessíveis e produzir a primeira pauta executiva baseada em evidências.

**Responsável:** agente — recuperação, reconciliação e documentação; CEO — autoridade final para decisões e aprovações reservadas.

**Critério de conclusão:** inventário com universo conhecido, estados de processamento, fontes, checkpoints, lacunas e limitações; pauta executiva sem duplicidades e sem execução presumida.

**Prazo:** não definido.

**Estado:** APPROVED — escopo de evolução documental; DOCUMENTED — candidato v2.2 após gravação; IMPLEMENTED — não aplicável à implementação técnica; TESTED — não executado; VERIFIED — pendente de readback; SYNCED — não realizado; RATIFIED — aguardando decisão final do CEO.


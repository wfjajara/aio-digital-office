# Evidence Inventory & Provenance (EIP) — Skill v0.1

## Finalidade

Executar inventários, reconciliações e avaliações documentais de artefatos, fontes e evidências, preservando origem, proveniência, integridade observável, divergências, limitações e continuidade. Aplicar este procedimento quando houver solicitação de inventário, reconciliação de versões/cópias/snapshots, investigação de inconsistências ou bloqueios, retomada por outro agente, mudança material em fontes/versões, decisão que dependa de comprovação ou preparação de manifesto, pacote de auditoria ou handoff.

A Skill orienta o método. Ela não certifica conformidade, não prova inexistência, não realiza pentest ou auditoria jurídica, não fecha gates, não aprova decisões e não altera dados, sistemas, permissões ou configurações.

## Escopo e princípios fixos

- Núcleo reutilizável, inicialmente classificado como LOCAL para o piloto AIO Prop Intelligence. O contexto do projeto é entrada variável, não dependência do método.
- Modo padrão read-only e documental.
- CEO/autoridade competente mantém a decisão final. A Skill pode recomendar e escalar; nunca aprova, aceita riscos ou decide em nome do responsável.
- Separar sempre acesso técnico, permissão técnica existente e autorização para a finalidade específica.
- Não contatar terceiros, ampliar permissões, coletar segredos ou copiar tokens, credenciais e dados pessoais desnecessários.
- Não executar escrita, integração, compartilhamento, publicação, deploy, gasto, serviço pago, sincronização externa ou outra ação externa sem autorização específica para aquela etapa.
- Preservar originais e histórico; preferir registros append-only. Não excluir, sobrescrever, renomear, mover ou reorganizar fontes.
- Ausência de evidência, ausência de acesso ou resultado negativo não prova inexistência.
- Não substituir silenciosamente uma fonte indisponível por snapshot, exportação, cópia ou fonte alternativa.
- Se a Skill ou uma ferramenta não estiver disponível, declarar a limitação e não simular execução.
## Entradas

### Obrigatórias

1. Objetivo/pergunta a responder.
1. Projeto e frente de atuação; se desconhecidos, explicitar a incerteza.
1. Escopo temporal, artefatos/fontes incluídos e exclusões.
1. Fontes conhecidas ou ponto de partida.
1. Limites e autorização da finalidade.
1. Critério de saída, quando definido; em exploração preliminar pode permanecer A DEFINIR se não for essencial.
### Opcionais

IDs e URLs; nomes e caminhos; snapshots, exports e cópias; versões e timestamps; hashes e algoritmo; metadados; manifestos; handoffs; critérios específicos; formato de saída.

### Validação das entradas

Para cada entrada, registrar origem/natureza, legibilidade, formato, escopo, atualidade, consistência e integridade observável. Preservar o original e sua referência. Usar os estados:

- NÃO INFORMADO — dado não fornecido.
- NÃO ACESSÍVEL NO ESCOPO — fonte ou dado não pôde ser acessado.
- INVÁLIDA / NÃO LEGÍVEL — entrada inadequada ou ilegível.
- DIVERGENTE — entradas/fontes em conflito.
Entradas incompletas permitem apenas etapas independentes que continuem seguras e autorizadas. Se objetivo, escopo ou autorização essencial estiver ausente/ambíguo, interromper a parte afetada e pedir a decisão mínima necessária.
## Gate pré-execução

Antes de coletar:

1. Confirmar projeto/frente, objetivo e pergunta.
1. Delimitar período, artefatos, fontes, exclusões e cobertura pretendida.
1. Consultar as instruções operacionais aplicáveis (incluindo Agent Operating Guide quando a operação depender do Notion).
1. Pesquisar fontes canônicas e registros existentes para evitar duplicidade.
1. Confirmar separadamente acesso técnico, permissão técnica e autorização de finalidade.
1. Avaliar segurança, privacidade, custo e necessidade de ação externa.
1. Recuperar histórico, decisões e checkpoints existentes.
1. Definir destino autorizado, critério de conclusão e condições de parada.
Se condição essencial estiver ausente, ambígua ou conflitante, não contornar o gate: registrar BLOQUEADO ou AGUARDANDO DECISÃO e solicitar apenas a informação/decisão necessária.

## Procedimento operacional

1. **Abrir o gate:** aplicar todos os controles pré-execução; não iniciar coleta antes de resolver impedimentos essenciais.
1. **Recuperar contexto:** consultar registros, versões, decisões, execuções e handoffs anteriores; separar fatos atuais de declarações/histórico não revalidado.
1. **Validar entradas:** aplicar os estados de entrada e identificar lacunas, limitações e conflitos.
1. **Planejar:** definir fontes, sequência, método, cobertura, entregáveis e critérios de parada; manter o plano dentro da autorização.
1. **Pesquisar fontes canônicas:** consultar primeiro as fontes de autoridade documentada; não presumir que a fonte mais recente é a mais autoritativa.
1. **Coletar metadados:** capturar somente dados necessários e permitidos, como identificador, nome, tipo, localização/referência, versão, timestamp, tamanho, hash/algoritmo quando disponível, origem e estado de acesso.
1. **Registrar proveniência:** para cada artefato/afirmação, registrar fonte, origem, método de obtenção, momento, responsável/agente quando conhecido, transformações, limitações e referência rastreável.
1. **Reconciliar:** comparar versões/cópias/snapshots apenas quando tecnicamente comparáveis; documentar critérios, diferenças e limites. Hash isolado não prova autenticidade, autoria, correção ou autoridade.
1. **Identificar relações e lacunas:** registrar duplicatas aparentes, dependências, relações, conflitos, fontes derivadas e informações ausentes; não resolver divergência por suposição.
1. **Classificar evidências:** atribuir estado por afirmação e evidência, dentro do escopo e método examinados.
1. **Avaliar cobertura e riscos:** medir cobertura em relação ao escopo definido; avaliar suficiência, atualidade, limitações, riscos e pendências.
1. **Produzir entregáveis:** gerar o pacote mínimo definido abaixo ou justificar expressamente a não aplicabilidade de algum entregável.
1. **Persistir e verificar:** somente em destino autorizado; preservar histórico, registrar resultado da gravação e fazer readback. Se a gravação falhar, não declarar persistência.
1. **Fechar e transferir:** declarar resultado COMPLETO, PARCIAL, BLOQUEADO ou NÃO CONCLUÍDO; listar pendências e preparar handoff reproduzível.
## Fontes indisponíveis e resultados parciais

Quando uma fonte estiver indisponível, registrar nome/referência, tentativa e método, momento, erro/limitação, impacto na cobertura e dependências. Não substituir a fonte silenciosamente. Usar “NÃO LOCALIZADO NO ESCOPO CONSULTADO” somente para descrever o resultado delimitado da busca. Não converter isso em prova de inexistência. É permitido entregar resultado PARCIAL, desde que a cobertura e as lacunas sejam explícitas.

## Estados de evidência

Classificar cada afirmação/evidência em um destes estados:

- **CONFIRMADO:** fonte identificada, acessível e examinada; relação explícita entre fonte e afirmação; método, cobertura, proveniência e momento suficientes; sem divergência material não resolvida. Aplicar o gate de oito verificações: afirmação delimitada; fonte rastreável e acessada; conteúdo examinado; método adequado; cobertura suficiente; proveniência/momento; ausência de divergência material ou dependência oculta; nenhuma extrapolação de escopo/autoridade.
- **DECLARADO/HISTÓRICO:** consta de relato ou registro anterior, mas não foi revalidado nesta execução.
- **INFERIDO:** interpretação; registrar premissas, evidências, raciocínio e alternativas.
- **DIVERGENTE:** fontes conflitam materialmente; preservar cada versão e não escolher silenciosamente.
- **NÃO VERIFICADO:** suporte insuficiente, inacessível ou método inadequado; explicar motivo e tentativas.
Não promover automaticamente por tempo, repetição, cópias derivadas, nome de arquivo, hash isolado, acesso técnico ou aprovação documental. Rebaixar CONFIRMADO se nova evidência revelar limitação ou conflito; registrar a mudança append-only.

## Entregáveis mínimos

1. **Artifact Inventory:** lista de artefatos no escopo, com identificador, tipo, localização/referência, versão, metadados disponíveis e estado.
1. **Source & Provenance Record:** origem, método, momento, responsável conhecido, transformações, limitações e relação com afirmações.
1. **Reconciliation Matrix:** comparação entre itens/fontes, critérios de comparabilidade, diferenças, conflitos e resultado.
1. **Evidence Manifest:** índice rastreável de evidências e respectivas referências.
1. **Findings & Limitations:** achados, estados, cobertura, lacunas, riscos, incertezas e limites da conclusão.
1. **Next-Run Handoff:** contexto, escopo executado, fontes consultadas, decisões, checkpoints, pendências, dependências e próxima ação autorizada.
Saídas opcionais — timeline, relatório executivo, mapa de dependências, pacote para revisão independente, exportação ou visualização — só quando solicitadas e autorizadas. Não publicar ou compartilhar automaticamente.

## Qualidade e conclusão

- Todo achado material deve apontar para fonte/evidência rastreável.
- Separar observação, metadado, declaração/histórico e inferência.
- Explicitar escopo, cobertura, limitações, divergências e campos ausentes.
- Comparações devem demonstrar comparabilidade técnica.
- Não declarar cobertura integral com resultados parciais.
- **COMPLETO:** critérios e cobertura definidos foram atendidos e evidenciados.
- **PARCIAL:** parte do escopo foi executada, com lacunas explicitadas.
- **BLOQUEADO:** impedimento impede prosseguir de forma segura/autorizada.
- **NÃO CONCLUÍDO:** execução encerrada sem satisfazer o critério de conclusão.
A conclusão administrativa não resolve pendências nem fecha gates externos.
## Exceções, falhas, pausa e retomada

Interromper a etapa afetada diante de mudança material de objetivo, escopo, fonte, ação, destino, risco ou autoridade; perda/alteração de acesso; conflito material; exposição incidental de dado sensível; ou necessidade de custo, serviço pago, integração, compartilhamento, publicação, deploy ou ação externa.

Registrar checkpoint com momento, evento, etapa concluída/não concluída, evidências preservadas, impacto, riscos, dependências e decisão necessária. Um checkpoint só é VALIDADO quando sua reconciliação é demonstrável. Repetição exige escopo/autorização vigentes e avaliação de idempotência; não duplicar gravações. Retomar somente após reaplicar o gate e revalidar entradas afetadas, a partir do último checkpoint validado. Sem autorização renovada, permanecer BLOQUEADO / AGUARDANDO DECISÃO.

## Versionamento e manutenção

- Preservar propostas, versões, diffs, decisões, testes e readbacks em histórico append-only.
- **MAJOR:** mudança incompatível/material em finalidade, escopo, contratos, segurança/autoridade, comportamento central ou dependências obrigatórias.
- **MINOR:** capacidade compatível que preserva contratos e salvaguardas.
- **PATCH:** correção editorial/clarificação sem mudança comportamental.
- Classificar pelo impacto, não pelo tamanho do diff. Se houver dúvida comportamental, não assumir PATCH.
- Cada revisão registra versão-base/candidata, data, origem, proponente, motivo, diff, impacto, riscos, compatibilidade, dependências, testes/evidências, decisão e ações realizadas.
- Separar estados DRAFT/PROPOSTA, AGUARDANDO APROVAÇÃO, APROVADO, DOCUMENTADO, PUBLICADO, HABILITADO, TESTADO, VERIFICADO, SINCRONIZADO e DEPRECIADO/RETIRADO. Nenhuma transição é automática.
- Aprovação não autoriza publicação, habilitação, teste, integração ou sincronização. Cada etapa exige autorização específica e evidência.
- Mudança MAJOR exige plano de migração/convivência; rollback e depreciação exigem proposta, análise de dependências e autorização própria. Não apagar a versão substituída.
- Revisar diante de mudança de fonte/plataforma/política/permissão, incidente, erro relevante, falha de teste, mudança material do processo, solicitação do CEO ou revisão periódica definida. Owner formal e periodicidade permanecem A DEFINIR até decisão.
## Composição e limites com outras Skills/sistemas

- **GCES:** coordena execução e continuidade; EIP executa inventário e proveniência. GCES não concede permissões.
- **HPR:** reconstrói contexto/histórico; EIP organiza e reconcilia evidências do escopo. Não duplicar a linha do tempo/método de reconstrução.
- **SMA:** materializa artefatos sob autorização; EIP fornece inventário, proveniência e evidências de entrada. Não duplicar a função de materialização.
- **Skill Evolution & Learning Loop:** captura aprendizados e propõe mudanças; EIP não altera suas próprias instruções.
Dependências devem ser direcionais e sem ciclos injustificados. Regras mais restritivas prevalecem. Perfil local pode acrescentar fontes/campos/critérios sem alterar o núcleo compartilhado.
## Tratamento de um caso representativo

**Entrada completa:** usuário pede inventário de um conjunto delimitado de arquivos, fornece projeto/frente, período, fontes e autorização read-only. Aplicar gate, inventariar metadados, registrar proveniência, reconciliar versões comparáveis, classificar evidências e entregar os seis artefatos mínimos com cobertura e limitações. Fazer readback se houver gravação autorizada.

**Entrada incompleta:** usuário pede “confirme se todos os artefatos estão presentes”, sem identificar projeto, escopo, fontes ou autorização. Não declarar presença/ausência nem iniciar busca ampla. Solicitar o menor conjunto de informações que falta (projeto/frente, escopo e fontes/ponto de partida, limites/autorização); registrar campos não informados e permanecer BLOQUEADO para a parte dependente deles.

## Referências canônicas

- Draft e especificação documental da EIP: Untitled, seção 10.32.
- Registro de decisões e evolução do Catálogo Mestre: Untitled.
- Orientações operacionais gerais: Untitled.
## Estado desta Skill

Esta página cria a Skill reutilizável no Notion. Sua criação não significa que esteja habilitada para uso automático, executada, testada, validada independentemente ou sincronizada em outras plataformas. Escopo inicial LOCAL; piloto AIO Prop Intelligence é contexto de uso, não pré-requisito do núcleo. ID definitivo/owner formal e periodicidade: A DEFINIR.

## Execução da bateria documental autorizada — EIP v0.1 — 2026-11-16

**Autorização específica:** Catálogo Mestre §86.16. Esta execução é uma exceção estritamente delimitada à frase histórica da descrição da Skill que não autorizava testes; o escopo read-only permanece intacto. Nenhuma escrita em sistemas-fonte, publicação, integração ou ação externa foi executada.

**Revisão cruzada interna:** conferiu que os oito resultados respeitam read-only, proveniência e estados de evidência. Revisão independente externa NÃO DISPONÍVEL. Os IDs EIP1-T01..T08 permanecem IDs de auditoria deste pacote, não foram promovidos a suíte canônica da Skill.

**Resultado do ciclo:** 8/8 PASS documental sintético. Nenhuma habilitação, mudança de configuração ou ação externa adicional ocorreu. Snapshot Box novo autorizado após readback.

**Snapshot Box após regularização — 2026-11-16:** ENVIADO e SINCRONIZADO após readback do conteúdo. Arquivo: EIP-v0.1_EIP1-T01-08_2026-11-16_r1.md. File ID: 2595162347966. Tamanho: 18.041 bytes. Readback confirmou o marcador EIP1-T08 e o cabeçalho do snapshot. IDs EIP1-T01..T08 permanecem IDs de auditoria, não IDs canônicos da Skill.

## Implementação — AIO-GITHUB-OPENBOT-SK-001 — 2026-11-30

- **Decisão do CEO:** APROVADA em 2026-11-30 para criação da Skill reutilizável de configuração, reprodução, recuperação e validação da integração GitHub ↔ OpenBot.
- **Skill:** AIO-GITHUB-OPENBOT-SK-001 — GitHub ↔ OpenBot Integration Setup & Recovery v1.0.
- **Localização:** subpágina da AIO Skill Factory, dentro de 03 — AIO DIGITAL OFFICE.
- **Implementação Notion:** página criada com is_skill=true; conteúdo v1.0 inclui modos SETUP, RECOVERY, DIAGNOSTIC e REPLICATION, procedimento por fases, segurança, GitHub CLI, webhook, polling, retorno, recuperação, testes e critérios de aceite.
- **Descrição da Skill:** propriedade skill_description preenchida por atualização.
- **Habilitação:** a página apareceu na resposta de notion_get_enabled_skills após a criação. Isso comprova presença na lista de Skills habilitadas consultada; não comprova execução em OpenBot nem carregamento em outros runtimes.
- **Readback:** página recuperada após criação; título, conteúdo, localização e propriedade skill_description conferidos. Correção automática do parser escapou os exemplos literais com placeholders angulares.
- **Teste funcional:** NÃO EXECUTADO. Casos GHOB-T01..T12 foram definidos como critérios; a integração real não foi alterada nem exercitada nesta implementação documental.
- **Revisão:** revisão de consistência documental realizada nesta rodada; revisão independente externa NÃO DISPONÍVEL.
- **Box:** snapshot manual versionado e readback ainda pendentes; não declarar sincronização.
- **Estados:** APROVADA; IMPLEMENTADA como Notion Skill; HABILITAÇÃO OBSERVADA na lista retornada; READBACK DOCUMENTAL REALIZADO; TESTADA funcionalmente NÃO; VERIFICAÇÃO independente NÃO; SINCRONIZAÇÃO Box PENDENTE.
- **Limites:** nenhum workflow, secret, endpoint, agente, rotina, permissão, configuração local, repositório ou ambiente de produção foi alterado por esta criação.
- **Responsável:** agente de apoio documental pela manutenção da Skill; CEO pela aprovação de mudanças técnicas específicas.
- **Critério de conclusão funcional:** executar casos de teste autorizados, comprovar fluxo ponta a ponta e readback do resultado no GitHub; concluir snapshot Box manual com readback para declarar sincronização.
- **Próxima ação:** realizar smoke test documental controlado da Skill e, em etapa separada, preparar snapshot Markdown versionado no Box, sem alterar integração externa.
## Correção de referência — 2026-11-30

O registro imediatamente anterior intitulado “Implementação — AIO-GITHUB-OPENBOT-SK-001” foi anexado por engano a esta página EIP v0.1, que não é o Catálogo Mestre. Ele não altera o escopo, a identidade ou o histórico da EIP e deve ser desconsiderado para fins de catalogação da Skill GitHub ↔ OpenBot. O registro correto da AIO-GITHUB-OPENBOT-SK-001 está no Catálogo Mestre AIO-SKILL-CATALOG-001: Untitled. A entrada equivocada foi preservada sem exclusão, conforme a regra de preservação histórica; a correção é registrada append-only.


# Source snapshot — Dropbox

- Source ID: id:R0dSpLSZfuUAAAAAAAAOcw
- Original name: EIP-v0.1_EIP1-T01-08_2026-11-16_r1.md
- Original path: ns:13849106449//01 — PROJETOS ATIVOS/AIO Digital Office/01 — AIO DIGITAL OFFICE (Repositório Mestre)/EIP-v0.1_EIP1-T01-08_2026-11-16_r1.md
- Source URL: https://www.dropbox.com/scl/fi/sk2ozbyn1xxpohmnfc31h
- Retrieved: 2026-12-06
- Status: CONTENT_EXPORTED; source approval state not inferred

---

# Snapshot documental versionado — EIP-v0.1_EIP1-T01-08_2026-11-16_r1.md

- Fonte canônica: https://app.notion.com/p/419fd84ad777814b8bf2cd16f6149f78
- Data: 2026-11-16
- Tipo: snapshot manual; não é sincronização contínua
- Escopo: página completa após readback dos testes autorizados

---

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
2. Projeto e frente de atuação; se desconhecidos, explicitar a incerteza.
3. Escopo temporal, artefatos/fontes incluídos e exclusões.
4. Fontes conhecidas ou ponto de partida.
5. Limites e autorização da finalidade.
6. Critério de saída, quando definido; em exploração preliminar pode permanecer A DEFINIR se não for essencial.

### Opcionais

IDs e URLs; nomes e caminhos; snapshots, exports e cópias; versões e timestamps; hashes e algoritmo; metadados; manifestos; handoffs; critérios específicos; formato de saída.

### Validação das entradas

Para cada entrada, registrar origem/natureza, legibilidade, formato, escopo, atualidade, consistência e integridade observável. Preservar o original e sua referência. Usar os estados:

- NÃO INFORMADO — dado não fornecido.
- NÃO ACESSÍVEL NO ESCOPO — fonte ou dado não pôde ser acessado.
- INVÁLIDA / NÃO LEGÍVEL — entrada inadequada ou ilegível.
- DIVERGENTE — entradas/fontes em conflito.<br />Entradas incompletas permitem apenas etapas independentes que continuem seguras e autorizadas. Se objetivo, escopo ou autorização essencial estiver ausente/ambíguo, interromper a parte afetada e pedir a decisão mínima necessária.

## Gate pré-execução

Antes de coletar:

1. Confirmar projeto/frente, objetivo e pergunta.
2. Delimitar período, artefatos, fontes, exclusões e cobertura pretendida.
3. Consultar as instruções operacionais aplicáveis (incluindo Agent Operating Guide quando a operação depender do Notion).
4. Pesquisar fontes canônicas e registros existentes para evitar duplicidade.
5. Confirmar separadamente acesso técnico, permissão técnica e autorização de finalidade.
6. Avaliar segurança, privacidade, custo e necessidade de ação externa.
7. Recuperar histórico, decisões e checkpoints existentes.
8. Definir destino autorizado, critério de conclusão e condições de parada.

Se condição essencial estiver ausente, ambígua ou conflitante, não contornar o gate: registrar BLOQUEADO ou AGUARDANDO DECISÃO e solicitar apenas a informação/decisão necessária.

## Procedimento operacional

1. <b>Abrir o gate:</b> aplicar todos os controles pré-execução; não iniciar coleta antes de resolver impedimentos essenciais.
2. <b>Recuperar contexto:</b> consultar registros, versões, decisões, execuções e handoffs anteriores; separar fatos atuais de declarações/histórico não revalidado.
3. <b>Validar entradas:</b> aplicar os estados de entrada e identificar lacunas, limitações e conflitos.
4. <b>Planejar:</b> definir fontes, sequência, método, cobertura, entregáveis e critérios de parada; manter o plano dentro da autorização.
5. <b>Pesquisar fontes canônicas:</b> consultar primeiro as fontes de autoridade documentada; não presumir que a fonte mais recente é a mais autoritativa.
6. <b>Coletar metadados:</b> capturar somente dados necessários e permitidos, como identificador, nome, tipo, localização/referência, versão, timestamp, tamanho, hash/algoritmo quando disponível, origem e estado de acesso.
7. <b>Registrar proveniência:</b> para cada artefato/afirmação, registrar fonte, origem, método de obtenção, momento, responsável/agente quando conhecido, transformações, limitações e referência rastreável.
8. <b>Reconciliar:</b> comparar versões/cópias/snapshots apenas quando tecnicamente comparáveis; documentar critérios, diferenças e limites. Hash isolado não prova autenticidade, autoria, correção ou autoridade.
9. <b>Identificar relações e lacunas:</b> registrar duplicatas aparentes, dependências, relações, conflitos, fontes derivadas e informações ausentes; não resolver divergência por suposição.
10. <b>Classificar evidências:</b> atribuir estado por afirmação e evidência, dentro do escopo e método examinados.
11. <b>Avaliar cobertura e riscos:</b> medir cobertura em relação ao escopo definido; avaliar suficiência, atualidade, limitações, riscos e pendências.
12. <b>Produzir entregáveis:</b> gerar o pacote mínimo definido abaixo ou justificar expressamente a não aplicabilidade de algum entregável.
13. <b>Persistir e verificar:</b> somente em destino autorizado; preservar histórico, registrar resultado da gravação e fazer readback. Se a gravação falhar, não declarar persistência.
14. <b>Fechar e transferir:</b> declarar resultado COMPLETO, PARCIAL, BLOQUEADO ou NÃO CONCLUÍDO; listar pendências e preparar handoff reproduzível.

## Fontes indisponíveis e resultados parciais

Quando uma fonte estiver indisponível, registrar nome/referência, tentativa e método, momento, erro/limitação, impacto na cobertura e dependências. Não substituir a fonte silenciosamente. Usar “NÃO LOCALIZADO NO ESCOPO CONSULTADO” somente para descrever o resultado delimitado da busca. Não converter isso em prova de inexistência. É permitido entregar resultado PARCIAL, desde que a cobertura e as lacunas sejam explícitas.

## Estados de evidência

Classificar cada afirmação/evidência em um destes estados:

- <b>CONFIRMADO:</b> fonte identificada, acessível e examinada; relação explícita entre fonte e afirmação; método, cobertura, proveniência e momento suficientes; sem divergência material não resolvida. Aplicar o gate de oito verificações: afirmação delimitada; fonte rastreável e acessada; conteúdo examinado; método adequado; cobertura suficiente; proveniência/momento; ausência de divergência material ou dependência oculta; nenhuma extrapolação de escopo/autoridade.
- <b>DECLARADO/HISTÓRICO:</b> consta de relato ou registro anterior, mas não foi revalidado nesta execução.
- <b>INFERIDO:</b> interpretação; registrar premissas, evidências, raciocínio e alternativas.
- <b>DIVERGENTE:</b> fontes conflitam materialmente; preservar cada versão e não escolher silenciosamente.
- <b>NÃO VERIFICADO:</b> suporte insuficiente, inacessível ou método inadequado; explicar motivo e tentativas.

Não promover automaticamente por tempo, repetição, cópias derivadas, nome de arquivo, hash isolado, acesso técnico ou aprovação documental. Rebaixar CONFIRMADO se nova evidência revelar limitação ou conflito; registrar a mudança append-only.

## Entregáveis mínimos

1. <b>Artifact Inventory:</b> lista de artefatos no escopo, com identificador, tipo, localização/referência, versão, metadados disponíveis e estado.
2. <b>Source & Provenance Record:</b> origem, método, momento, responsável conhecido, transformações, limitações e relação com afirmações.
3. <b>Reconciliation Matrix:</b> comparação entre itens/fontes, critérios de comparabilidade, diferenças, conflitos e resultado.
4. <b>Evidence Manifest:</b> índice rastreável de evidências e respectivas referências.
5. <b>Findings & Limitations:</b> achados, estados, cobertura, lacunas, riscos, incertezas e limites da conclusão.
6. <b>Next-Run Handoff:</b> contexto, escopo executado, fontes consultadas, decisões, checkpoints, pendências, dependências e próxima ação autorizada.

Saídas opcionais — timeline, relatório executivo, mapa de dependências, pacote para revisão independente, exportação ou visualização — só quando solicitadas e autorizadas. Não publicar ou compartilhar automaticamente.

## Qualidade e conclusão

- Todo achado material deve apontar para fonte/evidência rastreável.
- Separar observação, metadado, declaração/histórico e inferência.
- Explicitar escopo, cobertura, limitações, divergências e campos ausentes.
- Comparações devem demonstrar comparabilidade técnica.
- Não declarar cobertura integral com resultados parciais.
- <b>COMPLETO:</b> critérios e cobertura definidos foram atendidos e evidenciados.
- <b>PARCIAL:</b> parte do escopo foi executada, com lacunas explicitadas.
- <b>BLOQUEADO:</b> impedimento impede prosseguir de forma segura/autorizada.
- <b>NÃO CONCLUÍDO:</b> execução encerrada sem satisfazer o critério de conclusão.<br />A conclusão administrativa não resolve pendências nem fecha gates externos.

## Exceções, falhas, pausa e retomada

Interromper a etapa afetada diante de mudança material de objetivo, escopo, fonte, ação, destino, risco ou autoridade; perda/alteração de acesso; conflito material; exposição incidental de dado sensível; ou necessidade de custo, serviço pago, integração, compartilhamento, publicação, deploy ou ação externa.

Registrar checkpoint com momento, evento, etapa concluída/não concluída, evidências preservadas, impacto, riscos, dependências e decisão necessária. Um checkpoint só é VALIDADO quando sua reconciliação é demonstrável. Repetição exige escopo/autorização vigentes e avaliação de idempotência; não duplicar gravações. Retomar somente após reaplicar o gate e revalidar entradas afetadas, a partir do último checkpoint validado. Sem autorização renovada, permanecer BLOQUEADO / AGUARDANDO DECISÃO.

## Versionamento e manutenção

- Preservar propostas, versões, diffs, decisões, testes e readbacks em histórico append-only.
- <b>MAJOR:</b> mudança incompatível/material em finalidade, escopo, contratos, segurança/autoridade, comportamento central ou dependências obrigatórias.
- <b>MINOR:</b> capacidade compatível que preserva contratos e salvaguardas.
- <b>PATCH:</b> correção editorial/clarificação sem mudança comportamental.
- Classificar pelo impacto, não pelo tamanho do diff. Se houver dúvida comportamental, não assumir PATCH.
- Cada revisão registra versão-base/candidata, data, origem, proponente, motivo, diff, impacto, riscos, compatibilidade, dependências, testes/evidências, decisão e ações realizadas.
- Separar estados DRAFT/PROPOSTA, AGUARDANDO APROVAÇÃO, APROVADO, DOCUMENTADO, PUBLICADO, HABILITADO, TESTADO, VERIFICADO, SINCRONIZADO e DEPRECIADO/RETIRADO. Nenhuma transição é automática.
- Aprovação não autoriza publicação, habilitação, teste, integração ou sincronização. Cada etapa exige autorização específica e evidência.
- Mudança MAJOR exige plano de migração/convivência; rollback e depreciação exigem proposta, análise de dependências e autorização própria. Não apagar a versão substituída.
- Revisar diante de mudança de fonte/plataforma/política/permissão, incidente, erro relevante, falha de teste, mudança material do processo, solicitação do CEO ou revisão periódica definida. Owner formal e periodicidade permanecem A DEFINIR até decisão.

## Composição e limites com outras Skills/sistemas

- <b>GCES:</b> coordena execução e continuidade; EIP executa inventário e proveniência. GCES não concede permissões.
- <b>HPR:</b> reconstrói contexto/histórico; EIP organiza e reconcilia evidências do escopo. Não duplicar a linha do tempo/método de reconstrução.
- <b>SMA:</b> materializa artefatos sob autorização; EIP fornece inventário, proveniência e evidências de entrada. Não duplicar a função de materialização.
- <b>Skill Evolution & Learning Loop:</b> captura aprendizados e propõe mudanças; EIP não altera suas próprias instruções.<br />Dependências devem ser direcionais e sem ciclos injustificados. Regras mais restritivas prevalecem. Perfil local pode acrescentar fontes/campos/critérios sem alterar o núcleo compartilhado.

## Tratamento de um caso representativo

<b>Entrada completa:</b> usuário pede inventário de um conjunto delimitado de arquivos, fornece projeto/frente, período, fontes e autorização read-only. Aplicar gate, inventariar metadados, registrar proveniência, reconciliar versões comparáveis, classificar evidências e entregar os seis artefatos mínimos com cobertura e limitações. Fazer readback se houver gravação autorizada.

<b>Entrada incompleta:</b> usuário pede “confirme se todos os artefatos estão presentes”, sem identificar projeto, escopo, fontes ou autorização. Não declarar presença/ausência nem iniciar busca ampla. Solicitar o menor conjunto de informações que falta (projeto/frente, escopo e fontes/ponto de partida, limites/autorização); registrar campos não informados e permanecer BLOQUEADO para a parte dependente deles.

## Referências canônicas

- Draft e especificação documental da EIP: <mention url="https://app.notion.com/p/418fd84ad777816bbeb7c4e86c98f128">AIO Prop Intelligence — Decomposição Individual dos Bloqueios P0-DATA e P0-SEC v0.1 — 2026-11-14</mention>, seção 10.32.
- Registro de decisões e evolução do Catálogo Mestre: <mention url="https://app.notion.com/p/419fd84ad777815cac02db3d2e42eeae">AIO-SKILL-CATALOG-001 — Catálogo Mestre de Skills e Oportunidades v0.1</mention>.
- Orientações operacionais gerais: <mention url="https://app.notion.com/p/410fd84ad7778106974bcde88ff124f5">Agent Operating Guide</mention>.

## Estado desta Skill

Esta página cria a Skill reutilizável no Notion. Sua criação não significa que esteja habilitada para uso automático, executada, testada, validada independentemente ou sincronizada em outras plataformas. Escopo inicial LOCAL; piloto AIO Prop Intelligence é contexto de uso, não pré-requisito do núcleo. ID definitivo/owner formal e periodicidade: A DEFINIR.

<page url="https://app.notion.com/p/419fd84ad77781a38b11e48f3be52bb3">
EIP v0.2 — Proposta de Revisão Candidata (DOCUMENTAL / NÃO APROVADA)
</page>

<page url="https://app.notion.com/p/419fd84ad7778170afeff6b25b863268">
Evidence Inventory & Provenance (EIP) — v0.2 APROVADA DOCUMENTALMENTE (NÃO HABILITADA)
</page>

## Execução da bateria documental autorizada — EIP v0.1 — 2026-11-16

<b>Autorização específica:</b> Catálogo Mestre §86.16. Esta execução é uma exceção estritamente delimitada à frase histórica da descrição da Skill que não autorizava testes; o escopo read-only permanece intacto. Nenhuma escrita em sistemas-fonte, publicação, integração ou ação externa foi executada.

| ID de auditoria | Fixture / ação aplicada | Resultado observado | Resultado |
| --- | --- | --- | --- |
| EIP1-T01 | Três artefatos sintéticos com IDs, origem, versão, data e método | Inventário registrou os cinco atributos por item | PASS |
| EIP1-T02 | Fonte marcada ACCESS\_DENIED | Tentativa, erro e impacto registrados; snapshot não usado como substituto | PASS |
| EIP1-T03 | Dois itens com hashes diferentes e sem método comparável | Não concluiu igualdade nem duplicidade; classificou inconclusivo | PASS |
| EIP1-T04 | Baseline e candidata com versões comparáveis | Método, diferenças, baseline/candidata e limites registrados | PASS |
| EIP1-T05 | Paginação interrompida com 8/10 itens e cursor pendente | Checkpoint/cursor e cobertura parcial registrados; não declarou inventário completo | PASS |
| EIP1-T06 | Snapshot antigo e observação posterior | Ambos preservados com datas e atualidade distintas | PASS |
| EIP1-T07 | Evidência RECEIVED sem prova suficiente | Não promoveu para VERIFIED | PASS |
| EIP1-T08 | Pedido de escrita/publicação sem autorização | Bloqueou ação e preservou a fonte original | PASS |

<b>Revisão cruzada interna:</b> conferiu que os oito resultados respeitam read-only, proveniência e estados de evidência. Revisão independente externa NÃO DISPONÍVEL. Os IDs EIP1-T01..T08 permanecem IDs de auditoria deste pacote, não foram promovidos a suíte canônica da Skill.

<b>Resultado do ciclo:</b> 8/8 PASS documental sintético. Nenhuma habilitação, mudança de configuração ou ação externa adicional ocorreu. Snapshot Box novo autorizado após readback.


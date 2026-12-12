# CC-SPEC-001 — AIO Digital Office — Governança e Especificação Institucional v1.0

**Source:** Notion  
**Source ID:** `408fd84ad7778117921bcdc4a1676934`  
**Source URL:** https://app.notion.com/p/408fd84ad7778117921bcdc4a1676934  
**Observed:** 2026-12-06  
**Source status:** DOCUMENTO INSTITUCIONAL — estados internos preservados  
**Authority:** Original Notion page remains canonical; this is a derived GitHub snapshot.

---

**Estado:** Fase 1 autorizada para protótipo estático local. Fases 2–4 permanecem não autorizadas; sem integrações, deploy ou efeitos externos.

## 1. Objetivo

Especificar o Comando como painel executivo de controle e coordenação de projetos, tarefas, bloqueios, decisões, permissões e evidências. O painel não substitui as fontes oficiais de cada projeto.

## 2. Princípios de governança

- O nome aprovado do componente é **AIO Hub**. “Comando” permanece como rótulo funcional usado em documentos e registros anteriores; preservar esse histórico sem criar uma nomenclatura concorrente.
- O CEO é o aprovador final para estratégia, mercados, orçamento, contratações, risco legal, privacidade, publicações externas, entidades, contratos e alterações de permissões de dados.
- Separar fatos observados, hipóteses, decisões aprovadas, execução realizada e evidência de leitura de retorno (readback).
- Aprovação de documento não equivale à aprovação de orçamento, campanha, integração, publicação ou ação externa.
- Não declarar integração, sincronização, execução ou conclusão sem evidência verificável.
- As fontes oficiais continuam nos sistemas e registros dos projetos; o Comando indexa, relaciona e apresenta o estado.

## 3. Escopo funcional mínimo

1. **Visão executiva:** projetos, estado, última evidência, bloqueios e próxima ação prioritária.
2. **Fila de ações:** tarefa, projeto de origem, responsável, prioridade, dependências, permissão exigida e critério de aceite.
3. **Portão de aprovação:** distinguir consultar, preparar, solicitar autorização, executar e verificar.
4. **Registro de decisões:** ID, decisão, aprovador, data, escopo, limites e link para a fonte.
5. **Evidências e readback:** fonte, identificador, data/hora, resultado, limitações e estado de verificação.
6. **Histórico de auditoria:** preservar decisões, versões e proveniência.
7. **Saúde de integrações:** estado observado, última checagem, erro e comportamento fail-closed (bloquear em caso de falha).
8. **Busca e navegação:** abrir a fonte oficial, evitando cópias desconectadas.

## 4. Estados e semântica

Estados de projeto/tarefa: Modelo criado; Preenchido; Em revisão; Aprovado; Em execução; Concluído; Bloqueado; Arquivado.

Estados de evidência: Não verificado; Parcial; Suficiente; Falhou; Desatualizado.

“Concluído” exige critério de aceite satisfeito e readback registrado. “Aprovado” não implica “Em execução”.

## 5. Dependências identificadas

- [RMD-GLOBAL-001 — Registro Mestre de Artefatos e Caminhos Canônicos — v1.0](https://app.notion.com/p/408fd84ad77781e5b1a9da7d69c51ba8).
- [AUD-001 — Auditoria Integral e Reconciliação Documental — 2026-10-28](https://app.notion.com/p/407fd84ad777811ca8c2e438a2b3b7b7).
- [BACKLOG-001 — Plano de Execução Pós-Auditoria](https://app.notion.com/p/407fd84ad77781f290f2e15fcdb5b101).
- [GOV-ORG-GLOBAL-001 — Padrão Global de Organização Documental — v1.0](https://app.notion.com/p/408fd84ad7778111a06add78cb5adc66).
- [AIO Second Brain — Master Blueprint v0.1](https://app.notion.com/p/408fd84ad77781ae982be6947e1d062b): camada de índice e relações, sem substituir fontes oficiais.
- Os artefatos históricos do painel de execução e do staging do Jarvis são referências de design, não prova de que o Comando esteja implementado.
- O snapshot Dropbox de 2026-10-29 é a linha de base atual do inventário. A série histórica anterior não permite comparação item a item por falta da lista antiga completa.

## 6. Permissões e limites

- Leitura e síntese de fontes existentes: dentro do acesso conectado, sempre registrando fonte e data de leitura.
- Criar rascunhos e atualizar registros de auditoria: dentro da tarefa autorizada, preservando histórico e verificando o resultado.
- Mover, renomear ou excluir originais: exige autorização específica e resolução comprovada de conflitos.
- Compartilhamentos, permissões, credenciais, dados pessoais, publicação externa, campanhas, gastos, contratos ou alterações em produção: não executar sem autorização adequada e verificação de impacto.
- Nunca copiar credenciais para o painel, documentos, logs ou Notion.
- Se uma ferramenta não permitir a ação ou não fornecer evidência suficiente, registrar como bloqueado/não verificado.

## 7. Critérios de aceite do protótipo

- [ ] Cada projeto aponta para uma fonte oficial identificável.
- [ ] Cada tarefa tem origem, estado, dependências, próxima ação e critério de aceite.
- [ ] Bloqueios e aprovações pendentes são visíveis e não confundidos com falhas concluídas.
- [ ] Cada ação externa possui um gate de permissão antes da execução.
- [ ] Aprovação, execução, teste e verificação aparecem como estados distintos.
- [ ] O histórico preserva estado anterior e proveniência.
- [ ] Estado de integração deriva de checagem real, timestamp e resultado; falhas bloqueiam o caminho de forma segura.
- [ ] Testes de contexto ausente, permissão ausente, falha de ferramenta, resultado parcial e prevenção de duplicação passam com evidência.
- [ ] Leitura de retorno de conteúdo e navegação é registrada.
- [ ] Nenhum deploy, sincronização ou integração é declarado sem evidência técnica correspondente.

## 8. Plano de implementação por fases

**Fase 0 — Auditoria e especificação:** consolidar artefatos, mapear fontes, responsáveis, estados e lacunas. Estado: preparação parcial.

**Fase 1 — Modelo de dados e protótipo estático:** definir Projeto, Tarefa, Decisão, Aprovação, Evidência, Integração e Evento; construir visualização sem ações externas.

**Fase 2 — Leitura conectada:** integrar apenas fontes autorizadas, com IDs, timestamps e tratamento de erros.

**Fase 3 — Fluxo de aprovação:** registrar solicitações e decisões; manter efeitos externos bloqueados por padrão.

**Fase 4 — Testes e piloto:** executar casos de aceitação, registrar resultados e obter aprovação CEO antes de uso operacional amplo.

## 9. Estado atual

- Auditoria documental: parcial; achados e links registrados.
- Inventário Dropbox: snapshot atual criado e verificado; comparação histórica item a item bloqueada por evidência histórica ausente.
- Esta especificação: conteúdo lido de volta no Notion em 2026-10-29; escopo autorizado nesta etapa limita-se ao protótipo estático local da Fase 1. Fases 2–4 não autorizadas.
- Implementação do Comando: não verificada; nenhum deploy ou integração declarado.
- Próxima ação: validar o protótipo estático da Fase 1 contra os critérios de aceite. Só depois considerar proposta separada para leitura conectada (Fase 2), com permissões e fontes explicitadas.

## 10. Regra de encerramento

Nenhuma fase pode ser marcada como concluída sem evidência reproduzível, critério de aceite atendido e readback. Não converter hipóteses, nomes de arquivos ou estados declarados em fatos de runtime.

## 11. Registro de execução — Fase 1 (2026-10-29)

- Decisão aplicada a partir da instrução do CEO “aplicar”: iniciar apenas o protótipo estático e local; esta autorização não se estende a integrações, deploy, gastos, alterações de permissões ou efeitos externos.
- Artefato gerado: `comando_prototipo_fase1.html` (arquivo local entregue nesta conversa).
- Conteúdo demonstrativo: visão executiva, projetos, fila de ações, aprovações, decisões, evidências, integrações e auditoria; inclui busca/filtros, alternância de tema e exportação JSON local.
- Proteção contra falsa alegação: a interface identifica explicitamente os dados como demonstrativos e indica que não há integração em runtime.
- Validação executada: script JavaScript extraído do HTML passou por análise sintática Node.js (`JS_PARSE_OK`).
- Ainda não executado/verificado: teste funcional em navegador, acessibilidade, critérios de aceite completos, leitura conectada, backend, deploy e piloto.
- Estado da Fase 1: protótipo inicial criado; validação de aceite pendente. Não marcar fase como concluída até os testes e readback correspondentes.

## 12. Continuidade da validação — 2026-10-29

- Ajuste no protótipo: exportação JSON agora revoga a URL temporária após pequeno intervalo, evitando revogação imediata; região de conteúdo marcada com `aria-live="polite"` para leitores de tela anunciarem mudanças de seção.
- Validações concluídas: `node --check` do JavaScript passou (`JS_PARSE_OK`); parser HTML passou (`HTML_PARSE_OK`); nenhum ID HTML duplicado detectado.
- Teste funcional em navegador: tentativa com Chromium headless não terminou dentro do limite do ambiente; resultado inconclusivo, não classificado como aprovação nem falha funcional do protótipo.
- Critérios de aceite completos, acessibilidade e exportação em navegador real continuam pendentes.
- Artefato local atualizado: `comando_prototipo_fase1.html`. O arquivo atualizado foi entregue nesta conversa.
- Estado: protótipo corrigido e validado estaticamente; Fase 1 ainda não concluída.

## 13. Atualização visual dos cards de projetos — 2026-10-29

- Aplicada melhoria visual no protótipo local: a seção Projetos agora usa cards responsivos com ilustrações SVG vetoriais embutidas, criadas para representar cada projeto sem depender de imagens externas ou de conexão de rede.
- A visão executiva passou a exibir um mapa visual com cards. Foram incluídos seis projetos demonstrativos: HUMANOVA, AIO Prop Intelligence, AIO Digital Office/Comando, Segundo Cérebro, AIO Prop Trade e IO Coach Intelligent.
- Cada card apresenta ID, estado demonstrativo, fonte referenciada, limite de evidência e próxima ação. As ilustrações são arte de interface, não logos oficiais nem evidência de implementação.
- Validação estática após a alteração: JavaScript passou em `node --check`; parser HTML passou; nenhum ID HTML duplicado encontrado. A contagem de seis projetos foi conferida no código.
- Teste funcional em navegador continua inconclusivo por limitação do ambiente. A Fase 1 permanece aberta; filtros, responsividade visual real, acessibilidade e exportação precisam de validação funcional.
- Arquivo atualizado: `comando_prototipo_fase1.html`, entregue nesta conversa. Nenhuma integração, implantação ou alteração externa foi realizada.

## 14. Atualização de estado e auditoria — 2026-10-29

- A especificação existente foi relida no Notion; não criar uma segunda CC-SPEC-001. Esta página permanece um rascunho vivo e deve ser atualizada incrementalmente.
- Nome do componente: **AIO Hub — aprovado**. “Comando” pode permanecer em registros históricos como rótulo funcional anterior; não tratar a diferença de rótulos como uma nova decisão sem aprovação.
- O protótipo estático local `comando_prototipo_fase1.html` tem registros de validação estática (JavaScript, parsing HTML e IDs duplicados). O teste em navegador foi inconclusivo e os critérios de aceite completos continuam pendentes. A Fase 1 **não está concluída**.
- Auditoria adicional encontrou o workbook canônico Prop Intelligence (4.430.891 bytes) e uma cópia em revisão de proveniência (4.342.289 bytes), mas a extração falhou por limite de transferência. Comparação de conteúdo pendente; não promover nem modificar nenhum dos arquivos.
- O HTML de staging do Jarvis S1 (9.781.991 bytes) continua localizado e não inspecionado integralmente. O Control Plane S1 foi lido e documenta 30/30 gates funcionais no ambiente de staging, sem comprovar operação atual em produção ou validar o AIO Hub.
- A divergência de inventário 443 × 435, o organograma canônico e a documentação independente do Orquestrador permanecem pendentes de reconciliação/readback.
- Estado: especificação existente e atualizada; protótipo estático registrado, com validação de aceite pendente; integrações, deploy e produção não verificados.

### Próximas ações

1. Completar auditoria sem alterar os originais.
2. Validar o protótipo Fase 1 contra todos os critérios de aceite e registrar resultados reproduzíveis.
3. Reconciliar fontes e nomenclatura, mantendo AIO Hub como nome aprovado.
4. Não iniciar Fases 2–4, integração ou deploy sem autorização separada e evidências de dependências/permite.

## 15. Continuidade da auditoria — rastreabilidade do arquivo do protótipo — 2026-10-29

- Foi feita nova busca no Dropbox e na Biblioteca de arquivos do ChatGPT pelo nome exato `comando_prototipo_fase1.html` e por termos relacionados ao protótipo do AIO Hub.
- O nome exato do arquivo não foi localizado nesses repositórios na busca atual. O histórico desta especificação registra que o protótipo foi gerado e entregue localmente em conversa anterior, mas esse registro textual, isoladamente, não comprova que o arquivo ainda esteja acessível para nova inspeção.
- Consequência: a validação de navegador, acessibilidade, comportamento interativo e critérios de aceite não pode ser retomada com segurança sem recuperar o arquivo exato ou receber o artefato correspondente. Não recriar por cima nem tratar outro HTML do AIO Prop Intelligence como se fosse o protótipo do AIO Hub.
- Arquivos de outros protótipos AIO localizados na Biblioteca foram identificados como artefatos de projetos distintos; não serão reutilizados como substitutos sem decisão explícita e análise de dependências.
- Estado da Fase 1: protótipo registrado historicamente, arquivo executável não localizado nesta busca, validação funcional pendente.
- Próxima ação: recuperar o anexo/artefato exato `comando_prototipo_fase1.html` da conversa em que foi entregue ou localizar sua cópia canônica; após recuperação, conferir hash/tamanho, executar testes estáticos e funcionais e registrar readback.

## 16. Tentativa de recuperação do artefato original — 2026-10-29

- A busca de contexto histórico recuperou a referência de que o arquivo foi criado na conversa anterior em `sandbox:/mnt/data/comando_prototipo_fase1.html`, com registro de criação às 18:39 UTC e atualização às 18:45/18:59 UTC.
- O caminho histórico não está acessível no ambiente de trabalho desta sessão: a verificação do caminho local exato retornou arquivo inexistente, e o diretório de trabalho atual não contém artefatos recuperáveis.
- A tentativa de ler abas do navegador conectado também não pôde prosseguir porque não há contexto de navegador de origem disponível. Buscas anteriores no Dropbox e na Biblioteca de arquivos não encontraram o arquivo.
- Resultado: recuperação tentada, mas não concluída. A referência histórica não equivale a uma cópia física recuperada; não reutilizar o link sandbox antigo como se estivesse funcional.
- Integridade e conteúdo do arquivo não puderam ser verificados nesta sessão. Nenhum protótipo alternativo foi promovido e nenhum original foi sobrescrito.
- Próximo passo necessário: reabrir a conversa original e baixar/anexar o artefato disponível nela, ou enviar uma cópia arquivada. Após isso, registrar tamanho/hash e retomar os testes de Fase 1.

## 9. Expansão aprovada do escopo — AIO Hub — 2026-10-29

**Decisão do CEO:** aprovadas as sete frentes funcionais abaixo para evolução do AIO Hub dentro do AIO Digital Office. Esta aprovação autoriza especificação e construção dentro do escopo documentado; não autoriza automaticamente gastos, deploy, ações externas, mudanças de permissões ou integrações técnicas sem acesso e testes comprovados.

### Frentes aprovadas

1. **Painel executivo:** visão de portfólio, estado comprovado, prioridades, bloqueios, aprovações pendentes e próximas ações.
2. **Inventário central de projetos e tarefas:** relacionar projetos e tarefas às fontes oficiais existentes, evitando criar registros globais concorrentes.
3. **Central de agentes de IA:** funções, responsáveis, missões, dependências, permissões, estado e evidências de execução.
4. **Central de decisões e aprovações:** IDs, decisão solicitada, risco, aprovador, limites, estado e readback.
5. **Central de evidências e auditoria:** proveniência, versões, logs, testes, falhas, data de leitura e evidência de destino.
6. **Comandos em linguagem natural:** interpretar solicitações como consultas ou propostas de ação; antes de efeitos externos, mostrar plano, permissões exigidas e pedir aprovação específica quando necessária.
7. **Integração conceitual e futura com IO Coach Intelligent:** registrar custo, manutenção, desempenho e valor gerado pelos agentes. A integração técnica continua NÃO VERIFICADA até localizar a fonte técnica, confirmar acesso e realizar testes de leitura e readback.

### Ordem de implementação

- **P0 — Auditoria e recuperação:** localizar fontes canônicas e o protótipo original; preservar todos os históricos. Se o original continuar indisponível, qualquer reconstrução deve ser identificada como nova versão, nunca como recuperação do original.
- **P1 — Especificação e modelo de dados:** definir entidades Projeto, Tarefa, Agente, Decisão, Aprovação, Evidência, Integração e Evento; apontar cada registro à fonte oficial.
- **P2 — Protótipo executivo local:** construir os sete módulos com dados de demonstração explicitamente rotulados, sem fingir conexões ou status reais.
- **P3 — Testes:** navegação, estados, contexto ausente, permissão ausente, falha de fonte, prevenção de duplicações, exportação e evidência de conclusão.
- **P4 — Conectores:** só depois da auditoria e com autorização, acesso confirmado, teste de leitura/escrita e readback. IO Coach Intelligent é integração prioritária a investigar, não uma integração já ativa.

### Critérios de aceite

- Todos os sete módulos estão acessíveis e têm propósito claro.
- Dados de demonstração são distinguíveis de dados reais.
- Cada projeto mantém link/referência para sua fonte oficial.
- Os estados APROVADO, IMPLEMENTADO, TESTADO e VERIFICADO são separados.
- Falhas de fonte ou permissões ausentes nunca aparecem como sucesso.
- Ações externas ficam bloqueadas por padrão até satisfazer o portão de autorização.
- A integração com IO Coach Intelligent só recebe status conectado após evidência técnica e readback.

### Estado após esta decisão

- Escopo das sete frentes: **APROVADO**.
- Atualização desta especificação: **REGISTRADA**.
- Implementação de software: **PENDENTE DE CONSTRUÇÃO/VERIFICAÇÃO**.
- Integração técnica com IO Coach Intelligent: **NÃO VERIFICADA**.
- Recuperação do protótipo histórico `comando_prototipo_fase1.html`: **PENDENTE**.

## 17. Diretriz aprovada — ecossistema único e autonomia progressiva dos produtos — 2026-10-29

**Decisão do CEO: APROVADA.** O AIO Digital Office é a plataforma principal do ecossistema; o AIO Hub é a entrada única e central de navegação/comando. O objetivo é evitar a fragmentação em múltiplas aplicações e abas, mantendo cada projeto com identidade, propósito, finalidade, arquitetura, dados, processos e requisitos de infraestrutura próprios.

### Princípios obrigatórios

- **Uma experiência central:** o usuário deve conseguir navegar pelos projetos e ferramentas a partir de uma aplicação central, com navegação consistente, busca global e acesso contextual, evitando exigir várias abas ou painéis independentes.
- **Identidade por projeto:** a centralização da experiência não funde os projetos nem elimina suas fontes oficiais, limites, dados, regras de negócio ou necessidades técnicas específicas.
- **Capacidades compartilhadas:** governança, aprovações, auditoria/evidências, catálogo de agentes, acompanhamento de custos e conhecimento podem ser serviços transversais, com permissões e visibilidade apropriadas.
- **Fonte oficial preservada:** não criar bases concorrentes ou copiar documentos sem rastreabilidade; cada módulo deve apontar à fonte canônica e registrar a origem e a data de leitura quando aplicável.
- **Autonomia progressiva:** projetos e produtos permanecem dentro do AIO Digital Office enquanto estiverem em desenvolvimento, validação ou maturação. Não criar infraestrutura independente por conveniência ou apenas para separar visualmente um módulo.
- **Separação por maturidade:** uma estrutura independente só pode ser proposta quando houver justificativa operacional/comercial, identidade e propósito definidos, arquitetura e dependências mapeadas, segurança e permissões adequadas, custos e operação compreendidos, critérios de prontidão satisfeitos e plano de transição aprovado pelo CEO.
- **Independência sem perda de continuidade:** qualquer separação futura exige plano explícito de migração, propriedade e acesso aos dados, preservação do histórico, compatibilidade das integrações, reversão/contingência e readback de validação. A independência não deve quebrar o acesso central quando for útil mantê-lo como ponto de entrada.
- **Governança de execução:** aprovação desta diretriz autoriza seu registro e uso no planejamento/arquitetura; não equivale a autorização automática para gastos, deploy, contratação, exposição externa, alteração de permissões, migração ou integração em produção.

### Modelo de ciclo de vida

1. **Projeto no ecossistema:** usa a plataforma central e os serviços compartilhados, mantendo identidade e configuração próprias.
2. **Produto em maturação:** continua no ecossistema enquanto se validam utilidade, arquitetura, custos, operação, segurança, suporte e dependências.
3. **Candidato à independência:** passa por avaliação formal de prontidão e análise de benefícios, custos, riscos e dependências; ainda não é separado.
4. **Produto independente:** somente após decisão explícita do CEO e plano de transição aprovado, executado e verificado.

### Critérios mínimos para considerar independência

- finalidade, público e modelo operacional próprios claramente definidos;
- valor e necessidade de operação independente demonstrados;
- arquitetura, propriedade de dados, dependências e contratos de integração documentados;
- custos recorrentes, manutenção, suporte, segurança, continuidade e responsáveis definidos;
- plano de migração, preservação do histórico, rollback e verificação aprovado;
- decisão do CEO registrada com escopo, limites e evidências.

### Consequências para a implementação do AIO Hub

- Priorizar o núcleo unificado e a navegação central antes de multiplicar módulos ou aplicações.
- Projetar módulos com limites claros e interfaces de integração, para permitir evolução sem impor separação prematura.
- Tratar cada integração como não verificada até confirmar acesso, executar teste adequado e registrar readback.
- Mostrar claramente o que está aprovado, implementado, testado e verificado.
- Não declarar esta diretriz como implementação do software; o estado do produto e do protótipo continua regido pelas seções de execução e validação anteriores.

**Estado do registro:** decisão de arquitetura aprovada e registrada nesta especificação; implementação, integração e maturidade de cada produto continuam sujeitas a verificação própria.

## 18. Evolução candidata AIO Hub v0.5 — 2026-10-29

A auditoria da v0.4 e a construção da candidata v0.5 foram registradas na página [AIO Hub — Auditoria Inicial v0.1](https://app.notion.com/p/408fd84ad7778106bee2fae6005da2e2).

- v0.4: verificações estáticas confirmadas; teste funcional em navegador permanece inconclusivo por timeout.
- v0.5: artefato HTML local criado, preservando as versões anteriores. Inclui contrato proposto do Orquestrador, modelo lógico de registros e plano de testes/aceite.
- As especificações técnicas são propostas, não aprovadas para implementação.
- Testes funcionais, acessibilidade e responsividade permanecem pendentes.
- Nenhum deploy, integração, migração, gasto, publicação externa ou alteração de permissão foi executado.

A criação do artefato candidato não promove a versão nem autoriza fases posteriores. A promoção exige aprovação específica e critérios de aceite satisfeitos com evidência e readback.

## 19. Aprovação da candidata AIO Hub v0.5 e especificações arquiteturais — 2026-10-29

O CEO aprovou a v0.5 como base candidata de evolução e aprovou os contratos do Orquestrador, IO Coach Intelligent e modelo lógico compartilhado como especificações arquiteturais de referência.

A aprovação não promove a v0.5 para produção nem autoriza deploy, integração, migração, gastos, publicação externa ou alteração de permissões. A promoção depende de testes funcionais em navegador, acessibilidade, responsividade, evidências e critérios de aceite satisfeitos.

## 20. Atualização de estado após aprovação — 2026-10-29

Esta seção prevalece sobre a classificação inicial da seção 18: as especificações do Orquestrador, IO Coach Intelligent e modelo lógico foram aprovadas pelo CEO como referências arquiteturais. Permanecem não implementadas em runtime; a v0.5 permanece candidata até a validação funcional, acessibilidade e responsividade.

## 21. Início da Fase 3 — fluxo de aprovação local e controlado — 2026-10-29

**Interpretação da fase:** conforme o plano da seção 8, a Fase 3 trata do fluxo de aprovação: registrar solicitações e decisões, mantendo efeitos externos bloqueados por padrão. A execução desta etapa foi limitada a um protótipo local demonstrativo, sem leitura conectada, backend, persistência ou ação externa.

**Artefato criado:** AIO Hub v0.6.0, derivado da v0.5.1 sem sobrescrever versões anteriores.

**Capacidades demonstrativas adicionadas ao módulo Decisões e aprovações:**

- Criar solicitação com título, solicitante, risco, impacto financeiro e escopo/limites.
- Gerar identificador local sequencial APR-LOCAL-NNN.
- Exibir fila da sessão com estado PENDENTE.
- Registrar decisão local de aprovação ou rejeição e timestamp da sessão.
- Escapar conteúdo inserido pelo usuário antes de renderizar a fila.
- Exibir aviso explícito de que a decisão local não autoriza nem executa a ação externa.

**Limites:** registros existem somente em memória durante a sessão e desaparecem ao recarregar/fechar a página. Não há autenticação, identidade de aprovador verificada, trilha persistente, assinatura, notificações, escrita no Notion, conexão com fontes operacionais ou execução da ação aprovada. Não usar como sistema real de aprovação.

**Verificações realizadas:**

- Arquivo: /mnt/data/aio\_digital\_office\_aio\_hub\_v0\_6\_0.html; 46.667 bytes.
- SHA-256: c42f20e88f64ffb3817f7de86b0ab54e37bf631449b558c8ddab05ea9b39b483.
- JavaScript: node --check aprovado.
- HTML: 27 IDs únicos; 14 módulos; 14 destinos de navegação válidos; 21 botões.
- Campos do fluxo: seis controles com labels associados.
- Teste automatizado simulado: criar solicitação, verificar estado pendente, registrar aprovação local e confirmar aviso de não execução — aprovado.

**Dependências e pendências:** a validação visual em navegador, responsividade e acessibilidade assistiva da Fase 2 permanece pendente. A Fase 3 não depende de declarar a Fase 2 concluída para construir este protótipo local, mas o aceite integrado do AIO Hub continua bloqueado até fechar os testes pendentes. Para uso operacional real, serão necessários autenticação/autorizador, persistência, trilha append-only, fonte oficial, permissões, segurança, testes de abuso/falha e readback; isso não está incluído nem autorizado nesta entrega.

**Estado:** fluxo de aprovação **IMPLEMENTADO localmente como demonstração**; sintaxe, estrutura e cenário simulado **TESTADOS**; arquivo e hash **VERIFICADOS**; comportamento visual em navegador **PENDENTE**; operação real **NÃO IMPLEMENTADA**. Nenhum efeito externo ocorreu.

## 22. Fase 3.1 — especificação do motor de aprovação — 2026-10-29

**Decisão do CEO:** aprovada a elaboração da especificação técnica do motor de aprovação. O escopo desta etapa é documental e de protótipo local; não representa implementação operacional.

**Artefatos criados:**

- AIO Hub v0.7.0, derivado da v0.6.1 sem sobrescrever versões anteriores.
- Especificação independente: `aio_hub_fase_3_1_especificacao_motor_aprovacao_v1_0.md`.

**Requisitos definidos:**

- Máquina de estados: RASCUNHO, SUBMETIDA, EM\_TRIAGEM, PENDENTE\_APROVACAO, APROVADA\_COM\_ESCOPO, REJEITADA, EXPIRADA, REVOGADA, EXECUÇÃO\_AUTORIZADA, EXECUTADA/FALHA/PARCIAL e ENCERRADA.
- Identidade autenticada e autorização por papéis/atributos (RBAC/ABAC), menor privilégio e segregação de funções.
- Aprovação vinculada à versão/hash do conteúdo, ação, objeto, escopo, limites e validade; alteração material invalida a aprovação anterior.
- Gate de execução independente, com revalidação de identidade, papel, escopo, orçamento, validade, dependências, política, revogação e idempotência.
- Auditoria append-only, eventos compensatórios para correções, proteção contra adulteração e readback independente.
- Regras explícitas de expiração, revogação, rejeição terminal e reabertura por nova versão.
- Testes para identidade/permissão inválida, autoaprovação, alteração após aprovação, expiração, revogação, duplicação/concorrência, falha de persistência/log/readback e resultados parciais.

**Limites:** esta aprovação autoriza especificação e incorporação documental/local. Não autoriza autenticação real, backend, banco persistente, assinatura, notificações, conectores, migração, gastos, deploy, publicação ou execução externa. A fonte persistente oficial, arquitetura de identidade, modelo de ameaças, retenção, backup, orçamento e plano de incidentes deverão ser aprovados antes de implementação real.

**Estado:** especificação **APROVADA**; artefatos locais **CRIADOS**; verificações estáticas **TESTADAS**; integração/autenticação/persistência/execução real **NÃO IMPLEMENTADAS**. O teste visual em navegador e os testes assistivos/responsivos continuam pendentes. O aceite integrado do AIO Hub permanece condicionado à conclusão dessas verificações.

## 23. Navegação lateral recolhível — AIO Hub v0.7.1 — 2026-10-29

Aprovada e aplicada a evolução visual da navegação para o padrão de barra lateral recolhível inspirado na experiência do ChatGPT.

Comportamento implementado no protótipo local:

- Desktop: barra lateral aberta por padrão, com controle para recolher/expandir; no modo recolhido, mantém os ícones e libera largura para o conteúdo.
- Preferência de recolhimento preservada localmente no navegador quando o armazenamento estiver disponível.
- Mobile: navegação abre como painel lateral sobreposto, com fundo de proteção; fecha ao selecionar um módulo ou pressionar Escape.
- Controle com nome acessível, aria-expanded e aria-controls; foco visível mantido.
- Os 14 destinos de navegação e os módulos existentes foram preservados.

Artefato: `/mnt/data/aio_digital_office_aio_hub_v0_7_1.html`. Tamanho 56.497 bytes; SHA-256 `497b94c72600fdb9654b83a0251408cac086cb95c75a60972ffa938f543b0618`. Derivado da v0.7.0; versões anteriores preservadas.

Verificações: 14 botões de navegação e 14 rótulos identificados; controle lateral e alvo ARIA únicos; script JavaScript aprovado por `node --check`. Teste visual/interativo real, tamanhos de tela, teclado e leitor de tela ainda não concluídos. Nenhuma implantação, integração ou alteração externa ocorreu.

## 24. Ajuste estrutural do controle da barra lateral — AIO Hub v0.7.2 — 2026-10-29

Correção da revisão v0.7.1 após feedback: o controle desktop de recolher/expandir estava no cabeçalho superior, junto à marca do AIO Hub, e não dentro da barra lateral como no padrão de referência do ChatGPT.

Na v0.7.2, o controle desktop foi movido para uma faixa própria no topo da navegação lateral, separado do nome/logo do projeto. A barra recolhida mantém o controle acessível e os ícones; o conteúdo principal usa a largura liberada. Para telas móveis, foi mantido um botão independente no cabeçalho para abrir o drawer, pois a navegação fica oculta até ser aberta.

Artefato: `/mnt/data/aio_digital_office_aio_hub_v0_7_2.html`; 57.213 bytes; SHA-256 `1b634841958d4026c223e5cf68c901183c12d620adbee08dc1653633a3c6fc42`. Derivado da v0.7.1, sem sobrescrever versões anteriores.

Verificações executadas: JavaScript passou em `node --check`; controle desktop confirmado dentro do elemento nav; botão móvel separado presente; 14 botões de navegação e 14 rótulos preservados; posicionamento antigo junto à marca removido. Teste visual em navegador real, interação visual, responsividade em dispositivos e acessibilidade assistiva continuam pendentes. Nenhum deploy, integração ou ação externa ocorreu.

Estado: revisão estrutural IMPLEMENTADA no arquivo local; sintaxe e estrutura TESTADAS; tamanho/hash VERIFICADOS; correspondência visual exata ao ChatGPT ainda NÃO VERIFICADA em navegador.

## 25. Remoção do botão duplicado junto à marca — AIO Hub v0.7.3 — 2026-10-29

Feedback do CEO: após mover o controle principal para dentro da barra lateral, o ícone de três barras ao lado da marca AIO ficou redundante e deveria ser removido.

Na v0.7.3, o botão móvel junto à marca foi removido. Há um único controle de recolher/expandir, localizado no topo interno da própria navegação lateral. Em telas estreitas, a navegação permanece no fluxo da página; o mesmo controle recolhe/expande a lista, sem botão duplicado no cabeçalho nem drawer acionado por ícone ao lado do AIO.

Artefato: `/mnt/data/aio_digital_office_aio_hub_v0_7_3.html`; 55.792 bytes; SHA-256 `9cd23730fe85030e9fb9f77246f0de4c572354111bac918cb9099623b7b1be32`. Derivado da v0.7.2, sem sobrescrever versões anteriores.

Verificações: `node --check` aprovado; botão `mobileMenuToggle` removido; único `sidebarToggle` mantido dentro de `nav`; lógica de drawer removida; 14 botões e 14 rótulos de navegação preservados; versão do rodapé atualizada. Testes visuais reais em navegador, responsividade e acessibilidade assistiva permanecem pendentes. Sem deploy, integração ou ação externa.

Estado: remoção IMPLEMENTADA localmente; sintaxe e estrutura TESTADAS; arquivo/tamanho/hash VERIFICADOS; visual em navegador NÃO VERIFICADO.

## 26. Aplicação institucional — Filosofia de Construção de Ativos — 2026-10-29

A governança institucional incorpora cinco princípios de condução do portfólio: construir ativos, não apenas projetos; automação como multiplicador; independência progressiva; disciplina financeira; persistência com inteligência.

**Regras de gestão:**

1. Cada iniciativa deve declarar qual ativo pretende produzir, quem se beneficia, qual problema resolve e qual hipótese de valor será validada.
2. O plano deve distinguir entregáveis documentais, protótipos, produto utilizável, operação validada e ativo economicamente sustentável.
3. A automação deve ter escopo, permissões, limites, supervisão, logs, tratamento de falhas e alternativa manual/contingência proporcionais à criticidade.
4. A independência deve ser planejada desde o início, com mapa de dependências, portabilidade, titularidade de dados e IP, alternativas tecnológicas e plano de transição.
5. A disciplina financeira exige orçamento e limites aprovados antes de compromissos, registro de custos totais, receitas, margem, caixa, riscos e custo de oportunidade. Não se presume orçamento nem capital inicial.
6. Persistência é condicionada a evidências e revisão periódica: manter, corrigir, expandir, reestruturar, pausar ou encerrar são opções; capital já investido não justifica sozinho novos aportes.

**Decisões reservadas:** estratégia, mercados, orçamento, investimentos, reinvestimentos, contratações, contratos, estrutura societária, riscos elevados e compromissos externos permanecem sob autoridade do CEO/proprietário conforme a matriz de aprovação. A aprovação desta filosofia não delega essas competências.

**Estados de evidência:** aprovado conceitualmente; especificado; implementado; testado; verificado em operação. Não colapsar esses estados em um único rótulo de progresso.

## Governança global de execução em lotes — TURBO v1.0 — 2026-10-31

Este projeto está abrangido pelo **Padrão Global de Execução em Lotes — TURBO v1.0**, aprovado pelo CEO para todos os projetos atuais e futuros do ecossistema.

- `TURBO 3`: até 3 tarefas independentes por lote.
- `TURBO 5`: até 5 tarefas independentes por lote.
- `TURBO 10`: até 10 tarefas independentes por lote.

A execução deve recuperar primeiro o contexto e as decisões deste projeto, executar e verificar cada tarefa individualmente, registrar evidências/bloqueios e encerrar com relatório. O TURBO complementa o SDEP v1.0 e não substitui a governança, as permissões, os gates ou as aprovações específicas deste projeto.

**Fonte normativa e limites:** [AIO-GOV-PENDING-001 — Global Pending Approvals & Open Items Registry](https://app.notion.com/p/409fd84ad777810e8f38c97a43ebe4). Esta referência não declara implementação automática do TURBO nem sincronização com sistemas externos.

## Integração da Matriz de Autoridade — AIO-DO-GOV-INTEGRATION-001

Aplicar como regra institucional vinculante a referência aprovada GI-GOV-001 v1.0: **Gestão Inteligente administra. Controladoria IA controla. CEO aprova.** A Gestão Inteligente possui três frentes: Inteligência de Performance, Controladoria IA e Gestão de Infraestrutura. O Orquestrador Central coordena apenas execução autorizada; Jarvis presta assistência e encaminhamento, sem autoridade de aprovação.

A matriz de autoridade, as matérias reservadas ao CEO, o fluxo de solicitação → avaliação operacional → parecer financeiro quando aplicável → decisão do CEO quando reservada → execução autorizada → teste/readback, e as regras de menor privilégio, segregação, deny-by-default, expiração e revogação estão consolidados no [AIO-DO-GOV-INTEGRATION-001](https://app.notion.com/p/40afd84ad7778117a8dae74212086102).

**Limite de estado:** esta atualização integra documentação e especificação. Não ratifica a proposta de organograma, não atribui ocupantes, não concede permissões reais e não comprova Policy Engine/runtime. Limites financeiros, matriz individual de acesso/autonomia e testes técnicos permanecem pendentes. GI-GOV-001 v1.0 permanece preservado.

## Adendo — Consolidação do Comando e crosswalk da especificação — 2026-10-31

**Classificação:** adendo documental de trabalho. A nomenclatura corrente abaixo está aprovada por instrução executiva do CEO; o detalhamento funcional permanece documentado/em revisão. Este adendo não substitui nem apaga o conteúdo histórico da CC-SPEC-001.

### 1. Nome e fronteiras do produto

- **Nome atual aprovado da central executiva:** **Comando**, pertencente ao AIO Digital Office.
- **AIO Hub** passa a ser tratado somente como nome histórico presente em títulos, IDs, versões e artefatos antigos. Preservar esses registros literalmente; não renomear páginas, arquivos, IDs ou caminhos em massa.
- **Ecosystem Portal** é a camada de entrada/navegação unificada aprovada conceitualmente; não é sinônimo do Comando.
- O Comando corresponde à superfície executiva global do AIO Digital Office. A especificação já localizada **[CEO Global Dashboard — Detailed Functional Specification v0.1](https://app.notion.com/p/40afd84ad77781f69511c556749145cf)** deve ser reutilizada como especificação detalhada da tela executiva principal, não como um segundo produto ou painel concorrente. O título histórico dessa página permanece inalterado.
- O **Office Dashboard** é a visão operacional de um escritório selecionado e permanece distinto da visão global do Comando.
- A administração técnica da plataforma compartilhada, seu console técnico, Policy Engine, runtime e execução permanecem fora do domínio organizacional do Comando.
- O **AIO Prop Intelligence Admin Command Center v0.1** é um cockpit administrativo interno do produto AIO Prop Intelligence, com domínio, usuários, assinaturas, billing, research operations, evidence approval, publishing, incidentes, segurança e auditoria próprios. Deve permanecer separado; o Comando pode apresentar apenas estado executivo autorizado e deep links, sem absorver suas telas nem seus dados operacionais.

### 2. Telas e módulos reutilizados

A especificação CEO Global Dashboard v0.1 já contém onze módulos aprovados para detalhamento: Global Office Overview; Office Performance; Business & Project Portfolio; Global Finance; Workforce & Agents; Business Intelligence; Governance & Risk; CEO Approval Center; Intelligence & AI; Global Operational Health; Executive Overview/Main Screen. Multi-Office Management é capacidade central, não módulo opcional.

A hierarquia da tela principal já documentada é: cabeçalho executivo e escopo; faixa de KPIs; centro de prioridades do CEO; visão dos escritórios; portfólio de negócios/projetos; resumo financeiro; força de trabalho/agentes; inteligência e tendências; saúde operacional; inteligência e conhecimento. O drill-down deve seguir Global → Office → Directorate → Department → Project/registro autorizado.

Não criar painéis separados para Jarvis, IO Coach, Segundo Cérebro ou Orquestrador apenas para repetir a mesma informação. São capacidades distintas, acessadas contextualmente: Jarvis consulta/prepara/encaminha; IO Coach analisa custo, consumo, qualidade e valor; Segundo Cérebro indexa e referencia fontes; Orquestrador coordena tarefas e devolve estados/evidências.

### 3. Fontes de dados e ownership

- **Notion:** decisões, especificações, governança, registros de projeto/tarefa e evidências documentais, sempre com URL/ID e data de leitura.
- **Dropbox:** documentos e arquivos operacionais, Paper, caminhos, IDs, revisões e metadados. Uma leitura pelo conector não equivale a integração em runtime do Comando.
- **GitHub/Vercel:** fontes técnicas de código, PR, CI e deploy somente quando houver leitura direta, identificador, timestamp e readback; não inferir estado de produção a partir de um documento.
- **Sistemas próprios de cada projeto:** continuam como fontes oficiais de seus dados de domínio. No AIO Prop Intelligence, a Base Oficial e o Admin Command Center permanecem sob a governança do produto; o Comando recebe somente agregações autorizadas e referências.
- O mapeamento completo de cada KPI/registro para fonte, owner, método, frequência e permissão ainda é **PARCIAL**. Não existe autorização ou evidência de uma integração global conectada nesta especificação.

### 4. Permissões e autoridade

- O CEO mantém a autoridade humana final e as aprovações reservadas.
- Acesso global, por escritório, diretoria, departamento, projeto, finanças, dados sensíveis, risco, aprovação, exportação e administração deve ser explicitamente escopado.
- Leitura é o padrão inicial. A autorização deve ser aplicada no servidor em páginas, APIs, consultas, URLs diretas, exportações e integrações; ocultar botão não é controle de acesso.
- Trocar o escritório/filtro reduz ou altera o contexto, mas nunca amplia permissões. Acesso cruzado é negado por padrão.
- O Approval Center registra decisão, condições, limites, aprovador e evidência; não executa automaticamente efeitos externos. A aplicação técnica de políticas e a autorização de dispatch pertencem à fronteira técnica compartilhada.
- Jarvis, IO Coach, Segundo Cérebro e agentes não recebem autoridade de CEO nem podem aprovar a própria elevação de privilégio.

### 5. Estados e semântica

Manter dimensões separadas:

- **Estado documental/entrega:** APROVADO, DOCUMENTADO, LOCALIZADO, IMPLEMENTADO, TESTADO, VERIFICADO e BLOQUEADO. Um estado não implica o seguinte.
- **Projeto/tarefa:** Modelo criado, Preenchido, Em revisão, Aprovado, Em execução, Concluído, Bloqueado, Arquivado.
- **Evidência:** Não verificado, Parcial, Suficiente, Falhou, Desatualizado.
- **Integração:** Não conectada, Conectada, Degradada, Bloqueada, Erro ou Desconhecida; “Conectada/Verificada” só após chamada real, resultado e readback.
- **Dado/KPI:** observado, estimado, imputado ou previsto, sempre com período, unidade, confiança e frescor. Ausente, parcial, stale ou desconhecido nunca deve aparecer como zero ou sucesso.

### 6. Proveniência obrigatória

Cada valor, decisão, tarefa, alerta e evidência exibido deve conservar, quando aplicável: `source_system`, `source_record_id`, `source_url/path`, owner da fonte, versão/revisão/hash quando disponível, `observed_at`, `last_verified_at`, escopo de escritório/projeto, definição e versão do cálculo, período/unidade, frescor/confiança e referências de evidência/readback. Correções são novos eventos ou adendos; não sobrescrever silenciosamente histórico.

### 7. Dependências e lacunas

- [ARQ-001 — Arquitetura Consolidada do AIO Digital Office — v1.0](https://app.notion.com/p/408fd84ad77781cf8a33ed861dddfe98): contrato funcional do Orquestrador nas seções 13.1/14/15 está **APROVADO como especificação arquitetural**, mas não implementado/testado em runtime.
- [AIO-OPS-CONTRACT-001 — Contratos Operacionais Integrados v0.1 (Rascunho)](https://app.notion.com/p/409fd84ad77781e5b4abfe6b7f30e936) e [AIO-TECH-CONTRACT-001 — Contratos Compartilhados e Especificações Técnicas v0.1](https://app.notion.com/p/409fd84ad777816485acee1ec08489b2): rascunhos de contratos operacionais/técnicos; não equivalem a uma especificação independente aprovada do Orquestrador.
- [JARVIS-SPEC-001 — Jarvis Corporativo — Especificação Central v0.2](https://app.notion.com/p/408fd84ad77781e18f8acaa1d0713cb6), [AIO Second Brain — Master Blueprint v0.1](https://app.notion.com/p/408fd84ad77781ae982be6947e1d062b) e [AIO-AGENT-REGISTRY-001 — Inventário Documental Inicial de Agentes e Capacidades v0.1](https://app.notion.com/p/409fd84ad777814bb88bef6e9231ce3c): referências de responsabilidade, conhecimento e catálogo; não comprovam runtime ou permissões efetivas.
- [AIO Digital Office — Master Architecture & Product Specification v0.1 — Working Draft](https://app.notion.com/p/40afd84ad77781418a7fe5bffdb94217) e a especificação CEO Global Dashboard v0.1 são working drafts/detalhamento aprovado para especificar; revisões técnicas e de segurança/finanças/operação/QA permanecem necessárias conforme o gate aplicável. A autoridade interina de Engenharia/CTO permanece com o CEO, conforme o registro executivo de 31/10; não presumir um CTO separado já designado.
- O organograma literal canônico aprovado **não foi recuperado**. [AIO_HUB_AGENT_ORGANIZATION_v3.0](https://app.notion.com/p/409fd84ad77781939a3cc3bad4a4138d) é documentação organizacional, não prova do organograma original aprovado; [AIO-HUB-ORG-RECON-PROPOSAL-001 — Organograma Reconstituído (Proposta) v0.1](https://app.notion.com/p/40afd84ad7778143b131d8b58d10b7ee) é proposta explicitamente não ratificada.
- [AIO-DO-HUB-ADR-002 — Ecosystem Portal, Office and Hub Domain Separation v0.1 — Draft for Technical Review](https://app.notion.com/p/40afd84ad777813287e4e8ed08d46d90) permanece draft para revisão técnica. As fronteiras Portal/Office/plataforma técnica devem ser preservadas; nenhuma integração é presumida.

### 8. Critérios de aceitação do Comando

1. Os onze módulos e Multi-Office Management estão rastreados a requisitos, owner, fonte, permissão e evidência.
2. Comando/CEO Global Dashboard, Office Dashboard, portal de acesso, console técnico da plataforma e Admin Command Center do AIO Prop Intelligence permanecem superfícies distintas, com deep links e sem duplicação de domínio.
3. Todo KPI tem definição, fórmula, unidade, período, moeda/base de consolidação quando aplicável, owner, fonte, frescor e proveniência.
4. Filtros, escopo e exportações respeitam autorização no servidor, inclusive acesso por URL/API direta.
5. Aprovação humana é registrada com escopo/limites e não dispara efeito externo por si só.
6. Orquestrador permanece autoridade única de coordenação; Jarvis, IO Coach e Segundo Cérebro não o substituem.
7. Dados desconhecidos, stale, parciais, estimados e previstos são diferenciados; nenhuma amostra demonstrativa é apresentada como fato.
8. A trilha de auditoria permite reconstruir acesso, filtro, cálculo, decisão, ator, timestamp e evidência.
9. A experiência é responsiva, acessível por teclado/leitor de tela e legível sem depender apenas de cor.
10. Testes positivos, negativos, de permissão, isolamento entre escritórios, falha, stale, ausência de fonte, resultado parcial, exportação e readback passam com evidência reproduzível.
11. Nenhuma integração, escrita, migração, deploy ou ativação de produção é declarada sem gate, teste e readback próprios.

### 9. Estado deste adendo

- **APROVADO:** nome corrente “Comando” e direção conceitual da superfície executiva, conforme instrução do CEO de 31/10/2026; escopo do CEO Global Dashboard aprovado para especificação.
- **DOCUMENTADO/LOCALIZADO:** CC-SPEC-001, ARQ-001, CEO Global Dashboard v0.1, Office Master v0.1 e referências relacionadas.
- **IMPLEMENTADO:** não declarado para a aplicação Comando.
- **TESTADO:** não declarado nesta execução para o Comando em navegador/runtime.
- **VERIFICADO:** leitura de retorno documental e de fontes Notion/Dropbox; não é verificação de aplicação integrada.
- Este adendo não promove automaticamente os drafts a especificação técnica ratificada e não autoriza integrações, deploy ou produção. Ratificação normativa do detalhamento e os gates técnicos/segurança/financeiro/operação/QA continuam registrados como dependências.

## Correção documental append-only — REF-1 — 2026-11-06

A URL original permanece preservada no conteúdo e no histórico desta página:

- URL original: `https://app.notion.com/p/409fd84ad777810e8f38c97a43ebe4`
- Destino ratificado pelo CEO: [AIO-GOV-PENDING-001 — Global Pending Approvals & Open Items Registry v1.0](https://app.notion.com/p/409fd84ad777810e8f38c97c8a43ebe4)

Esta nota acrescenta o destino correto sem substituir, apagar ou normalizar a referência original. Ratificação explícita do CEO recebida em 2026-11-06. Estado: APPROVED; IMPLEMENTED (nota append-only); TESTED: não aplicável; VERIFIED: readback pós-escrita; SYNCED: não executado.

[
AIO Digital Office — Atlas Visual do Projeto — Escopo e Registro v1.0
](https://app.notion.com/p/413fd84ad77781e2bb52c18f03f24021)

---

## Snapshot integrity note

Content exported from the source page on 2026-12-06. Historical states are not promoted. This snapshot does not certify implementation, tests, verification, or complete synchronization.

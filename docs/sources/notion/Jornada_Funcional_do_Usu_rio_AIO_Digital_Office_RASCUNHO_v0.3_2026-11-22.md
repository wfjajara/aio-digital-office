# Jornada Funcional do Usuário — AIO Digital Office — RASCUNHO v0.3 — 2026-11-22

> **Estado:** DOCUMENTADO — rascunho v0.3. Caminho C removido por decisão do CEO em 2026-11-22. Não aprovado como baseline, não implementado, não testado.
**Base:** ARQ-001 (adendo de 2026-11-20) e AIO-DBE v0.3.0 (baseline documental aprovada em 2026-11-16). Em caso de divergência, a AIO-DBE prevalece para etapas e gates.
**Escopo:** documental. Não autoriza desenvolvimento, deploy, integrações, gastos ou publicação.

## 1. Objetivo

Descrever a jornada da pessoa, da entrada até a operação do negócio, com foco no que ela vê, decide e recebe em cada etapa.

## 2. Caminhos de entrada (decididos)

- **A. Oportunidade selecionada** (High-Fish, conforme AIO-DBE): oportunidade já identificada e selecionada pelo ecossistema.
- **B. Ideia própria:** a pessoa traz uma ideia ainda não estruturada. Inclui a estruturação inicial da ideia como primeiro passo do próprio caminho B.
O caminho "projeto previamente estruturado" foi removido, conforme a AIO-DBE v0.3.0 e a decisão do CEO de 2026-11-22.

Em ambos os caminhos, a entrada exige origem, autorização para análise e owner (G0). Ambiguidade material resulta em HOLD.

## 3. Etapas, alinhadas aos gates da AIO-DBE

1. **Descoberta (G0 — Intake e elegibilidade):** origem, escopo, categoria digital e evidências mínimas. Saída: brief de descoberta. *Perguntas de intenção a definir.*
1. **Mapeamento e diagnóstico (G1 — Discovery validado):** proposta de valor, cliente, oferta, jornada, processos, decisões, dados, riscos e lacunas. O owner reconhece a representação, sem que isso implique viabilidade.
1. **Estruturação do conhecimento (G2 — Knowledge baseline):** artefatos classificados, fontes, versões e critérios de qualidade. Skills aprovadas não concedem permissões.
1. **Desenho da força de trabalho (G3):** agentes e responsabilidades, limites, supervisão e riscos. Sem ativação automática.
1. **Autorização de execução (G4 — GO/NO-GO):** avaliação de risco, dados, modelos, fornecedores, continuidade, plano de parada e autorização explícita do CEO, por escopo, ambiente e período. Falha em controle crítico é NO-GO.
1. **Medição (G5):** evidências de execução, qualidade, incidentes e limitações. Ausência de incidente não prova eficácia.
1. **Melhoria (G6):** proposta versionada, avaliação de impacto e retorno aos gates necessários antes de qualquer mudança efetiva.
Em cada etapa: o que a pessoa vê, o que decide, o que recebe e qual evidência fica registrada.

## 4. Regras transversais (da AIO-DBE)

- Cada passagem entre etapas identifica artefato de origem, versão, owner, data, evidências, lacunas, riscos abertos e aceite do destinatário. Não há avanço implícito.
- Rejeição ou falta de dados devolve a etapa à origem ou mantém HOLD.
- Em incerteza material, falha de controle, evidência insuficiente ou conflito de autoridade: HOLD ou NO-GO.
- Saídas de IA e dados externos são tratados como não confiáveis até validação.
- Nenhuma decisão ou ação é automatizada só porque há métrica, agente ou workflow disponível.
## 5. Lacunas e dependências em aberto

- Perguntas da etapa de intenção ainda não definidas.
- Critérios objetivos de avaliação, a partir da seção de avaliação de risco da AIO-DBE.
- Relação com Jarvis, LCM e Second Brain: a confirmar por contrato, não presumida.
- Reavaliação do fluxo de criação de negócio sob esta jornada.
## 6. Critérios de aceite propostos

- Cada etapa tem entrada, gate, decisão humana, saída e evidência registrada.
- Nenhuma etapa avança sem decisão de quem tem autoridade.
- A pessoa entende em que etapa está e qual é o próximo passo.
- Retomada após interrupção reconstrói o estado sem perda.
## 7. Decisões pendentes do CEO

1. Estrutura de gates aprovada pelo CEO em 2026-11-22.
1. Ordem de prioridade das perguntas de intenção.
## 8. Limites

Aprovação documental não autoriza implementação, testes, integrações externas ou operação. Estados: IMPLEMENTADO — não; TESTADO — não; VERIFICADO — pendente de readback; SYNCED — não.

## Adendo de reconciliação funcional — G0–G6, jornada visível e perguntas de intenção — v0.1 CANDIDATE — 2026-11-22

**Natureza:** aprofundamento documental do RASCUNHO v0.3; não aprova nova baseline, não altera decisões de escopo e não autoriza implementação. AIO-DBE v0.3.0 é a baseline documental aprovada em ARQ-001. O mapa UAI-ARCH-001 é uma arquitetura transversal conceitual aprovada quanto à direção, mas não é dependência técnica ativa nem adiciona módulo ao AIO Digital Office.

### 1. Reconciliação de etapas e gates — não são a mesma coisa

A jornada aprovada no ARQ-001 contém sete etapas percebidas pelo usuário. Os gates G0–G6 da AIO-DBE são controles de decisão/autoridade. Não devem ser tratados como sete etapas equivalentes nem como uma sequência rígida de uma etapa por gate. Gates podem ocorrer em momentos diferentes e se repetir quando houver mudança de escopo, risco, dados, agentes, fornecedor ou operação.

**Regra:** os gates governam autorização e evidência; as etapas governam a experiência e a entrega de valor. Uma etapa pode permanecer em HOLD enquanto dados são completados. A aprovação de uma etapa não autoriza automaticamente a seguinte.

### 2. Perguntas de intenção — ordem e prioridade propostas

A recomendação é usar descoberta progressiva, uma pergunta principal por interação, reutilizando informações já fornecidas e evitando questionário extenso na primeira tela. A ordem abaixo é CANDIDATE e aguarda deliberação do CEO.

**Regras de adaptação:**

- Q01–Q05 e Q08 são mínimos para preparar G0; se faltarem owner, autorização, origem, elegibilidade ou evidência mínima, manter HOLD/CLARIFYING.
- Q06–Q11 são aprofundadas conforme a oportunidade; não precisam ser respondidas todas na primeira interação.
- Caminho A: recuperar contexto/evidências já disponíveis da oportunidade selecionada; confirmar intenção e atualização antes de repetir pesquisa.
- Caminho B: estruturar a ideia a partir da intenção; não exigir um plano de negócios prévio.
- Se houver documento fornecido, preservar sua origem e versão; recebimento/parsing não equivale a verificação independente.
- Não perguntar por credenciais, dados pessoais desnecessários ou segredos; dados reais e fontes externas seguem permissões e gates próprios.
### 3. Elegibilidade digital — perguntas mínimas de G0

Aplicar o checklist AIO-DBE v0.3.0, sem percentuais universais:

1. Qual produto/serviço/entrega é efetivamente oferecido?
1. O que o cliente contrata e recebe?
1. Onde ocorre o mecanismo central de criação e entrega de valor?
1. A dependência física é essencial ou acessória?
1. A unidade digital pode ser delimitada sem distorcer riscos/obrigações?
1. O canal digital é núcleo ou canal auxiliar?
1. Há logística, estoque, instalação ou prestação presencial relevante?
1. Quais evidências sustentam as respostas?
Saídas permitidas: DIGITAL-ELIGIBLE; DIGITAL-CORE-WITH-PHYSICAL-DEPENDENCY; HYBRID-HOLD; TRANSITION-HOLD; OUT-OF-SCOPE. Casos HOLD não avançam para estruturação operacional sem adjudicação competente.

### 4. Critérios de experiência e aceite por etapa

- O usuário consegue identificar caminho, etapa atual, o que falta e o próximo passo sem precisar entender os 14 módulos.
- A IA mostra o que sabe, o que presume, o que precisa perguntar e o que pesquisou; fontes e datas acompanham claims materiais.
- Cada gate tem autoridade, evidência mínima, resultado, motivo de HOLD/NO-GO e possibilidade de retomada.
- O usuário recebe um artefato útil ao final de cada etapa; o fluxo não termina em um dossiê estático.
- A retomada preserva contexto, decisões, versões, fontes, tarefas, lacunas e histórico sem duplicar registros.
- A decisão humana fica distinguida de recomendação, aprovação documental e autorização de execução.
### 5. Conflito de proveniência a reconciliar

O adendo CEO-approved de ARQ-001 em 2026-11-20 descreve três caminhos de entrada, incluindo projeto/plano previamente estruturado. O RASCUNHO v0.3 desta página registra que o CEO removeu o caminho C em 2026-11-22 e mantém apenas A/B. A busca no CEO Decision Pack não recuperou, nesta passagem, um registro independente dessa decisão de remoção. Por isso:

- manter v0.3 como a versão de trabalho mais recente e não reintroduzir caminho C;
- preservar o texto anterior de ARQ-001 sem sobrescrever;
- exigir referência/registro de decisão explícito antes de alterar a baseline de ARQ-001 ou declarar a divergência formalmente encerrada.
### 6. Relação com Universal AI Infrastructure

UAI-ARCH-001 v0.1 é uma direção arquitetural transversal aprovada conceitualmente para Produtos A/C e futuro B. Para a jornada do AIO Digital Office (Produto C), pode prover futuramente adaptadores/model routing, avaliação, observabilidade e custo, mas não é dependência ativa, não define fornecedor/gateway, não substitui AIO Hub nem cria módulo 15. Nenhum contrato, credencial, provedor, integração ou runtime foi selecionado/ativado.

### 7. Estado deste adendo

- DOCUMENTADO — proposta de alinhamento de jornada/gates e perguntas de intenção.
- APPROVED — não; o adendo e a ordem das perguntas ainda são candidatos.
- IMPLEMENTED — somente o registro documental append-only quando gravado.
- TESTED — não; nenhum teste funcional/UX/runtime.
- VERIFIED — readback textual após gravação; native verification Notion unverified.
- SYNCED — não.
## UAA Batch 015 — Consolidação da Jornada Funcional como baseline documental candidata — 2026-11-22

**Autoridade e escopo:** aprovação explícita do CEO nesta conversa para consolidar a jornada funcional como baseline documental CANDIDATA a continuar, após deliberação funcional sobre Q01 e Q11. A aprovação cobre consolidação e continuidade documental; não equivale à aprovação de implementação, testes, UX final ou operação.

### 1. Deliberação funcional sobre Q01 e Q11

- **Q01 — “O que você quer alcançar ou mudar?”** Mantida como primeira pergunta e ponto de entrada comum aos caminhos A/B. É aberta, orientada ao resultado e não presume solução. Deve ser reutilizada quando a intenção já estiver claramente registrada; nesse caso, confirmar apenas se houve mudança.
- **Q11 — “Qual é a próxima decisão que você precisa tomar: entender, comparar, validar, desenhar ou preparar execução?”** Mantida como pergunta de direcionamento ao final da descoberta progressiva, quando houver contexto suficiente para oferecer opções relevantes. Não é requisito mínimo de G0 e não concede autorização para execução. Se a necessidade imediata já estiver clara, pode ser inferida do pedido e confirmada sem repetir a pergunta.
- **Regra de experiência:** uma pergunta principal por interação; não exibir questionário completo; reutilizar fatos conhecidos; distinguir recomendação, decisão humana e autorização G4.
### 2. Baseline documental candidata consolidada

A candidata reúne, sem substituir fontes anteriores:

1. Dois caminhos de entrada A/B: oportunidade selecionada ou ideia própria.
1. Sete etapas percebidas pelo usuário, com mapeamento não rígido aos gates G0–G6.
1. Portão explícito de decisão humana entre Discovery e Business Design, distinto de G4.
1. Perguntas Q01–Q11 com prioridade P0/P1 e descoberta progressiva.
1. Checklist de elegibilidade digital e resultados permitidos conforme AIO-DBE v0.3.0.
1. Critérios de experiência, evidência, HOLD/NO-GO, retomada e preservação de contexto.
1. Limites de autoridade: aprovação de etapa não autoriza etapa seguinte; G4 exige autorização explícita por escopo, ambiente e período.
### 3. Prioridades mantidas como proposta candidata

- P0: Q01–Q06 e Q08, com Q01 como abertura. Para preparar G0, preservar os mínimos já definidos: caminho/origem, owner/autoridade, autorização de análise, elegibilidade e evidência mínima. Q06 e Q08 aprofundam problema/beneficiário e elegibilidade.
- P1: Q07 e Q09–Q11, aprofundadas conforme a necessidade. Q11 orienta a próxima entrega/decisão, sem substituir gate ou autorização.
- Q02–Q10 permanecem na ordem proposta do adendo anterior como CANDIDATE; esta atualização não registra aprovação individual do CEO para cada pergunta.
### 4. Proveniência e limites preservados

- A Jornada v0.3 e este adendo mantêm A/B como versão de trabalho atual; não reintroduzir caminho C sem nova decisão.
- A divergência documental com ARQ-001 (adendo de 2026-11-20 ainda apresenta três caminhos) permanece ABERTA quanto à proveniência da remoção do caminho C. ARQ-001 não foi alterado.
- AIO-DBE v0.3.0 continua a referência aprovada para etapas/gates; UAI-ARCH-001 permanece direção conceitual transversal, não dependência técnica ativa.
- Não houve implementação de interface/formulário, teste UX/funcional/runtime, pesquisa externa, coleta real de dados, integração, ativação de agente, gasto, publicação, piloto ou produção.
### 5. Estado e continuidade

- **APPROVED:** autorização do CEO para consolidar e continuar a documentação candidata, neste escopo.
- **DOCUMENTED / IMPLEMENTED:** consolidação registrada por adendo append-only nesta página.
- **APPROVED como baseline definitiva:** NÃO. A candidata ainda requer deliberações específicas futuras e reconciliação de proveniência do caminho C.
- **TESTED:** não realizado.
- **VERIFIED:** readback textual pós-gravação a confirmar; verificação nativa do Notion permanece não comprovada.
- **SYNCED:** não realizado.
- **Próxima ação:** continuar a revisão documental da candidata, resolver a proveniência do caminho C com fonte decisória identificável e preparar uma versão consolidada candidata, sem implementação.
- **Responsável:** agente documental; decisões reservadas permanecem com o CEO.
- **Prazo:** não definido.
- **Critério de conclusão:** etapas, gates, perguntas, elegibilidade, critérios de aceite, proveniência e limites coerentes entre a jornada e as fontes canônicas; readback dos registros atualizados.
## Jornada Funcional do Usuário — baseline documental consolidada v0.4 CANDIDATE — 2026-11-22

**Natureza e autoridade:** versão consolidada candidata, preparada sob autorização expressa do CEO para revisão e continuidade documental. Não substitui nem apaga o RASCUNHO v0.3 ou seus adendos; estes permanecem como histórico. AIO-DBE v0.3.0 continua sendo a referência aprovada para gates e critérios de governança. Esta versão não é baseline definitiva aprovada, não foi implementada nem testada.

### 1. Escopo e caminhos de entrada — proveniência reconciliada

A jornada mantém dois caminhos correntes:

- **A — Oportunidade selecionada:** a pessoa começa por oportunidade já identificada/selecionada pelo ecossistema.
- **B — Ideia própria:** a pessoa apresenta uma ideia ainda não estruturada; a estruturação inicial integra este caminho.
**Caminho C — projeto/plano previamente estruturado:** não integra o fluxo corrente A/B. A origem da decisão posterior foi recuperada no registro **AIO-DO-HUB — Change Register & Evidence Ledger 001**, seção “Disposições específicas aprovadas”, item “Jornada funcional”. Esse registro documenta aprovação do CEO para aprofundar A e B, mantendo a remoção de C conforme a Jornada v0.3 mais recente, e determina não reabrir C sem nova justificativa e decisão explícita. A disposição também aparece na seção “Ação imediata autorizada”, que aprova execução documental/manual e aprofundamento da jornada A/B.

**Tratamento da divergência com ARQ-001:** o adendo de 2026-11-20 em ARQ-001 continua preservado como registro histórico da orientação inicial, que listava três caminhos. A decisão posterior, registrada no Change Register em 2026-11-22, delimita o fluxo corrente a A/B. Portanto, não há necessidade de alterar ou sobrescrever o texto histórico de ARQ-001; a divergência de proveniência fica reconciliada por precedência temporal e referência explícita à deliberação posterior. C só poderá ser reaberto por nova justificativa e decisão explícita do CEO.

### 2. Princípio de experiência

A jornada deve começar pela intenção e pelo resultado desejado, não por uma solução, módulo ou formulário extenso. A pessoa deve compreender em cada momento:

- em que etapa está;
- o que já foi compreendido e com quais fontes;
- o que ainda é hipótese, lacuna ou risco;
- qual decisão está sendo solicitada;
- o que receberá como resultado e qual é o próximo passo.
Usar descoberta progressiva, uma pergunta principal por interação, reutilizando contexto conhecido e confirmando apenas mudanças relevantes. Não exigir respostas que já estejam documentadas.

### 3. Perguntas de intenção — conjunto candidato

**Q01 — abertura, deliberação funcional registrada:** “O que você quer alcançar ou mudar?” É a pergunta inicial comum a A/B, salvo quando a intenção já estiver clara no pedido/contexto; nesse caso, confirmar somente se houve alteração.

**Q02 — caminho:** “Você está começando por uma oportunidade selecionada ou por uma ideia própria?” Não perguntar novamente quando o caminho já estiver determinado.

**Q03 — estado atual:** “O que já existe hoje: apenas uma ideia, evidências, pesquisa, plano, produto ou negócio em operação?”

**Q04 — autoridade:** “Quem é o owner do projeto/negócio e quem pode tomar decisões por ele?”

**Q05 — permissão:** “Você autoriza a análise do material fornecido? Há fontes externas específicas que também autoriza consultar?” Separar autorização para analisar conteúdo recebido de autorização para pesquisa externa; não inferir acesso, contato ou integração.

**Q06 — cliente/problema:** “Quem é o cliente/beneficiário e qual problema ou necessidade precisa ser resolvido?”

**Q07 — solução/oferta:** “Que produto, serviço ou resultado poderia resolver esse problema?”

**Q08 — mercado e elegibilidade:** “Em que mercado/localidade isso atuaria e qual parte do valor é digital versus física/presencial?”

**Q09 — evidências:** “Que evidências, fontes, experiências ou sinais sustentam a ideia? O que ainda é hipótese?”

**Q10 — restrições:** “Quais restrições existem (tempo, orçamento, competências, tecnologia, legislação, dados ou capacidade)?”

**Q11 — direcionamento, deliberação funcional registrada:** “Qual é a próxima decisão que você precisa tomar: entender, comparar, validar, desenhar ou preparar execução?” Usar após contexto suficiente para apresentar opções relevantes; não é requisito mínimo de G0, não substitui decisão humana e não autoriza execução. Se a necessidade imediata já estiver clara, inferir provisoriamente e confirmar quando material.

**Estado de aprovação:** a deliberação funcional sobre Q01 e Q11 foi registrada pelo CEO na continuidade desta tarefa. A ordem completa Q01–Q11 e a classificação P0/P1 continuam candidatas; não inferir aprovação individual das perguntas Q02–Q10.

### 4. Prioridades candidatas e regras de G0

- **P0 candidata:** Q01–Q06 e Q08. Q01 abre a descoberta; Q02 identifica A/B; Q03 evita reinício desnecessário; Q04 identifica owner/autoridade; Q05 delimita permissão; Q06 e Q08 aprofundam problema/beneficiário e elegibilidade.
- **P1 candidata:** Q07 e Q09–Q11, aprofundadas conforme contexto. Q11 direciona a próxima entrega/decisão.
- Para preparar G0, manter os mínimos já definidos: origem/caminho, owner/autoridade, autorização de análise, elegibilidade e evidência mínima. Se faltar elemento material, permanecer HOLD/CLARIFYING.
- Uma pergunta por interação; perguntas podem ser omitidas quando a informação confiável já estiver disponível; registrar origem e data.
### 5. Etapas percebidas pelo usuário e gates — relação não rígida

1. **Business Create — Entrada:** caminho A/B, intenção, origem, escopo e elegibilidade. G0. Saída: brief de descoberta e lacunas.
1. **Opportunity Intelligence:** perguntas adaptativas, análise autorizada, comparação, evidências, hipóteses, riscos e alternativas. G1 e G2. Saída: diagnóstico e knowledge baseline.
1. **Decisão humana sobre oportunidade:** opções, recomendação, riscos e decisão PROCEED / HOLD / REVISE / STOP. Portão humano entre Discovery e Business Design; não equivale a G4.
1. **Business Design:** modelo, proposta de valor, cliente, oferta, mercado, hipóteses financeiras, tecnologia e modelo operacional. G2 atualizado; G3 quando houver agentes/modelos/ferramentas. Saída: Business Design Pack.
1. **Product Development & Launch Preparation:** produto, marca, processos, qualidade, prontidão e plano de lançamento. G3/G4. Nenhuma execução consequencial sem GO/NO-GO explícito e autorização específica.
1. **Business Operations:** operação somente após autorização e prontidão; métricas, qualidade, custos, incidentes e escalonamento. G5; G4 reaplicável a ações de risco.
1. **Portfolio & Expansion:** desempenho, melhoria, replicação e expansão. G6; mudanças materiais retornam aos gates aplicáveis.
As etapas governam a experiência/entrega; os gates governam evidência, autoridade e autorização. Não existe equivalência rígida etapa↔gate. Gates podem se repetir. Aprovação de uma etapa não autoriza a seguinte.

### 6. Elegibilidade digital

Aplicar o checklist AIO-DBE v0.3.0: oferta efetiva; o que cliente contrata/recebe; mecanismo central de criação/entrega de valor; dependência física essencial/acessória; unidade digital delimitável; canal digital núcleo/auxiliar; logística/estoque/instalação/presença; evidências. Saídas: DIGITAL-ELIGIBLE; DIGITAL-CORE-WITH-PHYSICAL-DEPENDENCY; HYBRID-HOLD; TRANSITION-HOLD; OUT-OF-SCOPE. HOLD exige adjudicação competente antes de estruturação operacional.

### 7. Regras de evidência, autoridade e continuidade

- Cada passagem registra artefato de origem/versão, owner, data, evidências, lacunas, riscos e aceite do destinatário.
- Distinguir fato, afirmação, estimativa, hipótese e desconhecido; claims materiais devem carregar fonte e data.
- Saídas de IA e dados externos não são confiáveis até validação adequada.
- Falta de dados, conflito de autoridade, evidência insuficiente ou falha de controle resulta em HOLD/NO-GO.
- Preservar fontes, versões, decisões, tarefas, lacunas e histórico; recebimento/parsing não equivale a verificação independente.
- Não pedir credenciais, segredos ou dados pessoais desnecessários.
- A relação com Jarvis, LCM e Second Brain depende de contratos e definições próprias; não presumir integração.
- UAI-ARCH-001 permanece direção arquitetural transversal conceitual, não dependência técnica ativa nem módulo adicional.
### 8. Critérios de aceite documental da jornada

- A pessoa identifica caminho, etapa atual, lacunas e próximo passo sem precisar conhecer os 14 módulos.
- A IA separa o que sabe, presume, pergunta e pesquisou.
- Cada gate identifica autoridade, evidência mínima, resultado e motivo de HOLD/NO-GO.
- Cada etapa entrega artefato útil, não apenas um dossiê estático.
- Retomada preserva contexto, decisões, versões, fontes e histórico sem duplicação.
- Decisão humana, aprovação documental e autorização de execução permanecem distintas.
### 9. Lacunas remanescentes e estado

- Ordem completa e prioridades Q01–Q11/P0–P1: CANDIDATE; não houve aprovação individual de Q02–Q10.
- Critérios objetivos detalhados de avaliação e templates de saída por etapa: aprofundamento documental pendente.
- Contratos/limites com Jarvis, LCM e Second Brain: pendentes, não presumidos.
- Critérios de aceite ainda precisam ser rastreados a evidências e entregáveis canônicos.
- **APPROVED:** continuidade e consolidação documental candidata; deliberação funcional Q01/Q11; caminho corrente A/B com C removido conforme registro CEO de 2026-11-22.
- **IMPLEMENTED:** adendo v0.4 candidato anexado append-only à página existente.
- **TESTED:** não realizado.
- **VERIFIED:** readback textual pós-gravação a confirmar; verificação nativa independente do Notion não demonstrada.
- **SYNCED:** não realizado.
- **Próxima ação:** revisar critérios objetivos e artefatos de saída por etapa; manter o trabalho documental, sem implementação.
- **Limites:** sem UX/software/forms, coleta real, pesquisa externa não autorizada, integração, agentes, gasto, publicação, piloto, deploy ou produção.
## UAA Batch 017 — Jornada Funcional v0.5 CANDIDATE — critérios por etapa e entregáveis — 2026-11-22

**Escopo:** continuidade documental autorizada pelo CEO. Aprofundar os critérios objetivos de avaliação e os artefatos de saída das sete etapas, usando a AIO-DBE v0.3.0 e preservando as decisões e versões anteriores. Esta é uma especificação documental candidata, não baseline definitiva.

### 1. Regra de leitura

As sete etapas descrevem a experiência e as entregas percebidas pelo usuário. G0–G6 são gates de controle, autoridade e evidência. Não existe correspondência rígida de uma etapa para um gate; gates podem se repetir quando escopo, risco, dados, workforce, fornecedor ou operação mudarem.

### 2. Critérios e entregáveis por etapa

### 3. Critérios transversais dos gates G0–G6

- **G0 — Intake e elegibilidade:** origem, autorização para análise, escopo, categoria digital, owner e evidências mínimas. Ambiguidade material = HOLD.
- **G1 — Discovery validado:** mapa de negócio, cliente, oferta, jornada, processos, decisões, dados, riscos, hipóteses e lacunas; owner reconhece a representação, sem que isso implique viabilidade.
- **G2 — Knowledge baseline:** artefatos classificados, fontes, versões, critérios de qualidade, owners e lacunas; Skill aprovada não concede grant.
- **G3 — Workforce design:** inventário de agentes/modelos, finalidade, limites, supervisão, dependências, riscos e grants pretendidos/propostos; sem ativação automática.
- **G4 — Operational authorization:** risco residual aceitável; autoridade comprovada; enforcement demonstrável; dados/modelos/fornecedores aprovados; continuidade, incidentes, observabilidade, plano de teste, stop/rollback e autorização explícita do CEO/owner. Falha em controle crítico = NO-GO.
- **G5 — Measurement & assurance:** evidências de execução autorizada, qualidade de dados, métricas, alertas, incidentes, desvios e limitações. Ausência de incidente não prova eficácia.
- **G6 — Improvement/change:** finding rastreável, proposta versionada, impacto, risco, compatibilidade, owner e decisão; retornar aos gates necessários antes de mudança efetiva.
### 4. Contrato mínimo de cada entregável

Cada artefato de saída deve conter, quando aplicável: ID/título e versão; etapa e gate; projeto/caso; objetivo e escopo; owner e autoridade decisória; fontes e datas; fatos, hipóteses e estimativas separados; critérios de aceite; riscos, lacunas e dependências; decisão/condição; evidência de conclusão; status APPROVED / IMPLEMENTED / TESTED / VERIFIED / SYNCED separados; próxima ação e histórico.

### 5. Regras de conclusão e limites

- Um entregável documental pode ser considerado preparado quando os campos aplicáveis estiverem preenchidos ou explicitamente marcados NÃO INFORMADO / A DEFINIR, as fontes estiverem vinculadas e o readback confirmar sua presença.
- A aprovação de um entregável não satisfaz automaticamente o gate seguinte.
- G4 não é satisfeito por um plano documental; exige evidência técnica e autorização específica.
- G5 não é satisfeito por métricas planejadas; exige evidências de execução autorizada.
- G6 pode produzir proposta e backlog, mas não autoriza a mudança.
- Nenhum formulário, UX, software, agente, teste runtime, integração, gasto, publicação, piloto, deploy ou operação foi criado ou executado por este lote.
### 6. Estado do lote

**APPROVED:** continuidade documental e aprofundamento por etapa, no escopo autorizado.
**IMPLEMENTED:** adendo v0.5 CANDIDATE anexado a esta página.
**TESTED:** não realizado; nenhum teste técnico/runtime.
**VERIFIED:** readback textual pós-gravação a confirmar.
**SYNCED:** não realizado.
**Baseline definitiva:** não aprovada; Q02–Q10 e prioridades completas permanecem candidatas.
**Próxima ação documental:** reconciliar este contrato de entregáveis com os documentos canônicos de requisitos/qualidade e produzir matriz de rastreabilidade etapa × gate × artefato × evidência, sem duplicar fontes.

## UAA Batch 018 — Matriz de rastreabilidade etapa × gate × artefato × evidência — v0.1 CANDIDATE — 2026-11-22

**Natureza:** matriz documental derivada da Jornada v0.5 CANDIDATE e da AIO-DBE v0.3.0. Não altera a autoridade dos gates nem declara qualquer gate satisfeito.

### Regras de integridade da matriz

1. Um artefato pode atender mais de uma etapa/gate, mas deve manter ID, versão, escopo e evidência próprios; não duplicar fonte canônica.
1. Gate é avaliado por critérios e evidência, não pela mera existência do artefato.
1. O estado “documentado” não equivale a aprovado, implementado, testado, verificado ou operacional.
1. Quando a evidência não estiver disponível, registrar NOT PROVIDED / NOT LOCATED / NOT VERIFIED conforme o caso, sem inferir inexistência.
1. A matriz é CANDIDATE e não altera a sequência Q01–Q11, as decisões de CEO ou os critérios superiores da AIO-DBE.
**Estado:** DOCUMENTED / CANDIDATE. Nenhum gate foi declarado aprovado ou satisfeito por este lote.

## UAA — Consolidação global de pendências documentais — Jornada Q02–Q10 — 2026-11-22

**Finalidade:** preparar, em um único pacote, a recomendação documental e a pauta decisória remanescente Q02–Q10, sem presumir aprovação da ordem completa ou das prioridades. Esta consolidação não reabre o caminho C.

### 1. Sequência funcional consolidada (proposta para decisão)

### 2. Decisões já registradas e pendentes

- Q01 como abertura e Q11 como orientação de saída: deliberação funcional registrada.
- Jornada Funcional: continuidade documental como baseline CANDIDATA; não aprovada como baseline definitiva.
- Caminhos A/B: fluxo corrente. Caminho C: removido por deliberação posterior recuperada no Change Register; ARQ-001 preservado historicamente, sem reescrita.
- Q02–Q10: conteúdo e ordem acima preparados como proposta documental; não há aprovação individual do CEO registrada para a sequência completa.
- Prioridades P0/P1: recomendação candidata; não declarar aprovação final.
- Pergunta por interação: uma pergunta principal de cada vez; saltar fatos já conhecidos e recuperar o contexto existente; permitir “não sei/a definir”; não transformar Q01–Q11 em formulário obrigatório.
### 3. Critérios de aplicação por gate

- G0: usar Q01–Q05 e Q08 como núcleo de intake; lacuna material de autorização, caminho, decisor ou elegibilidade resulta em HOLD/clarificação.
- G1: aprofundar Q06/Q07/Q09/Q10 e reconhecer fatos, hipóteses, fontes e incertezas; não exigir respostas desnecessárias antes da hora.
- Q11: formular depois de contexto suficiente para orientar decisão/entregável; não substituir autoridade decisória nem gate G4.
- Aprovação da ordem não autoriza UX, formulário, coleta real, pesquisa externa, agente, integração, gasto, piloto, publicação ou produção.
### 4. Pauta decisória residual única para o CEO

O único ponto decisório desta frente é: aprovar, devolver para ajuste ou manter como candidata a sequência Q02–Q10 e a proposta de prioridades P0/P1, com Q01/Q11 e A/B/C preservados conforme as decisões anteriores. Nenhuma pergunta precisa ser respondida individualmente nesta etapa documental.

**Estado R02:** pacote documental preparado; decisão CEO sobre sequência/prioridades Q02–Q10 AGUARDANDO. APPROVED — preparação documental dentro da continuidade já autorizada; IMPLEMENTED — adendo candidato; TESTED — não; VERIFIED — readback pendente; SYNCED — não.

**UAA RUN ÚNICO — readback pós-gravação — 2026-11-22:** fetch posterior localizou o adendo desta execução nesta página. VERIFIED — readback textual confirmado. TESTED — não; SYNCED — não.

## CEO — confirmação de separação decisória e continuidade UAA — 2026-11-22

**Deliberação recebida:** o CEO aprovou manter a definição Product A Platform MVP como referência documental aprovada com ressalvas e continuar a consolidação global UAA sem abrir novos lotes artificiais. A sequência/prioridades Q02–Q10 da Jornada permanece uma decisão independente, com pauta e registro próprios.

**Interpretação vinculante desta deliberação:**

- Product A Platform MVP: decisão CEO-DEC-PRODUCT-A-MVP-001 permanece APPROVED WITH RESERVATIONS. Proposta de valor, escopo funcional mínimo, exclusões e critérios qualitativos de evolução aprovados. Usuário inicial/ICP e métricas/limiares permanecem NÃO DEFINIDOS.
- Jornada Q02–Q10: a independência da decisão foi confirmada; isto NÃO aprova a sequência, a ordem nem as prioridades P0/P1. A proposta continua candidata e AGUARDANDO DELIBERAÇÃO ESPECÍFICA DO CEO no registro da Jornada.
- Q01 abertura, Q11 orientação de saída e caminhos A/B correntes permanecem conforme decisões anteriores; caminho C permanece removido, com ARQ-001 preservado historicamente.
- A continuidade UAA deve consumir a fila residual global já consolidada, não repetir tarefas concluídas, não criar lotes sucessivos e não transformar bloqueios de fonte/autoridade em novas tarefas de redação.
**Estado da consolidação:** as tarefas documentais executáveis identificadas no escopo e com fontes/autorização suficientes já foram processadas nos registros especializados. Não foi localizada nova tarefa documental executável que justifique reabrir R02/R03/R04 ou refazer Batch 025/026. A próxima movimentação depende de evento de desbloqueio: chegada de fonte primária, decisão CEO específica, mandato/aceite independente, ou gatilho de reabertura previamente definido.

**Fila residual única — exceções que permanecem:**

1. Fontes primárias: M05 export/payload/log row-level DPF de 2026-11-01; M11 binário original AIO Hub v0.7.7; M07 fonte inequívoca DM-01; M06 prompt original SEC-ENG; M03 fonte P08-CEO-03/NOA.
1. Cobertura: inventário integral de anexos, conversas, pastas e repositórios ainda PARTIAL; não declarar cobertura exaustiva.
1. Decisão CEO independente: sequência/prioridades Q02–Q10, conforme pacote candidato na Jornada.
1. Autoridade/aceite: CTO/Architecture e Security independente para ratificações BOC/IF/ACC; QA independente/X-06 para M11; oito papéis M09; System Owners, Records Custodians e titulares de SoR. Nenhuma nomeação, mandato ou aceite foi inferido.
1. Exceções condicionais/fechadas: AUD9-01/02 FECHADOS COM CONDIÇÃO; M04 concluído; MMI global NÃO PUBLICÁVEL até evidência/cobertura suficiente; M05/M11 bloqueados até fontes exatas. Não reabrir sem gatilho.
1. Fora do modo documental autorizado: runtime, implementação, integrações, grants, testes técnicos, QA ativo, deploy, produção, gastos e sincronização externa.
**Regra de execução:** manter uma única fila global; executar no mesmo ciclo tudo que se tornar documentalmente desbloqueado; produzir um único readback e um único relatório consolidado de exceções. Reabrir concluídos somente por nova fonte, decisão CEO, conflito material ou gatilho definido.

**Estados:** APPROVED — continuidade documental e separação da decisão Q02–Q10; IMPLEMENTED — atualização append-only dos registros canônicos; TESTED — não realizado; VERIFIED — readback textual após gravação; SYNCED — não declarado.

## CEO-DEC-JOURNEY-INTENT-ORDER-001 — Deliberação final — 2026-11-22

**Decisão do CEO:** APROVADA INTEGRALMENTE a sequência funcional Q01–Q11 e a classificação de prioridades P0/P1 propostas na pauta consolidada, com as ressalvas expressas abaixo.

### Sequência e prioridades aprovadas

### Ressalvas integrantes da aprovação

1. Descoberta progressiva: uma pergunta principal por interação; não apresentar Q01–Q11 como formulário obrigatório.
1. Reutilizar informações confiáveis já disponíveis; não perguntar novamente o que já está conhecido. Confirmar apenas mudanças materiais.
1. Aceitar respostas incompletas; registrar lacunas como NÃO INFORMADO / A DEFINIR, sem inferência.
1. Q05 mantém separadas a autorização para analisar materiais fornecidos e a autorização para consultar fontes externas.
1. A/B permanecem os caminhos correntes. O caminho C continua removido; não reintroduzir sem nova justificativa e decisão expressa do CEO.
1. Q11 orienta a próxima entrega/decisão; não substitui decisão humana, gate G4 ou autorização para execução.
1. A aprovação desta sequência/prioridades é documental/funcional. Não autoriza interface/formulário, coleta real, pesquisa externa, agentes, integrações, credenciais, gastos, piloto, publicação, deploy, produção ou operação.
### Efeito e limites

- A sequência Q01–Q11 e prioridades P0/P1 deixam de ser CANDIDATE e passam a APPROVED como baseline funcional-documental da Jornada.
- AIO-DBE v0.3.0 permanece a referência superior para etapas e gates; a aprovação não altera os gates nem declara qualquer gate satisfeito.
- A Jornada permanece documental; nenhum teste UX, funcional ou runtime foi realizado.
- Não altera decisões anteriores sobre Product A Platform MVP, segmento/ICP, métricas, arquitetura, SoR, ownership ou autoridade técnica.
**Estados:** APPROVED — sequência e prioridades aprovadas com ressalvas; IMPLEMENTED — registro documental append-only nesta página e nos registros executivos; TESTED — não realizado; VERIFIED — readback textual após gravação; SYNCED — não declarado.

## Correção de estado — decisão Q01–Q11 / P0–P1 — 2026-11-23

As seções anteriores que indicam Q02–Q10 e prioridades P0/P1 como AGUARDANDO DELIBERAÇÃO são registros históricos superados. A decisão posterior CEO-DEC-JOURNEY-INTENT-ORDER-001, registrada nesta página, aprovou integralmente a sequência Q01–Q11 e a classificação P0/P1 com ressalvas.

Estado vigente: baseline funcional-documental APPROVED. A decisão não satisfaz G0–G6, não aprova UX/formulário, coleta real, pesquisa externa, agentes, integrações, gastos, piloto, publicação, deploy ou produção. Jornada permanece documental e não testada.

## Deliberação do CEO — Jornada única de construção do negócio — 2026-11-26

**Decisão:** APROVADO pelo CEO nesta conversa. A experiência do AIO Digital Office deve ser organizada em uma jornada única e adaptável, com as etapas percebidas pelo cliente:

1. **Entrada:** o cliente apresenta sua necessidade e inicia o projeto/negócio.
1. **Inteligência:** o Digital Office compreende, organiza e analisa o contexto, as informações e as evidências, dentro das autorizações concedidas.
1. **Decisão:** o cliente/autoridade competente avalia diagnóstico e recomendações e decide se avança, revisa, mantém em espera ou interrompe.
1. **Estruturação:** o negócio recebe seu modelo, planejamento, organização e definição dos recursos necessários.
1. **Desenvolvimento:** produtos, serviços, processos e ativos são preparados e desenvolvidos conforme escopo e autorizações específicas.
1. **Operação:** o negócio passa a funcionar no ambiente do Digital Office somente após prontidão e autorização operacional aplicável.
1. **Crescimento:** desempenho, melhoria, otimização e expansão são acompanhados, com novas decisões e controles quando houver mudanças materiais.
**Princípio aprovado:** uma infraestrutura central, capacidades e modelos reutilizáveis e uma jornada adaptável. O cliente não precisa conhecer os módulos, agentes, departamentos ou ferramentas internas. A plataforma deve preservar o trabalho válido já existente, evitar reconstrução desnecessária e apresentar ao cliente a etapa atual, o que falta, a próxima ação e a entrega correspondente.

**Entrada e variações:** a jornada deve ser capaz de receber diferentes estados iniciais do cliente. A aprovação desta jornada não altera, por si só, a decisão documental vigente sobre os caminhos de entrada A/B nem reintroduz o caminho C. A reconciliação da experiência para projetos previamente estruturados permanece vinculada à proveniência e às decisões de escopo já registradas; não presumir alteração sem deliberação específica.

**Relação com governança:** as etapas descrevem a experiência e a entrega de valor; os gates G0–G6 controlam evidência, autoridade e autorização. Não existe equivalência rígida de uma etapa por gate. Aprovação de uma etapa não autoriza automaticamente a seguinte. G4 e demais autorizações específicas continuam aplicáveis antes de ações consequenciais, integração, gasto, publicação ou operação.

### Ação imediata autorizada

- **Ação:** consolidar documentalmente esta decisão na jornada funcional; reconciliar nomenclatura e descrições das sete etapas com AIO-DBE e ARQ-001; identificar entradas, saídas, decisões humanas, evidências, condições de HOLD/NO-GO, retomada e entregáveis visíveis ao cliente; registrar lacunas sem criar novas dependências técnicas ou repetir documentação já existente.
- **Responsável:** agente documental, sob autoridade final do CEO.
- **Status de acompanhamento:** EM ANDAMENTO — consolidação documental.
- **Prioridade:** IMPORTANTE.
- **Critério de conclusão:** uma versão documental consolidada da jornada que apresente as sete etapas de forma coerente com os gates, preserve as decisões e fontes históricas, explique a experiência do cliente sem expor a complexidade interna, identifique claramente entradas e saídas de cada etapa e tenha readback confirmado no registro canônico.
- **Prazo:** não definido.
- **Dependências:** fontes canônicas AIO-DBE, ARQ-001 e registros de decisão relacionados; reconciliação da variação de entrada de projeto previamente estruturado, sem reabrir decisão por inferência.
- **Limites:** autorização restrita à documentação e reconciliação. Não autoriza implementação de interface, desenvolvimento de software, testes, integrações, ativação de agentes, gastos, publicação, piloto ou operação.
### Estado da decisão e execução

- **APPROVED:** SIM — jornada única de sete etapas aprovada pelo CEO em 2026-11-26.
- **DOCUMENTADO:** adendo inserido nesta página; readback ainda necessário.
- **IMPLEMENTADO:** NÃO — fora do escopo autorizado.
- **TESTADO:** NÃO.
- **VERIFICADO:** pendente de readback após gravação.
- **SYNCED:** NÃO DECLARADO.
## Adendo — Separação entre jornada funcional e experiência do cliente — 2026-11-26

**Esclarecimento confirmado na continuidade da deliberação do CEO:** a jornada funcional de sete etapas está aprovada e em consolidação documental. A experiência do cliente na plataforma (Customer Experience / UX) ainda não está criada/implementada como experiência utilizável. Não confundir especificação documental existente com interface construída ou funcionalidade disponível.

### Artefatos e estado conhecido

- **Jornada Funcional do Usuário:** define as etapas, decisões, gates, evidências e entregas da experiência; consolidação documental em andamento.
- **AIO-START-PORTAL-SPEC-001 — AIO Start & Unified Portal Functional Specification v0.1:** especificação funcional documental existente, em estado DRAFT FOR CEO / TECHNICAL REVIEW, fase Laboratory — documentation and acceptance design (2026-11-05). Define princípios de portal unificado, AIO Start, intake, classificação, blueprint, workspace, dashboards e jornadas exemplificativas. Sua existência não comprova interface final, implementação, testes ou disponibilidade para clientes.
- **Experiência do cliente / UX e interface:** NÃO CRIADA / NÃO IMPLEMENTADA como produto utilizável, conforme o estado conhecido nesta reconciliação. Necessita de desenho funcional detalhado e posterior autorização própria para implementação.
### Encaminhamento documental

A consolidação deve manter duas camadas relacionadas, mas distintas:

1. **Jornada e modelo de serviço:** o que acontece nas sete etapas, quais decisões o cliente toma, o que recebe, quais evidências são produzidas e quais condições permitem avançar.
1. **Experiência do cliente na plataforma:** como cada etapa será apresentada e utilizada — portal e acesso, onboarding, escolha/identificação da entrada, perguntas progressivas, envio de materiais quando aplicável, visualização de diagnóstico e recomendações, decisões/aceites, workspace, acompanhamento, notificações e retomada. Os detalhes devem ser derivados da jornada aprovada e reconciliados com AIO-START-PORTAL-SPEC-001, sem presumir que todas essas interfaces já estejam especificadas ou construídas.
### Ação imediata — incluída na consolidação autorizada

- **Ação:** mapear, para cada uma das sete etapas, a experiência visível ao cliente: objetivo, informação solicitada, interação, decisão, saída/entrega, estado exibido, evidência registrada, possibilidade de retomada e exceções/HOLD. Separar explicitamente requisitos já documentados, lacunas de UX e itens que só poderão ser definidos em desenho posterior. Reconciliar o mapa com AIO-START-PORTAL-SPEC-001 e com os gates AIO-DBE G0–G6.
- **Responsável:** agente documental, sob autoridade final do CEO.
- **Status:** EM ANDAMENTO — consolidação documental; UX/plataforma não implementada.
- **Prioridade:** IMPORTANTE.
- **Critério de conclusão:** matriz ponta a ponta das sete etapas com visão do cliente e visão interna, entradas/saídas, telas ou superfícies candidatas identificadas como propostas (não existentes), decisões, evidências, estados, exceções, lacunas e rastreabilidade às fontes; readback confirmado.
- **Prazo:** não definido.
- **Limites:** escopo documental. Não autoriza prototipação, implementação de interface, desenvolvimento de software, testes, integrações, publicação, piloto ou operação.
### Estado

- **APPROVED:** jornada de sete etapas aprovada pelo CEO em 2026-11-26.
- **DOCUMENTADO:** este esclarecimento foi inserido nesta página; readback necessário.
- **IMPLEMENTED:** experiência de cliente não declarada como implementada.
- **TESTED:** não.
- **VERIFIED:** pendente de readback.
- **SYNCED:** não declarado.
## Verificação de readback — decisão da jornada de sete etapas — 2026-11-26

Readback realizado nesta data na página canônica da Jornada Funcional v0.3. Foram encontrados:

- o registro de aprovação explícita do CEO da jornada única de sete etapas em 2026-11-26;
- o adendo que separa a jornada funcional da experiência do cliente/UX;
- a ação documental de mapear cada etapa à experiência visível ao cliente;
- os limites de não implementação, não teste, não integração, não publicação e não operação.
**Estado atualizado:**

- APPROVED: jornada funcional única de sete etapas — confirmado pelo registro existente.
- DOCUMENTED: adendos de 26/11 presentes.
- IMPLEMENTED: UX/interface utilizável não implementada.
- TESTED: não executado.
- VERIFIED: readback textual concluído em 2026-11-26.
- SYNCED: não declarado.
**Limite:** esta verificação confirma a presença documental dos registros, não a completude da matriz de UX nem a implementação da plataforma. O documento integral v0.3 continua sem ratificação global como baseline.

## UAA-R02 — Reconciliação Q02–Q10, caminhos de entrada e jornada de sete etapas — 2026-11-29

**Natureza:** reconciliação documental append-only. Atualiza a leitura de Q02–Q10 à luz das decisões posteriores de 2026-11-26; não substitui a Jornada v0.3, não altera a ordem/prioridades Q01–Q11 já aprovadas e não declara UX implementada.

**Fontes de precedência:**

- AIO-IF-RECON-001 — Global Interface Contract Reconciliation — v0.1 Draft, RCR-10 e adendos de 2026-11-26.
- AIO-DO-MPRF-001 — Minimum Product Reception Foundation v0.1, adendo de precedência de 2026-11-26.
- AIO-START-PORTAL-SPEC-001 — AIO Start & Unified Portal Functional Specification v0.1, adendo de 2026-11-26.
- ARQ-001 — Arquitetura Consolidada do AIO Digital Office — v1.0, jornada de sete etapas e precedência posterior sobre os três caminhos históricos.
- Esta Jornada Funcional v0.3: deliberações Q01–Q11/P0–P1 e jornada de sete etapas, ambas com aprovação documental registrada.
### 1. Precedência vigente dos caminhos de entrada

A experiência de entrada corrente possui duas opções, identificadas aqui por descrição para evitar confusão com as letras A/B usadas em versões históricas:

1. **Oportunidade do catálogo:** a pessoa seleciona uma oportunidade disponível e inicia a jornada a partir do contexto/evidências já existentes, sem repetir coleta ou pesquisa que permaneçam válidas.
1. **Ideia própria:** a pessoa apresenta uma ideia e inicia a estruturação progressiva a partir da intenção e do contexto fornecido.
**Retomada de trabalho existente:** se a iniciativa/projeto já possui Client Workspace, a ação correta é reabrir e continuar esse workspace, preservando identidade, documentos, decisões, entregáveis, evidências e histórico. Isso não constitui uma terceira rota.

**Projeto externo previamente estruturado:** documentos, plano ou produto existentes podem ser usados como contexto/evidência dentro de uma das duas opções correntes. Importação/incorporação como rota autônoma não está aprovada e exige decisão específica do CEO.

**Precedência histórica:** o modelo de três caminhos registrado no MPRF em 13/11 e o adendo ARQ-001 de 20/11 permanecem como histórico. As disposições posteriores de 22–26/11 e a reconciliação global AIO-IF-RECON prevalecem nos pontos de conflito. A nota anterior desta Jornada que dizia não ter sido localizada decisão independente para remoção do caminho C fica superada pela documentação posterior; o histórico não foi apagado.

### 2. Crosswalk das perguntas Q02–Q10

**Preservação da deliberação:** as prioridades P0/P1 acima são as já aprovadas para a sequência Q01–Q11. Prioridade P0 não significa que toda resposta deva ser coletada como formulário obrigatório na primeira interação; aplica-se a descoberta progressiva, reutilização de contexto e critérios mínimos de gate.

### 3. Relação com as sete etapas e os gates

- **Entrada:** intenção, escolha do caminho, estado existente, owner/autoridade, autorização de análise e elegibilidade inicial — principalmente Q01–Q05 e Q08.
- **Inteligência:** compreensão do cliente/problema, alternativas, mercado, evidências e restrições — principalmente Q06–Q10.
- **Decisão:** apresentação de diagnóstico/alternativas para decisão do cliente ou autoridade competente. Q11 orienta a próxima necessidade, mas não é a decisão nem a autorização.
- **Estruturação, Desenvolvimento, Operação e Crescimento:** etapas posteriores da jornada; consomem o contexto, decisões, requisitos e evidências já reunidos. Não devem ser antecipadas pela simples resposta às perguntas de intake.
**Alinhamento com G0–G6:**

- G0 requer origem, autorização para análise, escopo, categoria/elegibilidade digital, owner e evidências mínimas. Q01–Q05 e Q08 fornecem a base; evidência de Q09 pode ser capturada no mínimo necessário e aprofundada em G1.
- G1 aprofunda mapa de negócio, cliente, oferta, jornada, processos, dados, riscos, hipóteses e lacunas; Q06–Q10 alimentam essa validação.
- G2 organiza artefatos, fontes, versões e critérios de qualidade; Q09 contribui para proveniência.
- G3 trata desenho da força de trabalho, papéis e supervisão; não é resolvido por Q04 nem por respostas de intake.
- G4 é autorização GO/NO-GO explícita, escopada por ação, ambiente e período. Q11 não a substitui.
- Os gates não são etapas equivalentes nem correspondem rigidamente a uma pergunta cada. Podem ocorrer ou se repetir conforme mudanças materiais de escopo, risco, dados, agentes, fornecedor ou operação.
### 4. Regras de interação preservadas

1. Uma pergunta principal por interação; não apresentar Q01–Q11 como formulário obrigatório.
1. Reutilizar informações confiáveis já disponíveis; perguntar novamente somente quando houver mudança material ou lacuna necessária.
1. Aceitar respostas parciais; registrar NÃO INFORMADO / A DEFINIR, sem inferir.
1. Manter separadas análise de material fornecido, pesquisa externa, decisão humana e autorização para execução.
1. Se já existir Client Workspace, retomar o contexto e identificar apenas o que mudou.
1. Não transformar interesse, diagnóstico, recomendação ou resposta a pergunta em aprovação, compromisso, grant ou execução.
### 5. Resultado, lacunas e estado

**RECONCILIADO:** Q02–Q10 com os dois caminhos correntes; tratamento de iniciativa existente via Client Workspace; projeto externo estruturado sem rota autônoma aprovada; distinção entre pergunta, etapa da jornada e gate de autorização.

**PRESERVADO:** sequência Q01–Q11 e prioridades P0/P1 aprovadas; jornada de sete etapas aprovada em 26/11; histórico de versões e caminhos anteriores.

**AINDA NÃO IMPLEMENTADO:** experiência de cliente/UX utilizável, interface, formulários, workspace funcional, coleta real e automação. AIO-START-PORTAL-SPEC-001 permanece especificação documental DRAFT; não há teste UX/funcional/runtime nesta reconciliação.

**Não realizado:** alteração de ARQ-001, alteração de contratos AIO-IF, criação de schemas/IDs, integração, pesquisa externa, teste técnico, publicação ou deploy.

**Estados:** APPROVED — decisões de jornada, sequência e caminhos conforme fontes de origem; DOCUMENTED — delta R02 append-only registrado; IMPLEMENTED — somente atualização documental; TESTED — não executado; VERIFIED — condicionado ao readback pós-gravação; SYNCED — não realizado.

## UAA-R02 — Reconciliação documental da sequência Q02–Q10 — 2026-11-29

**Escopo:** análise de coerência, redundância, dependências e guardrails das perguntas Q02–Q10 já documentadas nesta jornada. Não ratifica UX, não altera baseline e não autoriza implementação.

### Disposição da sequência

- **Q02 — caminho A/B:** útil como roteamento, mas deve ser omitida quando caminho e origem já forem conhecidos; preservar apenas confirmação de mudança quando necessária.
- **Q03 — estado existente:** manter como pergunta adaptativa, usando material recuperado para evitar reiniciar; distinguir artefato declarado de evidência verificada.
- **Q04 — owner/autoridade:** G0 essencial; separar owner do negócio/projeto, autoridade decisória e autoridade institucional AIO. Se não estiverem identificados, HOLD.
- **Q05 — autorização de análise/fontes:** G0 essencial; separar autorização para analisar material fornecido de autorização para pesquisa externa ou contato. Nenhuma autorização presumida.
- **Q06 — cliente/beneficiário e problema:** manter no aprofundamento Discovery, sem exigir repetição se já consta do contexto.
- **Q07 — solução possível:** pergunta exploratória P1, não requisito inicial nem pressuposto de viabilidade.
- **Q08 — mercado/localidade e elegibilidade digital:** manter como controle G0; aprofundar quando materialmente necessário para classificação. Dependência física/híbrida não resolvida pode exigir HOLD.
- **Q09 — evidências e hipóteses:** manter, com separação explícita de fatos, declarações, hipóteses, estimativas e desconhecidos; fontes e datas para claims externos.
- **Q10 — restrições:** manter como pergunta contextual, sem pressupor orçamento, prazo, competências, permissões, disponibilidade ou acesso.
### Regras consolidadas de apresentação

1. Não exibir Q02–Q10 como formulário fixo; usar uma pergunta principal por turno e descoberta progressiva.
1. Reutilizar respostas e artefatos disponíveis; perguntar apenas por lacunas que afetem a decisão atual.
1. Q04, Q05 e Q08 são controles de G0 quando materialmente aplicáveis; lacuna material mantém HOLD.
1. Q06, Q07, Q09 e Q10 são adaptativas; não bloquear intake por respostas que ainda não sejam necessárias.
1. A ordem de perguntas permanece **CANDIDATE / NOT RATIFIED**. Esta reconciliação não transforma a ordem em baseline aprovada.
1. Q01 e Q11 permanecem preservadas conforme disposições anteriores; esta rodada não as reabre.
### Resultado

- Redundâncias potenciais: eliminadas por regra de reutilização contextual, não por remoção de perguntas.
- Contradições materiais encontradas na sequência Q02–Q10: nenhuma identificada dentro do material consultado.
- Dependência de decisão: ratificação da ordem/prioridade continua reservada ao CEO; não necessária para manter o trabalho documental atual.
- Proveniência do caminho C: permanece gap anterior aberto; não reintroduzido nesta análise.
- Estados: DOCUMENTED — análise append-only; IMPLEMENTED — somente registro documental; TESTED — UX/runtime não testados; VERIFIED — readback a realizar; SYNCED — não declarado.

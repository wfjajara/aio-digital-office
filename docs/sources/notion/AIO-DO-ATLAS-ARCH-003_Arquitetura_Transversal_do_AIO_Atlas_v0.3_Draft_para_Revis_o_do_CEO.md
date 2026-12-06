# AIO-DO-ATLAS-ARCH-003 — Arquitetura Transversal do AIO Atlas — v0.3 — Draft para Revisão do CEO

**Document ID:** AIO-DO-ATLAS-ARCH-003
**Versão:** v0.3 — BASELINE DOCUMENTAL APROVADA PELO CEO
**Data:** 2026-11-09
**Documento-base preservado:** AIO-DO-ATLAS-ARCH-002 — Arquitetura Transversal do AIO Atlas — v0.2 — Draft para Revisão Técnica
**Revisão de origem:** AIO-DO-ATLAS-REV-001 — Revisão Interna Multidisciplinar da Arquitetura v0.2 — v0.1
**Decisão-mãe:** AIO-DO-ADR-ATLAS-001 — Decisão de Posicionamento do AIO Atlas — 2026-11-09
**Autoridade:** CEO — decisões D-01 a D-10 preservadas
**Natureza:** arquitetura lógica, especificação funcional e correção documental; sem desenho físico de implementação
**Estado:** APPROVED — DOCUMENTARY BASELINE — DOCUMENTAÇÃO APROVADA; SEM AUTORIZAÇÃO DE IMPLEMENTAÇÃO
**Responsável pela preparação:** ChatGPT, nas perspectivas CTO, Security & Risk, Produto/UX e QA
**Independência:** revisão interna assistida por IA; não independente de terceiro
**IMPLEMENTED / TESTED / SYNCED:** não declarados.

# 1. Objetivo, escopo e regra de preservação

Esta v0.3 responde aos 18 findings registrados em AIO-DO-ATLAS-REV-001 e às recomendações R1–R7. Seu objetivo é tornar a arquitetura lógica mais explícita, rastreável e verificável documentalmente, sem converter decisões ainda não aprovadas em políticas institucionais vigentes.

A v0.3:

- preserva o AIO Atlas como capacidade transversal do AIO Digital Office, fora dos 14 módulos oficiais;
- preserva os sete níveis institucionais e a navegação Global → Módulo → Projeto;
- preserva a separação Ecosystem Portal → AIO Digital Office → Hub → fontes canônicas;
- mantém D-01 a D-10 sem alteração;
- detalha taxonomia proposta de metadados, autorização, threat model, revogação e auditoria;
- explicita fronteiras de domínio e catálogo de contratos lógicos, sem APIs, schemas físicos ou integrações;
- identifica ARQ-001 §28 como autoridade documental do MMI, sem presumir fonte de runtime ou owner operacional designado;
- define jornadas, estados de UX e critérios de acessibilidade propostos para decisão;
- cria rastreabilidade documental para ATL-CAP-01 a ATL-CAP-12;
- corrige o estado editorial de G0/readback;
- registra RACI por papel, sem atribuir pessoas ou criar designações;
- mantém custo, suporte e continuidade como pontos que exigem dados e decisão posteriores.
**Limite:** esta versão não afirma que os controles estejam implementados, que as fontes estejam conectadas, que a autorização seja aplicada em runtime ou que os critérios tenham sido testados. Onde falta evidência, a lacuna permanece explicitamente aberta.

# 2. Autoridade, fontes e precedência

## 2.1 Fontes examinadas

1. AIO-DO-ATLAS-ARCH-002 — Arquitetura Transversal do AIO Atlas — v0.2 — Draft para Revisão Técnica — documento-base.
1. AIO-DO-ATLAS-REV-001 — Revisão Interna Multidisciplinar da Arquitetura v0.2 — v0.1 — findings e recomendações.
1. AIO-DO-ADR-ATLAS-001 — Decisão de Posicionamento do AIO Atlas — 2026-11-09 — autoridade para D-01 a D-10 e limites do Atlas.
1. ARQ-001 — Arquitetura Consolidada do AIO Digital Office — v1.0 — sete níveis, 14 módulos e MMI, especialmente §28.
1. AIO-START-PORTAL-SPEC-001 — AIO Start & Unified Portal Functional Specification v0.1 — Portal, CEO Global Dashboard, Office Dashboard, Hub Console e Central Project Workspace.
1. AIO_HUB_GOVERNANCE_SECURITY_v3.0 — princípios documentais de identidade, RBAC + ABAC + capability grants, fail-closed, revogação, segregação e evidências. O próprio documento declara que enforcement em runtime não está comprovado.
1. AIO-DO-ATLAS-IRP-001 — Pacote de Preparação para Revisão Multidisciplinar — v0.1 — escopo das quatro perspectivas.
## 2.2 Precedência

1. Decisões explícitas do CEO D-01 a D-10.
1. Fontes institucionais canônicas vigentes, cada uma dentro de seu domínio.
1. AIO-DO-ATLAS-ARCH-003, como proposta documental derivada e subordinada.
1. Findings e recomendações da revisão, como insumo crítico, não como autoridade para alterar decisões.
AIO-DO-HUB-ADR-002 permanece referência de separação de domínios em estado documental próprio; esta v0.3 não o ratifica nem o altera.

# 3. Invariantes preservados

Nenhuma proposta desta v0.3 altera esses invariantes. Qualquer incompatibilidade futura exige solicitação de mudança separada e decisão do CEO.

# 4. Arquitetura de domínios e fronteiras — correção CTO-01

## 4.1 Matriz de domínio e autoridade

**Regra de fronteira M01 / Hub Platform:** o nome do módulo AIO-M01 não atribui automaticamente a ele todos os serviços compartilhados de plataforma. A atribuição de cada serviço deve constar em catálogo com owner institucional, consumidor, autoridade de estado, fronteira de execução e dependências. Serviço sem owner ou limite definido não entra em escopo implementável.

## 4.2 Matriz de responsabilidades — RACI por papel

R = responsável por preparar/executar no mandato; A = autoridade/answerable; C = consultado; I = informado. Esta é uma matriz de papéis proposta; não nomeia pessoas, não concede permissões e não substitui designações formais.

# 5. Catálogo de contratos lógicos — correção CTO-02

Não há contrato de integração aprovado nesta versão. O catálogo abaixo define fronteiras sem schema físico, endpoint, protocolo, fornecedor ou execução.

Cada contrato futuro deverá incluir: owner produtor/consumidor; finalidade; identidade e contexto; classificação; autorização; campos e versionamento; semântica de erro; timeout/retry se aplicável; correlation ID; timestamp e proveniência; retenção; revogação; critérios de readback e aceite. A especificação física e a conexão dependem de decisão e autorização próprias.

# 6. Segurança e risco — correção SEC-01 a SEC-05

## 6.1 Taxonomia proposta de metadados — SEC-01

A taxonomia a seguir é uma proposta de classificação mínima para revisão do CEO e dos owners de fontes. **Não é declaração de que documentos existentes já estejam classificados**, nem substitui política corporativa de classificação que venha a ser confirmada.

**Regras obrigatórias propostas:**

1. Classificação é atribuída pelo owner da fonte ou autoridade formalmente delegada; Atlas não classifica por inferência.
1. A decisão é por fonte e atributo, não apenas por documento inteiro.
1. A autorização registra público, finalidade, escopo, validade, versão e evidência.
1. Ausência, conflito, expiração ou dúvida resulta em DENY.
1. Mudança de classificação exige reavaliação; a divulgação não é herdada automaticamente por links, relações ou agregações.
1. Títulos, existência, contagem, nomes de projeto, relações e identificadores também são metadados protegidos.
1. A exposição de uma referência não substitui autorização da fonte original.
1. Nenhum dado SENSITIVE é incluído no Atlas inicial.
**Pendência:** aprovação desta taxonomia e classificação atributo a atributo pelos owners competentes. SEC-01 permanece parcialmente resolvido e bloqueador até essa aprovação.

## 6.2 Modelo lógico de autorização — SEC-02

A proposta adota o modelo já documentado em AIO-HUB-GOV-SEC-003: RBAC + ABAC + capability grants. Isso reaproveita uma direção institucional existente, mas não declara que os componentes estejam implantados.

**Entrada mínima da decisão:**

- principal e identidade autenticada;
- tipo de ator (humano, agente, serviço ou worker);
- office/tenant e projeto;
- recurso e atributo solicitado;
- ação (READ_REFERENCE, READ_METADATA ou OPEN_SOURCE);
- finalidade declarada;
- classificação do recurso/atributo;
- entitlement/ACL da fonte e política aplicável;
- aprovação explícita, quando exigida;
- versão da política, timestamp, validade e estado de revogação.
**Lógica de decisão proposta:**

1. Validar identidade e estado do principal.
1. Validar contexto e vínculo com office/tenant/projeto.
1. Validar owner e classificação do atributo.
1. Consultar entitlement e política da fonte original.
1. Aplicar RBAC ao papel e ABAC aos atributos, finalidade, risco e contexto.
1. Exigir capability grant limitado quando o desenho institucional aplicável o exigir.
1. Validar aprovação humana específica quando a ação ou risco exigir.
1. Verificar validade, expiração e revogação.
1. Retornar ALLOW somente quando todos os controles aplicáveis forem positivos.
1. Retornar DENY quando qualquer controle negar; INDETERMINATE quando a evidência ou serviço não permitir decisão confiável. DENY e INDETERMINATE não expõem dados.
**Precedência:** DENY prevalece sobre ALLOW; INDETERMINATE é fail-closed; contexto ausente não é preenchido por inferência; autenticação não equivale a autorização; visibilidade de menu não equivale a acesso à fonte.

**Limite:** a especificação acima é um modelo documental proposto. Não define PEP/PDP implantados, não emite grants, não valida sessão real e não comprova enforcement. SEC-02 permanece parcialmente resolvido até decisão técnica, implementação e testes autorizados.

## 6.3 Threat model documental — SEC-03

**Ameaças fora do escopo de prova:** exploração de código, pentest, análise de infraestrutura, validação de token real, API, logs e testes de isolamento. Nenhuma foi executada.

## 6.4 Revogação, cache e consistência temporal — SEC-04

- O escopo inicial não usa cache persistente, cópia de conteúdo, polling, sincronização ou indexação automatizada.
- A autorização deve ser reavaliada em cada consulta/abertura de fonte, segundo a política da fonte.
- Revogação, expiração ou estado indeterminado bloqueiam novas exposições.
- O Atlas não deve manter uma autorização previamente concedida como válida após expiração ou revogação conhecida.
- Uma eventual proposta de cache futuro deve especificar TTL, chave de isolamento, invalidação, propagação de revogação, fencing, proteção contra replay, retenção e comportamento fail-closed; requer ADR e aprovação separados.
- O estado visual deve distinguir dado consultado anteriormente de autorização atual. Um timestamp de consulta não prova autorização atual.
SEC-04: resolvido documentalmente para o escopo inicial sem cache; qualquer desenho de cache permanece bloqueado.

## 6.5 Auditoria, privacidade e minimização — SEC-05

**Eventos mínimos candidatos:** consulta solicitada; decisão de autorização; bloqueio; metadado efetivamente exposto; abertura de fonte; falha de fonte; conflito de versão; revogação observada; readback de referência.

**Campos mínimos candidatos:** event_id, correlation_id, actor_ref pseudonimizado quando aplicável, projeto/contexto, resource_ref, action, policy_version, decision, timestamp, source_version e evidence_ref. Não registrar conteúdo integral, credenciais, tokens, segredos ou payload sensível.

**Requisitos:**

- finalidade e acesso aos logs definidos;
- retenção e descarte definidos por política institucional aplicável;
- redaction de identificadores e dados sensíveis;
- segregação entre operador, administrador e revisor;
- trilha protegida contra alteração silenciosa;
- acesso à trilha também sujeito a autorização.
**Pendência:** período de retenção, custodiante, base de tratamento e implementação não estão confirmados pelas fontes examinadas. Não inventar prazo. SEC-05 permanece parcialmente resolvido.

# 7. MMI e autoridade documental — correção CTO-04

ARQ-001 §28 é a fonte documental canônica identificada nesta revisão para o Module Maturity Index. A seção registra conceito aprovado, escala de 0% a 100%, metodologia uniforme e dimensões ponderadas; também declara que aprovação do mecanismo não atribui percentuais automaticamente nem prova disponibilidade técnica no Hub.

**Regra para Atlas:**

- referenciar ARQ-001 §28 como autoridade documental;
- preservar valor oficial, módulo, data de avaliação, versão metodológica, cobertura e evidência de origem quando esses campos estiverem efetivamente disponíveis;
- não calcular, estimar, preencher lacunas, alterar pesos ou derivar score;
- se a fonte não fornecer um campo, mostrar “não informado” ou “não verificado”;
- se a fonte estiver indisponível, não apresentar valor antigo como atual;
- não alegar sincronização ou conexão de runtime.
**Owner operacional:** não identificado nem designado nas fontes recuperadas. O owner institucional do documento ARQ-001 não deve ser convertido automaticamente em operador de um serviço MMI. Atribuição operacional permanece pendente.

**Contrato futuro:** ATL-C05, descrito na seção 5, só poderá ser detalhado depois de confirmados owner, fonte de runtime, política de acesso, versionamento e readback. CTO-04 fica parcialmente resolvido: autoridade documental identificada; fonte técnica/owner operacional ainda não evidenciados.

# 8. Freshness e proveniência — refinamento D-09

Cada referência apresentada deverá distinguir:

- source_updated_at: data de atualização informada pela fonte, se fornecida;
- observed_at: instante em que a consulta foi efetivamente realizada;
- source_version: versão informada pela fonte;
- freshness_state: estado derivado apenas de regra aprovada;
- expiry_policy_ref: referência à política de expiração aprovada para aquela fonte, quando existir;
- provenance_ref: referência à fonte e evidência que sustentam o dado.
**Estados:**

- CURRENT_AT_OBSERVATION: consulta bem-sucedida no timestamp informado; não garante atualidade posterior.
- STALE: ultrapassou limite aprovado para a fonte.
- NOT_QUERIED: não há consulta comprovada nesta visualização.
- ACCESS_DENIED: a política/fonte negou a consulta.
- UNAVAILABLE: fonte/serviço indisponível.
- NOT_VERIFIED: ausência de readback suficiente.
- VERSION_CONFLICT: divergência de versão que exige reconciliação.
- UNKNOWN: timestamp, versão ou regra necessários não foram fornecidos.
Nenhum TTL numérico é estabelecido nesta v0.3. Até existir política por fonte, não classificar como STALE por limiar arbitrário; usar UNKNOWN ou NOT_VERIFIED quando a evidência for insuficiente. D-09 permanece intacta.

# 9. Produto e UX — correção UX-01 a UX-04

## 9.1 Jornadas primárias — UX-01

**Jornada A — Atlas Global**

1. Usuário entra pelo Ecosystem Portal.
1. Portal encaminha para AIO Digital Office com contexto autenticado.
1. Atlas verifica contexto e autorização antes de montar a visão.
1. Atlas apresenta ecossistema, sete níveis e 14 módulos, apenas com referências autorizadas.
1. Usuário seleciona módulo; Atlas registra a transição de contexto sem copiar a fonte.
1. Usuário pode retornar ao Global preservando breadcrumb e origem.
**Jornada B — Atlas de Módulo**

1. Usuário parte do Atlas Global ou de link autorizado.
1. Atlas valida escopo do módulo e permissão.
1. Apresenta capacidades, processos, decisões, dependências e fontes autorizadas.
1. Relações sem evidência aparecem como propostas/não verificadas.
1. Usuário abre a fonte canônica; a fonte revalida a autorização.
**Jornada C — Atlas de Projeto**

1. Usuário seleciona projeto por referência autorizada.
1. Atlas valida contexto e classificação de cada atributo.
1. Apresenta documentos, evidências, decisões, roadmap, riscos e prontidão quando divulgáveis.
1. Indicadores oficiais mantêm fonte, data e versão; MMI não é recalculado.
1. Edição e execução continuam no workspace/sistema de origem; Atlas apenas referencia e navega.
**Jornada sem acesso:** se qualquer validação falhar, não revelar título, existência, contagem ou relações protegidas. Exibir mensagem genérica compatível com a política e opção de retornar a uma superfície autorizada.

## 9.2 Regra Atlas × Workspace — UX-04

- Atlas = descoberta, mapa, contexto, navegação e referência.
- Central Project Workspace = superfície de trabalho para status, entregáveis, evidências, dependências, aprovações e próximas ações, conforme Portal Spec.
- Documento, roadmap, evidência ou decisão mantém uma única fonte canônica.
- Atlas exibe resumo/metadata permitido e link para a fonte; não replica conteúdo integral nem cria editor concorrente.
- Se o item não puder ser referenciado sem duplicação ou exposição, não o exibir.
- Nenhuma mudança no workspace é executada pelo Atlas.
## 9.3 Matriz de estado e resposta — UX-03

Ações devem ser determinadas pelo estado de autorização e pelo estado da fonte separadamente. ACCESS_DENIED não é estado de freshness; CURRENT_AT_OBSERVATION não é autorização.

## 9.4 Acessibilidade mensurável — UX-02

**Padrão candidato para aprovação:** WCAG 2.2 nível AA. Esta é uma recomendação de referência para decisão; não é ainda padrão institucional ratificado para o Atlas.

Critérios propostos:

- todas as funções principais operáveis por teclado, sem armadilha de foco;
- foco visível em todos os controles interativos e ordem de foco coerente;
- contraste mínimo de 4,5:1 para texto normal e 3:1 para texto grande e componentes gráficos relevantes;
- conteúdo responsivo/reflow sem perda de função em largura equivalente a 320 CSS px;
- zoom de texto até 200% sem perda de conteúdo/função;
- títulos hierárquicos, landmarks, rótulos e nomes acessíveis;
- estados de erro, bloqueio e atualização anunciáveis sem depender apenas de cor;
- alvos interativos com tamanho/espaçamento adequado ao padrão adotado;
- testes futuros com teclado, leitor de tela e viewport móvel, em ambiente autorizado.
**Pendência:** CEO/Produto devem aprovar o padrão candidato e o escopo de conformidade. Não houve auditoria de acessibilidade nem teste nesta fase.

# 10. QA e testabilidade — correção QA-01 a QA-05

## 10.1 Matriz requisito → cenário → resultado → evidência — QA-01 / QA-02

Os cenários são especificações de teste futuro, não testes executados. Nenhuma evidência de runtime foi criada nesta etapa.

## 10.2 Critérios de aceite verificáveis — QA-02

Um requisito só pode ser declarado aceito quando:

1. possui ID estável e owner por papel;
1. possui pré-condições e escopo;
1. define resultado esperado observável;
1. identifica fonte/oráculo de verdade;
1. define evidência que será coletada;
1. possui regra PASS / FAIL / BLOCKED / NOT TESTED;
1. preserva versão do requisito e da política;
1. registra limitações e ambiente;
1. não depende de interpretação subjetiva sem critério;
1. readback confirma que a evidência corresponde ao artefato/versão examinados.
## 10.3 Estados e transições — QA-03

**A. Estado documental do artefato:** DRAFT → PREPARED → SUBMITTED_FOR_REVIEW → APPROVED ou RETURNED_FOR_REVISION. APPROVED não implica IMPLEMENTED.

**B. Estado de consulta:** NOT_QUERIED → CURRENT_AT_OBSERVATION / STALE / ACCESS_DENIED / UNAVAILABLE / NOT_VERIFIED / VERSION_CONFLICT / UNKNOWN. Uma nova consulta pode produzir outro estado, preservando o histórico da observação anterior.

**C. Decisão de autorização:** ALLOW / DENY / INDETERMINATE. Não é estado de documento nem de freshness. DENY e INDETERMINATE não expõem dados.

**D. Estado de execução (fora do escopo inicial):** NOT_AUTHORIZED / AUTHORIZED / IMPLEMENTED / TESTED / VERIFIED / ENABLED / SUSPENDED / REVOKED. Não usar nesta fase para inferir atividade do Atlas.

Transições inválidas:

- DRAFT → IMPLEMENTED sem aprovação e autorização específica;
- NOT_QUERIED → CURRENT_AT_OBSERVATION sem consulta/readback;
- INDETERMINATE → ALLOW por timeout ou fallback;
- ACCESS_DENIED → exibir metadados por cache;
- APPROVED → VERIFIED sem evidência;
- TESTED → VERIFIED sem critérios e readback correspondentes.
## 10.4 Correção editorial de gates — QA-04

O status anterior de G0 “readback pendente” foi superado pelo adendo de readback da v0.2 e pelo readback do relatório REV-001. A v0.3 passa a registrar:

- G0 — consolidação documental v0.2: READBACK DOCUMENTAL CONCLUÍDO;
- revisão interna CTO/Security/Produto/QA: CONCLUÍDA DOCUMENTALMENTE por ChatGPT, sem independência externa;
- revisão por terceiro: NÃO REALIZADA;
- validação técnica/runtime: NÃO REALIZADA;
- baseline técnica: NÃO APROVADA; depende da decisão do CEO.
O histórico da v0.2 não é reescrito. Esta correção é registrada apenas nesta nova versão.

## 10.5 Dados sintéticos e oráculos — QA-05

Para eventual plano de testes futuro, usar apenas dados sintéticos não sensíveis e fontes de teste expressamente autorizadas. Cada conjunto deverá ter:

- test_data_id e versão;
- finalidade e cenário;
- classificação “synthetic”;
- projeto/ambiente isolado;
- owner por papel;
- oráculo esperado e regra de comparação;
- evidência de criação/limpeza;
- proibição de credenciais ou dados reais.
Oráculos candidatos: readback da fonte canônica; matriz de autorização aprovada; política de classificação; versão de requisito; resultado esperado definido; evidência de bloqueio/ausência de exposição. Nenhum dataset foi criado e nenhum teste foi executado.

# 11. Ownership operacional, continuidade e custo — CTO-03 / GAP-10

## 11.1 RACI mínimo proposto

Nenhuma pessoa/equipe foi designada. A matriz não concede permissão ou cria obrigação operacional vigente.

## 11.2 Continuidade e suporte

Antes de qualquer implementação futura, deverão ser definidos:

- owner e substituto por serviço;
- canal e severidade de incidente;
- janela de suporte e expectativa de disponibilidade;
- procedimento de indisponibilidade e recuperação;
- backup/restore, se houver estado persistente;
- RTO/RPO quando houver serviço crítico e dados para justificá-los;
- processo de revogação e suspensão;
- dependências de terceiros e plano de saída;
- evidência de custo total e alternativa sem custo.
**Custo:** não há orçamento, fornecedor, contrato ou serviço pago aprovado por esta v0.3. Qualquer custo, trial, upgrade ou contratação exige aprovação específica do CEO.

GAP-10 permanece aberto até haver owners designados, estimativa verificável e modelo de continuidade aprovado.

# 12. Disposição dos 18 findings — rastreabilidade da correção

**Resumo:** 10 findings resolvidos documentalmente; 8 parcialmente resolvidos; 0 declarado resolvido tecnicamente. Os 8 parciais permanecem abertos para aprovação, designação, evidência de fonte ou validação técnica. Nenhum finding é ocultado ou removido do histórico.

# 13. Disposição dos GAP-01 a GAP-10

“Resolvido documentalmente” não significa implementado, testado ou operacional.

# 14. Gates atualizados

A conclusão documental das quatro perspectivas não substitui revisão independente nem validação técnica. Os gates G1–G4 indicam que o trabalho documental foi executado por este agente, com a limitação de independência declarada.

# 15. Critérios de aceite documental da v0.3

- [x] D-01 a D-10 preservadas individualmente.
- [x] 14 módulos e sete níveis mantidos.
- [x] Fronteira M01 / Hub Platform explicitada.
- [x] Catálogo de contratos lógicos ATL-C01 a ATL-C07 incluído.
- [x] Taxonomia proposta de metadados e default deny detalhados.
- [x] Modelo de autorização alinhado ao AIO-HUB-GOV-SEC-003.
- [x] Threat model documental incluído.
- [x] Revogação e cache tratados para o escopo inicial.
- [x] Auditoria e minimização especificadas sem inventar retenção.
- [x] Autoridade documental MMI identificada em ARQ-001 §28.
- [x] Jornadas Global, Módulo e Projeto incluídas.
- [x] Regra Atlas × Workspace definida.
- [x] Critérios de acessibilidade propostos, pendentes de aprovação.
- [x] Matriz ATL-REQ-01 a ATL-REQ-12 incluída.
- [x] Estados, transições e critérios de aceite documentados.
- [x] QA-04/readback reconciliado sem reescrever v0.2.
- [x] RACI por papel e dependências operacionais registrados.
- [x] 18 findings rastreados com estado e pendências.
- [x] GAP-01 a GAP-10 atualizados com limites.
- [x] Gates G0–G7 atualizados.
- [x] Aprovação do CEO da v0.3 como baseline documental — 2026-11-09.
- [ ] Ratificação da taxonomia de metadados.
- [ ] Aprovação do padrão de acessibilidade candidato.
- [ ] Designação de owners operacionais.
- [ ] Confirmação de owner/runtime da fonte MMI.
- [ ] Revisão independente por terceiro, se requerida pelo CEO.
- [ ] Qualquer baseline técnica posterior.
# 16. Histórico e comparação com v0.2

- v0.2 preservada integralmente como versão anterior.
- v0.3 criada como nova página subordinada à v0.2; nenhum conteúdo anterior foi sobrescrito ou apagado.
- D-01 a D-10 mantidas sem alteração.
- Findings originais preservados no AIO-DO-ATLAS-REV-001; esta versão acrescenta disposição rastreável.
- Propostas de taxonomia, acessibilidade e contratos permanecem DRAFT até aprovação.
- Nenhum owner humano foi designado.
- Nenhuma fonte externa foi conectada.
# 17. Limites e status final

**Próxima ação:** tratar a v0.3 como baseline documental aprovada e prosseguir somente com trabalho documental autorizado. Os 8 findings parcialmente resolvidos continuam abertos. Nenhuma implementação, teste técnico, integração, compartilhamento ou deploy está autorizado por esta decisão.

## 18. Readback e verificação documental — 2026-11-09

- Página recuperada após criação pelo ID registrado.
- Readback confirmou a presença de D-01 a D-10, dos 18 findings, GAP-01 a GAP-10, ATL-REQ-01 a ATL-REQ-12 e dos contratos lógicos ATL-C01 a ATL-C07.
- Readback confirmou a taxonomia proposta, default deny, modelo RBAC + ABAC + capability grants, threat model, matriz de domínio/RACI, referência documental MMI em ARQ-001 §28, jornadas UX, critérios de acessibilidade candidatos, estados/transições, critérios QA e gates G0–G7.
- **VERIFIED:** conteúdo e rastreabilidade documental da v0.3 confirmados por readback.
- **Verificação nativa do Notion:** permanece `unverified`.
- **APPROVED:** D-01 a D-10 preservadas; v0.3 aprovada pelo CEO como baseline documental, conforme registro da §19.
- **IMPLEMENTED / TESTED / SYNCED:** não declarados. Nenhuma integração, execução, teste técnico, publicação, compartilhamento ou deploy foi realizado.
# 19. Registro de decisão do CEO — aprovação da baseline documental

- **Data:** 2026-11-09
- **Decisão:** APPROVED — o CEO aprova AIO-DO-ATLAS-ARCH-003 (v0.3) como baseline documental de arquitetura do AIO Atlas.
- **Escopo da aprovação:** referência documental para orientar a continuidade da definição e governança do Atlas, preservando D-01 a D-10 e os limites descritos nesta versão.
- **Ressalvas preservadas:** os 8 findings parcialmente resolvidos permanecem abertos; 0 findings foram tecnicamente fechados. SEC-01 e SEC-02 continuam bloqueadores para avanço técnico.
- **Não autorizado por esta decisão:** implementação, testes técnicos, integrações, sincronização externa, implantação, ativação operacional, contratação, gastos ou serviços pagos. Qualquer uma dessas etapas exige autorização específica posterior.
- **Status após decisão:** APPROVED — baseline documental. IMPLEMENTED: não. TESTED: não. VERIFIED: readback documental após o registro de aprovação; verificação nativa do Notion permanece unverified. SYNCED: não declarado.
- **Histórico:** registro acrescentado ao final da v0.3; v0.2, revisão REV-001 e demais fontes permanecem preservadas e inalteradas.
## Adendo de esclarecimento arquitetural — hierarquia AIO Atlas / Visual Atlas / Menu — 2026-11-25

**Registro:** AIO-DO-ATLAS-HIERARCHY-001
**Autoridade:** CEO — aprovação expressa em 2026-11-25
**Estado:** APPROVED — esclarecimento de posicionamento e nomenclatura
**Modo:** documental, append-only; preserva versões e decisões anteriores.

### 1. Decisão e terminologia obrigatória

Ficam separados três níveis, que não são produtos concorrentes nem três sistemas independentes:

1. **Capacidade transversal — Inteligência Visual e Navegação (referência histórica: “AIO Atlas”).** É a capacidade arquitetural compartilhada do AIO Digital Office, fora dos 14 módulos. O rótulo “AIO Atlas” é um identificador histórico/arquitetural dessa capacidade; não deve ser apresentado como produto, aplicativo, módulo, dashboard ou ambiente independente.
1. **Instância documental — AIO Digital Office — Visual Atlas.** É a instância concreta em uso nesta frente: conjunto de dez materiais visuais/documentais, com fontes canônicas, evidências, estados e navegação. É o nome que deve ser usado na experiência e na comunicação operacional com o CEO.
1. **Interface — Menu de Navegação do Visual Atlas.** É somente a interface de acesso aos dez materiais e aos controles Menu / Anterior / Próximo. Não é produto, instância separada, fonte de dados ou camada de autoridade.
### 2. Para que a capacidade transversal foi originalmente concebida

A decisão ADR-001 de 2026-11-09 criou a capacidade transversal para evitar que cada módulo ou projeto desenvolvesse seu próprio mecanismo duplicado de visualização, descoberta e navegação. O conceito previa três escalas reutilizáveis:

- Global: visão do ecossistema e das relações gerais.
- Módulo: visão contextual de um módulo, suas capacidades, processos e documentos.
- Projeto: visão documental e de evidências de um projeto.
A intenção era reutilizar uma capacidade comum, preservando as fontes canônicas e os limites de cada domínio. O registro ADR-001 citou o Atlas Visual do AIO Prop Intelligence como exemplo de aplicação no nível Projeto. Essa referência histórica não significa que exista hoje uma plataforma AIO Atlas independente, nem autoriza criar outras instâncias. Nesta frente, a instância concreta em uso é o **AIO Digital Office — Visual Atlas**.

### 3. Hierarquia oficial

```plain text
AIO DIGITAL OFFICE
└── Capacidade transversal: Inteligência Visual e Navegação
    └── Identificador arquitetural histórico: “AIO Atlas”
        └── Instância documental desta frente:
            AIO Digital Office — Visual Atlas
            ├── Material 01
            ├── Material 02
            ├── Material 03
            ├── Material 04
            ├── Material 05
            ├── Material 06
            ├── Material 07
            ├── Material 08
            ├── Material 09
            └── Material 10
                └── Interface: Menu de Navegação
                    ├── Abrir material
                    ├── Menu
                    ├── Anterior
                    └── Próximo
```

A interface é uma parte da experiência da instância, não um nível institucional adicional. Os dez materiais são conteúdos/destinos documentais; não são dez módulos.

### 4. Regras obrigatórias para todos os documentos e diagramas desta frente

- Mostrar a capacidade transversal como componente/capacidade estratégica transversal, fora da caixa/lista dos 14 módulos.
- Mostrar o **AIO Digital Office — Visual Atlas** como instância documental dessa capacidade no contexto do AIO Digital Office.
- Mostrar o menu como interface/índice de navegação subordinado ao Visual Atlas.
- Não desenhar “AIO Atlas” como produto independente, aplicativo autônomo, módulo M15, dashboard, sistema de registro ou quarto domínio.
- Não usar “AIO Atlas”, “Visual Atlas” e “Menu” como sinônimos.
- Em títulos de interface, menus e comunicação operacional, usar **Visual Atlas** ou **AIO Digital Office — Visual Atlas**. Reservar “AIO Atlas” para referências históricas/arquiteturais à capacidade transversal.
- Quando um diagrama exigir concisão, usar: **Capacidade transversal → Instância: Visual Atlas → Interface: Menu**.
- Preservar os nomes, IDs, destinos e conteúdo dos dez materiais; esta decisão não os renomeia nem os altera.
- A capacidade transversal é reutilizável em tese; qualquer nova instância Global, de Módulo ou de outro Projeto exige contexto, fonte canônica e autorização próprios. Não presumir que essas instâncias estejam implementadas.
### 5. Limites de autoridade e execução

A capacidade não possui fonte canônica concorrente, não altera dados de origem, não aprova decisões, não executa processos, não orquestra agentes e não substitui Portal, dashboards, Hub Console ou sistemas-fonte. Sua função é apresentar, contextualizar e navegar informações autorizadas, com proveniência e estado explícitos.

### 6. Estado

- Hierarquia conceitual e terminologia: **APPROVED** pelo CEO em 2026-11-25.
- Atualização documental: autorizada e registrada por adendos append-only.
- Diagramas gráficos existentes: não redesenhados nesta ação; regra de representação estabelecida para revisão/atualização documental subsequente.
- Implementação de produto/app/runtime: não autorizada.
- Testes e sincronização: não declarados.
**Critério de conclusão documental:** ADR, arquitetura, fonte do Visual Atlas, Skill operacional e Portal Spec devem convergir para esta hierarquia e não apresentar o AIO Atlas como produto independente.

## AIO-DO-VISUAL-ATLAS-FRESHNESS-001 — Mecanismo de Validade Documental por Fonte — 2026-11-25

**Origem e autoridade:** problema 03 identificado pelo CEO e ação imediata aprovada expressamente em 2026-11-25.
**Escopo:** especificação documental do mecanismo de validade/freshness e proveniência por fonte no AIO Digital Office — Visual Atlas.
**Modo:** manual/documental; preservação append-only.
**Identificador relacionado:** ATL-C06 — Freshness Observation; GAP-06 — Freshness.

### 1. Decisão arquitetural

O Visual Atlas não exibirá um selo global ou genérico de “atualizado”. A validade será avaliada **individualmente por fonte** e associada à afirmação, indicador ou material que depende dela. Cada consulta é uma observação pontual, com data/hora, versão, estado de acesso, proveniência e regra de expiração.

As fontes originais permanecem soberanas. O Visual Atlas apenas referencia e apresenta metadados autorizados; não altera fontes, não cria cópias autoritativas e não transforma ausência de consulta em confirmação de atualidade.

### 2. Registro obrigatório por fonte

Cada fonte deverá ter um registro próprio com os campos abaixo, quando aplicáveis:

A ausência de TTL não pode ser preenchida por inferência nem herdada automaticamente de outra fonte. Enquanto não houver TTL específico definido, a validade será **TTL NÃO DEFINIDO / VALIDADE INDETERMINADA**; a fonte não poderá receber o estado ATUAL NA CONSULTA.

### 3. Estados de consulta e regra de atribuição

**Precedência de segurança:** CONFLITO DE VERSÃO, ACESSO NEGADO e INDISPONÍVEL nunca podem ser mascarados por uma consulta anterior bem-sucedida. Se uma afirmação depender de várias fontes, exibir o estado de cada fonte; a afirmação não poderá ser apresentada como atual quando qualquer fonte obrigatória estiver desatualizada, em conflito, inacessível, indisponível, não consultada ou com validade indeterminada.

### 4. Política de TTL por fonte

1. Não existe TTL universal do Visual Atlas.
1. Cada fonte terá TTL próprio, expresso em minutos, horas ou dias, com justificativa baseada em volatilidade, impacto de erro, frequência de mudança, criticidade e capacidade de consulta.
1. O TTL é proposto pelo responsável pela preparação do registro e validado pelo owner/autoridade da fonte dentro de seu domínio. Exceções institucionais e mudanças de política permanecem sujeitas à autoridade do CEO.
1. O TTL deve ser registrado antes que a fonte possa ser classificada como ATUAL NA CONSULTA.
1. Mudança de volatilidade, criticidade, finalidade, owner, versão metodológica ou consequência de erro exige reavaliação do TTL.
1. TTL não é garantia de que a fonte não mudou durante a janela; significa somente que a última observação bem-sucedida ainda está dentro da janela de validade definida.
1. Não inventar valores para fontes sem classificação/owner/evidência. O registro deve mostrar TTL NÃO DEFINIDO até que o valor por fonte seja validado.
### 5. Ciclo de consulta e apresentação

1. Resolver a identidade e a fonte canônica; verificar autorização antes de ler metadados.
1. Consultar somente o escopo autorizado e registrar resultado, horário, versão e proveniência.
1. Comparar a versão observada com a versão previamente registrada, quando comparável.
1. Calcular expires_at usando o TTL específico da fonte.
1. Atribuir o estado pela tabela da seção 3; em dúvida, usar NÃO VERIFICADO ou VALIDADE INDETERMINADA.
1. Na abertura do material, reavaliar o prazo com base no timestamp e TTL registrados. Uma consulta vencida não pode permanecer visualmente “atual”.
1. Exibir junto à informação: fonte, versão, última consulta, validade até, estado e limitação relevante.
1. Manter histórico das observações; uma nova consulta não apaga nem sobrescreve o registro anterior.
1. Se houver múltiplas fontes obrigatórias, preservar o estado individual de cada uma e sinalizar a condição mais restritiva na afirmação dependente.
### 6. Atualização manual e futura automação

**Estado atual:** consulta manual/documental, conforme ferramentas e acessos efetivamente disponíveis. Não há conexão atualizada automatizada comprovada por este adendo.

**Evolução futura possível:** leitura conectada, webhook, polling ou outra atualização automatizada somente após contrato de leitura aprovado, owner designado, classificação e autorização por fonte/atributo, política de segurança, tratamento de falhas, custo/entitlement verificados e autorização técnica específica. Nenhuma dessas atividades está autorizada ou implementada por esta decisão.

A expiração pode ser calculada quando o material for aberto/consultado, sem exigir um job em segundo plano; isso é requisito de comportamento futuro, não declaração de runtime existente.

### 7. Critérios documentais de aceite

- Cada afirmação relevante aponta para uma ou mais fontes identificáveis.
- Cada fonte possui registro individual e TTL próprio ou aparece explicitamente com VALIDADE INDETERMINADA.
- Nenhuma fonte sem consulta bem-sucedida e TTL definido recebe ATUAL NA CONSULTA.
- Os estados de falha e conflito são visíveis e não são substituídos por selo genérico.
- Data/hora, versão, TTL, expires_at e proveniência podem ser rastreados.
- A expiração e a precedência entre múltiplas fontes estão definidas.
- Histórico de observações é preservado.
- A interface não afirma atualização contínua nem conexão automatizada sem evidência.
### 8. Disposição do GAP-06 e limites

- **Resolvido documentalmente nesta etapa:** lacuna de especificação do mecanismo de validade, estados, registro por fonte, TTL específico e regras de apresentação.
- **Permanece aberto:** inventário completo das fontes efetivamente usadas pelos dez materiais; atribuição/validação de TTL individual para cada fonte; confirmação de owners; contratos físicos e conectividade.
- **Não autorizado/não realizado:** integração, polling, webhook, sincronização automática, alteração de runtime/portal, testes técnicos, deployment ou serviço pago.
- **Critério para fechar a atribuição por fonte:** matriz completa de fontes dos dez materiais, com autoridade, owner, classificação, TTL aprovado, evidência de consulta e readback.
### 9. Estados desta atualização

- APPROVED: mecanismo documental aprovado pelo CEO em 2026-11-25.
- DOCUMENTED: esta especificação append-only.
- IMPLEMENTED: somente atualização documental; mecanismo em runtime não implementado.
- TESTED: não realizado.
- VERIFIED: depende do readback desta gravação.
- SYNCED: não realizado; nenhuma conexão ou sincronização externa foi configurada.
## AIO-DO-VISUAL-ATLAS-SECURITY-001 — Fronteiras de Autoridade e Isolamento de Acesso — 2026-11-25

**Origem:** problema 04 identificado e aprovado pelo CEO em 2026-11-25.
**Prioridade:** ALTA IMPORTÂNCIA.
**Escopo:** reforço documental de segurança do AIO Digital Office — Visual Atlas.
**Preservação:** adendo append-only; não substitui nem apaga decisões anteriores.

### 1. Decisão

Reafirmar e tornar operacional o princípio DEFAULT DENY. O Visual Atlas só poderá expor uma referência, metadado ou conteúdo quando existir autorização positiva, explícita, válida e verificável para o recurso e o atributo solicitados, considerando identidade, finalidade, escritório, projeto, classificação e política da fonte original.

A autorização da fonte original permanece soberana. O Atlas não concede, amplia, herda ou presume permissões. Autenticação, pertencimento a escritório, presença no menu, posse de link ou acesso a outro documento não equivalem a autorização para este recurso.

### 2. Proteção da existência e dos metadados

A proteção aplica-se ao conteúdo e também à existência do recurso. Sem autorização, o Atlas não deve revelar:

- existência ou ausência de documento;
- título, nome, descrição, resumo ou trecho;
- ID, URI, caminho, localização ou nome de arquivo;
- contagem de documentos, resultados, versões ou anexos;
- relações, vínculos, referências, dependências ou nomes de projetos;
- datas, owner, escritório, classificação ou outros metadados que permitam inferir informação protegida.
A resposta visível a um usuário não autorizado deve ser genérica e não enumerável, sem confirmar se o recurso existe. Resultados de busca, filtros, sugestões, breadcrumbs, contadores, previews, notificações, menus e mensagens de erro estão sujeitos à mesma regra.

### 3. Contexto obrigatório de autorização

Cada decisão deve ser tomada por recurso e atributo, considerando no mínimo:

1. principal/identidade autenticada e tipo de ator;
1. ação pretendida: descobrir referência, ler metadados ou abrir fonte;
1. finalidade declarada;
1. escritório/tenant ativo e vínculo autorizado;
1. projeto e escopo funcional autorizado;
1. recurso e atributo específico solicitado;
1. classificação atribuída pelo owner da fonte;
1. ACL/entitlement e política da fonte original;
1. aprovação humana específica, quando exigida;
1. versão, validade e estado de revogação da política e da autorização.
Contexto ausente, ambíguo, conflitante, expirado ou não verificável não pode ser completado por inferência.

### 4. Modelo de decisão e precedência

Reutilizar o modelo documental já descrito em ARCH-003 §6.2: RBAC + ABAC + capability grants, sem criar autoridade paralela.

- ALLOW: somente quando todos os controles aplicáveis retornarem evidência positiva.
- DENY: quando identidade, contexto, classificação, ACL, política ou regra da fonte negar o acesso.
- INDETERMINATE: quando a decisão não puder ser comprovada por falha, ausência de resposta, conflito ou insuficiência de evidência.
DENY e INDETERMINATE são fail-closed: não expõem conteúdo nem metadados protegidos. DENY prevalece sobre ALLOW; uma autorização de um escritório/projeto não é reutilizada automaticamente em outro. A permissão para abrir a fonte deve ser novamente validada na origem; a autorização para exibir uma referência não implica autorização para abrir o documento.

### 5. Isolamento entre escritórios e projetos

O contexto do escritório e do projeto deve integrar a chave de autorização de cada solicitação. Não pode haver:

- mistura de resultados entre escritórios/tenants;
- herança automática de acesso entre projetos;
- agregação de títulos, contagens ou relações de contextos diferentes sem autorização;
- cache compartilhado que devolva metadados autorizados para outro principal/contexto;
- fallback para um contexto mais amplo quando o contexto solicitado não puder ser validado.
Mudança de escritório, projeto, principal, finalidade, classificação, ACL ou política exige nova decisão de autorização. O escopo concedido deve ser mínimo e limitado ao recurso, atributos, ação, contexto e validade aprovados.

### 6. Revogação, cache e falhas

A validade da autorização é independente do TTL documental de freshness. Uma fonte pode estar documentalmente atual e, ainda assim, não estar autorizada para o usuário.

- Verificar autorização antes de qualquer leitura ou exposição de metadados.
- Não usar cache como prova de autorização vigente.
- Vincular qualquer cache futuro ao principal, escritório, projeto, recurso, atributo, finalidade, versão da política e validade.
- Invalidar/reavaliar após expiração, revogação, alteração de ACL, classificação, contexto ou política.
- Se a fonte ou o serviço de autorização estiver indisponível, retornar INDETERMINATE e não expor dados.
- Não registrar em logs acessíveis ao usuário não autorizado detalhes que revelem a existência do recurso.
### 7. Ownership e autoridade

- Owner da fonte: autoridade sobre conteúdo, classificação, ACL e autorização de exposição no domínio da fonte, conforme política institucional aplicável.
- AIO Digital Office: responsabilidade funcional pela experiência, índice e aplicação dos requisitos documentais do Atlas; não pode sobrepor a decisão da fonte.
- Hub Platform: somente serviços técnicos que venham a ser formalmente especificados e autorizados; não assume autoridade de negócio ou de conteúdo.
- CEO: autoridade final para decisões institucionais reservadas e mudanças de escopo; não substitui a autorização operacional exigida do owner da fonte.
A matriz de papéis não designa pessoas nem concede permissões. Owners individuais e delegações não confirmados permanecem NÃO INFORMADOS.

### 8. Critérios de aceite documental e cenários de validação futura

O desenho deverá satisfazer, no mínimo:

- usuário sem acesso não consegue inferir a existência do documento por busca, contagem, menu, URL, preview ou mensagem;
- usuário autorizado no escritório A não recebe automaticamente metadados no escritório B;
- usuário autorizado no projeto X não recebe automaticamente metadados no projeto Y;
- ausência de classificação, owner, ACL ou decisão válida resulta em DENY/INDETERMINATE;
- autorização para referência não concede abertura da fonte;
- revogação/expiração exige reavaliação e impede reutilização de autorização antiga;
- falha do serviço de autorização ou da fonte não produz fallback permissivo;
- metadados de recursos restritos não vazam por cache, agregação, relações ou observabilidade.
Estes são critérios documentais para validação futura. Nenhum teste técnico é declarado executado.

### 9. Relação com decisões e registros existentes

Este adendo reforça, sem substituir:

- ARCH-003: INV-05 e INV-06; ATL-C03 Source Authorization; ATL-C04 Read-only Source Metadata; §6.1 taxonomia; §6.2 modelo lógico de autorização; SEC-01 e SEC-02.
- AIO-HUB-GOVERNANCE-SECURITY: RBAC + ABAC + capability grants, fail-closed, revogação e segregação.
- AIO-DO-VISUAL-ATLAS-FRESHNESS-001: validade documental por fonte, que é distinta da autorização de acesso.
### 10. Disposição e estados

- APPROVED: diretriz documental de segurança aprovada pelo CEO em 2026-11-25.
- DOCUMENTED: especificação append-only a registrar nos documentos indicados.
- IMPLEMENTED: não implementado em runtime.
- TESTED: não testado tecnicamente.
- VERIFIED: depende de readback das gravações.
- SYNCED: não declarado; nenhuma integração ou sincronização foi configurada.
- Pendências posteriores: designação formal dos owners; contratos físicos; implementação e testes de isolamento; evidência de enforcement na fonte e em todas as superfícies de descoberta.
## AIO-DO-VISUAL-ATLAS-NAV-001 — Experiência Integrada de Navegação — 2026-11-25

**Origem:** Problema 05 identificado pelo CEO e aprovado para resolução documental em 2026-11-25.
**Prioridade:** IMPORTANTE.
**Escopo:** especificação funcional da experiência integrada do AIO Digital Office — Visual Atlas.
**Modo:** documental, append-only. Implementação reservada a fase posterior.

### 1. Problema e objetivo

O menu conversacional atual permite abrir materiais por comandos, mas isso não comprova uma aplicação com navegação persistente, continuidade entre visitas, busca, histórico de visualização ou atualização automática. A experiência futura deverá funcionar como uma interface única e coerente, sem depender de comandos de conversa para cada deslocamento.

O objetivo é transformar o acesso aos dez materiais em uma experiência navegável e contextual, preservando as fontes canônicas e as regras de autorização, proveniência e validade documental já aprovadas.

### 2. Hierarquia e limites

- Capacidade transversal: Inteligência Visual e Navegação (referência histórica: “AIO Atlas”).
- Instância documental: **AIO Digital Office — Visual Atlas**.
- Interface subordinada: **Menu de Navegação do Visual Atlas**.
- Os dez materiais continuam sendo destinos/conteúdos documentais da mesma instância; não são dez módulos ou aplicações.
- O Visual Atlas é uma camada de apresentação e navegação, não uma nova fonte de verdade, sistema de registro, orquestrador, autoridade de aprovação ou cópia soberana dos documentos.
- A fonte original permanece soberana. A interface deve apresentar referências e conteúdo somente dentro das permissões efetivas da fonte.
### 3. Modelo funcional da experiência futura

**3.1 Estrutura persistente**

- Cabeçalho persistente com identidade “AIO Digital Office — Visual Atlas”, contexto do escritório/projeto ativo e controles globais.
- Navegação lateral ou painel de índice persistente, recolhível, com os dez materiais na ordem canônica 01–10.
- Área principal de conteúdo para o material selecionado.
- Breadcrumbs que mostrem o caminho de contexto autorizado, sem revelar metadados de recursos não autorizados.
- Controles consistentes de Menu, Anterior e Próximo; navegação circular 01↔10 conforme catálogo canônico.
- Estado visual inequívoco do material ativo e indicação de carregamento, erro ou indisponibilidade.
**3.2 Retorno ao contexto**

- Ao sair de um material para busca, menu ou outro destino e retornar, preservar o contexto de navegação quando ainda autorizado: material, seção/âncora e posição de leitura, quando tecnicamente viável.
- Oferecer “Continuar de onde parei” e “Voltar ao resultado anterior” apenas quando houver estado válido e autorização atual.
- Mudança de escritório, projeto, identidade ou permissão invalida a restauração automática do contexto anterior até nova autorização.
- Não usar histórico ou cache como prova de permissão.
**3.3 Histórico de visualização**

- Prever área “Recentes” com materiais efetivamente abertos, data/hora da última visualização e ponto de retorno disponível.
- Separar histórico pessoal de histórico compartilhado; o padrão proposto é pessoal e vinculado à identidade autenticada.
- Registrar somente metadados mínimos necessários à continuidade. Não copiar conteúdo dos documentos para o histórico.
- Respeitar retenção, privacidade, segregação entre escritórios/projetos e autorização por recurso.
- Histórico indisponível ou não autorizado não deve impedir a navegação normal.
**3.4 Busca**

- Busca global nos dez materiais e, somente quando houver contrato e autorização próprios, em metadados/conteúdo das fontes vinculadas.
- Resultados devem indicar material, seção, trecho permitido e estado documental da fonte, com navegação direta ao ponto autorizado.
- Filtros e sugestões não podem revelar existência, títulos, contagens ou metadados de recursos sem autorização.
- Distinguir “nenhum resultado”, “busca parcial”, “fonte não consultada”, “acesso negado” e “serviço indisponível”; não converter falha em resultado vazio.
- A busca não altera nem substitui a fonte original.
**3.5 Atualização e validade**

- Distinguir atualização da interface, atualização do índice e atualização da fonte original.
- A experiência poderá verificar fontes ao abrir/atualizar um material e apresentar estado por fonte conforme AIO-DO-VISUAL-ATLAS-FRESHNESS-001.
- “Atualização automática” futura deverá ser especificada por fonte, evento, frequência/TTL, owner, autorização, custo, falha, observabilidade e mecanismo de revogação.
- Não exibir selo global “atualizado”; não prometer tempo real ou sincronização contínua sem evidência.
- Sem contrato, conexão e autorização técnica, manter atualização manual/sob demanda e declarar a última consulta conhecida.
### 4. Estados de interface e tratamento de erros

A interface deverá prever, no mínimo:

- **CARREGANDO:** solicitação em andamento, sem apresentar conteúdo antigo como atual.
- **DISPONÍVEL:** material carregado e autorização válida.
- **SEM RESULTADOS:** consulta concluída sem correspondências autorizadas.
- **RESULTADOS PARCIAIS:** parte das fontes não pôde ser consultada; indicar a limitação sem expor itens protegidos.
- **ACESSO NEGADO:** resposta genérica, sem confirmar existência ou ausência do recurso.
- **INDETERMINADO:** autorização não comprovada; fail-closed.
- **FONTE INDISPONÍVEL:** fonte ou serviço não respondeu; permitir tentar novamente sem fallback permissivo.
- **DESATUALIZADO / VALIDADE INDETERMINADA:** apresentar estado da fonte e horário da última consulta, sem selo global.
- **CONFLITO DE VERSÃO:** interromper afirmações dependentes da fonte conflitante e apontar necessidade de reconciliação.
- **SESSÃO EXPIRADA:** solicitar autenticação novamente, sem restaurar conteúdo protegido antes de revalidar permissões.
- **ERRO DE NAVEGAÇÃO / DESTINO NÃO RESOLVIDO:** oferecer retorno seguro ao menu, sem inventar rota ou confirmar recurso protegido.
- **ERRO DE REDE / TEMPO ESGOTADO:** permitir nova tentativa e preservar contexto apenas se isso não comprometer segurança ou validade.
Mensagens ao usuário devem ser claras e acionáveis, mas genéricas quando detalhes puderem revelar a existência de recursos. Logs técnicos, quando futuramente autorizados, devem ter acesso segregado e não podem vazar metadados para usuários não autorizados.

### 5. Critérios de aceite documental para a fase de implementação

1. O usuário consegue percorrer os dez materiais em uma interface única, com menu persistente e Anterior/Próximo coerentes com o catálogo canônico.
1. O usuário consegue retornar ao material, seção e contexto anterior quando a sessão e a autorização ainda forem válidas.
1. Existe especificação de histórico pessoal de visualização, com minimização de dados, retenção e segregação definidas.
1. A busca diferencia ausência de resultados de falha, acesso negado, indisponibilidade e resultado parcial.
1. Cada resultado de busca e cada abertura respeitam autorização por recurso/atributo e a autoridade da fonte original.
1. Os estados de validade documental são exibidos por fonte, sem selo global de atualização.
1. Falhas de fonte, autorização, rede ou sessão operam em fail-closed e não expõem conteúdo ou metadados protegidos.
1. A interface não cria cópia soberana, rota inventada, integração presumida ou promessa de atualização contínua.
1. A hierarquia Capacidade transversal → Instância Visual Atlas → Interface Menu permanece explícita.
1. Os dez IDs, nomes, ordem e destinos continuam vinculados ao catálogo canônico §127.2.
### 6. Referência “Blend Clubs”

O CEO indicou “Blend Clubs” como referência de consistência para a experiência. A busca realizada nas fontes Notion consultadas não localizou uma especificação, URL ou registro que identifique precisamente essa referência. O nome fica preservado como referência fornecida, mas seus padrões visuais/funcionais não são presumidos nem copiados nesta especificação. A comparação detalhada dependerá da identificação da referência exata na fase de design.

### 7. Fases e limites de autorização

- **Fase atual — especificação documental:** aprovada e autorizada. Inclui requisitos, estados, critérios de aceite e alinhamento das fontes documentais.
- **Fase posterior — design detalhado/protótipo:** não iniciada nesta atualização; deverá respeitar os requisitos aqui registrados e a governança vigente.
- **Fase posterior — implementação, integração, persistência, busca indexada, atualização automática e testes:** não autorizada por esta decisão. Exige escopo técnico, contratos, owners, segurança, custos/entitlements e autorização específica do CEO.
- Não alterar Portal, Base44, código, rotas, runtime, integrações ou produção nesta etapa.
### 8. Estados desta atualização

- **APPROVED:** resolução documental e especificação da experiência aprovadas pelo CEO em 2026-11-25.
- **DOCUMENTED:** adendo append-only registrado nesta etapa.
- **IMPLEMENTED:** não implementado em aplicação/runtime.
- **TESTED:** não testado tecnicamente.
- **VERIFIED:** readback pós-gravação confirmado em 2026-11-25; o registro AIO-DO-VISUAL-ATLAS-NAV-001 e seus requisitos principais foram recuperados nesta página.
- **SYNCED:** não realizado; nenhuma sincronização ou integração foi configurada.
**Próxima ação documental:** manter esta especificação como requisito canônico da navegação do Visual Atlas e, quando a fase de design for autorizada, produzir o desenho de telas/fluxos e a matriz de estados sem iniciar implementação.

## AIO-DO-VISUAL-ATLAS-EVOLUTION-001 — Direção de Evolução, Capacidades e Arquitetura Lógica — 2026-11-25

**Autoridade:** CEO — aprovação expressa nesta conversa em 2026-11-25.
**Escopo:** evolução conceitual e documental do AIO Digital Office — Visual Atlas.
**Prioridade:** IMPORTANTE.
**Modo:** manual/documental; sem implementação, integração, deploy, alteração de fontes ou ativação operacional.

### 1. Decisão central de posicionamento

O maior potencial do Visual Atlas não está em produzir dez imagens isoladas, mas em construir uma **interface de inteligência sobre o conhecimento do AIO Digital Office**: um mapa vivo da organização capaz de explicar estrutura, relações, dependências, fontes oficiais, decisões abertas, gargalos e impactos potenciais de mudanças.

O Atlas será responsável pela **experiência de navegação e pelo índice de referência**, não pela propriedade dos dados. As fontes originais e os sistemas de origem continuam soberanos sobre seus dados, documentos, registros, versões e permissões. O Atlas não cria uma fonte de verdade concorrente.

O Atlas poderá localizar, relacionar, contextualizar, analisar e explicar. Não poderá, por conta própria, executar alterações, aprovar decisões, alterar infraestrutura ou substituir a autoridade do CEO, dos módulos, dos owners ou das fontes originais.

### 2. Capacidades de evolução aprovadas

O CEO aprova as seguintes capacidades como direção de produto e trabalho de especificação:

1. **Mapa de Conhecimento:** representar entidades, conceitos, capacidades, módulos, projetos, ferramentas, documentos, decisões e suas relações, com proveniência e distinção entre relações confirmadas e inferidas.
1. **Navegação Inteligente por Contexto:** adaptar descoberta e navegação ao contexto autorizado — escritório, projeto, módulo, assunto, entidade ou documento — preservando a hierarquia e o acesso à fonte original.
1. **Dependency Intelligence:** identificar e explicar dependências entre projetos, ferramentas, módulos, contratos, recursos e entregas; destacar relações críticas, bloqueios e possíveis efeitos em cadeia, sempre com evidência e grau de confiança.
1. **Evidence Explorer:** explorar evidências, fontes, decisões, entregáveis, estados, versões e vínculos de comprovação; permitir rastrear por que uma afirmação ou status é apresentado.
1. **Análise de Arquitetura e Impacto:** antes de qualquer alteração proposta em infraestrutura, analisar quais módulos, projetos, ferramentas, contratos, interfaces, documentos, permissões e entregas poderão ser afetados. Produzir explicação de impacto, dependências, riscos, incertezas e opções — sem executar a mudança nem aprová-la.
Relações inferidas devem ser identificadas como inferidas/hipóteses; relações confirmadas exigem evidência rastreável. Ausência de evidência não equivale a inexistência de relação.

### 3. Arquitetura lógica futura — oito camadas

A arquitetura lógica recomendada e aprovada como direção conceitual é:

1. **Camada de Experiência:** interface executiva e contextual, visualizações, painéis, pesquisa e interação.
1. **Camada Atlas de Navegação:** navegação persistente, rotas, contexto, breadcrumbs, histórico e descoberta.
1. **Camada de Entidades e Relações:** catálogo lógico de entidades, relações, conexões, dependências e grafo de conhecimento.
1. **Camada de Catálogo e Referência das Fontes Canônicas:** índice de referência, Source IDs, escopo, autoridade, localização lógica e vínculo com fontes oficiais.
1. **Camada de Leitura Autorizada, Contratos e Proveniência:** leitura somente conforme autorização efetiva, contratos de acesso, linhagem, origem, transformação e evidência.
1. **Camada de Versões, Auditoria, Validade e Verificação:** histórico de versões, eventos auditáveis, freshness por fonte, estados de consulta, verificação e conflitos.
1. **Camada de Identidade, Permissões, Isolamento e Política:** identidade, escritório/tenant, projeto, classificação, autorização por recurso e atributo, segregação e política fail-closed.
1. **Camada de Sistemas de Origem (Source Systems):** Notion, Dropbox, GitHub e fontes próprias dos projetos, além de outros sistemas que venham a ser aprovados e conectados.
A representação em oito camadas é uma **arquitetura lógica proposta para o futuro produto**. Não é baseline técnico aprovado, arquitetura física, topologia de implantação, autorização de conectores ou decisão de tecnologia. Não determina banco de dados, stack, serviços, APIs, cache, indexadores ou infraestrutura.

### 4. Fronteiras de propriedade e autoridade dos dados

- O Atlas é dono da experiência de navegação e do índice de referência que vier a ser definido, não dos dados originais.
- Cada Source System mantém ownership, autoridade, política de acesso, ciclo de vida e versão de seus próprios dados.
- O índice do Atlas deve apontar para a fonte e registrar referência/proveniência; não deve substituir a fonte nem se tornar repositório soberano por cópia.
- Qualquer leitura depende de autorização vigente da fonte e das políticas do AIO Digital Office.
- Acesso ao índice, ao título, à existência, às relações e aos metadados também está sujeito às regras de segurança e proteção de existência já aprovadas.
- Cache, histórico, grafo, índice ou evidência previamente consultada nunca substituem autorização atual.
- A perda de conexão, falha de autorização ou incerteza deve operar em fail-closed, sem fallback permissivo.
- Nenhuma capacidade de análise concede permissão para escrever, alterar, publicar, executar ou aprovar.
### 5. Evolução do produto — cinco etapas próprias do Atlas

O CEO aprova a seguinte proposta de progressão do produto:

- **N1 — Atlas Documental:** conjunto documental organizado, catálogo canônico, materiais, proveniência básica e navegação inicial.
- **N2 — Atlas Reestruturado:** experiência integrada e consistente, navegação persistente, retorno ao contexto, busca e histórico conforme requisitos aprovados.
- **N3 — Atlas Inteligente:** mapa de conhecimento, navegação contextual e relações entre entidades, com distinção entre informação confirmada e inferida.
- **N4 — Atlas Evidence-Driven:** Evidence Explorer, rastreabilidade de afirmações e estados, evidências, versões, validade e Dependency Intelligence sustentados por fontes.
- **N5 — Atlas Integrado:** leitura autorizada e integração governada com Source Systems aprovados, análise de impacto e atualização conforme contratos e políticas específicos.
Esses níveis N1–N5 constituem uma **escala de evolução do produto Visual Atlas**. Não alteram, substituem nem se confundem com A1 ou qualquer escala institucional de maturidade do AIO Digital Office. Não representam estado atual atingido, nem aprovam automaticamente gates, conectores ou implementação de cada etapa.

### 6. Regras de qualidade e critérios para evolução

- Cada entidade e relação deverá ter identificador, tipo, origem, escopo, estado de confirmação, evidência e data/versão quando disponíveis.
- Distinguir fato de fonte, inferência, hipótese, recomendação e decisão aprovada.
- Cada resultado de análise deve indicar fontes consultadas, fontes não consultadas, limitações, validade e incerteza.
- A análise de impacto deverá listar elementos potencialmente afetados e explicar a relação causal ou a dependência que sustenta cada item.
- Não afirmar impacto confirmado quando houver apenas proximidade temática ou inferência não validada.
- Não classificar uma dependência como bloqueadora sem evidência ou regra explicitada.
- Nenhuma alteração deve ser aplicada pelo Atlas; a saída é informativa e consultiva para decisão humana.
- Respeitar as decisões já registradas sobre catálogo único, navegação, freshness, DEFAULT DENY, RBAC + ABAC + capability grants, isolamento entre escritórios/projetos e soberania das fontes.
- A aprovação desta direção não declara capacidades implementadas, testadas, verificadas tecnicamente ou sincronizadas.
### 7. Ação imediata autorizada

**AÇÃO IMEDIATA:** consolidar esta direção em um blueprint documental do Visual Atlas, incluindo mapa de capacidades, arquitetura lógica de oito camadas, fronteiras de ownership dos dados, dependências entre capacidades e roadmap N1–N5. Em seguida, reconciliar o blueprint com a fonte canônica, a decisão de posicionamento, ARCH-003, Skill operacional e Change Register.

**RESPONSÁVEL:** apoio de documentação/arquitetura do AIO Digital Office; autoridade e aprovação final: CEO. Owner técnico por camada: NÃO INFORMADO / A DEFINIR.

**CRITÉRIO DE CONCLUSÃO:** blueprint registrado e lido de volta nas fontes documentais pertinentes; cinco capacidades descritas; oito camadas e fronteiras de dados explícitas; N1–N5 separados da maturidade A1; dependências e critérios de evolução identificados; nenhum estado técnico indevidamente declarado.

**PRAZO:** não definido.

**DEPENDÊNCIAS:** inventário de entidades e fontes canônicas; identificação de owners e contratos; matriz de autorização por escritório/projeto/fonte; confirmação de quais Source Systems poderão ser consultados em fases futuras.

### 8. Limites de autorização

Esta aprovação autoriza a consolidação e reconciliação documental da direção de evolução. Não autoriza:

- implementação de software, protótipo executável, banco, grafo, indexador ou runtime;
- criação de conectores, credenciais, integrações, sincronização ou ingestão;
- leitura adicional de fontes fora das permissões já concedidas;
- escrita em sistemas de origem ou alteração de infraestrutura;
- contratação, gasto, serviço pago, publicação ou deploy;
- promoção automática de N1–N5 ou declaração de baseline técnico.
Cada fase futura deverá ter escopo, dependências, riscos, custos/entitlements, controles e autorização específica do CEO.

### 9. Estados

- **APPROVED:** direção de evolução, cinco capacidades, arquitetura lógica conceitual de oito camadas, princípio de ownership dos dados e escala N1–N5 aprovados pelo CEO em 2026-11-25.
- **DOCUMENTED:** registro append-only desta decisão.
- **IMPLEMENTED:** não implementado.
- **TESTED:** não testado tecnicamente.
- **VERIFIED:** readback pós-gravação confirmado em 2026-11-25; capacidades, oito camadas, N1–N5, distinção de A1 e fronteira de ownership recuperados nesta fonte.
- **SYNCED:** não realizado.
**Registro relacionado:** AIO-DO-VISUAL-ATLAS-NAV-001 — Experiência Integrada de Navegação — 2026-11-25.

## Adendo de reconciliação editorial R7 — contagem dos findings — 2026-11-25

**Origem:** reconciliação executada por autorização expressa do CEO em 2026-11-25, com leitura da matriz nominal da §12 e do registro AIO-DO-ATLAS-CLOSE-001 §24.

A matriz nominal da §12 contém 18 findings. A contagem correta das linhas individuais é:

- **12 RESOLVED DOCUMENTALLY:** CTO-01, CTO-02, SEC-03, SEC-04, UX-01, UX-03, UX-04, QA-01, QA-02, QA-03, QA-04 e QA-05.
- **6 PARTIALLY RESOLVED:** CTO-03, CTO-04, SEC-01, SEC-02, SEC-05 e UX-02.
- **0 TECHNICALLY CLOSED.**
A frase anterior da §12 que declarava “10 findings resolvidos documentalmente; 8 parcialmente resolvidos” não corresponde à classificação das linhas nominais e fica **SUPERADA PARA FINS DE CONTAGEM ATUAL** por este adendo. A tabela nominal não é alterada; a versão histórica permanece preservada. Nenhum finding é criado, removido ou renumerado.

A revisão detalhada R1–R7, a reconciliação dos dez GAPs, as dependências e a declaração de fechamento documental estão em AIO-DO-ATLAS-CLOSE-001 — Fechamento Documental dos Findings Parciais — v0.1.

**Estados:** DOCUMENTED — adendo append-only; APPROVED — execução documental autorizada pelo CEO em 2026-11-25; IMPLEMENTED — somente registro documental; TESTED — não realizado; VERIFIED — readback pendente; SYNCED — não realizado. A baseline técnica permanece NOT READY / NOT APPROVED.

## Readback do adendo R7 — 2026-11-25

- A página foi recuperada após a gravação; o adendo R7 e a contagem 12 + 6 + 0 foram localizados.
- **VERIFIED — READBACK DOCUMENTAL** quanto à presença do adendo.
- Verificação nativa do Notion: unverified. Não equivale a auditoria independente ou validação técnica.
- IMPLEMENTED: somente registro documental. TESTED: não realizado. SYNCED: não declarado.
## Adendo R3 — autoridade e fonte operacional do MMI — 2026-11-25

A reconciliação adicional localizou AIO Digital Office — MMI Global Operational Specification & Executive Dashboard v1.1 — 2026-11-24.

Esta fonte complementa ARQ-001 §28: Notion é a fonte canônica documental/registro do MMI, estruturada em Evidence Matrix 210, Domain Scorecard 98, Module Calculator 14, Global Calculator 1 e painel executivo. A baseline registrada é 14/14 módulos N3 documental aprovado; 70/210 células D01–D05 aprovadas; 140/210 células D06–D15 são gates futuros N4–N6. O MMI percentual permanece NÃO CALCULADO / NÃO PUBLICÁVEL; 490 critérios NOT VERIFIED e 0/98 domínios elegíveis.

A especificação registra que fórmulas nativas estão configuradas, mas o readback retorna referências formulaResult:// sem valores numéricos interpretáveis; funcionamento NÃO TESTADO / NÃO VERIFICADO por leitura independente.

**Correção de proveniência:** a fonte canônica operacional documental é Notion; “runtime externo não identificado” não deve ser confundido com ausência de fonte de registro. Owner operacional nominal continua NÃO IDENTIFICADO; não inferir a partir do autor/owner do documento. Nenhum runtime independente foi comprovado.

Referência de fechamento: AIO-DO-ATLAS-CLOSE-001 — Fechamento Documental dos Findings Parciais — v0.1.

## Readback do adendo R3 — 2026-11-25

- O adendo R3 foi recuperado após a gravação e a fonte AIO-MMI-GLOBAL-OPS-001 v1.1 foi localizada no texto.
- **VERIFIED:** readback documental do adendo R3 concluído.
- Verificação nativa Notion: unverified; sem teste funcional, revisão independente ou prova de runtime.

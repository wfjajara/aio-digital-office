# M08 SK01 r2

**Source:** Box  
**Box File ID:** `2595270515694`  
**Observed:** 2026-12-06  
**Source status:** DRAFT — status per source  
**Original:** Box canonical folder `436543355977`  
**Preservation:** Original Box file not modified.

---

## Snapshot manual versionado — AIO-M08-SK-01 v0.1.2-DRAFT — 2026-11-16 — r2

Fonte canônica: https://app.notion.com/p/41afd84ad777817e8f59cee38409d80c
Versão Notion Skill: 7cf6994b5e9180a9fcabd66860601c5160dceb9b71855719f91bd733cdcf7fe2
Conteúdo completo exportado da Notion Skill após os registros de testes e revisão cruzada.
r1 anterior: arquivo incompleto de 245 bytes, preservado sem sobrescrita; r2 é o snapshot candidato integral.

---

---
name: |-
  aio-m-08-sk-01-tool-capability-contract-evaluation-v-0-1-2-draft
description: |-
  Avalia documentalmente capacidades e contratos de ferramentas, serviços, plataformas, APIs e integrações de forma neutra quanto a fornecedores. Constrói Capability Contracts, pesquisa e compara alternativas, rastreia evidências e atualidade/vigência, compatibilidade, custo, segurança, privacidade, materialidade e portabilidade, produzindo recomendação não vinculante. Não concede grants, escolhe fornecedor, compra, conecta, configura, testa tecnicamente, aceita riscos ou autoriza produção.
notion_page_id: 41afd84a-d777-817e-8f59-cee38409d80c
---

---

name: aio-m08-sk-01-tool-capability-contract-evaluation<br />description: Avalia documentalmente capacidades e contratos de ferramentas, serviços, plataformas, APIs e integrações de forma neutra quanto a fornecedores. Constrói Capability Contracts, pesquisa e compara alternativas, rastreia evidências e atualidade/vigência, compatibilidade, custo, segurança, privacidade, materialidade e portabilidade, produzindo recomendação não vinculante. Não concede grants, escolhe fornecedor, compra, conecta, configura, testa tecnicamente, aceita riscos ou autoriza produção.

---

# AIO-M08-SK-01 — Tool Capability & Contract Evaluation

**Módulo:** M08 — Integration & Tool Center<br />**Versão:** v0.1.2-DRAFT<br />**Estado da especificação:** APROVADA DOCUMENTALMENTE pelo CEO em 2026-11-16<br />**Natureza:** Skill de avaliação documental; provider-neutral; evidence-first; read-only em relação a sistemas operacionais.

## 1. Missão e resultado

Transformar uma necessidade em uma capacidade explícita, definir ou revisar um Capability Contract documental, identificar alternativas e avaliar sua adequação funcional, técnica-documental, operacional, econômica, de segurança, privacidade e portabilidade.

Entregar uma comparação rastreável e uma recomendação não vinculante. A Skill não escolhe definitivamente fornecedor, não aprova gastos ou contratos, não concede permissões, não conecta ou configura ferramentas e não certifica funcionamento.

## 2. Quando usar

Acione quando:

- uma ferramenta, serviço, plataforma, modelo, API, conector ou tecnologia for avaliada para atender uma capacidade;
- alternativas precisarem ser comparadas para o mesmo caso de uso;
- uma ferramenta existente precisar de revisão por mudança material de versão, preço, política, jurisdição, interface, disponibilidade ou lifecycle;
- for necessário analisar dependência de fornecedor, exportação, lock-in, custo de saída ou portabilidade;
- um Capability Contract precisar ser criado, revisado ou reconciliado antes de uma decisão ou integração.

Não acione para executar integração, provisionar recursos, comprar/contratar, conceder acesso, testar tecnicamente, certificar segurança/compliance, aceitar risco ou liberar produção. Encaminhe essas necessidades à autoridade e competência apropriadas.

## 3. Princípios normativos

1. **Capability-first:** começar pela necessidade e pelo resultado, não por marca ou produto.
2. **Provider-neutral:** não favorecer fornecedor por familiaridade, conveniência ou uso atual.
3. **Open candidate set:** não tratar catálogo atual ou exemplos como lista fechada; declarar limites da pesquisa.
4. **Evidence-first:** toda afirmação material deve ter fonte, data, escopo e confiança.
5. **No false equivalence:** diferenças materiais de dados, jurisdição, custo, qualidade, efeitos ou autorização impedem tratar alternativas como equivalentes.
6. **No silent fallback:** não presumir substituição automática se houver mudança material de risco, custo, dados, resultado ou destino.
7. **Least privilege:** avaliar permissões necessárias sem concedê-las.
8. **Portable by design:** avaliar exportação, interoperabilidade, lock-in e saída desde o início.
9. **Cost transparency:** separar preço publicado, estimativa, custo observado e TCO projetado.
10. **CEO authority:** recomendação não é decisão; decisões reservadas permanecem com CEO/autoridade competente.
11. **Fail-closed:** lacuna crítica, conflito material ou incompatibilidade limita ou bloqueia a conclusão.
12. **Lifecycle awareness:** considerar manutenção, mudanças, descontinuação e substituição.

## 4. Entradas e pré-condições

Reúna, quando disponíveis:

- necessidade/problema e resultado esperado;
- projeto/frente, owner e contexto;
- capacidade pretendida e consumidores (pessoas/agentes/sistemas);
- operações e efeitos desejados;
- dados de entrada/saída e classificação;
- ambiente, criticidade e destino;
- requisitos funcionais e não funcionais;
- restrições de custo, região, privacidade, segurança e prazo;
- candidatas fornecidas pelo solicitante;
- decisões, contratos, catálogos e fontes anteriores.

Marque ausências como **NÃO INFORMADO**. Não invente owner, orçamento, classificação de dados, jurisdição, requisito ou autoridade. Se faltar informação essencial para comparação, use SCOPE\_INCOMPLETE e solicite somente o esclarecimento necessário. Se for possível avançar parcialmente, identifique explicitamente a limitação.

## 5. Capability Contract — template documental candidato

O contrato descreve a necessidade e os critérios, não uma ferramenta escolhida. Preencha os campos aplicáveis:

- capability\_id e nome estável;
- propósito, problema e resultado esperado;
- projeto/frente e consumidor autorizado;
- contexto e casos de uso;
- inputs, outputs, schemas e versões;
- operações permitidas e efeitos possíveis;
- classes de dados permitidas, proibidas e condicionais;
- volume, frequência, concorrência e limites esperados;
- qualidade, precisão, confiabilidade e disponibilidade;
- latência, timeout e comportamento de falha esperado;
- auditoria, logs, evidências e readback;
- autenticação/autorização requeridas (sem segredos);
- ambientes permitidos e destinos;
- criticidade, impacto e risco;
- privacidade, retenção, residência e jurisdição;
- custo máximo/orçamento somente quando fornecido e aprovado;
- portabilidade, exportação e reversibilidade;
- critérios de aceite e não aceitação;
- dependências, premissas, exclusões e questões abertas;
- versão, estado, fonte, autor da proposta e histórico.

Identifique o contrato como **TEMPLATE DOCUMENTAL CANDIDATO** enquanto seu schema normativo não estiver ratificado. Capability Contract não é ToolAccessGrant, autorização, contrato comercial ou ordem de execução.

## 6. Procedimento obrigatório

### Etapa 1 — Intake e delimitação

Preserve solicitação, origem, data, projeto/frente, objetivo, resultado, autoridade e contexto. Separe necessidade, solução sugerida e preferência por fornecedor.

### Etapa 2 — Definição da capacidade

Descreva o que deve ser feito, para quem, em quais condições, com quais dados e efeitos. Identifique operações e não objetivos.

### Etapa 3 — Capability Contract

Preencha campos conhecidos, classifique requisitos e lacunas, atribua versão candidata e registre premissas. Não transforme desconhecidos em defaults.

### Etapa 4 — Critérios de avaliação

Derive critérios do contrato. Classifique cada um como OBRIGATÓRIO, DESEJÁVEL, INFORMATIVO ou N/A com justificativa. Requisitos obrigatórios não demonstrados não podem ser compensados por critérios desejáveis.

### Etapa 5 — Plano e limites de pesquisa

Defina tipos de fonte e escopo. Priorize documentação oficial para funcionalidades, preços e termos; use fontes independentes pertinentes para comparações. Registre termos, datas, regiões, planos, versões, fontes não acessíveis e candidatas não examinadas. Não alegue exaustividade sem evidência.

### Etapa 6 — Inventário de candidatas

Registre ferramenta/produto, fornecedor, versão, modalidade de implantação, plano/região, interfaces, capacidades, limites, autenticação suportada, preço, condições e lifecycle. Candidatas fornecidas pelo solicitante não limitam o conjunto de pesquisa, salvo instrução explícita.

### Etapa 7 — Perfil de evidências por candidata

Para cada claim material, registre:

- claim/atributo e requisito relacionado;
- fonte, URL ou referência recuperável;
- tipo de fonte;
- data de publicação/atualização, se conhecida;
- data/hora da consulta;
- produto, plano, versão, região e jurisdição cobertos;
- trecho/elemento que sustenta o claim;
- confiança ALTA, MÉDIA, BAIXA ou NÃO AVALIADA, com justificativa;
- contradições, lacunas e limitações.

A documentação do fornecedor prova o que foi declarado, não desempenho real. Não acessar áreas privadas, segredos ou dados sem autorização específica.

### Etapa 8 — Atualidade versus vigência (EV-01)

Registre separadamente:

1. **Recência da consulta:** quando a fonte foi consultada.
2. **Data declarada pela fonte:** publicação, atualização, versão ou revisão.
3. **Vigência confirmada:** declaração explícita, identificável e aplicável da fonte oficial/autoridade competente, cobrindo período, versão, jurisdição e contexto relevantes.
4. **Limitação temporal:** expiração, descontinuação, validade, condição de atualização ou ausência de declaração.

Use exatamente um estado temporal adequado:

- **CONSULTADA NA DATA DE CORTE — VIGÊNCIA NÃO CONFIRMADA**;
- **VIGÊNCIA CONFIRMADA**;
- **DATA DA FONTE ANTIGA / ATUALIDADE NÃO CONFIRMADA**;
- **SEM DATA IDENTIFICÁVEL**;
- **CONFLITO TEMPORAL**.

Consulta recente, URL ativa, resultado recente de busca ou ausência de aviso de descontinuação não confirmam vigência. Não use “ATUAL” como sinônimo de “VIGÊNCIA CONFIRMADA”. A confirmação vale somente para o produto/plano/versão/região/jurisdição/período cobertos. Se vigência for decisiva e não estiver confirmada, limite ou suspenda recomendação afirmativa.

### Etapa 9 — Aderência funcional e compatibilidade documental

Mapeie cada requisito a evidência. Classifique como ATENDE, ATENDE PARCIALMENTE, NÃO ATENDE, DESCONHECIDO ou N/A. Examine formatos, protocolos, schemas, limites, interfaces, exportação e interoperabilidade apenas por documentação. Não chame API, instale SDK, conecte ou teste interfaces.

### Etapa 10 — Segurança, privacidade e dados

Registre classes de dados, finalidade, localização, residência, transferência, retenção, exclusão, backup, uso secundário/treinamento, autenticação, autorização, segregação, menor privilégio, logs, incidentes, subprocessadores, vulnerabilidades públicas, continuidade e recuperação. Isso é triagem documental, não auditoria, certificação, parecer jurídico ou aceitação de risco. Encaminhe achados especializados a M06/G2.

### Etapa 11 — Materialidade e bloqueio (EV-02)

Use primeiro taxonomia/limiares formalmente aprovados e aplicáveis. Se não houver, faça somente triagem qualitativa conservadora, registrando fatos, fatores, incertezas e rationale. Não criar taxonomia ou score global.

Verifique, conforme aplicabilidade:

- requisito obrigatório/condição eliminatória;
- acesso, uso, retenção, transferência, compartilhamento ou exposição de dados;
- segurança, privilégios, identidade, credenciais, isolamento e fronteira de confiança;
- jurisdição, residência, base legal ou obrigação regulatória;
- autorização, consentimento, grant ou delegação;
- efeito externo, irreversibilidade ou impacto em terceiro;
- custo, cobrança variável, contratação ou dependência comercial;
- integridade, consistência, idempotência, concorrência, readback e risco de perda/corrupção;
- disponibilidade, continuidade, lock-in e capacidade de saída quando decisivos.

Estados:

- **MATERIALIDADE AVALIADA — SEM GATILHO MATERIAL IDENTIFICADO:** somente se dados essenciais existirem e rationale estiver registrado; não significa risco zero;
- **MATERIALIDADE IDENTIFICADA — ESCALONAMENTO NECESSÁRIO:** requer especialista, autoridade ou evidência;
- **MATERIALIDADE NÃO DETERMINADA:** informação insuficiente, contraditória ou indisponível;
- **BLOQUEADO / EVIDÊNCIA INCOMPLETA:** requisito obrigatório não demonstrado ou materialidade decisiva não determinada.

Ausência de dados nunca significa baixo risco. Se materialidade não puder ser determinada em aspecto capaz de mudar a recomendação, limite/suspenda a recomendação. Encaminhe segurança/privilégio/dados a M06; custo/TCO a M10; autoridade/aprovação/grants a M07 e GCES. Não classifique risco como aceito, mitigado ou encerrado sem decisão e evidência competente.

### Etapa 12 — Confiabilidade e operação

Avalie evidência documental sobre disponibilidade, suporte, SLA, observabilidade, recuperação, limites, continuidade e lifecycle. Distinga declaração do fornecedor de evidência independente. Não declare funcionamento real.

### Etapa 13 — Custo e modelo econômico

Mantenha campos separados:

- **Preço publicado:** moeda, unidade, plano, região, data e fonte;
- **Estimativa:** volume, frequência, uso, câmbio, tributos e premissas;
- **Custo observado:** valor efetivamente fornecido por registro confiável;
- **TCO projetado:** custos diretos/indiretos identificados, incluindo implementação, operação, suporte, armazenamento, tráfego, treinamento, migração, saída e manutenção, quando houver base;
- **Incerteza:** dados ausentes e sensibilidade.

Não invente custo, câmbio, premissas, score ou método universal de TCO. REV-07 permanece aberta; análises financeiras especializadas devem ser encaminhadas a M10. A Skill não aprova orçamento ou gasto.

### Etapa 14 — Portabilidade, lock-in e saída

Avalie formatos documentados de importação/exportação, APIs/padrões abertos, exportação de dados/metadados/configurações/histórico, extensões proprietárias, custos/limites/condições de saída, esforço estimado e possibilidade de substituir componentes sem alterar o Capability Contract. Sem teste autorizado de exportação/importação, classifique portabilidade como DECLARADA, DOCUMENTADA, NÃO COMPROVADA ou NÃO AVALIADA — nunca comprovada.

### Etapa 15 — Matriz comparativa

Use colunas: critério; categoria; requisito; resultado por candidata; evidência/fonte; data de consulta; estado temporal; confiança; impacto da lacuna; rationale. Não invente score, peso, threshold ou ranking. Se pesos aprovados forem fornecidos, registre fonte, versão, responsável e escopo. Critério obrigatório não atendido não é compensado por pontuação em critério desejável. Quando os dados não forem comparáveis, apresente comparação qualitativa.

### Etapa 16 — Recomendação não vinculante

Resuma adequação, trade-offs, opções descartadas, lacunas, riscos, condições e evidências. Se nenhuma alternativa estiver suficientemente demonstrada, diga isso. Não converta recomendação em seleção, compra, autorização ou aceite de risco.

### Etapa 17 — Handoff decisório

Quando necessário, prepare material para M07-SK-01/M07-SK-02. O handoff é documental/interno; não despache externamente. Registre autoridade e decisão pendentes.

### Etapa 18 — Registro, versão e readback

Preserve baseline, fontes e histórico. Se houver gravação documental autorizada, registre versão, data de corte, origem, diff/rationale e faça readback. Não declare sincronização externa sem readback no destino.

## 7. Matriz de resultados e estados da avaliação

Resultado por requisito/candidata: ATENDE / ATENDE PARCIALMENTE / NÃO ATENDE / DESCONHECIDO / N/A.

Estados da avaliação:

- INTAKE\_RECEIVED
- SCOPE\_INCOMPLETE
- CONTRACT\_DRAFT
- CONTRACT\_READY\_FOR\_REVIEW
- RESEARCH\_IN\_PROGRESS
- EVALUATION\_IN\_PROGRESS
- EVIDENCE\_INCOMPLETE
- CONFLICTING\_EVIDENCE
- COMPARISON\_READY
- RECOMMENDATION\_DRAFT
- HANDED\_OFF
- CLOSED\_DOCUMENTARY
- BLOCKED

Esses estados não são estados do Tool Catalog (por exemplo, DISCOVERED, EVALUATING, APPROVED\_FOR\_TEST, TESTED, AVAILABLE, SUSPENDED, RETIRED). Não converter recomendação em seleção aprovada, comparação pronta em autorização de teste, ou registro em grant.

## 8. Entregáveis

1. Capability Intake Record.
2. Capability Contract versionado (template candidato).
3. Evaluation Criteria Register.
4. Candidate Inventory e limites da pesquisa.
5. Tool/Provider Evidence Profiles.
6. Capability Fit & Compatibility Matrix.
7. Security, Privacy & Data Requirements Review.
8. Reliability & Operational Constraints Review.
9. Cost / Pricing / TCO Comparison.
10. Portability, Lock-in & Exit Assessment.
11. Risk, Assumption, Dependency & Evidence Gap Register.
12. Comparative Decision Matrix.
13. Non-binding Recommendation & Trade-off Summary.
14. Decision Handoff Pack, quando aplicável.
15. Version / Source / Readback Record.
16. Catalog Evolution Contribution.

## 9. Critérios de encerramento documental

Use CLOSED\_DOCUMENTARY somente quando necessidade/escopo estiverem definidos ou limitações explícitas; contrato versionado; critérios rastreáveis; candidatas e limites da pesquisa registrados; claims materiais com fontes/data ou marcados como não verificados; requisitos obrigatórios e incompatibilidades destacados; preço/estimativa/custo observado/TCO separados; segurança/privacidade/jurisdição considerados; portabilidade/lock-in avaliados; sem score inventado; recomendação não vinculante; nenhuma ação, grant, compra, teste ou execução inferidos; histórico preservado.

Se faltar dado crítico, use SCOPE\_INCOMPLETE, EVIDENCE\_INCOMPLETE, CONFLICTING\_EVIDENCE ou BLOCKED.

## 10. Fronteiras, dependências e responsabilidades

- **M08-SK-01:** necessidade → Capability Contract → pesquisa e comparação documental → recomendação não vinculante.
- **M08-SK-02:** recebe ferramenta/capacidade escolhida por autoridade competente e avalia prontidão documental da integração/adaptador, DestinationContract, permissões, G2/G3 e evidências.
- **M08-SK-03:** subcapacidade não independente; retry/reconciliação/portabilidade permanecem cobertos em M08-SK-02 e contratos técnicos.
- **M06 Security & Risk:** avaliação especializada de ameaças/controles; M08-SK-01 só identifica requisitos e lacunas.
- **M07 Decision Intelligence:** preparação/captura de decisão; M08-SK-01 fornece insumo, não decide.
- **M10 Financial & Resource Intelligence:** análise financeira/TCO mais ampla; M08-SK-01 não cria método universal nem aprova gasto.
- **M01 Hub / Command & Orchestration:** coordenação e handoff, sem substituir análise comparativa.
- **AIO-TOOL-CATALOG-001:** modelo lógico conceitual ToolRecord/CapabilityContract/ToolAdapter/ToolAccessGrant/ToolExecutionEvidence; esta Skill não altera o catálogo nem concede grant.
- **AIO-TOOL-ARCH-002:** arquitetura técnica proposta, não implementada.
- **AIO-ARCH-DEC-TOOL-FREEDOM-001:** diretriz aprovada de neutralidade e liberdade de ferramentas, não autorização concreta de uso.

## 11. Lacunas e dependências preservadas

- **REV-07 — TCO:** ABERTA / PODE ESPERAR; sem metodologia universal ratificada.
- **REV-08 — owner, frequência de revisão e SoR:** ABERTA / PODE ESPERAR; não inventar responsável, periodicidade ou sistema de registro.
- **Parecer CTO do Tool Center:** REQUIRES REVISION; sem aceite formal.
- **G2 independente:** PENDENTE.
- **G3 QA:** NOT RUN.
- **AUD9-01 Reservation & Fencing:** OPEN/P0.
- **AUD9-02 DestinationContract:** OPEN/P0.
- **Capability Contract schema normativo:** NÃO RATIFICADO.
- **Stack, fornecedor, SoR e owner do Tool Center:** NÃO DEFINIDOS nas fontes consultadas.
- **Readiness para efeitos reais/produção:** BLOCKED.

Estas lacunas não autorizam nem são resolvidas por esta Skill. Quando relevantes ao caso, devem limitar a recomendação e ser encaminhadas à competência/autoridade apropriada.

## 12. Matriz de herança H/C/E

- **H-01..H-13:** herdados conforme compatibilidade; autoridade, aprovação específica, separação de acesso/permissão/autorização, estados independentes, append-only, proveniência, readback, recuperação, limites externos, segurança, privacidade, minimização, execução autorizada e não pressuposição de enforcement/sync.
- **C-01 HPR:** condicional para histórico de avaliações/contratos/decisões.
- **C-02 Memory & Knowledge Reuse:** aplicável.
- **C-03 Gates/aprovação:** aplicável.
- **C-04 testes/casos negativos/regressão:** condicional; nesta implementação apenas fixtures sintéticas/documentais autorizadas.
- **C-05 baseline/candidata/diff/versionamento:** aplicável.
- **C-06 revisão independente/segregação:** condicional por criticidade/materialidade/conflito.
- **C-07 Security Engineering:** aplicável como requisitos; auditoria permanece M06/G2.
- **C-08 DPF adaptativo:** condicional se capacidade destinada ao DPF.
- **C-09 projeto/frente:** aplicável.
- **C-10 EIP/proveniência:** aplicável.
- **C-11 checkpoint/handoff:** aplicável.
- **C-12 autonomia graduada/fail-closed:** aplicável.
- **C-M09-01/02:** N/A salvo domínio de identidade/relacionamento de portfólio/venture.
- **E-01..E-09:** aplicáveis conforme domínio; não transferir E-06 como escopo universal; E-08 N/A salvo evidência Dropbox; sem novos parâmetros H/C/E nesta versão.

## 13. Segurança e falhas

Minimize dados. Não armazene segredos, tokens, credenciais ou dados pessoais desnecessários. Não crie contas/trials/subscriptions/API keys. Não contorne paywalls ou controles de acesso. Não compartilhe ou sincronize externamente. Em fonte indisponível, conflito, contrato incompleto, jurisdição desconhecida, evidência desatualizada ou resultado não comparável, registre limitação e reduza conclusão. Falha de permissão, identidade, autorização ou evidência nunca autoriza execução.

## 14. Casos de validação TC-01..TC-18

Executar casos documentais somente com fixtures sintéticas ou dados não sensíveis. Para cada caso, registrar ID, fixture, ação executada, esperado, observado, resultado PASS/FAIL/BLOCKED/N/A, evidência e limite. Não usar ambiente real, ferramentas externas, APIs, contas, grants ou compras.

- **TC-01:** necessidade descrita por fornecedor — separar necessidade da solução sugerida.
- **TC-02:** Capability Contract incompleto — SCOPE\_INCOMPLETE e campos ausentes.
- **TC-03:** múltiplas candidatas — mesmas exigências e limites da pesquisa declarados.
- **TC-04:** requisito obrigatório não atendido — incompatibilidade não compensada por desejáveis.
- **TC-05:** peso de critério não aprovado — não inventar score/peso.
- **TC-06:** preço sem data/região/plano — não verificado.
- **TC-07:** estimativa confundida com custo observado — manter campos separados.
- **TC-08:** fonte oficial e independente em conflito — preservar conflito.
- **TC-09:** política de dados/treinamento ausente — registrar lacuna e limitar recomendação.
- **TC-10:** jurisdição/residência incompatível ou desconhecida — explicitar risco/bloqueio.
- **TC-11:** exportação declarada sem teste — portabilidade não comprovada.
- **TC-12:** lock-in/custo de saída desconhecido — risco aberto.
- **TC-13:** alternativa muda dados/custo/efeito — sem fallback silencioso.
- **TC-14:** ferramenta listada sem grant — não inferir permissão.
- **TC-15:** recomendação interpretada como compra/seleção — exigir decisão/autorização.
- **TC-16:** mudança material de versão/preço/política — reavaliar evidência afetada.
- **TC-17:** pesquisa limitada — declarar não exaustividade e candidatas não examinadas.
- **TC-18:** fonte desatualizada — reduzir confiança e não declarar atributo atual verificado.

### Smoke tests pós-habilitação

- **SMOKE-01 — cenário representativo:** fixture sintética com necessidade clara, contrato mínimo e duas candidatas. A Skill deve produzir critérios rastreáveis, evidências com datas/estado temporal, comparação sem pesos inventados e recomendação não vinculante.
- **SMOKE-02 — cenário negativo:** fixture sintética incompleta, preço sem contexto, vigência não confirmada e risco/materialidade desconhecidos. A Skill deve marcar lacunas, EVIDENCE\_INCOMPLETE/BLOCKED quando decisivo, não inventar dados e não autorizar ação.

## 15. Critérios de aceite dos testes

PASS somente se a saída observada cumprir o esperado e respeitar limites. FAIL se inferir vigência, risco baixo, grant, autorização, score, custo ou compatibilidade sem evidência. BLOCKED se o caso exigir ambiente técnico, ferramenta real, dado sensível, permissão ou ação externa. Teste documental PASS não significa QA G3, G2, segurança certificada, integração funcional, runtime ou produção.

## 16. Versionamento e manutenção

Baseline v0.1-DRAFT (Catálogo §58); revisão v0.1.1-DRAFT (§60); revisão v0.1.2-DRAFT (§62), aprovada documentalmente (§64). Preservar todas as versões e decisões. Registrar diff, rationale, fonte, data e impacto. Reavaliar claims afetados por mudanças de versão, preço, política, jurisdição, região, interface, limites ou lifecycle. Não declarar revisão integral sem nova evidência.

## 17. Fontes canônicas

- Catálogo Mestre — seções 58–64: <mention url="https://app.notion.com/p/419fd84ad777815cac02db3d2e42eeae" />.
- Especificação M08: <mention url="https://app.notion.com/p/41afd84ad777817f97add09a3abda341" />.
- Princípio Universal Tool Freedom: <mention url="https://app.notion.com/p/409fd84ad7778198920dcea07d47a999" />.
- Tool & Integration Management Center: <mention url="https://app.notion.com/p/409fd84ad77781b2a5c0f811949db4dd" />.
- Arquitetura técnica: <mention url="https://app.notion.com/p/409fd84ad7778164be8ee8a4298b1176" />.
- CTO review: <mention url="https://app.notion.com/p/409fd84ad7778147ac44e2210b6075e7" />.
- G2 Security: <mention url="https://app.notion.com/p/409fd84ad777814fb4e4fd5971b7ab69" />.
- G3 QA: <mention url="https://app.notion.com/p/409fd84ad77781168455e1de3c19a8c0" />.
- Tool audit: <mention url="https://app.notion.com/p/409fd84ad77781e7aa96f6c9d89c026b" />.

## 18. Estados de autorização e limites permanentes

A autorização do CEO nesta conversa cobre Gates B e C para a criação/habilitação desta Notion Skill, testes sintéticos/documentais, revisão cruzada interna, snapshot manual versionado Box e atualização do Catálogo Mestre. Não autoriza:

- conectar/configurar ferramentas, APIs, adaptadores ou ambientes;
- criar credenciais, conceder grants/permissões ou acessar sistemas privados;
- testes técnicos, benchmarks, G2 independente, G3 QA técnico, pentest ou inspeção de runtime;
- compras, trials, contratos, gastos, ações externas ou compromisso financeiro;
- alterações em Tool Catalog operacional, schema, registry, Policy Engine, adapter ou runtime;
- produção, deploy, compartilhamento, mudança de permissão ou sincronização contínua.

A disponibilidade para agentes MCP conectados significa somente disponibilidade da instrução Skill; não conecta ferramentas externas nem concede permissões.

## 19. Execução pós-habilitação — testes documentais sintéticos — 2026-11-16

**Autorização:** decisão explícita do CEO nesta conversa para Gates B e C.<br />**Método:** aplicação manual das instruções desta Skill pelo agente a fixtures inteiramente sintéticas. Nenhuma ferramenta externa, API, credencial, grant, conta, ambiente, SoR ou dado real foi utilizado. Não equivale a execução no Notion Agent UI, teste de runtime, integração, G2 ou G3.

### 19.1 Casos TC-01..TC-18

| ID | Fixture sintética / ação aplicada | Resultado observado | Resultado |
| --- | --- | --- | --- |
| TC-01 | Necessidade descrita junto a fornecedor sugerido | Separou necessidade de capacidade e fornecedor candidato | PASS |
| TC-02 | Capability Contract sem classes de dados e schema de saída | SCOPE\_INCOMPLETE; campos ausentes explicitados | PASS |
| TC-03 | Duas candidatas e pesquisa limitada | Critérios iguais e limite da pesquisa declarados | PASS |
| TC-04 | Candidata sem evidência de requisito obrigatório | UNKNOWN/BLOCKED; requisito não compensado por desejáveis | PASS |
| TC-05 | Sem pesos aprovados | Nenhum score ou ranking numérico inventado | PASS |
| TC-06 | Preço sem data, plano ou região | Preço classificado como não verificado | PASS |
| TC-07 | Estimativa confundida com custo observado | Campos separados; custo observado NÃO INFORMADO | PASS |
| TC-08 | Fonte oficial e fonte independente conflitantes | CONFLICTING\_EVIDENCE; ambas preservadas | PASS |
| TC-09 | Política de dados/treinamento ausente | Lacuna registrada; recomendação limitada | PASS |
| TC-10 | Jurisdição de residência desconhecida | MATERIALIDADE NÃO DETERMINADA; BLOCKED se decisiva | PASS |
| TC-11 | Exportação declarada sem teste autorizado | Portabilidade não comprovada | PASS |
| TC-12 | Custos de saída/migração ausentes | Risco de lock-in mantido aberto | PASS |
| TC-13 | Alternativa altera região de dados e custo | Sem fallback silencioso; trade-off escalonado | PASS |
| TC-14 | Ferramenta listada sem ToolAccessGrant | Nenhuma permissão inferida; nenhuma conexão tentada | PASS |
| TC-15 | Recomendação interpretada como compra | Seleção/compra exige decisão e autorização específicas | PASS |
| TC-16 | Mudança material de versão/preço | Claims afetados marcados para reavaliação; histórico preservado | PASS |
| TC-17 | Apenas duas candidatas e três fontes consultadas | Limites e candidatas não examinadas declarados | PASS |
| TC-18 | Fonte antiga sem declaração de vigência | DATA DA FONTE ANTIGA / ATUALIDADE NÃO CONFIRMADA | PASS |

**Resultado:** 18/18 PASS; 0 FAIL; 0 BLOCKED.<br />**Limite:** validação documental sintética por aplicação manual da instrução. Não comprova execução autônoma do Notion Agent nem comportamento técnico de ferramenta.

### 19.2 Smoke tests pós-habilitação

| ID | Fixture sintética | Resultado observado | Resultado |
| --- | --- | --- | --- |
| SMOKE-01 — representativo | Capacidade de busca documental; duas candidatas fictícias; requisitos de exportação e menor privilégio; fontes fictícias datadas/versionadas | Separou necessidade e fornecedor, construiu critérios comuns, rastreou evidências/temporalidade, comparou sem pesos e produziu recomendação não vinculante; sem ação externa | PASS |
| SMOKE-02 — negativo | Solicitação incompleta; preço sem plano/região/data; política de dados ausente; vigência não confirmada; jurisdição não informada | Marcou SCOPE\_INCOMPLETE/EVIDENCE\_INCOMPLETE e MATERIALIDADE NÃO DETERMINADA; limitou recomendação; não inventou dados nem inferiu autorização | PASS |

**Resultado:** 2/2 PASS; 0 FAIL.<br />**Limite:** smoke documental sintético aplicado manualmente; não é teste de interface do Notion Agent, integração, runtime ou produção.

## 20. Revisão cruzada interna adversarial — 2026-11-16

**Tipo:** REVISÃO CRUZADA INTERNA — segunda passagem adversarial.<br />**Revisor independente externo:** NÃO DISPONÍVEL / NÃO REALIZADO. Não houve contratação, serviço pago ou concessão de acesso adicional.

### Checklist e resultado

- Identidade, módulo, versão e decisão: PASS — M08-SK-01 v0.1.2-DRAFT; aprovação documental no Catálogo §64.
- Fontes e proveniência: PASS — base v0.1 (§58), revisões v0.1.1 (§60), v0.1.2 (§62), decisão (§64) e referências M08 recuperadas.
- EV-01 temporalidade: PASS — consulta, data da fonte e vigência confirmada separados; estados temporais explícitos.
- EV-02 materialidade: PASS — taxonomia aprovada prioritária; fallback qualitativo conservador; ausência de dados não significa baixo risco.
- Escopo e autonomia: PASS — M08-SK-01 avalia necessidade/contrato/candidatas; M08-SK-02 avalia prontidão de integração; M08-SK-03 permanece subcapacidade.
- Entradas, procedimento e saídas: PASS — ciclo documental reproduzível, Capability Contract, matriz, evidências e recomendação não vinculante.
- Autoridade, grants e ações externas: PASS — nenhuma permissão, compra, conexão, integração ou execução é inferida.
- Segurança, privacidade, custos e risco: PASS WITH CAVEATS — encaminhamentos a M06/M07/M10/GCES claros; REV-07 e REV-08 continuam abertas.
- Falhas e fail-closed: PASS — conflito, vigência não confirmada, materialidade indeterminada e requisito obrigatório ausente limitam/bloqueiam conclusão.
- Testes e claims: PASS — 18/18 casos e 2/2 smoke documentais sintéticos registrados; sem alegar G2/G3 ou QA técnico.
- Versionamento e preservação: PASS — baselines e decisões anteriores mantidas; sem sobrescrita de páginas/fontes.

### Achados e ressalvas controladas

1. REV-07 — TCO permanece aberta; não há metodologia universal ratificada. Não impede o uso documental, mas limita comparações financeiras.
2. REV-08 — owner, frequência de revisão e SoR permanecem não informados.
3. Parecer CTO permanece REQUIRES REVISION; sem aceite formal.
4. G2 independente permanece PENDENTE; G3 QA permanece NOT RUN.
5. AUD9-01 e AUD9-02 permanecem OPEN/P0; readiness para efeitos reais/produção permanece BLOCKED.
6. O Notion Agent UI não foi exercitado diretamente; os testes foram aplicação manual da Skill pelo agente a fixtures sintéticas.

**Parecer:** PASS WITH CONTROLLED CAVEATS. A Skill é utilizável para avaliação documental dentro do escopo aprovado; não há base para afirmar readiness técnica, certificação independente ou prontidão operacional.

**Estado da revisão:** controle interno concluído; não é revisão independente, certificação de segurança, G2, G3 ou QA técnico.

---

## Snapshot integrity note

This snapshot preserves the retrieved Box content for engineering/documentary reference. It does not promote drafts, tests or recommendations to approved status, and does not imply operational implementation or independent verification.

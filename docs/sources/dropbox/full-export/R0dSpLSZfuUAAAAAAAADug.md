# Source snapshot — Dropbox

- Source ID: id:R0dSpLSZfuUAAAAAAAADug
- Original name: UPRDF — Human Specialist Sourcing & Preliminary Shortlist v1.0 — Draft for CEO Selection.paper
- Original path: ns:13849106449//01 — PROJETOS ATIVOS/AIO Digital Office/01 — AIO DIGITAL OFFICE (Repositório Mestre)/UPRDF — Human Specialist Sourcing & Preliminary Shortlist v1.0 — Draft for CEO Selection.paper
- Source URL: https://www.dropbox.com/scl/fi/ys0gisbw6ksvqdw45t0rc
- Retrieved: 2026-12-06
- Status: CONTENT_EXPORTED; source approval state not inferred

---

# UPRDF — Human Specialist Sourcing & Preliminary Shortlist v1.0 — Draft for CEO Selection
**Documento:** UPRDF-HSS-001
**Versão:** 1.0 — Draft for CEO Selection
**Data:** 03/11/2026
**Estado:** PRELIMINARY SOURCING — nenhuma pessoa selecionada, contatada ou contratada.
**Baseline:** UPRDF Specialist Review Assignment & Readiness Pack v1.0 (Dropbox Paper revision 1).
**ADRs:** ADR-UPRDF-001 e ADR-UPRDF-002 — OPEN.
**Método:** busca pública multi-workstream, análise de páginas profissionais, páginas institucionais e sinais públicos de atuação.
**Restrições:** NO CONTACT; NO CONTRACTS; NO FINANCIAL COMMITMENTS; NO ASSUMED AVAILABILITY; NO NEON; sem acesso a documentos privados, implementação ou produção.

## 1. Objetivo e limites

Produzir uma shortlist preliminar de pessoas e escritórios potencialmente adequados aos oito perfis HRS-01 a HRS-08, priorizando HRS-01 a HRS-06 para a revisão dos ADRs 001 e 002.

A pesquisa identifica sinais públicos de adequação; não confirma identidade legal, credenciais diretamente com emissores, situação profissional atual, disponibilidade, independência, conflitos, preço, capacidade contratual, qualidade real do trabalho ou aceite. Perfis e páginas podem conter declarações próprias. A shortlist não é ranking definitivo nem recomendação de contratação.

Nenhum contato foi realizado. Nenhuma mensagem, convite, solicitação de orçamento, contrato, compartilhamento do TDD, despesa ou compromisso foi efetuado.

## 2. Critérios de seleção e avaliação

Critérios ponderados para a pré-avaliação:
- Relevância direta para ADR-001/ADR-002 e findings P0.
- Evidência pública de trabalho aplicado, entregas, ambientes reais ou casos técnicos.
- Especialização e profundidade no domínio.
- Evidência pública de credenciais profissionais quando relevante.
- Potencial independência do autor do TDD e dos executores futuros.
- Transparência pública de atuação, serviços e afiliação.

Escala de evidência:
- FORTE: fonte institucional independente/terceira ou combinação de fontes primárias e profissionais.
- MODERADA: página profissional própria ou perfil profissional com experiência detalhada, ainda não confirmada externamente.
- LIMITADA: informação pública parcial ou muito dependente de autodeclaração.

Fit é julgamento documental inicial, não atestado de competência. Conflito/independência e disponibilidade são sempre PENDENTES até declaração e verificação direta autorizadas pelo CEO.

## 3. Shortlist preliminar — prioridade HRS-01 a HRS-06

### HRS-01 — Arquiteto(a) de Soluções / Plataforma (CTO-level)

**Candidato preliminar:** Iulian Mihai — Cloud / Enterprise Architect.
**Fit documental:** ALTO.
**Evidência pública:** apresenta mais de 15 anos em cloud architecture; experiência descrita com Autodesk, United Nations, Deutsche Bank, NTT DATA e outras organizações; experiência em arquitetura de landing zones, governança, SRE, continuidade, disaster recovery e plataformas enterprise. Publicou estudo de caso de transformação de aplicação legada em SaaS multi-tenant, incluindo DB-per-tenant, provisioning, subscriptions, tenant-aware release e unit economics.
**Fontes:** https://iulianmihai.com/en/experience/ ; https://iulianmihai.com/en/case-studies/saas-transformation/ ; https://iulianmihai.com/en/services/ ; perfil profissional https://www.linkedin.com/in/julianmihai
**Adequação:** bom candidato para revisão arquitetural do TDD e ADR-002, e para avaliar trade-offs de arquitetura SaaS e lifecycle. A experiência descrita é relevante para arquitetura de plataforma, mas não comprova por si só experiência específica com a topologia proposta pela UPRDF.
**Independência/conflitos:** apresenta atuação de consultoria e cofundação de empresa; afiliações e eventuais conflitos com clientes/fornecedores devem ser declarados. Confirmar se participou de qualquer fonte ou artefato da UPRDF (não há evidência pública disso).
**Credenciais:** certificações e formação são listadas na página profissional; validação diretamente com emissores pendente.
**Disponibilidade/aceite:** NÃO VERIFICADOS.
**Decisão:** INCLUIR NA SHORTLIST CEO — PRIORIDADE 1; não contatado.

### HRS-02 — Arquiteto(a) Cloud / Infrastructure / Multi-Tenancy

**Candidato preliminar:** Antonio Messina — Cloud Architect.
**Fit documental:** ALTO para ADR-001.
**Evidência pública:** perfil profissional descreve função de Cloud Architect em plataforma SaaS cloud-native multi-tenant na Conduent, construída em AWS/EKS, com estratégia de namespaces, networking, ingress, workload isolation, IAM least privilege, encryption, observability e FinOps. O perfil também lista AWS Certified Solutions Architect e Certified Kubernetes Application Developer.
**Fonte:** https://it.linkedin.com/in/amessina
**Adequação:** alinhamento direto com alternativas de isolamento e enforcement em infraestrutura, principalmente Kubernetes/EKS e shared infrastructure. Deve ser testado em entrevista técnica se sua experiência cobre também isolation em database, cache, object storage, queues, logs e restore.
**Independência/conflitos:** perfil indica vínculo/engajamento atual com Conduent; confirmar vínculo, cliente, exclusividade, restrições do empregador e conflito de disponibilidade antes de qualquer possível contratação. Não presumir independência.
**Credenciais:** certificações listadas em perfil; validar status e titularidade com AWS/CNCF.
**Disponibilidade/aceite:** NÃO VERIFICADOS.
**Decisão:** INCLUIR NA SHORTLIST CEO — PRIORIDADE 1; condicionado à análise de conflito profissional.

### HRS-03 — Security Architecture / Threat Modeling

**Candidato preliminar:** Saleem Yousaf — Cloud & Cyber Security Architect; Cyber Spartans.
**Fit documental:** ALTO.
**Evidência pública:** página profissional e portfólio descrevem security architecture em AWS/Azure, STRIDE threat modelling, Zero Trust, API security, network segmentation, cloud assurance, ambientes governamentais e infraestrutura crítica. O portfólio informa certificações Azure Solutions Architect Expert, Azure Security Engineer Associate, AWS Cloud Practitioner, CASP+ e CEH; status e validade devem ser confirmados com emissores. GitHub e página da consultoria indicam trabalho em BreachForge, ferramenta própria de breach-and-attack simulation.
**Fontes:** https://saleemyousaf.co.uk/about/ ; https://saleemyousaf.co.uk/experience/ ; https://github.com/saleem-yousaf ; https://cyberspartans.co.uk/
**Adequação:** forte correspondência com threat model, trust boundaries, STRIDE, IAM, network segmentation e validação de segurança para ADR-001/002.
**Independência/conflitos:** fundador/diretor de consultoria e proprietário de produto de segurança; declarar conflitos comerciais, clientes concorrentes e eventual interesse em recomendar ferramentas próprias. Revisão deve ser vendor-neutral e sem venda casada.
**Credenciais:** listadas publicamente, mas algumas certificações exibidas em perfis podem estar expiradas; exigir validação de validade atual e credenciais primárias. Não tratar certificação como prova suficiente de experiência.
**Disponibilidade/aceite:** NÃO VERIFICADOS.
**Decisão:** INCLUIR NA SHORTLIST CEO — PRIORIDADE 1; sujeito a declaração de conflito e verificação das credenciais.

### HRS-04 — Legal / Technology Transactions / IP / Licensing

**Candidato preliminar:** Alan Campos Elias Thomaz — Founding Partner, Campos Thomaz Advogados.
**Fit documental:** ALTO para direito de tecnologia e transações; escopo deve ser confirmado para chain of title, open-source, sublicensing e white-label.
**Evidência pública:** Chambers and Partners lista o profissional em Technology e Data Protection no Brasil; a biografia pública descreve atuação em contratos comerciais complexos, tecnologia, transferência de tecnologia, SaaS, plataformas digitais, privacidade e expansão cross-border. O escritório publica prática específica de Tech Transactions, com SaaS, software licensing, cloud, reseller/distribution, joint development e acordos de dados.
**Fontes:** https://chambers.com/lawyer/alan-campos-elias-thomaz-brazil-95:26623174 ; https://camposthomaz.com/atuacao/tech-transactions/ ; https://camposthomaz.com/atuacao/tecnologia-e-negocios-digitais/
**Adequação:** candidato forte para revisar propriedade intelectual, direitos de uso, licenciamento, sublicenciamento, distribuição, white-label e contratos cross-border. O escopo deve incluir análise por jurisdição e não se limitar a contratos brasileiros.
**Independência/conflitos:** escritório pode representar fornecedores, plataformas ou empresas do setor; conflito de clientes precisa ser verificado formalmente antes de compartilhar qualquer informação. A página pública não revela conflitos nem disponibilidade.
**Credenciais:** perfil Chambers descreve formação jurídica e reconhecimento profissional; OAB e credenciais devem ser verificadas formalmente.
**Disponibilidade/aceite:** NÃO VERIFICADOS.
**Decisão:** INCLUIR ESCRITÓRIO/PROFISSIONAL NA SHORTLIST CEO — PRIORIDADE 1; sujeito a conflict check e definição de jurisdições.

### HRS-05 — Privacy / Data Protection

**Candidato preliminar:** Adriano Mendes — Sócio fundador, Assis e Mendes Advogados.
**Fit documental:** ALTO para LGPD/GDPR e privacy governance.
**Evidência pública:** biografia institucional descreve atuação como advogado em direito digital, tecnologia, contratos e proteção de dados, assessoria a empresas nacionais e estrangeiras, trabalho como DPO as a Service e certificação ECPC-B Professional DPO. Assespro-SP publica biografia profissional com mais de 20 anos de atuação e formação em contratos, M&A e privacy/cybersecurity.
**Fontes:** https://assisemendes.com.br/equipe/ ; https://assespro-sp.org.br/adriano-mendes/
**Adequação:** relevante para data mapping, controller/processor, LGPD/GDPR, transferência internacional, privacy by design, retenção, deletion e data breach. A revisão deve esclarecer se a análise cobre Paraguai, Brasil, UE, EUA e outras jurisdições aplicáveis, ou se será necessário counsel local adicional.
**Independência/conflitos:** presta serviços DPO e assessoria a empresas de tecnologia/hospedagem; verificar relações existentes com fornecedores, operadores e potenciais clientes da UPRDF. Como HRS-04 está em outro escritório, mantém-se separação preliminar entre parecer de IP/transações e parecer de privacidade.
**Credenciais:** página institucional lista OAB e ECPC-B; conferir inscrição ativa, credenciais e escopo de habilitação. Certificação DPO não substitui habilitação jurídica local.
**Disponibilidade/aceite:** NÃO VERIFICADOS.
**Decisão:** INCLUIR NA SHORTLIST CEO — PRIORIDADE 1; sujeito a conflict check e definição de jurisdições.

### HRS-06 — QA / Test Architect independente

**Candidato preliminar:** Jakub Klech — Quality Architect / Independent QA Consultant.
**Fit documental:** ALTO para QA independente e test strategy.
**Evidência pública:** página profissional identifica atuação como consultor independente, QA audits, test strategy, banking/fintech/pharma, 10+ anos em QA, experiência de liderança de equipes e oversight de aplicações. Lista ISTQB CTFL, PRINCE2 Foundation e ITIL Foundation; publica talks e oferece B2B remote engagements.
**Fonte:** https://jakubklech.com/
**Adequação:** boa correspondência com revisão independente de critérios de aceite, traceability, test matrix, risk-based QA e evidências. Confirmar experiência em isolamento multi-tenant, security testing, event-driven workflows, restore/rollback e deployment orchestration.
**Independência/conflitos:** modelo de consultoria independente aparente, mas confirmar que não participou do TDD, da arquitetura ou de futura implementação; declarar clientes e conflitos. Deve permanecer separado do executor técnico.
**Credenciais:** ISTQB CTFL, PRINCE2 e ITIL listadas na página; verificar diretamente com emissores e conferir validade quando aplicável.
**Disponibilidade/aceite:** NÃO VERIFICADOS.
**Decisão:** INCLUIR NA SHORTLIST CEO — PRIORIDADE 1; condicionado à independência efetiva e profundidade em testes de plataforma.

## 4. Shortlist complementar — HRS-07 e HRS-08

### HRS-07 — SRE / Operations / Disaster Recovery

**Candidato preliminar:** Ioan Ciprian A. Pascu — Independent Consultant, Segnetix; Backup, Recovery & Cyber Resilience Architect.
**Fit documental:** ALTO para backup/restore e DR; PARCIAL para SRE amplo.
**Evidência pública:** perfil profissional descreve mais de 15 anos em proteção de dados, experiência anterior na Proximus com plataforma BaaS de grande escala, desenho de BC/DR, RPO/RTO, testes de recuperação e automação. Lista certificações Commvault Cloud SaaS, Commvault Cloud Platform Architect — SaaS, Commvault Certified Expert, Azure Fundamentals e Dell Backup Recovery Associate.
**Fonte:** https://be.linkedin.com/in/ionutpascu
**Adequação:** muito relevante para backup, restore, cyber resilience, RPO/RTO e validação de recuperação. Não substitui integralmente um SRE com experiência em SLO/SLI, incident command, service mesh, control-plane reliability e production operations.
**Independência/conflitos:** perfil indica consultoria independente atual e trabalhos de cliente; verificar contratos em vigor, afiliação com vendors e conflitos. A especialização Commvault pode introduzir viés de fornecedor; manter avaliação agnóstica a produto.
**Credenciais:** certificações listadas publicamente; validar diretamente com Commvault, Microsoft e Dell.
**Disponibilidade/aceite:** NÃO VERIFICADOS.
**Decisão:** INCLUIR NA SHORTLIST COMPLEMENTAR — escopo específico de backup/restore/DR; procurar segundo perfil SRE caso o review exija operação de runtime ampla.

### HRS-08 — FinOps / Cloud Economics

**Candidato preliminar:** Carlo Wejszko — FinOps practitioner / community contributor.
**Fit documental:** MODERADO-ALTO para FinOps practice e unit economics; evidência de disponibilidade limitada.
**Evidência pública:** publicação profissional descreve trajetória de sete anos em FinOps, certificações FinOps Practitioner e FinOps Professional, experiência de treinamento e reconhecimento como FinOps Ambassador; afirma contribuição a práticas em LSEG e Direct Line Group e pesquisa sobre adoção de FinOps publicada na comunidade IBM.
**Fontes:** https://www.linkedin.com/posts/carlow_finops-ibm-dlg-activity-7468213582271377409-u2vO ; https://community.ibm.com/community/user/blogs/carlo-wejszko/2025/08/01/pathways-to-finops-adoption
**Adequação:** pode apoiar comparação econômica entre shared, dedicated e hybrid, cost allocation, maturity e operating model. Confirmar experiência em unit economics por tenant, workload placement e TCO multi-cloud.
**Independência/conflitos:** publicação declara que deixou de trabalhar para um vendor, mas afiliação profissional atual e interesses comerciais não foram confirmados. Verificar antes de qualquer possível contratação.
**Credenciais:** certificações e título Ambassador aparecem em declaração pública do próprio profissional; validar com FinOps Foundation/Linux Foundation e histórico de certificação.
**Disponibilidade/aceite:** NÃO VERIFICADOS.
**Decisão:** INCLUIR NA SHORTLIST COMPLEMENTAR — condicionado à confirmação de atuação atual e independência.

## 5. Matriz comparativa e priorização

| HRS | Candidato | Fit documental | Evidência pública | Principal ressalva | Prioridade |
| --- | --- | --- | --- | --- | --- |
| HRS-01 | Iulian Mihai | ALTO | MODERADA | Autodeclarações e conflito/availability pendentes | P1 |
| HRS-02 | Antonio Messina | ALTO | MODERADA | Engajamento atual Conduent; conflito/availability | P1 |
| HRS-03 | Saleem Yousaf | ALTO | MODERADA | Consultoria e produto próprio; conflito/vendor bias | P1 |
| HRS-04 | Alan Campos Elias Thomaz / Campos Thomaz | ALTO | FORTE | Conflict check e jurisdições | P1 |
| HRS-05 | Adriano Mendes / Assis e Mendes | ALTO | FORTE | Conflict check; delimitar jurisdições e papel legal | P1 |
| HRS-06 | Jakub Klech | ALTO | MODERADA | Independência efetiva e profundidade em multi-tenancy | P1 |
| HRS-07 | Ioan Ciprian A. Pascu | ALTO em DR; parcial em SRE | MODERADA | Vendor alignment; não cobre sozinho SRE amplo | P2 |
| HRS-08 | Carlo Wejszko | MODERADO-ALTO | MODERADA | Afiliação e disponibilidade atuais desconhecidas | P2 |

FORTE refere-se à existência de fontes institucionais/terceiras relevantes, não à validação completa da pessoa. MODERADA indica que a evidência depende principalmente de perfil profissional ou portfólio próprio. Não há credencial verificada diretamente com emissor neste levantamento.

## 6. Cobertura dos ADRs

### ADR-UPRDF-001 — Tenant Isolation Strategy

Cobertura recomendada:
- HRS-01: arquitetura geral, modelos de tenancy e trade-offs.
- HRS-02: cloud/Kubernetes/network/workload isolation e enforcement.
- HRS-03: threat model, abuse cases, authorization e cross-tenant risks.
- HRS-05: privacy/data residency/data lifecycle e papéis legais.
- HRS-06: test matrix independente e evidência de isolamento.
- HRS-08: TCO, cost allocation e unit economics.

HRS-07 pode contribuir com isolamento/recuperação de backup por tenant, mas não substitui os perfis essenciais.

### ADR-UPRDF-002 — Control Plane / Execution Plane

Cobertura recomendada:
- HRS-01: arquitetura, component boundaries, control/execution topology e contracts.
- HRS-02: infraestrutura, rede, workers, compute, isolation e provisioning.
- HRS-03: trust boundaries, service identity, secrets, threat model e privilege separation.
- HRS-06: contratos de teste, fault injection, acceptance e regressão.
- HRS-07: observability, incident response, recovery, backup/restore e rollback.

HRS-08 é consultivo para trade-offs econômicos de execução compartilhada versus isolada.

## 7. Red flags e diligência obrigatória antes de qualquer seleção

1. Confirmar nome completo, identidade profissional e vínculo atual por fonte independente.
2. Solicitar CV/resumo de projetos relevantes, com referências que possam ser verificadas sem violar confidencialidade.
3. Validar certificações diretamente com os emissores e status atual.
4. Verificar licenças profissionais e OAB/ordem competente para advogados, por jurisdição.
5. Obter declaração escrita de independência, conflitos, clientes concorrentes, vínculos com fornecedores e participação em artefatos do projeto.
6. Confirmar se o candidato já trabalhou para algum fornecedor, cliente ou parceiro potencial da UPRDF.
7. Validar experiência específica em multi-tenant SaaS, control plane/execution plane, security architecture ou QA independente conforme perfil; experiência genérica em cloud não basta.
8. Para HRS-04/HRS-05, determinar as jurisdições reais e definir se serão necessários counsel local adicional no Paraguai, Brasil, UE, EUA ou outros territórios.
9. Verificar disponibilidade, modalidade remota, idioma, prazo, escopo, seguro profissional quando aplicável e referências.
10. Exigir declaração de ausência de uso de dados confidenciais de terceiros e compromisso de confidencialidade antes de eventual acesso ao TDD.

Nenhuma diligência acima foi executada com os indivíduos; a presente etapa limita-se a fontes públicas.

## 8. Recomendação preliminar ao CEO

**Shortlist prioritária para avaliação posterior:** HRS-01 Iulian Mihai; HRS-02 Antonio Messina; HRS-03 Saleem Yousaf; HRS-04 Alan Campos Elias Thomaz/Campos Thomaz; HRS-05 Adriano Mendes/Assis e Mendes; HRS-06 Jakub Klech.

**Complementares:** HRS-07 Ioan Pascu para backup/restore/DR; HRS-08 Carlo Wejszko para FinOps/unit economics.

Esta é uma shortlist de pesquisa, não uma recomendação de contratação. Antes de qualquer convite, o CEO deve decidir quais perfis deseja avaliar e autorizar expressamente o contato. Não foi inferido aceite ou disponibilidade de nenhum candidato.

## 9. Estado separado

| Dimensão | Estado | Evidência |
| --- | --- | --- |
| APROVADO | Nenhum candidato selecionado | CEO final selection pendente |
| IMPLEMENTADO | Pesquisa pública e shortlist documental criada | Este relatório |
| TESTADO | Não aplicável | Nenhum teste técnico ou entrevista |
| VERIFICADO | Fontes públicas lidas e cruzadas | Não equivale a verificação de credenciais com emissores |
| CANDIDATOS | 8 perfis preliminares | 6 prioridade P1; 2 P2 |
| CREDENCIAIS | Parcialmente descritas em fontes públicas | Verificação primária pendente |
| INDEPENDÊNCIA / CONFLITOS | PENDENTE | Sem declarações dos candidatos |
| DISPONIBILIDADE / ACEITE | PENDENTE | Nenhum contato |
| ADR-001 / ADR-002 | OPEN | Nenhuma decisão técnica alterada |
| CONTATO / CONTRATO / DESPESA | NÃO REALIZADOS | Restrições preservadas |
| NEON | NÃO CONECTADO | NO NEON |

## 10. CEO decision gate

O CEO poderá, em etapa separada, escolher quais candidatos deseja autorizar para contato preliminar. Qualquer compartilhamento do TDD, NDA, orçamento, contratação, acesso, despesa ou parecer formal exigirá autorização específica conforme o respectivo gate.

**Encerramento:** sourcing público e shortlist preliminar preparados; nenhuma pessoa contatada, selecionada ou contratada; credenciais, conflitos, independência, disponibilidade e aceite permanecem pendentes; ADR-001 e ADR-002 continuam OPEN.
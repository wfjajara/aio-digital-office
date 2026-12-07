# Source snapshot — Dropbox

- Source ID: id:R0dSpLSZfuUAAAAAAAADsw
- Original name: UPRDF — CEO Specialist Selection & Due Diligence Pack v1.0 — Draft.paper
- Original path: ns:13849106449//01 — PROJETOS ATIVOS/AIO Digital Office/01 — AIO DIGITAL OFFICE (Repositório Mestre)/UPRDF — CEO Specialist Selection & Due Diligence Pack v1.0 — Draft.paper
- Source URL: https://www.dropbox.com/scl/fi/73zyt9qrm48v61xwrircl
- Retrieved: 2026-12-06
- Status: CONTENT_EXPORTED; source approval state not inferred

---

# UPRDF — CEO Specialist Selection & Due Diligence Pack v1.0 — Draft
**Documento:** UPRDF-CEO-SEL-001
**Versão:** 1.0 — Draft for CEO Review
**Data:** 03/11/2026
**Baseline de sourcing:** UPRDF Human Specialist Sourcing & Preliminary Shortlist v1.0, Paper ID id:R0dSpLSZfuUAAAAAAAADCA, revision 1.
**Escopo:** comparação de candidatos, matriz preliminar de conflitos, checklist de verificação de credenciais e registro de seleção do CEO.
**Estado:** PREPARADO PARA DECISÃO — nenhum candidato selecionado ou contatado.
**Restrições:** NO CONTACT; NO CONTRACTS; NO FINANCIAL COMMITMENTS; NO NEON; sem compartilhamento do TDD, NDA, acesso, onboarding ou contratação.

## 1. Objetivo e limites

Preparar a decisão do CEO sobre quais perfis da shortlist preliminar poderão avançar para diligência e eventual revisão especializada da UPRDF, com foco inicial em ADR-UPRDF-001 (Tenant Isolation Strategy) e ADR-UPRDF-002 (Control Plane / Execution Plane).

Este pack organiza evidência pública já registrada no baseline. Não constitui validação independente de identidade, currículo, credenciais, experiência, independência, conflitos, disponibilidade, preço, capacidade ou qualidade. Nenhuma pessoa foi selecionada, entrevistada, contatada ou contratada nesta etapa.

A seleção para uma etapa de diligência não equivale a autorização para compartilhar documentos técnicos, solicitar proposta comercial, assinar NDA, conceder acesso, contratar ou incorrer em despesas. Cada ação exige gate e autorização específicos.

## 2. Critérios de comparação

Critérios para decisão preliminar do CEO:
- Relevância técnica ou profissional direta para o perfil HRS e os ADRs.
- Profundidade e especificidade da experiência declarada, não apenas senioridade genérica.
- Qualidade e independência das evidências públicas disponíveis.
- Capacidade de atuar de forma independente, imparcial e sem vendor bias.
- Riscos de conflito, vínculo empregatício, clientes, fornecedores, produtos próprios ou participação prévia no projeto.
- Necessidade de complementaridade entre especialistas e cobertura de escopo.
- Para perfis jurídicos, jurisdições, habilitação profissional e limites do aconselhamento.

Escala:
- ALTO / MODERADO / PARCIAL: adequação documental aparente, não competência validada.
- FORTE / MODERADA: qualidade relativa das fontes públicas encontradas, não validação de credenciais.
- PENDENTE: informação que exige declaração, documento primário ou verificação autorizada.

## 3. Comparação executiva — prioridade P1

| Perfil | Candidato preliminar | Adequação documental | Evidência pública | Principal contribuição esperada | Risco/condição principal |
| --- | --- | --- | --- | --- | --- |
| HRS-01 | Iulian Mihai | ALTA | MODERADA | Arquitetura de plataforma, SaaS multi-tenant, lifecycle e ADR-002 | Consultoria/cofundação; confirmar afiliações, conflitos e independência |
| HRS-02 | Antonio Messina | ALTA para ADR-001 | MODERADA | Cloud, AWS/EKS, Kubernetes, workload isolation e IAM | Perfil indica vínculo com Conduent; confirmar restrições do empregador e conflito |
| HRS-03 | Saleem Yousaf | ALTA | MODERADA | Threat modeling, STRIDE, Zero Trust, API security e trust boundaries | Consultoria e produto próprio de segurança; controlar vendor bias e validar credenciais |
| HRS-04 | Alan Campos Elias Thomaz / Campos Thomaz Advogados | ALTA | FORTE | Technology transactions, SaaS, licensing, IP e distribuição | Conflict check, jurisdições, escopo e habilitação profissional formal |
| HRS-05 | Adriano Mendes / Assis e Mendes Advogados | ALTA | FORTE | LGPD, privacidade, contratos digitais e governança de dados | Conflict check, jurisdições, papel jurídico e credenciais |
| HRS-06 | Jakub Klech | ALTA | MODERADA | QA independente, test strategy, auditoria e acceptance | Independência efetiva e experiência específica em multi-tenant/security testing |

## 4. Comparação executiva — perfis complementares P2

| Perfil | Candidato preliminar | Adequação documental | Evidência pública | Principal contribuição esperada | Risco/condição principal |
| --- | --- | --- | --- | --- | --- |
| HRS-07 | Ioan Ciprian A. Pascu | ALTA em backup/DR; PARCIAL em SRE amplo | MODERADA | Backup, restore, disaster recovery e cyber resilience | Não cobre sozinho SRE/operations amplo; verificar vínculos e alinhamento com vendors |
| HRS-08 | Carlo Wejszko | MODERADA-ALTA | MODERADA | FinOps, cost allocation, TCO e unit economics | Afiliação atual, independência, certificações e disponibilidade não confirmadas |

**Leitura executiva:** HRS-01 e HRS-02 cobrem arquitetura e infraestrutura; HRS-03 adiciona revisão adversarial de segurança; HRS-04 e HRS-05 cobrem dimensões jurídicas distintas (IP/transações e privacidade); HRS-06 fornece QA independente. HRS-07 e HRS-08 são complementares, não substitutos dos perfis P1.

## 5. Cobertura dos ADRs e combinação de equipe

### ADR-UPRDF-001 — Tenant Isolation Strategy
- HRS-01: avaliar opções de tenancy e trade-offs de arquitetura.
- HRS-02: validar isolamento de compute, rede, Kubernetes, IAM e infraestrutura.
- HRS-03: analisar cross-tenant attack paths, authorization boundaries e threat model.
- HRS-05: avaliar privacidade, residência, ciclo de vida e responsabilidades de dados.
- HRS-06: desenhar testes independentes de isolamento, negative tests e evidências de acceptance.
- HRS-08: contribuir com TCO, custo por tenant e economia das alternativas.
- HRS-07: contribuição complementar para backup/restore e recuperação por tenant.

### ADR-UPRDF-002 — Control Plane / Execution Plane
- HRS-01: arquitetura lógica, boundaries, contratos e topologia.
- HRS-02: infraestrutura, provisioning, workers, rede e isolamento do execution plane.
- HRS-03: trust boundaries, service identity, secrets e privilege separation.
- HRS-06: testes de contratos, fault injection, acceptance e regressão.
- HRS-07: observability, incident response, backup/restore e rollback.
- HRS-08: análise econômica consultiva das opções compartilhadas e isoladas.

**Combinação inicial a considerar pelo CEO:** núcleo P1 multidisciplinar HRS-01 a HRS-06, com HRS-07/HRS-08 acionados apenas se o escopo de revisão justificar. A seleção pode ser parcial; não há obrigação de selecionar todos os perfis ou os candidatos indicados.

## 6. Matriz preliminar de conflitos e independência

| Perfil/candidato | Sinal conhecido no baseline | Declaração necessária | Verificação independente necessária | Gate |
| --- | --- | --- | --- | --- |
| HRS-01 — Iulian Mihai | Consultoria e cofundação/atuação empresarial; afiliações e clientes não integralmente confirmados | Empregadores, clientes relevantes, fornecedores, participação prévia no TDD/UPRDF, interesses financeiros | Confirmar identidade, vínculos e eventual relação com vendors/partes interessadas | PENDENTE |
| HRS-02 — Antonio Messina | Perfil indica vínculo/engajamento com Conduent | Emprego atual, autorização do empregador, exclusividade, confidencialidade, clientes e fornecedores relacionados | Confirmar vínculo e eventuais restrições; verificar conflito com stack/vendor candidato | PENDENTE |
| HRS-03 — Saleem Yousaf | Fundador/diretor de consultoria e envolvimento em produto próprio de segurança | Clientes, produtos, participação financeira, ferramentas próprias que possam ser recomendadas | Verificar se a análise pode ser vendor-neutral e se há conflitos com fornecedores/concorrentes | PENDENTE |
| HRS-04 — Alan Campos Elias Thomaz / escritório | Atuação de escritório em transações tecnológicas e proteção de dados; possíveis relações com clientes do setor | Lista de conflitos em nível suficiente, partes relacionadas, jurisdições, limitações de representação | Conflict check formal pelo escritório antes de receber nomes/documentos confidenciais | PENDENTE |
| HRS-05 — Adriano Mendes / escritório | Atuação em direito digital, contratos e proteção de dados; possíveis relações com clientes do setor | Lista de conflitos em nível suficiente, partes relacionadas, jurisdições, limitações de representação | Conflict check formal pelo escritório antes de receber nomes/documentos confidenciais | PENDENTE |
| HRS-06 — Jakub Klech | Consultor independente declarado; independência efetiva não demonstrada | Clientes recentes/relevantes, vínculos com autores/implementadores, fornecedores e concorrentes | Confirmar independência organizacional e ausência de participação no desenho/implementação sob revisão | PENDENTE |
| HRS-07 — Ioan Ciprian A. Pascu | Perfil com especialização e possíveis alinhamentos de fornecedores de backup/resiliência | Empregadores, parcerias, incentivos, revenda, certificações e relações com vendors | Verificar neutralidade entre fornecedores e vínculos comerciais | PENDENTE |
| HRS-08 — Carlo Wejszko | Contribuições públicas FinOps; afiliação atual não confirmada | Emprego atual, clientes, fornecedores, incentivos, participação em comunidades/organizações relevantes | Confirmar vínculos e independência para recomendações econômicas | PENDENTE |

A matriz acima registra perguntas e sinais preliminares, não acusações ou constatações de conflito. Um conflito pode ser inexistente, mitigável, administrável com recusa parcial ou impeditivo. A decisão exige disclosure e análise documentada.

## 7. Checklist de verificação de credenciais e identidade

### Aplicável a todos os candidatos
- [ ] Confirmar nome completo e identidade profissional por fonte primária adequada.
- [ ] Obter CV ou histórico profissional atualizado e datas de vínculo.
- [ ] Confirmar projetos relevantes, escopo pessoal, responsabilidades e resultados.
- [ ] Solicitar referências profissionais verificáveis, respeitando confidencialidade de terceiros.
- [ ] Validar diretamente com emissores as certificações alegadas, número/ID, titularidade, status e validade.
- [ ] Confirmar formação acadêmica quando for critério material, diretamente com instituição ou serviço oficial.
- [ ] Obter declaração escrita de conflitos, independência, clientes, fornecedores, vínculos, interesses financeiros e participação prévia no projeto.
- [ ] Confirmar disponibilidade, idioma, fuso, modalidade de trabalho e capacidade de cumprir o escopo — somente após autorização de contato.
- [ ] Confirmar ausência de impedimentos de confidencialidade ou obrigações com empregadores/clientes atuais.
- [ ] Registrar evidência, fonte, data, responsável pela checagem e resultado; não armazenar dados pessoais desnecessários.

### Verificações específicas por perfil
- **HRS-01:** validar casos de arquitetura SaaS multi-tenant; solicitar explicação técnica de DB-per-tenant, provisioning, tenant-aware release, disaster recovery e unit economics; validar certificações/formação declaradas.
- **HRS-02:** validar AWS Solutions Architect e CKAD diretamente nos emissores; confirmar participação pessoal em AWS/EKS multi-tenant; testar profundidade em database, cache, object storage, queues, logs e restore, além de Kubernetes.
- **HRS-03:** validar cada certificação relevante diretamente com o emissor e seu status; solicitar exemplo de threat model/STRIDE e metodologia; confirmar experiência prática em API security, IAM, network segmentation e cloud security; exigir disclosure sobre ferramentas próprias.
- **HRS-04:** verificar inscrição e situação profissional na OAB/ordem competente e jurisdições de atuação; confirmar experiência em SaaS, software licensing, reseller/distribution, white-label, chain of title, open-source e sublicensing; executar conflict check formal.
- **HRS-05:** verificar inscrição e situação profissional na OAB/ordem competente; validar formação/certificação DPO alegada diretamente com emissor; confirmar prática em LGPD/GDPR, transferências internacionais, controller/processor, DPA e incident response; executar conflict check formal.
- **HRS-06:** validar ISTQB CTFL e demais certificações alegadas diretamente com emissores; solicitar exemplos de estratégia de teste independente, security testing, tenant isolation e evidência de acceptance; confirmar que não desenhou nem implementou o sistema sob revisão.
- **HRS-07:** validar certificações Commvault/Azure/Dell diretamente com emissores; solicitar casos de backup/restore, RPO/RTO, DR, recuperação granular por tenant e testes de restore; identificar vínculos e incentivos de fornecedores.
- **HRS-08:** validar FinOps Practitioner/Professional/Ambassador conforme aplicável; confirmar experiência atual em TCO, showback/chargeback, unit economics e cost allocation; distinguir contribuição comunitária de experiência profissional comprovada.

Nenhuma dessas verificações foi realizada com os candidatos ou emissores nesta etapa. O checklist está preparado para execução futura somente após autorização específica.

## 8. Critérios de aprovação para avançar à diligência

Um candidato só deve avançar quando:
1. O CEO selecionar explicitamente o perfil/candidato.
2. A identidade e as qualificações essenciais forem verificáveis em fontes primárias.
3. Conflitos e independência forem declarados e avaliados.
4. O escopo individual e os limites do parecer estiverem definidos.
5. Não houver conflito impeditivo não mitigado.
6. O CEO autorizar expressamente o contato preliminar.

**Gate separado:** qualquer convite, compartilhamento do TDD, NDA, proposta, contratação, pagamento, acesso a sistemas ou dados depende de autorização posterior e específica. A autorização para contato não implica autorização para compartilhar material confidencial.

## 9. Registro de seleção do CEO — não preenchido

**Decisão do CEO:** PENDENTE — nenhuma seleção realizada.

| Perfil | Candidato | Decisão do CEO | Condições / observações |
| --- | --- | --- | --- |
| HRS-01 | Iulian Mihai | NÃO DECIDIDO | __________________ |
| HRS-02 | Antonio Messina | NÃO DECIDIDO | __________________ |
| HRS-03 | Saleem Yousaf | NÃO DECIDIDO | __________________ |
| HRS-04 | Alan Campos Elias Thomaz / Campos Thomaz | NÃO DECIDIDO | __________________ |
| HRS-05 | Adriano Mendes / Assis e Mendes | NÃO DECIDIDO | __________________ |
| HRS-06 | Jakub Klech | NÃO DECIDIDO | __________________ |
| HRS-07 | Ioan Ciprian A. Pascu | NÃO DECIDIDO | __________________ |
| HRS-08 | Carlo Wejszko | NÃO DECIDIDO | __________________ |

**Ato de seleção:** não registrado.
**Perfis autorizados para contato:** nenhum.
**Contato autorizado:** NÃO.
**Compartilhamento do TDD autorizado:** NÃO.
**NDA / contratação / despesa autorizados:** NÃO.
**Assinatura/ratificação do CEO:** pendente.

## 10. Registro de evidências e fontes de sourcing

As URLs abaixo são as fontes públicas registradas no baseline de sourcing; a sua existência/consulta anterior não equivale a validação primária de credenciais.

- HRS-01: https://iulianmihai.com/en/experience/ ; https://iulianmihai.com/en/case-studies/saas-transformation/ ; https://iulianmihai.com/en/services/ ; https://www.linkedin.com/in/julianmihai
- HRS-02: https://it.linkedin.com/in/amessina
- HRS-03: https://saleemyousaf.co.uk/about/ ; https://saleemyousaf.co.uk/experience/ ; https://github.com/saleem-yousaf ; https://cyberspartans.co.uk/
- HRS-04: https://chambers.com/lawyer/alan-campos-elias-thomaz-brazil-95:26623174 ; https://camposthomaz.com/atuacao/tech-transactions/ ; https://camposthomaz.com/atuacao/tecnologia-e-negocios-digitais/
- HRS-05: https://assisemendes.com.br/equipe/ ; https://assespro-sp.org.br/adriano-mendes/
- HRS-06: https://jakubklech.com/
- HRS-07: https://be.linkedin.com/in/ionutpascu
- HRS-08: https://www.linkedin.com/posts/carlow_finops-ibm-dlg-activity-7468213582271377409-u2vO ; https://community.ibm.com/community/user/blogs/carlo-wejszko/2025/08/01/pathways-to-finops-adoption

## 11. Estado e gates preservados

| Dimensão | Estado | Evidência / observação |
| --- | --- | --- |
| APROVADO | Pack de preparação solicitado pelo CEO | Seleção de pessoas permanece pendente |
| IMPLEMENTADO | Comparação, matriz preliminar, checklist e registro em branco preparados | Este documento |
| TESTADO | Não aplicável | Nenhuma entrevista, prova técnica ou verificação com emissores |
| VERIFICADO | Conteúdo estruturado a partir do baseline de sourcing lido | Não equivale a validação externa nova |
| SELEÇÃO CEO | PENDENTE | Nenhum candidato selecionado |
| CONFLITOS / INDEPENDÊNCIA | PENDENTE | Nenhuma declaração recebida |
| CREDENCIAIS | PENDENTE | Nenhuma validação primária executada |
| DISPONIBILIDADE / ACEITE | PENDENTE | Nenhum contato |
| ADR-UPRDF-001 / ADR-UPRDF-002 | OPEN | Nenhuma decisão alterada |
| CONTATO / CONTRATO / DESPESA | NÃO REALIZADOS | Restrições mantidas |
| TDD / ACESSO / NDA | NÃO AUTORIZADOS | Nenhum compartilhamento |
| NEON | NÃO CONECTADO | NO NEON |

## 12. Próxima etapa recomendada

CEO revisar a comparação e preencher o registro de seleção. Se desejar avançar, emitir autorização explícita e limitada para contato preliminar somente dos candidatos escolhidos, sem compartilhar o TDD, sem NDA, sem proposta vinculante, sem contratação e sem despesa. A diligência e o acesso a documentos permanecem gates posteriores.

**Encerramento:** pack documental preparado e readback pendente. Nenhum candidato selecionado, contatado ou contratado. ADR-001 e ADR-002 permanecem OPEN.
## 13. CEO Decision Session — aguardando decisões explícitas
**Estado da sessão:** ABERTA — AGUARDANDO DECISÃO DO CEO. Esta continuação não seleciona candidatos, não autoriza contato e não altera ADRs.
**Escopo mantido:** revisão prioritária HRS-01 a HRS-06; HRS-07 e HRS-08 permanecem complementares. Decisões podem ser individuais e parciais.
**Como registrar:** para cada perfil, o CEO deve responder SELECIONAR PARA PRÓXIMA ETAPA, NÃO SELECIONAR ou ADIAR. Selecionar para próxima etapa significa apenas autorizar preparação de diligência; não autoriza contato, compartilhamento de TDD, NDA, contratação, despesas ou acesso.
**Registro de decisões:** HRS-01 — PENDENTE; HRS-02 — PENDENTE; HRS-03 — PENDENTE; HRS-04 — PENDENTE; HRS-05 — PENDENTE; HRS-06 — PENDENTE; HRS-07 — PENDENTE; HRS-08 — PENDENTE.
**Restrições reafirmadas:** NO CONTACT; NO TDD SHARING; NO CONTRACTS; NO FINANCIAL COMMITMENTS; NO NEON. ADR-UPRDF-001 e ADR-UPRDF-002 permanecem OPEN.
**Próximo gate:** receber as decisões explícitas do CEO; então atualizar o registro de seleção sem executar ações externas.
## 14. Registro formal da decisão do CEO — HRS-01 a HRS-08
**Decisão:** APROVADOS — todos os oito perfis HRS-01, HRS-02, HRS-03, HRS-04, HRS-05, HRS-06, HRS-07 e HRS-08 foram selecionados pelo CEO para avançar à etapa de diligência da UPRDF.
**Implementação autorizada:** preparação e execução interna das workstreams individuais de diligência; verificação de identidade e credenciais em fontes primárias; preparação de declarações e verificações de conflito de interesses e independência; definição de escopos, entregáveis e critérios de aceite; mapeamento dos pareceres para ADR-UPRDF-001 (Tenant Isolation Strategy) e ADR-UPRDF-002 (Control Plane / Execution Plane). A seleção não equivale a validação dos candidatos.
**Limites preservados:** NO CONTACT; NO TDD SHARING; NO CONTRACTS; NO FINANCIAL COMMITMENTS; NO NEON. Sem convites, compartilhamento de informação confidencial, NDA, contratação, pagamentos, despesas, acesso ou onboarding. Qualquer desses atos exige autorização específica posterior.
**Gates técnicos:** ADR-UPRDF-001 e ADR-UPRDF-002 permanecem OPEN. Nenhuma implementação técnica da UPRDF, deployment ou operação em produção está autorizada por esta decisão.
**Status:** APROVADO — seleção dos oito perfis. IMPLEMENTADO — registro desta decisão e preparação documental das diligências autorizados; workstreams a desenvolver. TESTADO — não executado. VERIFICADO — pendente de readback desta atualização. PENDENTE — validação factual/primária, conflitos, independência, disponibilidade e aceite dos especialistas, pareceres e decisões dos ADRs.
## 15. CEO authorization — individual workstreams and primary credential verification
**Decisão do CEO:** APROVADA a implementação detalhada dos oito workstreams HRS-01 a HRS-08 e AUTORIZADA a verificação primária de identidade e credenciais, dentro dos limites deste estágio de estruturação.
**Pareceres técnicos:** autorizado preparar dossiês, escopos e matriz de evidências. Parecer técnico independente externo depende de validação de independência e autorização específica para contato/engajamento.
**Parecer jurídico formal:** ADIADO para fase posterior. Nesta fase, somente mapeamento documental de questões de IP, licensing, privacidade, proteção de dados, jurisdições e requisitos a revisar futuramente. Sem contratação de counsel, solicitação de parecer externo ou declaração de conformidade legal.
**Documento operacional:** UPRDF — Individual Specialist Diligence Workstreams & Primary Verification Plan v1.0. Dropbox Paper ID `id:R0dSpLSZfuUAAAAAAAADDg`; revisão 1; readback estrutural confirmado.
**Restrições preservadas:** NO CONTACT; NO TDD SHARING; NO CONTRACTS; NO FINANCIAL COMMITMENTS; NO NEON. Disponibilidade, aceite e declarações diretas de conflito permanecem não avaliados enquanto contato não estiver autorizado.
## 16. Execução documental e primeira rodada de verificação
Foi criado o documento UPRDF — Individual Specialist Diligence Workstreams & Primary Verification Plan v1.0 (Dropbox Paper ID `id:R0dSpLSZfuUAAAAAAAADDg`, revisão 2), contendo oito workstreams individualizados, critérios de evidência, matriz ADR-001/002, adiamento do parecer jurídico formal e primeira rodada de pesquisa pública.
**Resultado resumido:** HRS-04 obteve corroboração parcial do número OAB/SP em fontes oficiais, sem confirmação atual de situação cadastral; HRS-01 e HRS-03 permanecem apoiados apenas em evidência própria/institucional não primária; HRS-02, HRS-06 e HRS-07 aguardam identificadores ou consentimento para validação; HRS-05 e HRS-08 não tiveram credenciais confirmadas em fonte primária nesta rodada.
**Estado:** workstreams documentados e readback confirmado; verificação primária iniciada, mas não concluída para os oito perfis. Nenhum contato ou compartilhamento ocorreu. Parecer jurídico formal adiado para fase posterior; mapeamento documental permanece dentro do escopo.
## 17. Segunda rodada de verificação primária — resultado e lacunas
Em 03/11/2026 foi realizada nova pesquisa pública para os oito perfis. Nenhum candidato foi contatado. Nenhum dos oito atingiu CONFIRMADO EM FONTE PRIMÁRIA para identidade + credencial profissional relevante. HRS-04 e HRS-05 têm corroboração parcial de inscrições OAB por publicações judiciais indexadas, mas sem consulta atual individual no cadastro oficial; HRS-02 requer resolução de homonímia; HRS-06 depende de certificado e consentimento para validação ISTQB; HRS-07 depende de validação direta dos IDs nos emissores; HRS-08 tem Practitioner listado com expiração jul/2026 e demais credenciais ainda autodeclaradas.
**Relatório detalhado e missing information register:** UPRDF — Primary Credential Verification Round 2 & Missing Information Register v1.0. Paper ID `id:R0dSpLSZfuUAAAAAAAADEQ`; revisão 1. https://www.dropbox.com/scl/fi/fdkvopeed6k9veda6mruc/UPRDF-Primary-Credential-Verification-Round-2-Missing-Information-Register-v1.0.paper?rlkey=a6wgr05t3ljqqnewxqv3u4k30&dl=0
**Status:** IMPLEMENTADO — pesquisa pública, classificação, dossiês e registro de lacunas documentados. VERIFICADO — readback documental concluído para relatório, plano de diligência e este pack. TESTADO — nenhum teste técnico UPRDF. PENDENTE — validação individual com emissores, OAB/CNA, identidade, independência, conflitos, disponibilidade e aceite.
**Restrições preservadas:** NO CONTACT; NO TDD SHARING; NO CONTRACTS; NO FINANCIAL COMMITMENTS; NO NEON. Parecer jurídico formal ADIADO. ADR-UPRDF-001/002 permanecem OPEN.
## 18. Terceira rodada — evidências oficiais e badges de emissores
A terceira rodada obteve evidência primária parcial, sem validar integralmente nenhum especialista para engajamento independente: Companies House confirma Saleem Shahed Yousaf como diretor ativo/PSC da Cyber Spartans Limited; Credly identifica Saleem como titular do badge CompTIA SecurityX/CASP+ expirado em 29/10/2024. O badge AWS Cloud Practitioner linkado pelo LinkedIn indica expiração em 05/09/2026, mas a página recuperada não expõe titular e diverge da data setembro/2027 indicada no LinkedIn. Credly confirma quatro badges Commvault emitidos para titulares chamados Ioan Pascu/Ionut Pascu (HRS-07), pendente reconciliar nome com identidade legal. O badge FinOps Practitioner linkado pelo LinkedIn de HRS-08 mostra expiração em 02/07/2026, mas a página recuperada não expõe titular.
HRS-01 não teve badge individual inequívoco localizado. HRS-02 teve o perfil profissional específico e a descrição de papel na Conduent melhor delimitados, mas sem validação pelo empregador ou emissor. HRS-04 OAB/SP 315686 e HRS-05 OAB/SP 196596 continuam sem confirmação individual atual pelo CNA; HRS-05 também mantém discrepância de nome completo. HRS-06 ISTQB CTFL 33216 não teve registro individual confirmado; certificados anteriores a janeiro de 2017 podem não constar no registro público.
**Estado:** diligência documental avançou, mas seleção CEO continua distinta de validação factual, independência e contratação. Nenhum contato, compartilhamento do TDD ou compromisso foi realizado. NO CONTACT; NO TDD SHARING; NO CONSENT ASSUMPTION; NO CONTRACTS; NO FINANCIAL COMMITMENTS; NO NEON. Parecer jurídico formal ADIADO; ADR-UPRDF-001/002 OPEN.
## 19. Limited Specialist Information Requests & Contact Authorization Pack
Preparado **UPRDF — Limited Specialist Information Requests & Contact Authorization Pack v1.0 — Draft for CEO Decision**, Paper ID `id:R0dSpLSZfuUAAAAAAAADFA`, revisão 1. URL: https://www.dropbox.com/scl/fi/ufrw4msg3tephc5n0cxlj/UPRDF-Limited-Specialist-Information-Requests-Contact-Authorization-Pack-v1.0-Draft-for-CEO-Decision.paper?rlkey=i46nk0p2avz7gltg8tp3m6x4e&dl=0
O pack prepara oito solicitações individualizadas, matriz de evidências, declaração de independência/conflitos, limites de dados, controles de contato e CEO Decision Record em branco. **Não houve contato nem autorização de contato.** O gate permanece NO CONTACT UNTIL CEO AUTHORIZATION; NO TDD SHARING; NO CONTRACTS; NO FINANCIAL COMMITMENTS; NO NEON. Parecer jurídico formal ADIADO; ADR-UPRDF-001/002 OPEN.
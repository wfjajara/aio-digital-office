# Source snapshot — Dropbox

- Source ID: id:R0dSpLSZfuUAAAAAAAAD-Q
- Original name: UPRDF — Individual Specialist Diligence Workstreams & Primary Verification Plan v1.0.paper
- Original path: ns:13849106449//01 — PROJETOS ATIVOS/AIO Digital Office/01 — AIO DIGITAL OFFICE (Repositório Mestre)/UPRDF — Individual Specialist Diligence Workstreams & Primary Verification Plan v1.0.paper
- Source URL: https://www.dropbox.com/scl/fi/rt149yqd1jo8oec2bmews
- Retrieved: 2026-12-06
- Status: CONTENT_EXPORTED; source approval state not inferred

---

# UPRDF — Individual Specialist Diligence Workstreams & Primary Verification Plan v1.0
## 1. Finalidade e autoridade
Este documento operacionaliza a decisão do CEO de aprovar HRS-01 a HRS-08 e autorizar a implementação interna de oito workstreams individuais de diligência, incluindo verificação de identidade e credenciais em fontes primárias, avaliação de experiência relevante, preparação de critérios de conflito e independência e definição de escopos de revisão para ADR-UPRDF-001 e ADR-UPRDF-002.
A aprovação dos perfis significa seleção para diligência, não validação factual, contratação, nomeação formal, disponibilidade ou aceite dos especialistas.

## 2. Decisão de fase — pareceres técnicos e jurídicos
**Pareceres técnicos:** autorizada a preparação dos escopos e dos dossiês de evidência. A emissão de parecer técnico independente depende de validação do especialista, confirmação de independência e autorização específica para contato/engajamento.
**Parecer jurídico formal:** ADIADO para fase posterior do projeto. Na fase atual, executar somente mapeamento documental de temas legais, IP, licenciamento, privacidade, proteção de dados, jurisdições e questões a submeter a counsel quando o desenho e o modelo operacional estiverem suficientemente definidos. Não contratar advogado, solicitar parecer externo, assumir conformidade jurídica ou declarar aprovação legal.
**Racional:** o projeto ainda está em estruturação; não há desenho final, jurisdições operacionais definitivas, contratos, clientes, fluxos reais de dados ou modelo comercial final que permitam um parecer jurídico conclusivo.

## 3. Regras de evidência e resultados
Para cada afirmação sobre identidade, credencial, vínculo ou experiência, registrar fonte primária, URL/registro, data da consulta, dado consultado, resultado e limitação. Classificações: CONFIRMADO EM FONTE PRIMÁRIA; CORROBORADO EM FONTE INSTITUCIONAL; NÃO CONFIRMADO; DIVERGENTE; NÃO APLICÁVEL; AGUARDA IDENTIFICADOR/CONSENTIMENTO.
Não inferir que ausência de resultado significa falsidade. Não tratar LinkedIn, currículo próprio, portfólio próprio ou postagem como validação primária. Não coletar dados pessoais excessivos. Quando a validação exigir número de certificado, consentimento ou acesso restrito, marcar como pendente e aguardar etapa autorizada.
Não realizar contato, convite, entrevista, pedido de referências, compartilhamento do TDD, NDA, contratação, pagamento, despesa, acesso ou onboarding nesta fase.

## 4. Workstream HRS-01 — Iulian Mihai
**Área:** arquitetura de plataforma, SaaS multi-tenant e transformação SaaS.
**Objetivo:** verificar identidade profissional, credenciais alegadas, experiência efetiva em arquitetura SaaS multi-tenant, provisioning, tenant lifecycle, isolamento, subscription e unit economics.
**Verificações primárias:** localizar registros oficiais de empresa/afiliação quando publicamente identificáveis; confirmar certificações diretamente com emissores, se forem alegadas e houver identificador; buscar documentação de autoria/participação em projetos em fontes institucionais independentes. Case studies publicados pelo próprio candidato são evidência secundária, não prova primária.
**Entregáveis:** ficha de identidade; matriz de alegações e fontes; experiência por projeto/papel/período; lacunas; adequação para ADR-001/002.
**Critério:** READY FOR CEO REVIEW somente após corroborar identidade e pelo menos uma evidência independente de experiência relevante; caso contrário CONDITIONAL ou HOLD.

## 5. Workstream HRS-02 — Antonio Messina
**Área:** cloud architecture, AWS/EKS, Kubernetes, IAM, networking e isolamento.
**Objetivo:** confirmar identidade, vínculo profissional divulgado, certificações AWS/CKAD alegadas e experiência relevante em plataformas SaaS multi-tenant.
**Verificações primárias:** diretórios oficiais AWS Certification e CNCF/Linux Foundation quando houver dados de validação disponíveis; registros institucionais do empregador/organização; publicações técnicas atribuíveis e verificáveis. Não presumir validade de certificação a partir de perfil social.
**Entregáveis:** ficha de credenciais; evidência de experiência em tenant isolation, IAM, network segmentation e execution plane; conflitos/independência a esclarecer; contribuição ADR-001/002.
**Critério:** READY, CONDITIONAL ou HOLD conforme confirmação independente e relevância comprovada.

## 6. Workstream HRS-03 — Saleem Yousaf
**Área:** security architecture, cloud security, threat modeling, STRIDE, Zero Trust e API security.
**Objetivo:** confirmar identidade, credenciais profissionais alegadas e experiência em arquitetura de segurança e avaliação de ameaças.
**Verificações primárias:** registros oficiais de certificações pelos emissores correspondentes, quando identificáveis; registros empresariais/institucionais públicos; evidências de autoria e responsabilidade técnica em fontes independentes. Conteúdo de portfólio próprio é apenas evidência secundária.
**Entregáveis:** ficha de credenciais; matriz de experiência; mapa de conflitos/vínculos com produtos e vendors; escopo de threat-model review para ADR-001/002.
**Critério:** READY, CONDITIONAL ou HOLD; não presumir independência por ser consultor externo.

## 7. Workstream HRS-04 — Alan Campos Elias Thomaz / Campos Thomaz Advogados
**Área:** tech transactions, software/SaaS licensing, IP, distribuição e contratos tecnológicos.
**Objetivo nesta fase:** validar apenas informações profissionais e institucionais publicamente verificáveis e preparar o mapa de questões jurídicas da UPRDF. Não solicitar nem emitir parecer jurídico formal.
**Verificações primárias futuras, se necessárias e legalmente apropriadas:** cadastro público da OAB na jurisdição aplicável e registros institucionais oficiais do escritório. Diretórios jurídicos e páginas do escritório são fontes secundárias/institucionais, não substituem registro profissional.
**Entregáveis nesta fase:** checklist de temas legais e de IP; mapa de jurisdições/decisões em aberto; lista de documentos que serão necessários para futura revisão; status de validação pública sem contato.
**Gate:** parecer jurídico formal adiado até existir arquitetura, fluxos de dados, jurisdições e modelo contratual/comercial suficientemente definidos e autorização específica do CEO.

## 8. Workstream HRS-05 — Adriano Mendes / Assis e Mendes Advogados
**Área:** privacidade, LGPD, proteção de dados e governança de dados.
**Objetivo nesta fase:** estruturar mapa de privacidade e dados da UPRDF e validar apenas informações profissionais publicamente disponíveis; não contratar DPO nem solicitar parecer formal.
**Verificações primárias futuras, se aplicáveis:** cadastro oficial OAB; emissores oficiais das certificações de privacidade/DPO alegadas; registros institucionais do escritório. Certificações não verificáveis sem identificador ficam pendentes.
**Entregáveis nesta fase:** data inventory template; mapa preliminar de papéis controlador/operador; transferências internacionais, residência, retenção, incidentes e suboperadores como tópicos de design; questões para futura revisão jurídica.
**Gate:** avaliação jurídica formal e aconselhamento regulatório adiados até o desenho de dados e jurisdições estar definido e houver autorização específica.

## 9. Workstream HRS-06 — Jakub Klech
**Área:** QA independente, test architecture, acceptance e security testing.
**Objetivo:** verificar identidade, certificações alegadas e experiência relevante em QA independente, estratégia de testes, fintech/banking/pharma e testes de isolamento multi-tenant.
**Verificações primárias:** diretório oficial ISTQB ou entidade nacional membro para CTFL, quando houver mecanismo público; emissores oficiais PRINCE2/ITIL se aplicável; evidências institucionais independentes de atuação e projetos.
**Entregáveis:** ficha de credenciais; mapa de experiência; critérios de independência; proposta documental de plano de testes e acceptance evidence para UPRDF.
**Critério:** READY somente após avaliar independência em relação ao design e implementação sob revisão; não atribuir função de QA independente antes dessa verificação.

## 10. Workstream HRS-07 — Ioan Ciprian A. Pascu
**Área:** backup, restore, disaster recovery e cyber resilience.
**Objetivo:** confirmar identidade, certificações Commvault/Azure/Dell alegadas e experiência em RPO/RTO, restore, DR, recuperação por tenant e rollback.
**Verificações primárias:** portais oficiais de certificação Commvault, Microsoft Learn Credentials e Dell Technologies, quando identificadores estiverem disponíveis; fontes institucionais verificáveis de empregadores/projetos.
**Entregáveis:** ficha de credenciais; experiência por tecnologia e responsabilidade; mapa de cobertura DR/backup; lacunas de SRE/operations que este perfil não cobre integralmente.
**Critério:** READY, CONDITIONAL ou HOLD. Não considerar este perfil substituto de um SRE/Operations generalista sem evidência adicional.

## 11. Workstream HRS-08 — Carlo Wejszko
**Área:** FinOps, cloud economics, cost allocation, showback/chargeback e unit economics.
**Objetivo:** confirmar identidade, afiliação atual, certificações FinOps alegadas e experiência prática em economia de plataforma e alocação por tenant.
**Verificações primárias:** diretório/emissor oficial FinOps Foundation para credenciais verificáveis; fontes institucionais dos empregadores; publicações profissionais independentes. Posts e artigos pessoais não bastam para confirmar vínculo ou certificação.
**Entregáveis:** ficha de credenciais; experiência em TCO, cost allocation, showback/chargeback, unit economics; mapa de conflitos com vendors e independência.
**Critério:** READY, CONDITIONAL ou HOLD, distinguindo participação comunitária de experiência profissional comprovada.

## 12. Matriz de revisão por ADR
**ADR-UPRDF-001 — Tenant Isolation Strategy:** HRS-01 arquitetura SaaS; HRS-02 cloud/Kubernetes/IAM/networking; HRS-03 threat model/security; HRS-05 requisitos de privacidade e dados em nível de design; HRS-06 plano de testes de isolamento; HRS-07 recuperação e backup por tenant; HRS-08 custo por modelo de isolamento. HRS-04 permanece apenas como mapa de questões de licensing/IP e não emite parecer legal nesta fase.
**ADR-UPRDF-002 — Control Plane / Execution Plane:** HRS-01 topologia e lifecycle; HRS-02 cloud architecture e boundary design; HRS-03 trust boundaries e threat model; HRS-06 testes de integração, autorização e isolamento; HRS-07 resiliência e recovery; HRS-08 custos e observabilidade econômica. HRS-04/HRS-05 contribuem somente com requisitos e questões legais/privacidade documentais, sem parecer formal.

## 13. Checklist de dossiê individual
- Identidade e nome profissional corroborados em fonte apropriada.
- Credenciais verificadas diretamente com emissor/registro oficial, ou status pendente justificado.
- Experiência relevante separada entre alegação própria, evidência institucional e confirmação independente.
- Vínculos profissionais atuais confirmados apenas quando houver fonte primária pública.
- Conflitos de interesse e independência: matriz preliminar; declaração direta somente após autorização de contato.
- Disponibilidade e aceite: NÃO AVALIADOS enquanto NO CONTACT estiver vigente.
- Escopo, entregáveis, limitações e ADRs mapeados.
- Recomendação: READY FOR CEO REVIEW / CONDITIONAL / HOLD, com evidências e lacunas.

## 14. Status, limites e próximos gates
**APROVADO:** seleção dos oito perfis e autorização do CEO para implementar os workstreams e a verificação primária de credenciais/identidade.
**IMPLEMENTADO:** este plano documental individual e a matriz de revisão por ADR.
**TESTADO:** nenhum teste técnico da UPRDF executado nesta atividade.
**VERIFICADO:** readback documental a realizar após gravação; nenhuma credencial individual é declarada confirmada neste documento.
**PENDENTE:** pesquisas primárias individualizadas, dados/IDs necessários para validação de credenciais restritas, declarações de conflito e independência, disponibilidade e aceite.
**ADIADO:** parecer jurídico formal, contratação de counsel e validação legal conclusiva.
**RESTRIÇÕES:** NO CONTACT; NO TDD SHARING; NO CONTRACTS; NO FINANCIAL COMMITMENTS; NO NEON; sem implementação técnica, deployment ou produção.

## 15. Primeira rodada de verificação pública — evidências e limites
**HRS-01 — Iulian Mihai | RESULTADO: NÃO CONFIRMADO EM FONTE PRIMÁRIA.** Foi localizada uma página de case study publicada pelo próprio profissional descrevendo um projeto SaaS com DB-per-tenant, provisioning automatizado, subscription management e FinOps. É evidência auto-publicada e útil para orientar diligência, mas não comprova identidade, cliente, papel ou resultado por fonte independente. Fonte: https://iulianmihai.com/ro/case-studies/saas-transformation/.
**HRS-02 — Antonio Messina | RESULTADO: AGUARDA IDENTIFICADORES.** Nesta rodada não foi localizada confirmação primária individual das certificações AWS/CKAD nem prova oficial de vínculo profissional. A documentação oficial AWS explica que os resultados e histórico ficam na conta AWS Certification e que badges digitais podem ser emitidos via Credly; sem credential ID/badge verificável, a certificação individual não pode ser confirmada. Fonte de processo: https://aws.amazon.com/pt/certification/faqs/.
**HRS-03 — Saleem Yousaf | RESULTADO: NÃO CONFIRMADO EM FONTE PRIMÁRIA.** Site profissional e site da Cyber Spartans apresentam alegações de experiência e certificações AWS/Azure/CEH, mas são fontes do próprio profissional/consultoria. O perfil público também lista credenciais e identificador de Azure Fundamentals, mas não foi possível validar com emissor nesta rodada. Fontes secundárias/autodeclaradas: https://cyberspartans.co.uk/ ; https://saleemyousaf.co.uk/experience/ ; https://uk.linkedin.com/in/saleemyousaf.
**HRS-04 — Alan Campos Elias Thomaz | RESULTADO: CORROBORADO PARCIALMENTE POR FONTES OFICIAIS.** A página institucional do escritório o identifica como sócio fundador e descreve atuação em direito e tecnologia. Documento oficial da ANPD reproduz inscrição OAB/SP nº 315.686; publicação no Diário Eletrônico da OAB também lista o nome e o número. Isso corrobora nome e inscrição histórica, mas não substitui consulta atual de situação/regularidade diretamente na OAB. Fontes: https://camposthomaz.com/equipe/alan-campos-elias-thomaz/ ; https://www.gov.br/anpd/pt-br/assuntos/fiscalizacao-2/saiba-como_fiscalizamos/arquivos-processos-de-fiscalizacao-concluidos/copy_of_versopblicatelegram_completo.pdf/%40%40display-file/file ; https://diario.oab.org.br/assets/diarios/diario-eletronico-oab-12-11-2024.pdf.
**HRS-05 — Adriano Mendes | RESULTADO: NÃO CONFIRMADO EM REGISTRO PROFISSIONAL PRIMÁRIO.** A página institucional do escritório e a página da ASSESPRO-SP descrevem Adriano Mendes como advogado e fundador, com atuação em direito digital e proteção de dados. Não foi localizada nesta rodada confirmação atual de inscrição OAB ou verificação de certificação DPO diretamente por emissor. Fontes institucionais, não registro primário: https://assisemendes.com.br/equipe/ ; https://assespro-sp.org.br/adriano-mendes/.
**HRS-06 — Jakub Klech | RESULTADO: AGUARDA IDENTIFICADOR/CONSENTIMENTO.** Não foi localizada confirmação primária individual do ISTQB CTFL. Um board nacional ISTQB consultado informa que a verificação exige formulário, certificado e carta de consentimento, e pode ter taxa; portanto, sem documento/consentimento do titular, a confirmação não pode ser concluída. Fonte do mecanismo: https://itb.istqb.in/certification-verification.
**HRS-07 — Ioan Ciprian A. Pascu | RESULTADO: AGUARDA IDENTIFICADORES.** Não foi localizada confirmação individual primária de certificações Commvault, Microsoft Azure ou Dell. Para avançar, são necessários IDs públicos de credencial ou artefatos verificáveis em portais oficiais dos emissores; não inferir validade a partir de perfil profissional.
**HRS-08 — Carlo Wejszko | RESULTADO: NÃO CONFIRMADO EM FONTE PRIMÁRIA.** Não foi localizada confirmação individual de credenciais FinOps por diretório/emissor oficial nem confirmação primária de vínculo atual. Artigos e posts profissionais anteriormente identificados permanecem evidência secundária e não bastam para validar certificações ou emprego.
**Conclusão da rodada:** a verificação primária foi iniciada por pesquisa de fontes oficiais e institucionais. Somente HRS-04 obteve corroboração parcial em documento governamental e publicação oficial da OAB quanto ao número de inscrição, sem confirmação de situação atual. Para os demais perfis, as credenciais individuais permanecem NÃO CONFIRMADAS ou AGUARDAM identificadores/consentimento. Nenhum candidato foi contatado. A seleção CEO permanece válida; a validação factual continua em andamento.
## 16. Segunda rodada de verificação pública e missing information register
Foi concluída nova pesquisa pública para HRS-01 a HRS-08 em 03/11/2026. Nenhum dos oito perfis atingiu CONFIRMADO EM FONTE PRIMÁRIA para identidade + credencial relevante nesta rodada. Foram localizadas evidências secundárias/institucionais e canais oficiais de validação, mas as consultas individuais de emissores/OAB não foram concluídas.
**Resultados principais:** HRS-01 e HRS-03 permanecem em evidência autodeclarada; HRS-02 exige resolução de homonímia e IDs AWS/CKAD; HRS-04 tem OAB/SP 315686 corroborada por publicação judicial indexada, mas situação atual não consultada no CNA/OAB; HRS-05 tem OAB/SP 196596 associado em publicação judicial ao nome completo Adriano Campos de Assis e Mendes, exigindo confirmação de identidade e status atual; HRS-06 lista ISTQB CTFL ID 33216, mas verificação formal exige certificado e consentimento; HRS-07 lista IDs/badges Commvault, Microsoft e Dell sem validação do emissor; HRS-08 lista Practitioner com expiração em jul/2026 e Professional/Trainer autodeclarados, pendentes de confirmação FinOps.
**Relatório completo:** UPRDF — Primary Credential Verification Round 2 & Missing Information Register v1.0. Dropbox Paper ID `id:R0dSpLSZfuUAAAAAAAADEQ`; revisão 1. URL: https://www.dropbox.com/scl/fi/fdkvopeed6k9veda6mruc/UPRDF-Primary-Credential-Verification-Round-2-Missing-Information-Register-v1.0.paper?rlkey=a6wgr05t3ljqqnewxqv3u4k30&dl=0
**Restrições preservadas:** NO CONTACT; NO TDD SHARING; NO CONTRACTS; NO FINANCIAL COMMITMENTS; NO NEON. Parecer jurídico formal ADIADO. ADR-UPRDF-001/002 permanecem OPEN.
## 17. Terceira rodada — registros oficiais e badges de emissores
A rodada de 03/11/2026 obteve: HRS-03 — Companies House confirma Saleem Shahed Yousaf como diretor ativo e pessoa com controle significativo da Cyber Spartans Limited (company 13735278); Credly identifica Saleem como titular do badge CompTIA SecurityX/CASP+ expirado em 29/10/2024. O badge AWS Cloud Practitioner linkado pelo LinkedIn indica expiração em 05/09/2026, mas a página recuperada não expõe titular e diverge da data setembro/2027 indicada no LinkedIn. HRS-07 — quatro badges Credly Commvault foram confirmados para titulares nomeados Ioan Pascu/Ionut Pascu; reconciliar a variante do nome com a identidade completa do perfil continua pendente; Dell CertMetrics falhou por SSL e Microsoft H295-7088 não foi validado. HRS-08 — Credly confirma emissão/expiração em 02/07/2026 do badge FinOps Practitioner linkado pelo LinkedIn, mas a página recuperada não expõe titular; a associação a Carlo depende do perfil secundário. Professional/Trainer/Ambassador permanecem autodeclarados sem badge individual localizado.
HRS-01: não foram localizados badges inequívocos vinculados ao perfil; homônimos não foram atribuídos. HRS-02: perfil específico linkedin.com/in/amessina melhor delimita o candidato e descreve cargo Conduent em plataforma SaaS multi-tenant AWS, mas vínculo e credenciais não foram confirmados pela empresa/emissores. HRS-04: consulta individual atual OAB/SP 315686 não concluída. HRS-05: OAB/SP 196596 e nome completo não reconciliados; status atual não confirmado. HRS-06: ISTQB CTFL 33216 listado no perfil, mas não foi obtido registro individual; certificados pré-2017 podem não constar do registro público ISTQB.
**Fontes primárias principais:** Companies House — https://find-and-update.company-information.service.gov.uk/company/13735278/officers ; https://find-and-update.company-information.service.gov.uk/company/13735278/persons-with-significant-control ; Credly Commvault — https://credly.com/badges/da495186-2c26-4d9d-8f07-ace32ab5d60f ; https://credly.com/badges/708dca6e-2381-4ed0-8796-8c99ebc4b370 ; https://credly.com/badges/4dc4860e-8b4e-4654-b75d-24b3d7a99ada ; https://credly.com/badges/14241335-4659-4ef6-9c27-c66cb2ffcf04 ; Credly CompTIA — https://credly.com/badges/62872317-3a0d-4a0c-a46c-53e1563c2dd9 ; Credly AWS — https://credly.com/badges/b356f778-7f0f-4f30-b38a-64c2fd917148 ; Credly FinOps — https://credly.com/badges/65869535-c82b-4ee0-ba62-6ab124d69f27 .
**Limites:** o registro CNA foi localizado, mas nenhuma consulta individual atual de OAB foi concluída; badge indisponível ou endpoint com falha não equivale a credencial inválida; evidência primária de badge não prova competência prática, experiência alegada ou independência. NO CONTACT e demais restrições continuam ativas.
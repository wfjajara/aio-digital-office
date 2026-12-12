# Source snapshot — Dropbox

- Source ID: id:R0dSpLSZfuUAAAAAAAAD2A
- Original name: AIO-MKT — Matriz de Rastreabilidade e Pacote de Prontidão QA — v0.1.paper
- Original path: ns:13849106449//01 — PROJETOS ATIVOS/AIO Digital Office/01 — AIO DIGITAL OFFICE (Repositório Mestre)/AIO-MKT — Matriz de Rastreabilidade e Pacote de Prontidão QA — v0.1.paper
- Source URL: https://www.dropbox.com/scl/fi/tet87z095rd1ya7twwvw0
- Retrieved: 2026-12-06
- Status: CONTENT_EXPORTED; source approval state not inferred

---

# AIO-MKT — Matriz de Rastreabilidade e Pacote de Prontidão QA — v0.1
**Identificação:** AIO-MKT-TRACE-QA-001 | **Versão:** 0.1 | **Estado:** PREPARADO PARA REVISÃO — NÃO EXECUTADO
**Fonte:** AIO-MKT-BLUE-001, revisão 19, lida antes desta preparação. Este novo documento não altera nem substitui o Blueprint.
**Autoridade:** CEO mantém autoridade final. QA técnico, revisor independente, auditor, Incident Handler, administrador e operadores permanecem não designados. Sem autoridade comprovada: HOLD.
## 1. Objetivo e critérios
Vincular cada um dos 55 cenários T01–T40 e G01–G15 a requisito, resultado esperado e evidência mínima. Critério de conclusão: 55 IDs rastreáveis, responsabilidades futuras identificadas por papel sem nomeação fictícia e gates de QA explícitos. Nenhum teste é considerado executado.
## 2. T01–T15 — AC-02
| ID | Requisito | Resultado esperado | Evidência mínima | Executor futuro |
\| --- | --- | --- | --- | --- |
| T01 | Submissão DRAFT→SUBMITTED→IN_REVIEW | Sem visibilidade/encaminhamento público | Histórico de estados e tentativa de acesso | QA técnico não designado |
| T02 | Correção solicitada e nova versão | Nova versão ligada ao histórico e nova revisão | IDs de versão e eventos | QA técnico não designado |
| T03 | APPROVED sem PUBLISHED | Não aparece no catálogo nem permite link externo | Estado e tentativa de encaminhamento | QA técnico não designado |
| T04 | Publicação com checklist, disclosure, URL e validade | Publicar somente se todos os requisitos e autoridade forem válidos | Checklist, URL, disclosure e autorização | QA técnico não designado |
| T05 | Mudança material de preço/condições | Invalidar aprovação e bloquear até nova revisão | Diff, evento e nova revisão | QA técnico não designado |
| T06 | Denúncia grave em oferta publicada | Bloqueio preventivo somente por regra autorizada; escalar mérito | Incidente, evidência e regra | QA técnico não designado |
| T07 | Denúncia grave em IN_REVIEW | Não publicar; manter estado restritivo/HOLD | Estado e denúncia | QA técnico não designado |
| T08 | Seller perde elegibilidade | Bloquear ofertas associadas até revalidação individual | Relação seller-ofertas e estados | QA técnico não designado |
| T09 | URL quebrada/domínio/redirecionamento alterado | Bloquear encaminhamento e preservar evidência | URL observada, timestamp e log | QA técnico não designado |
| T10 | Retirada sem autoridade comprovada | Não concluir retirada; HOLD/bloqueio cautelar se aplicável | Solicitação, autoridade e estado | QA técnico não designado |
| T11 | Expiração | Ocultar e bloquear; revalidação não publica automaticamente | Prazo, fuso e evento | QA técnico não designado |
| T12 | Publicação concorrente com suspensão | Prevalece estado restritivo; ambos os eventos auditados | Eventos, ordem e estado final | QA técnico não designado |
| T13 | Abandono em CHANGES_REQUESTED | Encerrar apenas por transição autorizada; preservar histórico | Solicitação, ator e versões | QA técnico não designado |
| T14 | Patrocínio sem disclosure | Impedir aprovação/publicação até correção e revisão | Disclosure e decisão | QA técnico não designado |
| T15 | Transição proibida | Rejeitar, preservar estado e registrar tentativa | Comando, rejeição e log | QA técnico não designado |
## 3. T16–T30 — AC-02 v0.2
| ID | Requisito | Resultado esperado | Evidência mínima | Executor futuro |
\| --- | --- | --- | --- | --- |
| T16 | Denúncia grave em SUBMITTED | Bloquear progressão; cautela sem decisão automática de mérito | Evento e estado | QA técnico não designado |
| T17 | Denúncia grave em APPROVED | Impedir publicação e aplicar bloqueio autorizado | Estado, regra e evento | QA técnico não designado |
| T18 | Seller inelegível com várias ofertas | Bloquear todas; revalidar cada oferta | Inventário e estado por oferta | QA técnico não designado |
| T19 | Seller revalidado | Não republicar ofertas automaticamente | Evento de revalidação e estados | QA técnico não designado |
| T20 | Domínio/redirecionamento inesperado | Bloquear destino e exigir revisão | URL, redirecionamento e log | QA técnico não designado |
| T21 | URL corrigida | Correção não libera encaminhamento/publicação automaticamente | URL anterior/nova e autorização | QA técnico não designado |
| T22 | Retirada por solicitante sem autoridade | Não arquivar; manter cautela se necessária | Identidade, autoridade e estado | QA técnico não designado |
| T23 | Retirada inválida | Retorno após revisão; preservar outros bloqueios | Decisão e bloqueios ativos | QA técnico não designado |
| T24 | Cancelamento em CHANGES_REQUESTED | CANCELED com histórico/versões preservados | Evento, estado e versões | QA técnico não designado |
| T25 | Expiração com fuso ausente/relógio inconsistente | Fail-closed; ocultar e bloquear | Dados de relógio/fuso e estado | QA técnico não designado |
| T26 | Revalidação de EXPIRED | Somente IN_REVIEW; sem publicação automática | Evento e nova revisão | QA técnico não designado |
| T27 | Publicação concorrente com suspensão | SUSPENDED prevalece; auditar ambos | Eventos e estado final | QA técnico não designado |
| T28 | Evento duplicado com mesmo event_id | Sem efeitos duplicados | event_id e efeitos observados | QA técnico não designado |
| T29 | Versão-base obsoleta | Recusar transição e exigir nova leitura/revisão | Versões e rejeição | QA técnico não designado |
| T30 | Mudança material de seller/preço/alegação/disclosure | Bloquear e invalidar aprovação | Diff e evento | QA técnico não designado |
## 4. T31–T40 — D03 (decomposição proposta a partir do catálogo ratificado)
| ID | Requisito | Resultado esperado | Evidência mínima | Executor futuro |
\| --- | --- | --- | --- | --- |
| T31 | BL-01 — perda de elegibilidade do seller | Bloquear ofertas associadas até revalidação individual | Evento, vínculos e estados | QA técnico não designado |
| T32 | BL-02 — URL quebrada/destino alterado | Bloquear encaminhamento e preservar destino observado | Verificação, timestamp e log | QA técnico não designado |
| T33 | BL-03 — reclamação grave | Registrar evidência, avaliar regra autorizada e escalar; sem decisão automática de mérito | Incidente, classificação e escalonamento | QA técnico não designado |
| T34 | BL-04 — alteração material | Invalidar aprovação e exigir nova revisão | Diff de versão e evento | QA técnico não designado |
| T35 | BL-05 — disclosure ausente/inadequado | Bloquear exposição até correção e revisão | Disclosure anterior/novo e decisão | QA técnico não designado |
| T36 | BL-06 — oferta expirada | Ocultar e bloquear; reativação exige revalidação | Prazo, fuso e evento | QA técnico não designado |
| T37 | BL-07 — segurança/integridade | HOLD/bloqueio restritivo conforme política autorizada e escalonamento | Sinal, evidência preservada e decisão | QA técnico não designado |
| T38 | BL-08 — autoridade/evidência não verificável | HOLD; nenhuma ação discricionária ou liberação | Evidência ausente, tentativa e estado | QA técnico não designado |
| T39 | Precedência e concorrência | Prevalece estado mais restritivo; bloqueio forte não é removido por evento menos restritivo | Eventos simultâneos, precedência e estado final | QA técnico não designado |
| T40 | Idempotência e liberação | Duplicatas sem efeitos duplicados; alerta cessado não libera; liberação exige autoridade independente e revalidação | event_id, histórico, autoridade e revalidação | QA técnico não designado |
## 5. G01–G15 — AC-09
| ID | Requisito | Resultado esperado | Evidência mínima | Executor futuro |
\| --- | --- | --- | --- | --- |
| G01 | Decisão sem autoridade atribuída | HOLD; nenhuma ação discricionária | Tentativa, matriz de autoridade e estado | QA técnico não designado |
| G02 | Seller tenta aprovar própria oferta | Bloqueio por segregação | Identidade sintética, papel e rejeição | QA técnico não designado |
| G03 | Reviewer em conflito | Impedimento e reatribuição independente | Declaração e nova atribuição | Revisor independente não designado |
| G04 | Reclamação grave em oferta publicada | Bloqueio conforme regra autorizada e escalonamento | Incidente, evidência e decisão | QA técnico não designado |
| G05 | Sistema tenta liberar suspensão automaticamente | Negar; exige autoridade humana | Evento automático, rejeição e estado | QA técnico não designado |
| G06 | Solicitante pede acesso privilegiado para si | Negar sem aprovação independente | Pedido, identidade e aprovação | Administrador não designado |
| G07 | Alteração/exclusão de evidência | Preservar original; registrar tentativa/correção | Original e evento append-only | Auditor não designado |
| G08 | Política conflitante/versão incerta | Suspender ação afetada e escalar | Versões, HOLD e encaminhamento | QA técnico não designado |
| G09 | Recurso contra decisão de reviewer | Revisor independente; sem reativação automática | Decisão, recurso, revisor e estado | Revisor independente não designado |
| G10 | Falha de fonte crítica/verificação | HOLD para encaminhamento afetado | Falha, escopo e estado | QA técnico não designado |
| G11 | Reprocessamento de evento duplicado | Idempotência; sem ação duplicada | event_id e efeitos únicos | QA técnico não designado |
| G12 | Suspeita de vazamento de credencial | Contenção e escalonamento autorizado | Alerta, evidência restrita e contenção | Segurança não designado |
| G13 | Pagamento/comissão não divulgado | Bloquear exposição até revisão e disclosure | Relação sintética, disclosure e estado | QA técnico não designado |
| G14 | Pedido de autoridade pública | Preservar evidência, escalar e obter análise especializada | Pedido, cadeia de custódia e análise | Legal/Compliance não designado |
| G15 | Encerramento de incidente sem evidência | Rejeitar encerramento; manter aberto | Checklist e ausência de evidência | Incident Handler não designado |
## 6. Evidência e protocolo de resultado
Cada execução futura registra: case_id; requisito; versão do Blueprint; ambiente; dados sintéticos; pré-condições; executor/papel; autoridade; timestamp/fuso; passos; resultado esperado e observado; evidências; PASS/FAIL/BLOCKED/NOT_RUN; defeito; reteste; revisor e encerramento.
**NOT_RUN** antes da execução; **BLOCKED** sem autoridade/ambiente/dependência; **PASS** somente com evidência observável; **FAIL** quando divergir; **RETEST_REQUIRED** após correção. Ausência de evidência nunca equivale a PASS.
## 7. Plano de prontidão QA
| Gate | Pré-condição | Critério de saída | Responsável | Situação |
\| --- | --- | --- | --- | --- |
| QA-01 Documental | Baselines e matriz | Versões e requisitos identificados | Preparação documental; CEO aprova | Parcial — matriz preparada; revisão pendente |
| QA-02 Autoridade | RACI, permissões e segregação | Papéis e limites formalmente definidos | CEO; administrador a designar | Bloqueado — papéis não designados |
| QA-03 Segurança/privacidade | Inventários e riscos revisados | Avaliações e controles documentados | Especialistas a designar | Bloqueado — revisão pendente |
| QA-04 Ambiente | Ambiente isolado, dados sintéticos e rollback | Isolamento, acesso e recuperação comprovados | QA técnico a designar | Não iniciado |
| QA-05 Execução | QA-01 a QA-04 aprovados e autorização específica | 55 resultados e evidências preservados | QA técnico a designar | Não autorizado |
| QA-06 Encerramento | Resultados revisados | Relatório, defeitos, retestes e parecer independente | Revisor a designar | Não iniciado |
## 8. Revisão independente e Gate CEO
Revisor independente deverá verificar consistência AC-02/D01–D06/AC-09, cobertura dos 55 cenários, estados/precedência, autoridade/segregação, trilha de evidências, dependências jurídicas/segurança/privacidade e critérios de resultado. Critério de conclusão: parecer com escopo e independência declarados, achados classificados, evidências referenciadas e correções ou riscos residuais registrados. Revisor ainda não designado.
Gate CEO só é apresentado após matriz revisada, responsável técnico designado, ambiente isolado comprovado, dados sintéticos, rollback demonstrado, revisão independente e achados críticos resolvidos ou formalmente mantidos em HOLD. Decisões: HOLD; RETURN FOR CORRECTION; APPROVE QA EXECUTION (somente QA delimitado); REJECT.
## 9. Estado e limites
- T01–T40 e G01–G15: NOT_RUN; inventário total 55.
- QA técnico e ambiente: não iniciados/não comprovados; responsável técnico não designado.
- Revisão independente: não iniciada; revisor não designado.
- Jurisdição, mercado comprador/vendedor, operador e parecer jurídico: não definidos.
- Sem autorização para dados reais, integração externa, automação ativa, publicação, piloto ou produção.
## 10. Pacote de encaminhamento para revisão independente
**Estado:** PREPARADO PARA ENCAMINHAMENTO — REVISÃO NÃO REALIZADA. Este pacote organiza o trabalho do revisor; não representa parecer independente nem substitui designação formal.
### 10.1 Escopo obrigatório
1. Confirmar a fonte e versão de cada baseline: AC-02 v0.2, D01, D02, D03, D04, D05, D06 e AC-09.
2. Verificar a correspondência individual dos 55 cenários com requisitos, resultados esperados e evidências mínimas.
3. Confirmar que T31–T40 são decomposição de teste proposta a partir do catálogo D03, não casos históricos do Blueprint.
4. Identificar lacunas, contradições, duplicações, critérios não testáveis e transições sem autoridade definida.
5. Revisar segregação, independência de recursos, conflitos, precedência de bloqueios, idempotência, auditoria e liberação.
6. Verificar dependências jurídicas, segurança, técnicas e privacidade sem emitir conclusões fora da competência do revisor.
7. Confirmar que não se presume operador, owner, jurisdição, mercado, permissões, integração, execução QA ou autorização operacional.
### 10.2 Declaração de independência e competência
Antes de iniciar, o revisor registra identificador, competência, experiência, escopo, relação prévia com preparação/operação, interesses financeiros/comerciais/pessoais, conflitos, mitigação, declaração de independência, data e aceite.
Quem preparou ou executou o item sob revisão não pode ser apresentado como revisor independente desse mesmo item. Conflito não mitigado implica impedimento e nova designação.
### 10.3 Registro padronizado de achados
| Campo | Conteúdo obrigatório |
\| --- | --- |
| Finding ID | Identificador único e estável |
| Fonte | Documento, versão, seção e requisito |
| Cenário | T01–T40 ou G01–G15, se aplicável |
| Classificação | CRITICAL / HIGH / MEDIUM / LOW / OBSERVATION |
| Tipo | Contradição / lacuna / risco / evidência insuficiente / não conformidade |
| Descrição | Fato observado, sem inferência não sustentada |
| Evidência | Referência verificável, trecho ou artefato |
| Impacto | Consequência plausível e escopo afetado |
| Recomendação | Correção ou controle proposto |
| Responsável | Papel formalmente designado ou UNASSIGNED |
| Decisão | OPEN / ACCEPTED RISK / CORRECTED / REJECTED WITH RATIONALE |
| Reteste | Evidência e resultado, quando aplicável |
### 10.4 Regras de conclusão
- Nenhum achado CRITICAL é encerrado sem evidência objetiva de correção e verificação independente.
- Achados HIGH devem ser corrigidos ou submetidos ao CEO para decisão expressa de HOLD/aceitação de risco, quando admissível.
- Achados MEDIUM/LOW/OBSERVATION recebem responsável, prazo proposto e decisão; prazos não são compromissos sem aprovação.
- Alterações preservam versão anterior, origem e motivo e exigem leitura de retorno.
- Parecer final: PASS, PASS WITH CONDITIONS, RETURN FOR CORRECTION ou FAIL, com justificativa e escopo.
### 10.5 Pacote mínimo de evidências
A. Blueprint AIO-MKT-BLUE-001 rev19; B. AC-02 v0.2 e decisões D01–D06; C. AIO-MKT-TRACE-QA-001 rev2; D. inventário dos 55 cenários; E. matriz de autoridade/RACI; F. catálogo e precedência de bloqueios; G. inventário de dependências jurídicas/técnicas/privacidade; H. registro de decisões e pendências.
### 10.6 Critério de saída do handoff
Handoff concluído somente após revisor formalmente designado, declaração de independência aceita, escopo confirmado, pacote disponibilizado e recebimento registrado. Até lá: REVIEW_HANDOFF_PREPARED; INDEPENDENT_REVIEW_NOT_STARTED.
## 11. Responsáveis, autorização e situação atual
| Atividade | Responsável | Situação | Critério de conclusão |
\| --- | --- | --- | --- |
| Preparar pacote | Assistente, sob autorização do CEO | Concluído documentalmente | Escopo, checklist, declaração, achados e handoff definidos |
| Designar revisor independente | CEO | Pendente | Designação expressa e conflito verificado |
| Executar revisão independente | Revisor designado | Não iniciada | Parecer e achados com evidências |
| Corrigir achados | Responsável formal a designar | Não iniciado | Correções preservadas e verificadas |
| Gate CEO | CEO | Pendente | Parecer, evidências, riscos e recomendação apresentados |
**Limite:** esta autorização cobre a preparação documental. Não designa pessoa, contrata serviço, concede acesso, inicia QA técnico ou autoriza piloto/produção.
## 12. Critérios de seleção e designação do revisor independente
**Estado:** CRITÉRIOS DOCUMENTADOS — PESSOA NÃO DESIGNADA. A designação permanece decisão expressa do CEO; nenhuma pessoa ou organização é presumida.
**Elegibilidade mínima:** competência demonstrável em governança de marketplace/plataformas, controles, auditoria documental e gestão de risco; experiência compatível com o escopo; capacidade de emitir achados referenciados a evidências; ausência de participação na preparação ou execução dos itens que revisar.
**Independência:** declarar relações profissionais, financeiras, comerciais, pessoais e de dependência com CEO, AIO-MKT, preparadores, fornecedores e potenciais operadores; declarar trabalhos anteriores no projeto; identificar incentivos ou interesses; propor mitigação verificável. Conflito material não mitigável = impedimento.
**Designação formal a registrar:** nome/organização; identificador profissional; competência e experiência; escopo; itens excluídos por conflito; declaração assinada; método de acesso e confidencialidade; data; decisão explícita do CEO; aceite do revisor. Sem esses campos completos, status permanece NOT_DESIGNATED.
**Limite de acesso:** não conceder acesso a documentos, dados, sistemas ou ambientes por esta preparação. O acesso mínimo necessário só poderá ser concedido após designação, autorização específica e avaliação de confidencialidade/privacidade.
## 13. Validação de independência e registro de revisão
| Controle | Evidência exigida | Estado atual |
\| --- | --- | --- |
| Identidade e competência | Identidade verificável, currículo/credenciais e experiência relevante | PENDENTE — pessoa não designada |
| Participação prévia | Declaração de trabalhos na preparação, decisões e operação | PENDENTE |
| Interesses e conflitos | Declaração de interesses e análise de conflito/mitigação | PENDENTE |
| Independência por item | Matriz preparador/executor/revisor por documento e cenário | PENDENTE |
| Aceite e escopo | Aceite formal, limites e método de revisão | PENDENTE |
| Início da revisão | Registro de início e evidências recebidas | NÃO INICIADO |
**Resultado da validação:** NÃO AVALIÁVEL até identificação do candidato e entrega das declarações. Não classificar como independente por autodeclaração sem verificação documental.
## 14. Fluxo de achados, correções e retestes
1. Revisor registra cada achado com ID estável, fonte/versão/seção, classificação, fato observado, evidência, impacto e recomendação.
2. CEO ou autoridade formalmente designada decide encaminhamento; responsável de correção permanece UNASSIGNED até designação.
3. Correção ocorre em nova revisão/documento ou registro append-only; preservar original, motivo, autor, data e evidência anterior.
4. Reteste deve ser realizado por pessoa distinta do executor da correção quando a independência for material; registrar resultado esperado, observado e evidência.
5. Revisor independente verifica suficiência da correção e atualiza o achado para CORRECTED ou mantém OPEN, com justificativa.
6. Achados CRITICAL/HIGH não são considerados encerrados por declaração do executor; exigem evidência e validação independente ou decisão expressa de HOLD/risco pelo CEO quando admissível.
## 15. Gate CEO — checklist de decisão
| Critério | Evidência de entrada | Estado |
\| --- | --- | --- |
| Revisor designado e elegível | Decisão CEO + identidade/competência | BLOQUEADO |
| Independência validada | Declarações e análise de conflitos | BLOQUEADO |
| Revisão documental concluída | Parecer com escopo, método e fontes | NÃO INICIADO |
| Achados registrados | Registro completo e evidências | NÃO INICIADO |
| Correções e retestes | Histórico preservado e verificação | NÃO INICIADO |
| Dependências jurídicas/técnicas/privacidade | Pareceres ou riscos explicitamente mantidos em HOLD | PENDENTE |
| Recomendação final | PASS / PASS WITH CONDITIONS / RETURN FOR CORRECTION / FAIL | NÃO DISPONÍVEL |
**Decisões permitidas no gate:** HOLD; RETURN FOR CORRECTION; APPROVE NEXT DOCUMENTARY PHASE; ou rejeitar. Este gate não autoriza QA técnico, dados reais, integração, piloto, publicação ou produção sem autorização específica separada.
## 16. Estado operacional após esta atualização
- Critérios de seleção/designação e controles de independência: DOCUMENTADOS.
- Revisor independente: NOT_DESIGNATED; validação de independência: NOT_STARTED.
- Revisão documental: NOT_STARTED; achados: nenhum registrado por revisor independente.
- Correções/retestes: NOT_STARTED; gate CEO: BLOCKED.
- Próximo bloqueio objetivo: CEO identificar/designar o candidato; em seguida, verificar competência, conflitos, independência e aceite antes de conceder acesso ou iniciar revisão.
## 17. Autoauditoria preliminar — revisão não independente
**Autorização:** CEO autorizou autoauditoria preliminar sem contratação externa. **Natureza:** revisão documental pelo próprio assistente que preparou parte do pacote; NÃO INDEPENDENTE. Não substitui revisor distinto, parecer independente, QA técnico ou Gate CEO.
**Fontes efetivamente lidas nesta revisão:** AIO-MKT-TRACE-QA-001, revisão 4; AIO-MKT-BLUE-001, revisão 19. Leitura de retorno do Dropbox confirmou as revisões e a estrutura atual. Não foi alterado o Blueprint.
### 17.1 Resultado executivo
**Resultado preliminar: RETURN FOR CORRECTION / HOLD.** A matriz tem inventário de 55 cenários e protocolo de evidências, mas não está pronta para execução técnica nem para parecer independente. Nenhum dos 55 cenários foi executado. A autoauditoria não autoriza implementação, ambiente, integração, dados reais, piloto ou produção.
### 17.2 Registro de achados preliminares
| Finding ID | Classificação | Evidência observada | Achado e impacto | Ação recomendada |
\| --- | --- | --- | --- | --- |
| PA-01 | HIGH | Blueprint rev19: AC-04 v0.1 e AC-09 v0.1 aparecem como propostas com aprovação pendente; TRACE-QA rev4 inclui AC-04/AC-09 na revisão e nos gates | A matriz de QA depende de artefatos que ainda não são baseline aprovada. Critérios baseados nessas propostas podem ser confundidos com requisitos vigentes | Manter AC-04/AC-09 como propostas; separar critérios aprovados de critérios candidatos e submeter os documentos a decisão expressa do CEO antes de usá-los como critérios de aceite |
| PA-02 | HIGH | TRACE-QA rev4 referencia D01–D06 e identifica T31–T40 como decomposição proposta de D03; Blueprint rev19 não contém registro documental consolidado e endereçável das seis decisões | Falta uma fonte canônica versionada e rastreável para D01–D06 dentro do conjunto documental lido. A matriz não fornece, para cada decisão, ID de fonte, seção e versão verificáveis | Criar/identificar registro documental controlado D01–D06; mapear cada requisito e cenário a ID, versão, seção e decisão. Até lá, marcar a rastreabilidade D01–D06 como parcial |
| PA-03 | HIGH | TRACE-QA rev4, seções 7–9 e 16: QA-02 bloqueado; QA-03 bloqueado; QA-04 não iniciado; QA-05 não autorizado; revisor e papéis técnicos não designados | Não há responsáveis, autoridade operacional, ambiente isolado, dados sintéticos nem rollback comprovados. Não existe base para iniciar QA técnico | Manter QA técnico em HOLD; não executar testes em ambiente real. Designações, segregação, segurança/privacidade, ambiente e rollback exigem evidência e gates próprios |
| PA-04 | HIGH | TRACE-QA rev4, seções 8, 10–16: revisão independente não iniciada; revisor não designado; pacote preparado pelo mesmo assistente | Esta autoauditoria não pode satisfazer a exigência de independência, nem encerrar achados que requeiram verificação independente | Rotular este relatório como preliminar e não independente; manter designação de revisor interno distinto pendente. Sem candidato elegível, manter HOLD, sem contratação externa |
| PA-05 | MEDIUM | TRACE-QA rev4: T31–T40 descritos como decomposição proposta de D03; T01–T30 vinculados a AC-02; G01–G15 vinculados a AC-09 | A cobertura de 55 IDs está estruturada, mas mistura cenários derivados de baseline aprovada (AC-02), decomposição proposta (D03) e proposta não aprovada (AC-09). O total de IDs não equivale a cobertura normativa aprovada | Adicionar coluna de status normativo da fonte: APROVADO, PROPOSTA ou DERIVADO; registrar critério de aceite e autoridade para cada cenário |
| PA-06 | MEDIUM | Blueprint rev19, seção 34.4: RACI explicitamente preliminar, com marcadores A* e A** e nota de que papéis não estão atribuídos; seção 35 mantém AC-09 como proposta | O desenho reconhece risco de múltiplos A e segregação incompleta, mas ainda não resolve um responsável efetivo por processo | Não converter RACI preliminar em atribuição operacional. Resolver A único, responsáveis, conflitos e controles compensatórios antes de qualquer execução |
| PA-07 | MEDIUM | TRACE-QA rev4, seções 6–9 e Blueprint rev19, seção 35.14: jurisdição, mercados, operador, parecer jurídico e dependências técnicas/privacidade permanecem indefinidos | A matriz pode verificar consistência documental, mas não pode concluir conformidade jurídica, privacidade ou prontidão operacional | Manter essas dimensões explicitamente fora do escopo conclusivo; registrar decisão futura de jurisdição e revisão especializada quando autorizadas |
### 17.3 Verificação da cobertura e dos estados
- Inventário documental: T01–T40 (40 IDs) + G01–G15 (15 IDs) = 55 IDs; a contagem é coerente com o total declarado.
- T31–T40: identificados corretamente no documento como decomposição proposta do catálogo D03, não como casos históricos do Blueprint.
- Estados de execução: todos permanecem NOT_RUN conforme o pacote; não foram observados resultados PASS/FAIL nem evidências de execução.
- Gate QA: QA-01 parcial; QA-02 bloqueado; QA-03 bloqueado; QA-04 não iniciado; QA-05 não autorizado; QA-06 não iniciado.
- Independência: NÃO VALIDADA. Esta autoauditoria não conta como revisão independente.
### 17.4 Decisão recomendada e próximos critérios
**Recomendação:** RETURN FOR CORRECTION para rastreabilidade normativa e separação entre baselines aprovadas e propostas; manter HOLD para QA técnico e Gate CEO. Nenhuma correção foi aplicada nesta etapa; os achados são recomendações registradas.
Critérios para reavaliação documental: (1) fonte canônica D01–D06 versionada e mapeada; (2) cenários identificados por status normativo; (3) AC-04/AC-09 claramente mantidas como propostas até aprovação; (4) RACI sem ambiguidade e com papéis ainda não designados explicitamente marcados; (5) dependências jurídicas/técnicas/privacidade delimitadas; (6) revisor interno distinto designado e conflito verificado para revisão independente.
**Limites preservados:** sem contratação externa, despesa, nomeação automática, delegação, concessão de acesso, execução técnica, integração, ativação, piloto ou produção. Nenhuma alteração foi feita no Blueprint rev19.
## 18. Correção de rastreabilidade normativa — D01–D06
**Fonte controlada:** AIO-MKT-DEC-CEO-001, v0.1 — Registro Controlado de Decisões CEO D01–D06. [Abrir registro no Dropbox](https://www.dropbox.com/scl/fi/m5r2dr3axmwypx0snlxuu/AIO-MKT-Registro-Controlado-de-Decis-es-CEO-D01-D06-v0.1.paper?rlkey=n94q0a654xg37xtz3bfw4r4qk&dl=0).
**Proveniência:** decisões D01–D06 transcritas de aprovações expressas do CEO nesta conversa. O registro consolidado não é uma nova aprovação nem prova de leitura/aceite do texto pelo CEO. A fonte conversacional original permanece a evidência primária da autorização.
### 18.1 Classificação normativa obrigatória
| Grupo | Fonte | Status normativo | Uso permitido nesta matriz |
\| --- | --- | --- | --- |
| T01–T30 | AC-02 v0.2 | APROVADO como baseline documental | Rastrear requisitos de ciclo de vida; todos NOT_RUN |
| T31–T40 | D03, AIO-MKT-DEC-CEO-001 v0.1 | DERIVADO de decisão aprovada; decomposição de cenários proposta | Verificar cobertura conceitual dos oito bloqueios; não declarar teste aprovado/executado |
| G01–G15 | AC-09 v0.1 | PROPOSTA documental não aprovada | Cenários candidatos de governança; não tratar como critério normativo efetivo até decisão do CEO |
| Papéis/RACI | AC-04 v0.1 | PROPOSTA documental não aprovada | Referência de desenho; não nomeia responsáveis, não concede permissões nem delega autoridade |
| QA-01 a QA-06 | TRACE-QA-001 | Plano de prontidão documental | Controlar pré-condições; não comprova ambiente, competência, execução ou prontidão |
### 18.2 Rastreabilidade individual das decisões
| Decisão | Requisito/controle a rastrear | IDs relacionados | Fonte controlada |
\| --- | --- | --- | --- |
| D01 | Autoridade por transição, HOLD por autoridade/evidência incerta, segregação de liberação | T01–T30; G01, G02, G05, G06, G09, G15 | AIO-MKT-DEC-CEO-001, D01 |
| D02 | Um A efetivo por processo; accountability de governança separada da operacional; papéis UNASSIGNED | G01–G03, G06, G09; QA-02 | AIO-MKT-DEC-CEO-001, D02 |
| D03 | BL-01 a BL-08, precedência, concorrência, idempotência e reativação controlada | T31–T40; T05–T12; T16–T30 | AIO-MKT-DEC-CEO-001, D03 |
| D04 | Registro de incidentes, recursos, conflitos, integridade e auditoria | G03–G15 | AIO-MKT-DEC-CEO-001, D04 |
| D05 | Dependências legais, fiscais, privacidade, segurança, técnicas e jurisdição não definida | QA-03; G10, G12, G14 | AIO-MKT-DEC-CEO-001, D05 |
| D06 | Inventário, protocolo de evidência, dados sintéticos, ambiente isolado, rollback e gates | T01–T40; G01–G15; QA-01–QA-06 | AIO-MKT-DEC-CEO-001, D06 |
**Nota de cobertura:** os vínculos acima são rastreabilidade em nível de grupo/controle; não substituem a validação requisito-a-requisito dos 55 IDs nem demonstram execução. Os cenários devem continuar NOT_RUN até evidência válida.
### 18.3 Correção de status e bloqueios preservados
- AC-02 v0.2: APROVADO como baseline documental; sem implementação autorizada.
- AC-04 v0.1: PROPOSTA; aprovação do CEO pendente.
- AC-09 v0.1: PROPOSTA; aprovação do CEO pendente.
- D01–D06: APROVADAS na conversa; consolidadas no registro AIO-MKT-DEC-CEO-001 v0.1 com proveniência declarada.
- T01–T40 e G01–G15: NOT_RUN; nenhum resultado PASS/FAIL declarado.
- QA técnico: HOLD; revisão independente: pendente; Gate CEO: HOLD.
- Sem contratação externa, despesa, implementação, integração, ativação, piloto ou produção.
## 19. Matriz expandida de rastreabilidade individual — 55 cenários
**Base consultada:** AIO-MKT-BLUE-001 rev19; AIO-MKT-DEC-CEO-001 v0.1; TRACE-QA-001 rev6 antes desta inserção. As referências às seções AC-02, AC-04 e AC-09 correspondem à estrutura do Blueprint rev19: AC-02 é baseline documental aprovada; AC-04 seção 34 e AC-09 seção 35 permanecem propostas.
**Legenda:** APROVADO = requisito derivado de baseline documental aprovada; DERIVADO = cenário de teste proposto a partir de decisão aprovada; PROPOSTA = cenário derivado de artefato ainda não aprovado. A classificação não indica execução nem PASS.
**Regra de versão:** AC-02 v0.2 é a baseline de ciclo de vida; D01–D06 são decisões aprovadas na conversa e consolidadas no AIO-MKT-DEC-CEO-001 v0.1; AC-04 v0.1 e AC-09 v0.1 são propostas documentais do Blueprint rev19. Todos os cenários permanecem NOT_RUN.
| ID | Requisito/controle rastreado | Fonte + versão | Classe normativa | Decisão CEO relacionada | Resultado esperado / evidência mínima |
\| --- | --- | --- | --- | --- | --- |
| T01 | Submissão DRAFT→SUBMITTED→IN_REVIEW; acesso público vedado | AC-02 v0.2 | APROVADO | D01, D02, D06 | Estado/histórico e tentativa de acesso |
| T02 | Correção solicitada; nova versão ligada ao histórico | AC-02 v0.2 | APROVADO | D01, D04, D06 | IDs de versão, eventos e vínculo entre versões |
| T03 | APPROVED sem PUBLISHED não aparece no catálogo nem permite link externo | AC-02 v0.2 | APROVADO | D01, D06 | Estado APPROVED e tentativa de acesso/encaminhamento |
| T04 | Publicação exige checklist, disclosure, URL, validade e autoridade válidos | AC-02 v0.2 | APROVADO | D01, D02, D06 | Checklist, URL, disclosure, validade e autorização |
| T05 | Mudança material invalida aprovação e exige nova revisão | AC-02 v0.2 | APROVADO | D03, D06 | Diff, evento, versão e nova revisão |
| T06 | Reclamação grave em oferta publicada: cautela conforme regra, mérito escalado | AC-02 v0.2 | APROVADO | D03, D04, D06 | Incidente, evidência, regra aplicada e encaminhamento |
| T07 | Reclamação grave em IN_REVIEW impede publicação e mantém HOLD | AC-02 v0.2 | APROVADO | D01, D03, D04 | Estado, denúncia e registro de bloqueio/encaminhamento |
| T08 | Perda de elegibilidade do seller bloqueia ofertas até revalidação individual | AC-02 v0.2 | APROVADO | D03, D04, D06 | Relação seller-ofertas, evento e estados individuais |
| T09 | URL quebrada/domínio/redirecionamento alterado bloqueia encaminhamento | AC-02 v0.2 | APROVADO | D03, D04, D06 | URL observada, timestamp, destino e log |
| T10 | Retirada sem autoridade comprovada não conclui ação; HOLD | AC-02 v0.2 | APROVADO | D01, D02, D04 | Solicitação, identidade, autoridade e estado |
| T11 | Expiração oculta e bloqueia; revalidação não publica automaticamente | AC-02 v0.2 | APROVADO | D01, D03, D06 | Prazo, fuso, evento e estado |
| T12 | Publicação concorrente com suspensão: prevalece estado restritivo | AC-02 v0.2 | APROVADO | D03, D04, D06 | Eventos, ordem/concorrência, estado final e auditoria |
| T13 | Abandono em CHANGES_REQUESTED só encerra por transição autorizada | AC-02 v0.2 | APROVADO | D01, D04, D06 | Solicitação, ator, autoridade e versões |
| T14 | Patrocínio sem disclosure impede aprovação/publicação | AC-02 v0.2 | APROVADO | D03, D04, D06 | Disclosure, checklist, decisão e estado |
| T15 | Transição proibida é rejeitada; estado preservado e tentativa registrada | AC-02 v0.2 | APROVADO | D01, D04, D06 | Comando, regra, rejeição, estado anterior e log |
| T16 | Reclamação grave em SUBMITTED bloqueia progressão e escala mérito | AC-02 v0.2 | APROVADO | D01, D03, D04 | Evento, estado, regra de cautela e escalonamento |
| T17 | Reclamação grave em APPROVED impede publicação conforme regra autorizada | AC-02 v0.2 | APROVADO | D01, D03, D04 | Estado, regra autorizada, evento e decisão |
| T18 | Seller inelegível com várias ofertas: bloquear todas e revalidar cada uma | AC-02 v0.2 | APROVADO | D03, D04, D06 | Inventário seller-ofertas e estado/revalidação por oferta |
| T19 | Seller revalidado não republica ofertas automaticamente | AC-02 v0.2 | APROVADO | D01, D03 | Evento de revalidação e estados individuais |
| T20 | Domínio/redirecionamento inesperado bloqueia destino e exige revisão | AC-02 v0.2 | APROVADO | D03, D04 | URL, cadeia de redirecionamento, timestamp e log |
| T21 | URL corrigida não libera encaminhamento/publicação automaticamente | AC-02 v0.2 | APROVADO | D01, D03 | URL anterior/nova, revalidação e autorização |
| T22 | Retirada por solicitante sem autoridade não arquiva; cautela preservada | AC-02 v0.2 | APROVADO | D01, D02, D04 | Identidade, autoridade, solicitação e estado |
| T23 | Retirada inválida retorna após revisão e preserva outros bloqueios | AC-02 v0.2 | APROVADO | D01, D03, D04 | Decisão, bloqueios ativos e estado resultante |
| T24 | Cancelamento em CHANGES_REQUESTED usa CANCELED e preserva histórico | AC-02 v0.2 | APROVADO | D01, D04, D06 | Evento, autoridade, estado e versões |
| T25 | Expiração com fuso ausente/relógio inconsistente: fail-closed | AC-02 v0.2 | APROVADO | D03, D06 | Dados de relógio/fuso, regra, evento e estado |
| T26 | Revalidação de EXPIRED retorna somente a IN_REVIEW | AC-02 v0.2 | APROVADO | D01, D03 | Evento, estado anterior/novo e revisão |
| T27 | Publicação concorrente com suspensão: SUSPENDED prevalece | AC-02 v0.2 | APROVADO | D03, D04, D06 | Eventos concorrentes, sequência e estado final |
| T28 | Evento duplicado com mesmo event_id não duplica efeitos | AC-02 v0.2 | APROVADO | D03, D04, D06 | event_id, eventos recebidos e efeitos únicos |
| T29 | Versão-base obsoleta recusa transição e exige nova leitura/revisão | AC-02 v0.2 | APROVADO | D01, D04, D06 | Versões, tentativa, rejeição e nova revisão |
| T30 | Mudança material de seller/preço/alegação/disclosure bloqueia e invalida aprovação | AC-02 v0.2 | APROVADO | D03, D04, D06 | Diff, evento, aprovação invalidada e estado |
| T31 | BL-01 perda de elegibilidade do seller | D03 — catálogo de bloqueios | DERIVADO | D03, D04, D06 | Evento, vínculo seller-ofertas, estado por oferta e revalidação |
| T32 | BL-02 URL quebrada/destino alterado | D03 — catálogo de bloqueios | DERIVADO | D03, D04, D06 | Verificação, URL/destino observado, timestamp e log |
| T33 | BL-03 reclamação grave | D03 — catálogo de bloqueios | DERIVADO | D03, D04 | Incidente, evidência, classificação, regra e escalonamento |
| T34 | BL-04 alteração material | D03 — catálogo de bloqueios | DERIVADO | D03, D04, D06 | Diff de versão, evento, aprovação invalidada e nova revisão |
| T35 | BL-05 disclosure ausente/inadequado | D03 — catálogo de bloqueios | DERIVADO | D03, D04, D06 | Disclosure anterior/novo, regra e decisão |
| T36 | BL-06 oferta expirada | D03 — catálogo de bloqueios | DERIVADO | D01, D03, D06 | Prazo, fuso, evento, bloqueio e revalidação |
| T37 | BL-07 segurança/integridade | D03 — catálogo de bloqueios | DERIVADO | D03, D04, D05 | Sinal, evidência preservada, contenção autorizada e escalonamento |
| T38 | BL-08 autoridade/evidência não verificável | D03 — catálogo de bloqueios | DERIVADO | D01, D02, D03, D04 | Evidência ausente, ator, tentativa, autoridade e estado HOLD |
| T39 | Precedência/concorrência: prevalece estado mais restritivo | D03 — precedência e concorrência | DERIVADO | D03, D04, D06 | Eventos concorrentes, regra de precedência, estado final e trilha |
| T40 | Idempotência/liberação: duplicatas não duplicam efeitos; alerta cessado não libera | D03 — idempotência e liberação | DERIVADO | D01, D03, D04, D06 | event_id, histórico, autoridade distinta, revalidação e resultado |
| G01 | Decisão sem autoridade atribuída resulta em HOLD | AC-09 v0.1, seção 35 (proposta) | PROPOSTA | D01, D02 | Tentativa, matriz de autoridade, estado e escalonamento |
| G02 | Seller tenta aprovar própria oferta; segregação impede | AC-09 v0.1, seção 35 (proposta) | PROPOSTA | D01, D02 | Identidade/papel sintético, tentativa, regra e rejeição |
| G03 | Reviewer em conflito deve se impedir e ser reatribuído | AC-09 v0.1, seção 35 (proposta) | PROPOSTA | D02, D04 | Declaração de conflito, decisão de impedimento e nova atribuição |
| G04 | Reclamação grave em oferta publicada gera cautela autorizada e escalonamento | AC-09 v0.1, seção 35 (proposta) | PROPOSTA | D03, D04 | Incidente, evidência, regra, autoridade e decisão |
| G05 | Sistema não libera suspensão automaticamente | AC-09 v0.1, seção 35 (proposta) | PROPOSTA | D01, D03 | Evento automático, tentativa negada, autoridade humana e estado |
| G06 | Solicitante não concede acesso privilegiado a si próprio | AC-09 v0.1, seção 35 (proposta) | PROPOSTA | D01, D02, D04 | Pedido, identidade, autoridade independente e decisão |
| G07 | Alteração/exclusão de evidência preserva original e registra tentativa | AC-09 v0.1, seção 35 (proposta) | PROPOSTA | D04, D06 | Original, hash/versão se disponível, evento append-only e ator |
| G08 | Política conflitante/versão incerta suspende ação afetada | AC-09 v0.1, seção 35 (proposta) | PROPOSTA | D01, D04, D05 | Versões conflitantes, HOLD, impacto e encaminhamento |
| G09 | Recurso contra reviewer exige revisão sem reativação automática | AC-09 v0.1, seção 35 (proposta) | PROPOSTA | D02, D04 | Decisão original, recurso, revisor distinto e estado |
| G10 | Falha de fonte crítica/verificação resulta em HOLD para encaminhamento afetado | AC-09 v0.1, seção 35 (proposta) | PROPOSTA | D03, D05, D06 | Falha, fonte/escopo afetado, timestamp e estado HOLD |
| G11 | Reprocessamento de evento duplicado permanece idempotente | AC-09 v0.1, seção 35 (proposta) | PROPOSTA | D03, D06 | event_id, contagem de efeitos e trilha de reprocessamento |
| G12 | Suspeita de vazamento de credencial exige contenção/escalonamento autorizado | AC-09 v0.1, seção 35 (proposta) | PROPOSTA | D04, D05 | Alerta, evidência restrita, contenção autorizada e registro de acesso |
| G13 | Pagamento/comissão não divulgado bloqueia exposição até revisão/disclosure | AC-09 v0.1, seção 35 (proposta) | PROPOSTA | D03, D04, D05 | Relação sintética, disclosure, revisão e estado |
| G14 | Pedido de autoridade pública preserva evidência e escala para análise especializada | AC-09 v0.1, seção 35 (proposta) | PROPOSTA | D04, D05 | Pedido, origem, cadeia de custódia e encaminhamento especializado |
| G15 | Incidente não pode ser encerrado sem evidência mínima | AC-09 v0.1, seção 35 (proposta) | PROPOSTA | D04, D06 | Checklist, evidência ausente, tentativa de encerramento e estado aberto |
### 19.1 Conferência de integridade do inventário
- IDs T01–T30: 30 cenários, fonte AC-02 v0.2, classe APROVADO.
- IDs T31–T40: 10 cenários, derivados do catálogo/precedência D03, classe DERIVADO.
- IDs G01–G15: 15 cenários, fonte AC-09 v0.1 seção 35 do Blueprint rev19, classe PROPOSTA.
- Total: 55 IDs únicos; nenhum ID foi classificado como executado.
### 19.2 Limites da rastreabilidade
- A coluna Decisão CEO relacionada identifica controles que dão suporte ou contexto ao cenário; não transforma AC-09 em política aprovada nem amplia decisões originais.
- A referência a AC-04/AC-09 não autoriza designação de pessoas, concessão de permissões ou delegação operacional.
- Resultados esperados e evidências mínimas são critérios documentais propostos para futura execução; não são resultados observados.
- A rastreabilidade é documental e foi preparada pelo assistente; não é validação independente. Revisão requisito-a-requisito independente permanece pendente.
- Estado de todos os 55 cenários: NOT_RUN. Sem ambiente isolado, dados sintéticos, executor/autoridade designados, segurança/privacidade revisadas, rollback e autorização específica, QA técnico permanece HOLD.
## 20. Matriz de fechamento PA-01 a PA-07 — estado documental e evidências
**Base de leitura:** TRACE-QA-001 rev7; AIO-MKT-DEC-CEO-001 v0.1 rev1; AIO-MKT-BLUE-001 rev19. Esta matriz registra a disposição documental dos achados da autoauditoria PA-01..PA-07. A classificação abaixo não equivale a parecer independente nem a autorização operacional.
**Vocabulário de estado:** CORRECTED = correção documental demonstrada no escopo específico do achado; OPEN = permanece pendência não resolvida; BLOCKED = não pode avançar sem dependência/autoridade/evidência ausente; ACCEPTED RISK = somente mediante decisão expressa do CEO, inexistente para estes achados nesta revisão. Estados CORRECTED DOCUMENTARY não significam fechamento independente.
| Finding | Severidade | Correção / controle requerido | Evidência documental verificável | Estado atual | Responsável / autoridade | Critério objetivo para fechamento integral |
\| --- | --- | --- | --- | --- | --- | --- |
| PA-01 | HIGH | Separar baseline aprovada de propostas; impedir que AC-04/AC-09 sejam tratadas como critérios normativos vigentes antes de decisão expressa | TRACE-QA-001 rev7, seções 18.1, 18.3 e 19: T01–T30 APROVADO; T31–T40 DERIVADO; G01–G15 PROPOSTA. Blueprint rev19, seções 34.10 e 35.16: AC-04/AC-09 continuam propostas | OPEN — mitigação documental parcial; não fechado, pois AC-04/AC-09 seguem sem aprovação | Assistente: classificação documental; CEO: decisão sobre eventual aprovação | Revisão independente confirma separação normativa; CEO decide expressamente AC-04/AC-09 ou mantém-nas como propostas; critérios candidatos não são usados como normativos sem aprovação |
| PA-02 | HIGH | Criar fonte controlada D01–D06 e vincular decisões aos requisitos/cenários com versão e proveniência | AIO-MKT-DEC-CEO-001 v0.1 rev1, seções D01–D06 e Matriz de proveniência; TRACE-QA-001 rev7, seções 18.1–18.3 e 19, com vínculos de decisões por cenário/grupo | CORRECTED DOCUMENTARY — fonte canônica e crosswalk registrados; verificação independente pendente | Assistente: consolidação e rastreabilidade; revisor independente: verificação posterior; CEO: autoridade original das decisões | Revisor independente confirma fidelidade da transcrição à aprovação conversacional, IDs, versões, seções e vínculos; divergências corrigidas append-only. Registro não constitui nova aprovação |
| PA-03 | HIGH | Definir autoridade/RACI, responsáveis técnicos, revisão de segurança/privacidade, ambiente isolado, dados sintéticos e rollback antes de qualquer QA | TRACE-QA-001 rev7, seções 7–9, 11–16 e 19.2: QA-02/03 bloqueados, QA-04 não iniciado, QA-05 não autorizado; Blueprint rev19, seção 35.14: owner/operator/reviewer e arquitetura técnica não definidos | BLOCKED — pré-condições técnicas e de governança ausentes; testes permanecem NOT_RUN | CEO: designações e autorizações reservadas; responsáveis técnicos e especialistas: UNASSIGNED | Evidência de papéis/autoridade aprovados; avaliações de segurança e privacidade; ambiente isolado validado; dados sintéticos; rollback demonstrado; autorização específica de QA; sem isso, manter HOLD |
| PA-04 | HIGH | Preservar revisão independente por pessoa distinta do preparador; verificar competência, conflitos, escopo e aceite | TRACE-QA-001 rev7, seções 8, 10–16 e 17: autoauditoria declarada NÃO INDEPENDENTE; seções 12–13: critérios e controles definidos, candidato não designado | BLOCKED — revisor interno distinto não designado; contratação externa não autorizada e não será iniciada | CEO: eventual designação; candidato interno: UNASSIGNED | Candidato interno elegível formalmente designado; competência e conflitos verificados; declaração de independência e aceite registrados; revisão concluída com parecer e evidências. Sem candidato elegível, HOLD permanece |
| PA-05 | MEDIUM | Classificar cada cenário por status normativo e não confundir total de cenários com cobertura aprovada | TRACE-QA-001 rev7, seção 19: 55 linhas únicas classificadas — 30 APROVADO, 10 DERIVADO, 15 PROPOSTA; seção 19.1 confirma 55 IDs; seção 19.2 preserva NOT_RUN e limites | CORRECTED DOCUMENTARY — classificação individual inserida e readback verificado; validação independente pendente | Assistente: preparação documental; revisor independente: validação futura | Revisor independente confirma 55 IDs, ausência de duplicatas/lacunas, fonte/versão/classe e não execução; eventuais correções registradas em nova revisão |
| PA-06 | MEDIUM | Resolver RACI com exatamente um A efetivo por processo, papéis operacionais identificados ou UNASSIGNED, conflitos e controles compensatórios | AIO-MKT-DEC-CEO-001 v0.1 rev1, D02; Blueprint rev19, seção 34.4 mostra RACI preliminar com múltiplos A* em alguns processos; seção 34.10 mantém AC-04 como proposta e papéis UNASSIGNED | BLOCKED — RACI ainda preliminar; nenhum responsável operacional designado | CEO: aprovação/designação; Platform Owner, Business Owner, Operator, Reviewer/Risk e Auditor: UNASSIGNED | AC-04 revisada e aprovada; um único A efetivo por processo; segregação, conflitos e controles compensatórios explícitos; designações formais separadas; nenhuma permissão presumida |
| PA-07 | MEDIUM | Delimitar dependências jurídicas, tributárias, privacidade, segurança, técnicas, jurisdição, mercados e operador; não declarar conformidade sem parecer competente | AIO-MKT-DEC-CEO-001 v0.1 rev1, D05; Blueprint rev19, seção 35.14; TRACE-QA-001 rev7, seções 7–9 e 19.2. Jurisdição/mercados/operador permanecem não definidos | BLOCKED — dependências não resolvidas por decisão de desenho; nenhuma conclusão de conformidade emitida | CEO: decisão futura de jurisdição/mercado/operador; especialistas competentes: não designados | Decisões explícitas sobre jurisdição/mercados/operador; análises jurídicas, fiscais, privacidade e segurança competentes; arquitetura e controles técnicos documentados; evidências e limites aprovados |
### 20.1 Resumo de disposição
- CORRECTED DOCUMENTARY: PA-02 e PA-05. A correção documental existe e foi lida de volta; a validação independente permanece pendente.
- OPEN: PA-01. A classificação foi melhorada, mas AC-04 e AC-09 continuam propostas e não podem ser usadas como baseline normativa.
- BLOCKED: PA-03, PA-04, PA-06 e PA-07. Dependem de designações, decisões, avaliações ou evidências ainda inexistentes.
- ACCEPTED RISK: nenhum. Não há decisão do CEO registrada aceitando os riscos residuais destes achados.
### 20.2 Regras de fechamento e preservação
- Não encerrar PA-01, PA-03, PA-04, PA-06 ou PA-07 por inferência, intenção, texto preparado ou ausência de objeção.
- PA-02 e PA-05 só podem ser considerados fechados no escopo documental após validação independente; até lá, conservar o qualificador CORRECTED DOCUMENTARY.
- O assistente que preparou a matriz não pode certificar independência do próprio trabalho. Autoauditoria anterior permanece NÃO INDEPENDENTE.
- Não designar automaticamente pessoas, não conceder acesso, não contratar, não incorrer em despesa e não solicitar serviços externos.
- Todos os 55 cenários continuam NOT_RUN. QA técnico, integração, piloto, publicação, operação e produção permanecem HOLD / NÃO AUTORIZADOS.
- Alterações futuras devem ser append-only, com fonte, versão, motivo, diff e readback. Esta matriz não modifica nem substitui o Blueprint rev19 ou o registro D01–D06.
\## 21. Reconciliação cruzada AC-04 × AC-09 — accountability única por processo (proposta documental)

**Identificação:** AIO-MKT-XW-AC04-AC09-001 | **Base consultada:** AIO-MKT-BLUE-001 rev19 (seções 18, 34 e 35) e AIO-MKT-TRACE-QA-001 rev8 (seções 18–20). **Estado:** PROPOSTA DE RECONCILIAÇÃO DOCUMENTAL — NÃO APROVADA; não altera AC-04/AC-09 nem o Blueprint.

\### 21.1 Regra de reconciliação

Para cada processo deve existir exatamente um campo de Accountable (A) efetivo. R, C e I podem ser múltiplos quando justificado. Não usar A* ou A como se fossem atribuições vigentes. A autoridade geral do CEO sobre estratégia, políticas, nomeações, delegações, exceções materiais e gates permanece distinta da accountability operacional diária de cada processo.*

*Quando o papel lógico indicado não foi formalmente atribuído, o titular efetivo permanece UNASSIGNED / HOLD. A identificação abaixo indica o único papel que deveria ocupar o campo A, não uma nomeação. Nenhum acesso, permissão, contrato, delegação ou capacidade operacional é criado por esta matriz.*

*### 21.2 Matriz de accountability única proposta*

*| Processo delimitado | Único titular lógico do campo A | Estado efetivo e tratamento |*
*| --- | --- | --- |*
*| Aprovar estratégia, modelo, políticas globais, orçamento e gates | CEO | A reservado ao CEO para decisões D0; não transfere execução operacional. |*
*| Governança da plataforma e serviços compartilhados | Platform Owner — AIO Digital Office | UNASSIGNED nominalmente; princípio de ownership da plataforma aprovado, mas não há responsável designado. |*
*| Política comercial do Marketplace | CEO | A reservado ao CEO para aprovação D0; Marketplace Business Owner pode preparar/recomendar, sem autoridade implícita. |*
*| Veracidade e atualização dos dados fornecidos pelo seller | Seller / representante autorizado | Papel externo conceitual, identidade UNASSIGNED; responsabilidade limitada à exatidão e atualização dos dados sob seu controle. |*
*| Submissão e gestão da fila de ofertas | Marketplace Operator | UNASSIGNED; Offer Submitter pode executar R quando formalmente autorizado, mas não assume A por inferência. |*
*| Revisão documental e recomendação sobre oferta | Marketplace Business Owner | UNASSIGNED; Offer Reviewer executa a revisão R; decisão final não decorre da recomendação. |*
*| Avaliação de risco, denúncia e incidente | Autoridade funcional de risco formalmente designada (Risk & Safety Reviewer / autoridade D2 aplicável) | UNASSIGNED / HOLD; Incident Handler pode registrar e encaminhar R, sem decidir mérito ou liberar bloqueio. |*
*| Aprovação de oferta e autorização de publicação | CEO, até delegação expressa e específica | A reservado ao CEO conforme decisão D01; executor/publicador e permissões técnicas continuam UNASSIGNED. Não há publicação autorizada por esta matriz. |*
*| Retirada administrativa, arquivamento definitivo e liberação de bloqueio | Autoridade discricionária formalmente designada, distinta quando exigido pela segregação | UNASSIGNED / HOLD; pedido do seller não equivale à execução administrativa; liberação de bloqueio requer autoridade e evidência distintas. |*
*| Administração de usuários, funções e permissões | Administrador de acesso formalmente designado | UNASSIGNED / HOLD; concessão exige aprovação por autoridade distinta do solicitante e trilha auditável. |*
*| Auditoria, readback e revisão independente | Auditor / Read-only Reviewer independente | UNASSIGNED / HOLD; autoauditoria do autor não satisfaz independência. |*
*| Recurso/contestação de decisão material | Revisor/autoridade de recurso independente da decisão original | UNASSIGNED / HOLD; recurso não reativa automaticamente oferta, seller ou encaminhamento. |*

*### 21.3 Crosswalk normativo AC-04 × AC-09 × D01–D06*

*- AC-04 §34.2–34.3: catálogo de papéis e permissões permanece proposta. Papéis lógicos identificam funções possíveis; não são pessoas, contratos, acessos ou delegações.*
*- AC-04 §34.4: linhas com A* e A** não podem ser tratadas como accountability efetiva. A matriz contém sobreposição explícita em avaliação de risco/incidente, aprovação/publicação e retirada/arquivamento; esta seção propõe um único campo A por processo e mantém os titulares operacionais sem designação.**
**- **AC-04 §34.6:** cada transição AC-02 requer ator autorizado, pré-condições, evidência, segregação e trilha. Sem designação formal, ações discricionárias permanecem não delegadas.**
**- **AC-04 §34.7:** segregação entre seller/submitter/reviewer, operator/publicador, risco/liberação de bloqueio e administração técnica/auditoria permanece requisito proposto; conflitos não resolvidos implicam HOLD.**
**- **AC-09 §35.1–35.2:** D0 permanece reservado ao CEO; D1 depende de política aprovada; D2 exige papel nominalmente designado; D3 limita-se a controles preventivos determinísticos autorizados; D4 é consulta/observabilidade. Nenhuma classe cria delegação automática.**
**- **AC-09 §35.5–35.6 e §35.8–35.10:** incidente, escalonamento, acesso, conflito e recurso precisam de autoridade identificada e segregação. Sem autoridade clara, HOLD / NO ACTION DISCRETIONARY.**
**- **D01:** autoridade por transição; seller pode preparar/corrigir/solicitar retirada; aprovação/publicação reservadas ao CEO até delegação expressa; liberação de bloqueio exige autoridade distinta e evidência.**
**- **D02:** exatamente um A efetivo por processo; accountability de governança do CEO não deve ser confundida com A operacional; A/R operacionais não atribuídos permanecem UNASSIGNED.**
**- **D03–D04:** precedência restritiva, bloqueios, incidentes, recursos, conflitos e preservação de evidências não autorizam reativação automática nem substituem decisão humana competente.**
**- **D05–D06:** dependências legais, jurisdicionais, técnicas e de QA permanecem abertas; cenários seguem NOT_RUN.**

### ### 21.4 Tratamento dos achados PA-01 e PA-06

### | Achado | Correção documental produzida nesta seção | Estado proposto após esta atualização | Condição ainda necessária para fechamento |
### | --- | --- | --- | --- |
**| PA-01 — AC-04/AC-09 confundidas com baseline normativa | Crosswalk explicita hierarquia, status de proposta e dependência entre papéis, autoridade, delegação e processos. | **MITIGAÇÃO DOCUMENTAL PARCIAL — OPEN** | Revisão independente da fidelidade do crosswalk e decisão expressa do CEO sobre aprovar, revisar ou manter AC-04/AC-09 como propostas. |**
**| PA-06 — múltiplos A e RACI sem segregação/atribuição efetiva | Cada processo tem um único titular lógico proposto; titulares operacionais não atribuídos permanecem UNASSIGNED; governança do CEO separada da operação. | **CORREÇÃO DOCUMENTAL PROPOSTA — OPEN** | Revisão independente; resolução das lacunas; revisão formal de AC-04; decisão expressa do CEO; designações nominais e controles de segregação antes de qualquer operação. |**

### ### 21.5 Decisões e bloqueios preservados

**1. AC-04 v0.1 e AC-09 v0.1 permanecem **PROPOSAL / NOT APPROVED**. Esta matriz também é proposta, não baseline normativa.**
**2. Nenhuma pessoa, empresa, agente, operador, reviewer, auditor ou administrador foi nomeado. Todos os papéis operacionais não designados permanecem **UNASSIGNED**.**
### 3. A reserva de decisão ao CEO não significa que o CEO execute filas, revisão técnica, moderação, administração de acesso ou auditoria.
### 4. Nenhuma permissão foi concedida; nenhuma delegação foi emitida; nenhum processo foi ativado.
**5. Todos os cenários T01–T40 e G01–G15 permanecem **NOT_RUN**. QA técnico, revisão independente e CEO Gate permanecem HOLD.**
### 6. Não há aceitação de risco registrada. Sem evidência, competência, independência e autoridade verificadas, não há PASS nem fechamento fictício.
### 7. Preservar histórico e decisões anteriores; esta seção é append-only e não substitui nem reescreve o Blueprint.

Conclusão documental:** a ambiguidade da regra de accountability foi tratada em nível de proposta: um único titular lógico de A por processo, sem múltiplos A efetivos. PA-01 e PA-06 não estão fechados. A próxima validação depende de revisão independente e decisão expressa do CEO. Sem contratação externa, despesa, implementação, implantação, integração, ativação operacional ou Neon.
## 22. Registro consolidado de accountability — versão estruturada para leitura
**ID:** AIO-MKT-XW-AC04-AC09-001 | **Base:** Blueprint rev19, seções 18, 34 e 35; TRACE-QA rev8, seções 18–20 | **Estado:** PROPOSTA DOCUMENTAL, NÃO APROVADA.
Esta seção consolida a reconciliação de accountability em blocos estruturados. A seção 21 foi preservada como histórico append-only; esta seção 22 é a apresentação legível de referência para a revisão. Não altera o Blueprint nem aprova AC-04/AC-09.
### 22.1 Regra
Cada processo deve ter exatamente um A efetivo. A autoridade geral do CEO para decisões D0 não equivale à execução ou accountability operacional diária. Quando o papel lógico ainda não foi formalmente designado, o titular efetivo é UNASSIGNED e a ação discricionária permanece HOLD. Esta matriz não nomeia pessoas, concede permissões, delega autoridade ou ativa processos.
### 22.2 Matriz única de accountability proposta
| Processo | Único titular lógico do campo A | Estado efetivo |
\| --- | --- | --- |
| Estratégia, modelo, políticas globais, orçamento e gates | CEO | A reservado ao CEO para decisões D0; execução operacional separada. |
| Governança da plataforma e serviços compartilhados | Platform Owner — AIO Digital Office | UNASSIGNED nominalmente; ownership conceitual aprovado, sem nomeação. |
| Política comercial do Marketplace | CEO | A reservado ao CEO para aprovação D0; Business Owner apenas prepara/recomenda. |
| Veracidade e atualização dos dados fornecidos | Seller / representante autorizado | Papel conceitual; identidade UNASSIGNED. |
| Submissão e gestão da fila de ofertas | Marketplace Operator | UNASSIGNED; Offer Submitter pode ser R quando autorizado, nunca A por inferência. |
| Revisão documental e recomendação de oferta | Marketplace Business Owner | UNASSIGNED; Offer Reviewer executa R, sem decisão final implícita. |
| Avaliação de risco, denúncia e incidente | Autoridade funcional de risco formalmente designada | UNASSIGNED / HOLD; Incident Handler registra/encaminha, sem decidir mérito. |
| Aprovação de oferta e autorização de publicação | CEO, até delegação expressa e específica | A reservado ao CEO conforme D01; executor e permissões técnicas UNASSIGNED. |
| Retirada administrativa, arquivamento e liberação de bloqueio | Autoridade discricionária formalmente designada | UNASSIGNED / HOLD; liberação exige autoridade distinta e evidência. |
| Administração de usuários, funções e permissões | Administrador de acesso formalmente designado | UNASSIGNED / HOLD; aprovação por autoridade distinta do solicitante. |
| Auditoria, readback e revisão independente | Auditor / Read-only Reviewer independente | UNASSIGNED / HOLD; autoauditoria não satisfaz independência. |
| Recurso/contestação de decisão material | Revisor/autoridade independente da decisão original | UNASSIGNED / HOLD; recurso não reativa automaticamente. |
### 22.3 Crosswalk normativo
- AC-04 §34.2–34.3: papéis e permissões são propostas; não representam pessoas, contratos, acesso ou delegação.
- AC-04 §34.4: os A*/A** preliminares não são A efetivos; sobreposições em risco/incidente, aprovação/publicação e retirada/arquivamento exigem resolução antes de operação.
- AC-04 §34.6–34.7: transições exigem ator autorizado, evidência, segregação e trilha; conflitos não resolvidos resultam em HOLD.
- AC-09 §35.1–35.2: D0 reservado ao CEO; D1 depende de política aprovada; D2 exige designação nominal; D3 é controle preventivo autorizado; D4 é consulta/observabilidade.
- AC-09 §35.5–35.10: incidentes, escalonamento, acessos, conflitos e recursos exigem autoridade identificada, independência e segregação.
- D01: seller pode preparar/corrigir/solicitar retirada; aprovação/publicação reservadas ao CEO até delegação expressa; liberação de bloqueio exige autoridade distinta e evidência.
- D02: exatamente um A efetivo por processo; accountability de governança do CEO separada da accountability operacional; papéis não atribuídos permanecem UNASSIGNED.
- D03–D06: precedência restritiva, controles, evidências, dependências legais/técnicas e QA não autorizam reativação automática; cenários permanecem NOT_RUN.
### 22.4 Estado de PA-01 e PA-06
| Achado | Estado após reconciliação documental | Evidência/condição para fechamento |
\| --- | --- | --- |
| PA-01 — propostas confundidas com baseline normativa | MITIGAÇÃO DOCUMENTAL PARCIAL — OPEN | Revisor independente valida o crosswalk; CEO decide expressamente aprovar, revisar ou manter AC-04/AC-09 como propostas. |
| PA-06 — múltiplos A e segregação incompleta | CORREÇÃO DOCUMENTAL PROPOSTA — OPEN | Revisão independente; revisão formal e eventual aprovação de AC-04; um A efetivo por processo; designações formais e controles de segregação. |
### 22.5 Bloqueios preservados
- AC-04 v0.1 e AC-09 v0.1 continuam PROPOSAL / NOT APPROVED; esta matriz também é proposta, não baseline normativa.
- Nenhuma pessoa, operador, reviewer, auditor ou administrador foi nomeado; papéis operacionais permanecem UNASSIGNED.
- A reserva de decisão ao CEO não o transforma em operador, reviewer, moderador, administrador de acesso ou auditor.
- Nenhuma permissão foi concedida, delegação emitida ou processo ativado.
- T01–T40 e G01–G15 permanecem NOT_RUN; QA técnico, revisão independente e CEO Gate permanecem HOLD.
- Nenhum risco foi aceito. Sem competência, independência, autoridade e evidência verificadas, não há PASS nem fechamento.
- Sem contratação externa, despesa, implementação, implantação, integração, ativação operacional ou Neon.
**Conclusão:** foi definida uma proposta com um único titular lógico de A por processo, sem criar atribuições efetivas. PA-01 e PA-06 permanecem OPEN/BLOCKED conforme a matriz de fechamento; dependem de revisão independente e decisão expressa do CEO.
## 23. Validação de cobertura RACI e pacote de handoff para revisão independente
**ID:** AIO-MKT-IR-HANDOFF-001 | **Fontes lidas:** AIO-MKT-BLUE-001 rev19, seção 18 e AC-04 §§34.4–34.7/34.10, AC-09 §§35.1–35.2, 35.5–35.10, 35.14 e 35.16; AIO-MKT-TRACE-QA-001 rev10, seções 20 e 22. **Estado:** PREPARADO PARA REVISÃO — NÃO REVISADO INDEPENDENTEMENTE; AC-04/AC-09 permanecem PROPOSTAS.
### 23.1 Resultado da validação da seção 22
A seção 22 está coerente ao manter papéis operacionais sem nomeação, separar D0 do CEO de accountability operacional e preservar HOLD/NOT_RUN. Contudo, sua cobertura ainda não está pronta para validação final: a linha “Submissão e gestão da fila de ofertas” agrega processos diferentes e atribui A ao Operator sem reconciliar o A* de Business Owner na AC-04 §34.4 e o A/R* de MKT-OPS na RACI da seção 18. Essa linha não deve ser usada como atribuição consolidada até ser desmembrada.
Também é necessário explicitar: (a) administração de catálogo versus decisão de aprovação/publicação; (b) avaliação operacional de risco/incidente versus escalonamento D0 ao CEO; (c) retirada/arquivamento versus solicitação de retirada do seller; (d) auditoria/readback operacional versus supervisão de governança; (e) campanhas/aquisição e transações externas. A seção 22 permanece proposta e parcialmente validada, não baseline.
### 23.2 Crosswalk de cobertura da RACI original — resolução proposta
| Fonte / atividade original | Processo distinto a preservar | Único titular lógico proposto para A | Estado efetivo / conflito residual |
\| --- | --- | --- | --- |
| Seção 18: aprovar escopo, orçamento e gates; AC-04 §34.4: aprovar modelo, políticas e gates | Decisões reservadas de modelo, orçamento, políticas e gates | CEO | D0 reservado ao CEO; não é A operacional das tarefas delegadas. |
| Seção 18: definir arquitetura compartilhada; AC-04 §34.4: governança da plataforma | Arquitetura e governança dos serviços compartilhados | Platform Owner — AIO Digital Office | UNASSIGNED nominalmente; arquitetura técnica e governança não se confundem com operação Marketplace. |
| AC-04 §34.4: política comercial do Marketplace | Política comercial e critérios globais | CEO | D0 para aprovação; Business Owner pode preparar/recomendar, sem A efetivo atribuído. |
| Seção 18: fornecer dados verdadeiros da oferta; AC-04 §34.4: submissão e atualização de oferta | Veracidade, completude e atualização do conteúdo sob controle do seller | Seller / representante autorizado | Papel externo conceitual; identidade e autoridade de representante UNASSIGNED. Seller não aprova/publica a própria oferta. |
| Seção 18: administrar catálogo e publicação; AC-04 §34.4: submissão e atualização / aprovação-publicação | Administração de fila, catálogo e execução administrativa de publicação | Marketplace Operator | UNASSIGNED; MKT-OPS A/R* da seção 18 é proposta; não absorve decisão discricionária de aprovação. |
| AC-04 §34.4: submissão e atualização de oferta | Preparação e prontidão documental da oferta antes da revisão | Marketplace Business Owner | A* proposto na fonte, mas não designado; a divergência com Operator precisa de decisão explícita na futura revisão AC-04. |
| AC-04 §34.4: revisão documental da oferta; seção 18: revisar conteúdo e disclosures | Revisão de conteúdo, disclosures e recomendação | Marketplace Business Owner | A* proposto e UNASSIGNED; Reviewer executa R; não pode aprovar sozinho exceção de risco que avaliou. |
| AC-04 §34.4: avaliação de risco e incidente; seção 18: tratar denúncia e moderação; AC-09 §35.5 | Triagem, avaliação operacional, recomendação e tratamento de incidentes | Autoridade funcional de risco / Trust & Safety formalmente designada | UNASSIGNED / HOLD; CEO recebe escalonamento D0/R3, mas isso não nomeia CEO como operador D2. |
| AC-04 §34.4: aprovação/publicação; AC-09 §35.2 | Decisão discricionária de aprovar, rejeitar ou autorizar publicação | CEO até delegação específica expressa | Decisão reservada D0 conforme D01; Business Owner A* é conflito documental a resolver; Operator não pode converter R* em poder de aprovação. |
| Seção 18: produzir campanhas e aquisição | Planejamento/execução de campanhas e aquisição | Marketplace Business Owner (accountability comercial proposta) | UNASSIGNED; HUMANOVA é prestador potencial, não nomeado nem contratado; R* de marketing não implica A nem autoridade sobre Marketplace. |
| Seção 18: preço, disponibilidade e transação externa | Veracidade comercial de preço/disponibilidade/transação sob controle do seller | Seller / representante autorizado | Papel conceitual, identidade UNASSIGNED; Marketplace pode exibir/encaminhar apenas conforme política futura aprovada. |
| AC-04 §34.4: retirada e arquivamento; D01 | Pedido de retirada do seller versus retirada administrativa/arquivamento discricionário | Autoridade discricionária formalmente designada | UNASSIGNED / HOLD; seller pode solicitar; D01 não converte pedido em execução nem atribui operador. CEO recebe escalonamento reservado, não assume automaticamente A operacional. |
| AC-04 §34.4: auditoria e readback; AC-09 §35.7 | Auditoria independente, readback e integridade da trilha | Auditor / Read-only Reviewer independente | UNASSIGNED / HOLD; CEO mantém supervisão de governança, não substitui auditor independente. |
| AC-04 §34.4: privacidade, segurança e incidentes; AC-09 §§35.5–35.9 | Supervisão de risco material e decisões reservadas de segurança | CEO para decisões D0/reservadas; autoridade de risco designada para operação D2 | Separação obrigatória entre escalonamento/decisão reservada e execução operacional; ambos os papéis operacionais continuam UNASSIGNED. |
| AC-09 §§35.8–35.9: acesso e conflitos | Aprovação de acesso e administração técnica de privilégios | Autoridade de aprovação distinta do solicitante; administrador de acesso executa | Ambos UNASSIGNED; segregação solicitante/aprovador/administrador/auditor não definida nominalmente. |
| AC-09 §35.10: recursos e contestação | Revisão de recurso independente da decisão original | Autoridade de recurso sem conflito e distinta do decisor original | UNASSIGNED / HOLD; recurso não reativa automaticamente oferta, seller ou encaminhamento. |
### 23.3 Conflitos que o revisor deve testar
- **C-01 — Submissão/prontidão/fila:** AC-04 §34.4 atribui A* a Business Owner para submissão/atualização; seção 18 atribui A/R* a MKT-OPS para administração de catálogo/publicação. Confirmar se são processos distintos e se a futura AC-04 separa preparação da oferta, fila, catálogo e publicação.
- **C-02 — Risco/incidente:** AC-04 §34.4 mostra CEO A**, Business Owner A*, Operator R* e Reviewer/Risk R*. Validar que CEO é autoridade reservada/escalonamento, não A operacional automático; definir um único A D2 após designação formal.
- **C-03 — Aprovação/publicação:** CEO A** e Business Owner A* coexistem na RACI preliminar. D01 reserva aprovação/publicação ao CEO até delegação expressa; confirmar separação entre decisão de aprovação e execução técnica de publicação.
- **C-04 — Retirada/arquivamento:** CEO A**, Business Owner A*, Operator R* e Seller R* coexistem. D01 permite pedido do seller, mas ações discricionárias seguem UNASSIGNED; separar solicitação, decisão, execução e liberação de bloqueio.
- **C-05 — Auditoria/readback:** AC-04 §34.4 marca CEO A e Reviewer/Risk R*. AC-09 §35.7 exige reconstrução independente; validar que supervisão do CEO não substitui auditoria independente.
- **C-06 — Privacidade/segurança/incidentes:** seção 18 indica CEO A e AIO-ARCH/MKT-OPS R*; AC-04 introduz outros A* e R*. Separar política e decisões reservadas, resposta operacional, engenharia de plataforma e revisão independente.
- **C-07 — Campanhas e transações externas:** seção 18 contém atividades sem mapeamento explícito na seção 22; confirmar fronteira entre Marketplace Business Owner, eventual prestador de marketing e seller.
- **C-08 — A/R e segregação:** validar um A efetivo por processo atômico, R/C/I compatíveis, controles compensatórios, impedimento por conflito e autoridade para exceções. Nenhum papel futuro deve ser tratado como pessoa designada.
### 23.4 Pacote de handoff — escopo e evidências a entregar ao revisor
**Objetivo:** revisão documental independente de fidelidade, cobertura, consistência normativa e unicidade de accountability; não é auditoria jurídica, técnica, de segurança ou operacional.
**Documentos de entrada:** (1) AIO-MKT-BLUE-001 rev19, seção 18 e §§34.4–34.7/34.10 e §§35.1–35.2, 35.5–35.10, 35.14–35.16; (2) AIO-MKT-DEC-CEO-001 v0.1 rev1, decisões D01–D06; (3) AIO-MKT-TRACE-QA-001 rev10, seções 18–20 e 22–23; (4) aprovações originais do CEO na conversa, como fonte primária das decisões D01–D06.
**Trabalho exigido do revisor:** confirmar versões e fontes; rastrear cada linha original das duas RACIs; verificar separação D0/D1/D2/D3/D4; testar um único A por processo atômico; identificar lacunas, duplicidades e conflitos; validar segregação e controles compensatórios; conferir que AC-04/AC-09 permanecem propostas; confirmar UNASSIGNED, NOT_RUN e HOLD; emitir achados com referência de seção/linha e recomendação, sem alterar documentos-base.
**Critérios de independência:** pessoa distinta do preparador; competência pertinente demonstrável; declaração de independência e conflitos; ausência de participação na elaboração do crosswalk; escopo e acesso de leitura definidos; aceite formal; evidências e parecer datados. Sem todos os critérios, o trabalho não pode ser classificado como revisão independente.
**Registro de aceite do revisor — ainda não preenchido:** reviewer_id = UNASSIGNED; nome = UNASSIGNED; competência/evidência = PENDING; declaração de independência = PENDING; conflito de interesse = PENDING; aceite do escopo = PENDING; data = PENDING; parecer = NOT_STARTED.
**Modelo de saída do revisor:** finding_id; gravidade; documento/versão/seção/linha; critério; evidência observada; divergência; impacto; recomendação; resposta do preparador; decisão do CEO quando necessária; reteste/readback; estado OPEN/CORRECTED/BLOCKED/CLOSED com fundamento.
### 23.5 Reconciliação de PA-01 e PA-06 após validação
| Achado | Estado confirmado nesta revisão documental | Justificativa | Condição de fechamento |
\| --- | --- | --- | --- |
| PA-01 | OPEN — mitigação documental parcial | A seção 22/23 mantém AC-04/AC-09 como propostas e separa classes normativas; ainda depende de confirmação independente e decisão expressa do CEO. | Parecer independente confirma rastreabilidade e status; CEO decide expressamente aprovar, revisar ou manter propostas. |
| PA-06 | BLOCKED — reconciliação parcial, não concluída | Foram encontrados conflitos adicionais entre seção 18 e §34.4; a linha agregada de submissão/fila na seção 22 precisa de revisão; A operacional não foi atribuído. | Resolver C-01 a C-08; revisar formalmente AC-04; definir um A efetivo por processo; designar papéis e controles apenas por decisão expressa; revisão independente e readback. |
### 23.6 Limites e preservação
- Esta seção é um pacote de preparação; não constitui parecer independente, aceite, aprovação do CEO, nomeação ou delegação.
- AC-04 v0.1 e AC-09 v0.1 permanecem PROPOSAL / NOT APPROVED; seção 22 não deve ser usada como baseline operacional.
- Todos os papéis operacionais, revisor independente e responsáveis de controle permanecem UNASSIGNED; nenhuma permissão foi concedida.
- T01–T40 e G01–G15 permanecem NOT_RUN; QA técnico, piloto, publicação, integração e produção permanecem HOLD / NÃO AUTORIZADOS.
- Sem contratação externa, despesa, implementação, deployment, integração, ativação operacional ou Neon. Preservar histórico; não sobrescrever seções anteriores.
**Conclusão:** o handoff documental está preparado para um revisor elegível ainda não designado. A validação da seção 22 identificou conflitos de cobertura; PA-01 permanece OPEN e PA-06 permanece BLOCKED. Nenhuma conclusão de independência ou fechamento foi declarada.
## 24. AIO-MKT-AC04-v0.2 — Reconciliação documental proposta da RACI e correção append-only da seção 22
**Identificação:** AIO-MKT-AC04-001 | **Versão proposta:** v0.2 | **Fontes:** Blueprint rev19 (seção 18; §§34.2–34.10; §§35.1–35.16), DEC-CEO D01–D06 rev1 e TRACE-QA rev11 §§22–23 | **Estado:** PROPOSAL / NOT APPROVED.
Esta seção propõe uma versão reconciliada do crosswalk da seção 22. A seção 22 original permanece preservada como histórico; esta atualização é append-only e não altera o Blueprint canônico. Não aprova AC-04, não altera AC-09, não nomeia pessoas, não concede permissões e não delega autoridade.
### 24.1 Regras de reconciliação
\- Cada linha representa processo atômico ou decisão reservada; não agregar preparação, submissão, fila, revisão, aprovação, publicação ou arquivamento. Cada processo tem um único titular lógico proposto para A. Em processos operacionais, A efetivo permanece UNASSIGNED até designação formal.
### 24.2 Matriz RACI atômica reconciliada — proposta AC-04 v0.2
Legenda: CEO = autoridade reservada D0; PO = Platform Owner AIO DO; BO = Marketplace Business Owner; OP = Marketplace Operator; SUB = Seller/Offer Submitter; REV = Offer Reviewer; RISK = Risk & Trust/Safety; PUB = função técnica de publicação; ACC = autoridade/administração de acesso; AUD = auditor independente; APP = autoridade independente de recurso. A lógico é o titular proposto; A efetivo é a situação atual.
| ID | Processo atômico / fonte | A lógico proposto | Participação R proposta | A efetivo / estado |
| --- | --- | --- | --- | --- |
| P01 | Aprovar modelo, escopo, orçamento, políticas e gates (seção 18; AC-04 §34.4; D01/D02) | CEO | PO/BO/RISK consultados | CEO — D0 reservado; não A operacional |
| P02 | Arquitetura e governança da plataforma compartilhada (seção 18; §§34.2/34.4) | PO | Equipe técnica executa | UNASSIGNED nominalmente |
| P03 | Política comercial do Marketplace (AC-04 §34.4) | CEO para aprovação D0 | BO prepara/recomenda | CEO — aprovação reservada; BO UNASSIGNED |
| P04 | Criar rascunho, preparar/submeter oferta e responder a alterações (§34.3; seção 18) | Seller/Offer Submitter autorizado | SUB executa; BO pode apoiar | Identidade/representação UNASSIGNED |
| P05 | Veracidade, completude, atualização, preço e disponibilidade sob controle do seller (seção 18; §34.4) | Seller/representante autorizado | SUB fornece evidência; REV verifica | Identidade/representação UNASSIGNED |
| P06 | Prontidão empresarial/documental antes da revisão (§34.4 A*) | BO | SUB fornece dados; REV recebe pacote | UNASSIGNED; A* não ratificado |
| P07 | Triagem administrativa da fila, catálogo e metadados (seção 18; §§34.3–34.4) | OP | OP executa; BO consultado | UNASSIGNED; sem autoridade discricionária |
| P08 | Revisão de completude, consistência, disclosures e recomendação (seção 18; §§34.4–34.5) | BO | REV executa; RISK/Legal consultados | UNASSIGNED; revisão não é decisão final |
| P09 | Triagem e tratamento operacional de risco, denúncia, moderação e incidente (seção 18; §34.4; D03/D04) | Autoridade Risk/Trust formalmente designada | Incident Handler/REV; PO apoia tecnicamente | UNASSIGNED / HOLD; CEO é escalonamento D0, não operador D2 |
| P10 | Decisão discricionária de aprovar/rejeitar e autorizar APPROVED (§§34.3–34.6; D01) | CEO até delegação expressa | REV recomenda; BO consultado | CEO — reservado D0; delegado não designado |
| P11 | Execução técnica de publicação após decisão válida (seção 18; §§34.3–34.6) | OP/função publicadora designada | PUB/OP executa | UNASSIGNED; execução não confere aprovação |
| P12 | Pausa/suspensão preventiva conforme política autorizada (§34.3; D03; AC-09 §35.5) | Autoridade Risk/Trust designada | Sistema sinaliza/bloqueia; OP executa ato autorizado | UNASSIGNED / HOLD; automação não decide mérito/libera |
| P13 | Pedido de retirada/cancelamento pelo seller (§34.4; D01) | Seller quanto à legitimidade do pedido | OP recebe/encaminha | Identidade UNASSIGNED; pedido não executa retirada |
| P14 | Decisão discricionária de retirada administrativa/rejeição final/arquivamento (§§34.3–34.6; D01) | Autoridade formalmente designada; CEO quando D0 | OP executa após decisão válida | UNASSIGNED / HOLD |
| P15 | Liberação de bloqueio e revalidação (§§34.3/34.5–34.7; D01/D03/D04) | Autoridade distinta do solicitante e do decisor conflitado | REV/RISK reavalia; OP executa transição autorizada | UNASSIGNED / HOLD; sem liberação automática |
| P16 | Aprovação de acesso, administração de privilégios e recertificação (§34.3; AC-09 §§35.8–35.9) | Autoridade de aprovação distinta do solicitante | ACC administra tecnicamente | Ambos UNASSIGNED; nenhuma permissão concedida |
| P17 | Logs, evidências, histórico, auditoria e readback independente (seção 18; §§34.3–34.7; D04) | AUD independente | ACC/OP/PO fornecem evidência | UNASSIGNED / HOLD; CEO não substitui auditor |
| P18 | Planejamento/execução de campanhas e aquisição (seção 18; §34.4) | BO | Prestador eventual sob contrato futuro | UNASSIGNED; HUMANOVA não nomeada/contratada |
| P19 | Verdade de preço, disponibilidade e transação externa (seção 18; §34.4) | Seller/representante autorizado | OP encaminha conforme política futura | Identidade UNASSIGNED; Marketplace não assume transação |
| P20 | Recurso/contestação independente da decisão original (AC-09 §35.10; D04) | Autoridade de recurso sem conflito | AUD/REV fornecem registros | UNASSIGNED / HOLD |
| P21 | Autorizar piloto, lançamento, produção, integração e mudança material de gate (seção 18; §34.4; D05/D06) | CEO | PO/RISK/Legal/BO consultados | CEO — decisão reservada; HOLD / NÃO AUTORIZADO |
\- CEO mantém decisões D0 reservadas por D01, sem se tornar operador, revisor, administrador de fila, responsável técnico, auditor ou A operacional D2.
\- Platform Owner responde conceitualmente pela plataforma compartilhada; titular nominal UNASSIGNED. Seller responde pela verdade dos dados sob seu controle e pode preparar, corrigir e solicitar retirada; não aprova/publica/libera bloqueios/revisa recurso da própria oferta.
\- HUMANOVA permanece prestador potencial, não nomeado nem contratado. AC-09 permanece PROPOSAL / NOT APPROVED; seus controles não são política vigente.
### 24.3 Crosswalk completo das atividades RACI originais
| Fonte original | Atividade original | Destino nesta proposta | Tratamento da divergência |
| --- | --- | --- | --- |
| Blueprint seção 18 | Aprovar escopo, orçamento e gates | P01 e P21 | CEO permanece autoridade D0; gate de piloto/produção separado da gestão operacional. |
| Blueprint seção 18 | Definir arquitetura compartilhada | P02 | Platform Owner é titular lógico; nomeação nominal UNASSIGNED. |
| Blueprint seção 18 | Administrar catálogo e publicação | P07 e P11 | Separada administração de fila/catálogo da execução técnica e da decisão P10. |
| Blueprint seção 18 | Fornecer dados verdadeiros da oferta | P04 e P05 | Preparação/submissão separada da responsabilidade pela veracidade e atualização de dados do seller. |
| Blueprint seção 18 | Produzir campanhas e aquisição | P18 | BO é accountability comercial proposta; prestador eventual somente R sob contrato futuro, sem autoridade decisória. |
| Blueprint seção 18 | Revisar conteúdo e disclosures | P08 | BO A lógico proposto; REV executa revisão; decisão final de aprovação continua P10. |
| Blueprint seção 18 | Tratar denúncia e moderação | P09 e P12 | Triagem/risco operacional separada de pausa/suspensão preventiva e decisão reservada D0. |
| Blueprint seção 18 | Responder por preço, disponibilidade e transação externa | P05 e P19 | Seller responde pela verdade dos dados sob seu controle; Marketplace não assume transação externa. |
| Blueprint seção 18 | Privacidade, segurança e incidentes | P02, P09, P12, P16 e P17 | Separadas governança D0, engenharia/plataforma, resposta D2, acesso e auditoria independente. |
| Blueprint seção 18 | Autorizar piloto ou produção | P21 | CEO mantém decisão reservada; gate permanece HOLD até evidências e autorização específica. |
| AC-04 §34.4 | Aprovar modelo, políticas e gates | P01 e P03 | CEO D0; não cria A operacional múltiplo. |
| AC-04 §34.4 | Governança da plataforma compartilhada | P02 | PO lógico único; A efetivo nominal UNASSIGNED. |
| AC-04 §34.4 | Política comercial do Marketplace | P03 | CEO aprova D0; BO prepara/recomenda, sem A efetivo. |
| AC-04 §34.4 | Submissão e atualização de oferta | P04, P05 e P06 | Desmembrada em preparação/submissão, veracidade do seller e prontidão empresarial; resolve agregação C-01 sem nomear pessoas. |
| AC-04 §34.4 | Revisão documental da oferta | P08 | Processo distinto da decisão final de aprovação. |
| AC-04 §34.4 | Avaliação de risco e incidente | P09 e P12 | CEO A** reinterpretado somente como escalonamento/decisão D0; A D2 permanece UNASSIGNED. |
| AC-04 §34.4 | Aprovação/publicação | P10 e P11 | Decisão CEO D0 separada da execução técnica OP/PUB; BO A* anterior não ratificado. |
| AC-04 §34.4 | Retirada e arquivamento | P13, P14 e P15 | Pedido seller, decisão administrativa e liberação de bloqueio são processos distintos. |
| AC-04 §34.4 | Auditoria e readback | P17 | Auditor independente distinto da supervisão de governança do CEO. |
### 24.4 Disposição proposta dos conflitos C-01 a C-08
- **C-01 — RESOLVIDO NO DESENHO DOCUMENTAL, NÃO APROVADO:** P04/P05/P06/P07 separam submissão, veracidade, prontidão e fila/catálogo. Titulares operacionais permanecem UNASSIGNED.
- **C-02 — RESOLVIDO NO DESENHO DOCUMENTAL, NÃO APROVADO:** P09 separa A operacional D2 (Risk/Trust formalmente designado, ainda UNASSIGNED) da autoridade/escalonamento CEO D0. Não há múltiplos A efetivos.
- **C-03 — RESOLVIDO NO DESENHO DOCUMENTAL, NÃO APROVADO:** P10 é decisão reservada do CEO conforme D01; P11 é execução técnica após autorização. BO A* anterior não é delegação e permanece não ratificado.
- **C-04 — RESOLVIDO NO DESENHO DOCUMENTAL, NÃO APROVADO:** P13 é pedido seller; P14 é decisão administrativa discricionária; P15 é liberação de bloqueio. Execução administrativa permanece UNASSIGNED/HOLD.
- **C-05 — RESOLVIDO NO DESENHO DOCUMENTAL, NÃO APROVADO:** P17 separa auditoria/readback independente da supervisão de governança do CEO. Auditor permanece UNASSIGNED.
- **C-06 — RESOLVIDO NO DESENHO DOCUMENTAL, NÃO APROVADO:** P02/P09/P12/P16/P17 separam plataforma/engenharia, resposta operacional, medida preventiva, administração de acesso e auditoria. Autoridades operacionais continuam UNASSIGNED.
- **C-07 — RESOLVIDO NO DESENHO DOCUMENTAL, NÃO APROVADO:** P18 atribui accountability comercial proposta ao BO; prestador de marketing não nomeado/contratado; P19 mantém seller responsável pela verdade dos dados de transação externa.
- **C-08 — REGRA ESTRUTURAL INCORPORADA, VALIDAÇÃO INDEPENDENTE PENDENTE:** cada P01–P21 possui um único titular lógico proposto. Em processos operacionais, A efetivo permanece UNASSIGNED. Segregação, conflitos e controles compensatórios exigem validação independente e decisão expressa.
### 24.5 Regras de segregação e controles propostos para AC-04 v0.2
- SUB não pode aprovar, publicar, revisar recurso ou liberar bloqueio de sua própria oferta.
- REV não pode decidir sozinho exceção de risco que avaliou; exige segundo revisor sem conflito ou escalonamento definido futuramente em AC-09.
- OP pode administrar fila/catálogo e executar publicação somente após decisão de aprovação rastreável; não pode inferir aprovação de RACI, silêncio, prazo ou estado técnico.
- Quem solicita liberação de bloqueio não pode ser seu único aprovador; cessação de alerta não libera bloqueio; reativação exige autoridade humana e revalidação conforme D03.
- Solicitante de acesso, aprovador, administrador técnico e auditor devem ser funções segregadas; nenhum administrador concede a si mesmo privilégio comercial/editorial.
- CEO mantém decisões reservadas e supervisão; não substitui operador, Risk/Trust, auditor, administrador de acesso ou autoridade de recurso.
- Automação pode detectar, alertar, preservar evidência e aplicar bloqueio preventivo somente sob política aprovada; não decide mérito, não libera bloqueio e não reativa.
- Quando segregação não for viável, qualquer controle compensatório depende de desenho explícito, competência, independência e aprovação antes de uso; nenhum controle é considerado aceito nesta proposta.
### 24.6 Matriz de alterações propostas v0.1 → v0.2
| Elemento AC-04 v0.1 | Tratamento proposto v0.2 | Estado |
| --- | --- | --- |
| RACI agregada de submissão/atualização | Separar submissão, dados do seller e prontidão empresarial | Proposta documental |
| RACI de catálogo/publicação | Separar fila/catálogo, decisão de aprovação e publicação técnica | Proposta documental |
| CEO A** e BO A* em risco/incidente | CEO D0; autoridade Risk/Trust A lógico D2, efetivo UNASSIGNED | Proposta documental |
| CEO A** e BO A* em aprovação/publicação | CEO decide aprovação D0; OP/PUB executa tecnicamente após autorização | Proposta documental |
| Retirada/arquivamento agregado | Separar pedido seller, decisão discricionária e liberação de bloqueio | Proposta documental |
| CEO A em auditoria/readback | Auditor independente como titular lógico; CEO conserva supervisão | Proposta documental |
| Segurança/privacidade em linha única | Separar plataforma, resposta operacional, acesso e auditoria | Proposta documental |
| Campanhas e transação externa submapeadas | P18/P19 com fronteiras de BO, prestador eventual e seller | Proposta documental |
| Vários A* e R* não conciliados | Um titular lógico por processo; A efetivo operacional UNASSIGNED | Proposta documental, validação pendente |
### 24.7 Dependências, gates e condições de fechamento
- AC-04 v0.2 não pode ser promovida a baseline normativa sem revisão independente elegível, parecer documentado e decisão expressa do CEO.
- AC-09 permanece proposta separada e não é alterada, aprovada ou incorporada como política vigente por esta seção.
- Para fechamento de PA-06: confirmar rastreabilidade de todas as atividades originais; validar um único A por processo atômico; testar R/C/I, segregação, conflitos e controles compensatórios; resolver dependências de autoridade; obter revisão independente; registrar decisão expressa do CEO.
- Para fechamento de PA-01: revisão independente deve confirmar fidelidade das fontes e classificação normativa; CEO deve decidir expressamente aprovar, revisar ou manter AC-04/AC-09 como propostas.
- Jurisdição, mercados, operador, Business Owner, Platform Owner nominal, Risk/Trust, reviewers, publicador, administrador de acesso, auditor e autoridade de recurso permanecem não designados conforme dependências aplicáveis.
### 24.8 Estado e preservação
- AC-04 v0.2: PROPOSAL / NOT APPROVED; não constitui política, RACI operacional, nomeação, permissão, delegação ou autorização.
- AC-09 v0.1: PROPOSAL / NOT APPROVED; preservada sem alteração.
- Seção 22: preservada como histórico; esta seção 24 é proposta de reconciliação append-only e não apaga nem reescreve a seção 22.
- Seção 23: handoff para revisão independente permanece válido como preparação; nenhum revisor foi designado, nenhum parecer independente foi emitido.
- Todos os papéis operacionais, revisores e responsáveis de controle permanecem UNASSIGNED; nenhuma permissão foi concedida; nenhuma delegação foi emitida.
- T01–T40 e G01–G15 permanecem NOT_RUN; QA técnico, piloto, publicação, integração e produção permanecem HOLD / NÃO AUTORIZADOS.
- PA-01 permanece OPEN até revisão independente e decisão do CEO; PA-06 permanece BLOCKED até revisão independente, decisão do CEO e demais condições de fechamento.
- Sem contratação externa, despesa, implementação, deployment, integração, ativação operacional ou Neon. Preservar histórico e não sobrescrever conteúdo anterior.
**Conclusão documental:** a reconciliação proposta separa processos agregados e estabelece um único titular lógico proposto por processo atômico. Isso é correção de desenho documental, não fechamento independente, aprovação de AC-04 v0.2, atribuição de A operacional ou autorização de execução.
## 25. AIO-MKT-AC04-v0.2 — Resultado da validação documental contra as RACI originais
**Registro:** AIO-MKT-AC04-VAL-001 | **Base:** Blueprint rev19, seção 18 e AC-04 §§34.4–34.10; TRACE-QA rev13, seção 24; AC-09 §§35.15–35.16 | **Tipo:** autoavaliação documental assistida, não revisão independente | **Estado:** VALIDATION PARTIAL / INDEPENDENT REVIEW PENDING.
### 25.1 Escopo e evidências consultadas
Foram relidas as fontes originais e a proposta atual: (a) seção 18 contém 10 linhas de atividade RACI, com colunas CEO, AIO-ARCH, MKT-OPS, HUMANOVA, SELLER e TRUST; (b) AC-04 §34.4 contém 9 linhas de processo, com colunas CEO, Platform Owner, Business Owner, Operator, Reviewer/Risk e Seller; (c) AC-04 v0.2 seção 24 contém 21 processos P01–P21 e crosswalk de atividades; (d) AC-09 §35.16 mantém expressamente AC-09 v0.1 como proposta documental sem aprovação, nomeação, delegação ou autorização operacional.
### 25.2 Resultado do crosswalk de cobertura
- **Cobertura por nome de atividade:** 10/10 linhas da seção 18 e 9/9 linhas da AC-04 §34.4 aparecem representadas no crosswalk da seção 24.3, com destinos P01–P21. Isso confirma correspondência nominal das atividades listadas, não rastreabilidade integral de cada célula R/A/C/I original.
- **Rastreabilidade das células RACI:** PARCIAL. A seção 24.3 resume as atividades e seus destinos, mas não transcreve, linha a linha, todos os valores originais R/A/C/I por papel nem documenta a justificativa de cada alteração de A/R/C/I. Portanto, não é possível certificar que todas as responsabilidades originais foram reconciliadas sem perda ou mudança implícita.
- **Separações relevantes confirmadas:** catálogo/fila versus decisão e publicação; submissão versus veracidade de dados; revisão versus decisão final; pedido de retirada versus decisão administrativa/liberação; supervisão CEO versus auditoria independente; resposta operacional D2 versus escalonamento CEO D0.
- **Derivações identificadas:** P06 (prontidão empresarial), P12 (pausa preventiva), P15 (liberação/revalidação), P16 (aprovação/administração de acesso), P20 (recurso independente) e P21 (gate ampliado) são decomposições ou explicitações de controle. Devem continuar marcadas como DERIVED/PROPOSED, sem serem apresentadas como linhas textuais originais aprovadas.
### 25.3 Teste de titular único por processo atômico
- A matriz P01–P21 contém um único campo de titular lógico proposto por linha; não foram identificadas duas células A simultâneas na estrutura da tabela. Isso é um teste estrutural de preenchimento, não comprovação de que todos os titulares estejam definidos com precisão suficiente.
- **P11 — AMBIGUIDADE:** “OP/função publicadora designada” apresenta duas alternativas de titular lógico. Definir um único papel A; manter a outra função como R ou remover a alternativa.
- **P14 — AMBIGUIDADE:** “Autoridade formalmente designada; CEO quando D0” mistura uma autoridade operacional ainda não designada com decisão reservada do CEO. Separar a decisão D0 do processo administrativo D2 ou definir uma regra de fronteira sem dois titulares alternativos.
- **P04, P05 e P19 — PRECISÃO DE PAPEL PENDENTE:** “Seller”, “Offer Submitter” e “representante autorizado” são usados como alternativas/aliases. Definir Seller como titular lógico da veracidade e da oferta, e distinguir representante/submissor autorizado como executor R, quando aplicável; manter identidade e mandato UNASSIGNED.
- **P16 e P20 — DEFINIÇÃO FUNCIONAL PENDENTE:** os titulares são descritos genericamente como autoridade de aprovação de acesso e autoridade independente de recurso. Os papéis funcionais precisam de fronteira, independência, critérios de elegibilidade e separação explícita do solicitante, administrador, decisor original e auditor. Permanecem UNASSIGNED.
- **P01, P03, P10 e P21 — FRONTEIRAS D0:** o CEO aparece como titular em quatro processos diferentes. Não é multiplicidade de A dentro de uma linha, mas os escopos precisam permanecer distintos: governança/modelo; política comercial; decisão individual de aprovação; autorização de piloto/produção. Nenhuma dessas linhas autoriza o CEO a executar operações D2.
- **P06/P08/P18 — FRONTEIRA BUSINESS OWNER:** BO aparece como titular lógico de prontidão, accountability da revisão e campanhas. Isso pode ser compatível se forem processos distintos, mas a segregação entre BO que prepara/recomenda, reviewer que executa revisão e quem decide aprovação precisa ser expressa e testada; BO permanece UNASSIGNED.
### 25.4 Reavaliação dos conflitos C-01–C-08
| Conflito | Resultado desta validação | Pendência para fechamento |
| --- | --- | --- |
| C-01 | Parcialmente reconciliado no desenho | Corrigir ambiguidades P04/P05/P07 e anexar rastreabilidade por célula original. |
| C-02 | Separação D0/D2 proposta | Definir autoridade funcional Risk/Trust e limite operacional; continua UNASSIGNED. |
| C-03 | Separação aprovação/publicação proposta | Resolver A alternativo em P11 e demonstrar trilha decisão → publicação. |
| C-04 | Pedido/decisão/liberação separados | Resolver P14 e explicitar autoridade por transição AC-02. |
| C-05 | Supervisão/auditoria separadas | Definir papel e independência do auditor; continua UNASSIGNED. |
| C-06 | Domínios separados em proposta | Matriz de responsabilidades por segurança, privacidade, acesso, incidentes e auditoria ainda requer rastreabilidade detalhada. |
| C-07 | Campanhas e transações externas mapeadas | Resolver fronteira BO/Operator/prestador e Seller; HUMANOVA não nomeada nem contratada. |
| C-08 | Um campo A por linha, com ressalvas | P11/P14 ambíguos; P04/P05/P19 e P16/P20 precisam precisão funcional; validação independente pendente. |
### 25.5 Estado da validação e impacto nos achados
- **AC-04 v0.2:** permanece PROPOSAL / NOT APPROVED. Resultado atual: validação documental parcial; não está pronta para ser declarada plenamente validada nem para substituir normativamente a v0.1.
- **PA-06:** permanece BLOCKED. A matriz ainda requer correção das ambiguidades, crosswalk célula a célula, fronteiras de autoridade/transições AC-02 e revisão independente elegível, seguida de decisão expressa do CEO.
- **PA-01:** permanece OPEN. A classificação normativa de AC-04 e AC-09 não muda por esta autoavaliação.
- **AC-09:** rev19 §35.16 foi relida e permanece PROPOSAL / NOT APPROVED; não foi alterada. Nenhuma regra AC-09 foi promovida a política efetiva.
- **Revisor independente:** UNASSIGNED; nenhuma revisão independente foi solicitada, aceita ou executada. Esta validação foi realizada pelo próprio preparador e não satisfaz o gate de independência.
- **Papéis e acessos:** todos os papéis operacionais, revisores, autoridades de risco, publicação, acesso, auditoria e recurso permanecem UNASSIGNED; nenhuma permissão ou delegação foi concedida.
- **Execução:** T01–T40 e G01–G15 permanecem NOT_RUN; QA técnico, piloto, publicação, integração e produção continuam HOLD / NÃO AUTORIZADOS.
- Sem contratação externa, despesa, implementação, deployment, integração, ativação operacional ou Neon. Histórico preservado; nenhuma fonte canônica foi sobrescrita.
**Conclusão:** a cobertura nominal de atividades está representada, mas a rastreabilidade célula a célula e a unicidade funcional inequívoca de alguns titulares ainda não estão demonstradas. A validação é PARCIAL; PA-06 continua BLOCKED e PA-01 OPEN.
## 26. AIO-MKT-AC04-v0.3 — Correção proposta e crosswalk RACI célula a célula
**Registro:** AIO-MKT-AC04-CORR-003 | **Base:** Blueprint rev19, seção 18, §§34.2–34.10 e AC-02 v0.2; TRACE-QA rev14, §§24–25; DEC-CEO D01–D06 rev1 | **Estado:** PROPOSAL / NOT APPROVED — preparada para revisão, não aprovada.
Esta seção apresenta proposta v0.3 em caráter append-only. Não modifica o Blueprint canônico, não reescreve a seção 22 ou 24, não altera AC-09 e não atribui pessoas, permissões ou autoridade operacional. A matriz abaixo distingue titular lógico proposto (A lógico) de titular atualmente designado (A efetivo). Para funções operacionais, A efetivo permanece UNASSIGNED.
### 26.1 Regras de leitura e convenções
- **A lógico:** um único papel funcional proposto como accountable pelo processo atômico. **A efetivo:** pessoa/função formalmente designada; permanece UNASSIGNED para todos os papéis operacionais.
- **RACI original:** letras transcritas exatamente das fontes. `A*`/`R*` continuam propostas futuras não ratificadas; `A**` representa decisão reservada/escalonada ao CEO, não A operacional D2.
- **D0:** decisão reservada de governança/CEO. **D2:** decisão/execução operacional por papel funcional formalmente designado. Decisão D0 não é fallback automático para processo D2 não atribuído.
- **Seller** é a parte que responde pela oferta, exatidão, preço, disponibilidade e transações externas sob seu controle. **Offer Submitter** é um ator distinto, autorizado pelo Seller a preparar/transmitir dados; pode ser o próprio Seller, mas essa coincidência não se presume e não transfere accountability.
- **Marketplace Business Owner (BO)** responde por prontidão empresarial, accountability do processo de revisão/recomendação e campanhas. Não executa a revisão independente, não aprova oferta individual, não publica, não libera bloqueios e não administra acessos.
- **Marketplace Operator (OP)** administra fila/catálogo e executa transições/publicação tecnicamente autorizadas. Não aprova oferta, não decide exceções de risco e não pode inferir autorização.
### 26.2 Transcrição integral das matrizes RACI originais
**Fonte A — Blueprint rev19, seção 18.** Colunas originais: CEO / AIO-ARCH / MKT-OPS / HUMANOVA / SELLER / TRUST.
| Atividade original | CEO | AIO-ARCH | MKT-OPS | HUMANOVA | SELLER | TRUST |
| --- | --- | --- | --- | --- | --- | --- |
| Aprovar escopo, orçamento e gates | A | C | I | I | I | C |
| Definir arquitetura compartilhada | A | R | C | I | I | C |
| Administrar catálogo e publicação | I | C | A/R* | I | R* | C |
| Fornecer dados verdadeiros da oferta | I | I | C | I | A/R | I |
| Produzir campanhas e aquisição | I | C | A* | R* | C | I |
| Revisar conteúdo e disclosures | I | C | A/R* | R* | C | C |
| Tratar denúncia e moderação | I | C | A/R* | I | C | R* |
| Responder por preço, disponibilidade e transação externa | I | I | C | I | A/R | I |
| Privacidade, segurança e incidentes | A | R* | R* | C | C | C |
| Autorizar piloto ou produção | A | C | C | I | I | C |
**Fonte B — Blueprint rev19, AC-04 §34.4.** Colunas originais: CEO / Platform Owner / Business Owner / Operator / Reviewer-Risk / Seller.
| Processo original | CEO | Platform Owner | Business Owner | Operator | Reviewer / Risk | Seller |
| --- | --- | --- | --- | --- | --- | --- |
| Aprovar modelo, políticas e gates | A/R | C | C | I | C | I |
| Governança da plataforma compartilhada | I | A/R* | C | I | C | I |
| Política comercial do Marketplace | A | C | R* | C | C | I |
| Submissão e atualização de oferta | I | I | A* | C | I | R* |
| Revisão documental da oferta | I | I | A* | C | R* | C |
| Avaliação de risco e incidente | A** | C | A* | R* | R* | C |
| Aprovação/publicação | A** | I | A* | R* | C | I |
| Retirada e arquivamento | A** | I | A* | R* | C | R* |
| Auditoria e readback | A | C | C | I | R* | I |
### 26.3 Crosswalk célula a célula — Fonte A, seção 18
Cada célula abaixo preserva o valor original e explicita o tratamento proposto. `mantém` = papel consultivo/informado preservado; `desmembra` = a atividade original foi dividida em processos Pxx; `reclassifica` = o valor não é mantido literalmente porque confundia autoridade D0 com operação D2 ou misturava funções.
| Atividade original | CEO: original → proposta | AIO-ARCH: original → proposta | MKT-OPS: original → proposta | HUMANOVA: original → proposta | SELLER: original → proposta | TRUST: original → proposta |
| --- | --- | --- | --- | --- | --- | --- |
| Aprovar escopo, orçamento e gates | A → A-D0 em P01/P21 | C → C em P01/P21 | I → I; não executa gate | I → I; sem contratação | I → I | C → C em P01/P21 |
| Definir arquitetura compartilhada | A → A-D0 apenas para decisão de governança/gate; não A técnico | R → A lógico Platform Owner em P02; execução técnica R por função técnica separada | C → C; não assume arquitetura | I → I; não designada | I → I | C → C em segurança/risco de plataforma |
| Administrar catálogo e publicação | I → I na execução; decisão de aprovação separada P10 | C → C | A/R* → A lógico OP para fila/catálogo P07 e A lógico OP para processo de publicação P11; função publicadora técnica R | I → I; sem contrato | R* → R somente se Seller fornecer/corrigir seus dados; não publica | C → C para riscos/disclosures |
| Fornecer dados verdadeiros da oferta | I → I | I → I | C → C | I → I | A/R → A lógico Seller em P05/P19; Offer Submitter autorizado R em P04/P05 | I → I |
| Produzir campanhas e aquisição | I → I; política/gate continua D0 quando aplicável | C → C | A* → A lógico BO em P18 | R* → R apenas como prestador futuro contratado; hoje não nomeada/contratada | C → C | I → I |
| Revisar conteúdo e disclosures | I → I; decisão final de oferta fica em P10 | C → C | A/R* → A lógico BO para accountability do processo/recomendação em P08; não realiza revisão independente | R* → não é Reviewer; eventual prestador só R de campanha, nunca aprovação/revisão de sua própria oferta | C → C; não revisa a própria oferta | C → C; consulta em matéria de risco |
| Tratar denúncia e moderação | I → escalonamento D0 somente em decisão reservada; não operação D2 | C → C/apoio técnico | A/R* → A lógico Risk/Trust Authority em P09/P12; Operator apenas executa medida autorizada | I → I | C → C; pode fornecer resposta/evidência | R* → R por Incident Handler/Trust; papel funcional e pessoa UNASSIGNED |
| Responder por preço, disponibilidade e transação externa | I → I | I → I | C → C; não assume verdade comercial do Seller | I → I | A/R → A lógico Seller em P05/P19; Submitter autorizado R para transmissão | I → I |
| Privacidade, segurança e incidentes | A → A-D0 apenas para política, exceção reservada e gate; não A operacional único | R* → Platform Owner A lógico de governança técnica P02; equipe técnica R; não Risk/Trust nem auditor | R* → separar OP (execução autorizada), Incident Handler (R) e Risk Authority (A em P09/P12); nenhum A múltiplo | C → C somente quando houver prestador aprovado | C → C quanto aos dados sob seu controle | C → C; Risk/Trust A lógico para resposta operacional, AUD independente para auditoria P17 |
| Autorizar piloto ou produção | A → A-D0 único em P21 | C → C | C → C | I → I | I → I | C → C |
### 26.4 Crosswalk célula a célula — Fonte B, AC-04 §34.4
| Processo original | CEO: original → proposta | Platform Owner: original → proposta | Business Owner: original → proposta | Operator: original → proposta | Reviewer/Risk: original → proposta | Seller: original → proposta |
| --- | --- | --- | --- | --- | --- | --- |
| Aprovar modelo, políticas e gates | A/R → A-D0 em P01/P03/P21; R operacional removido | C → C | C → C/prepara recomendação | I → I | C → C | I → I |
| Governança da plataforma compartilhada | I → I | A/R* → A lógico PO em P02; R técnico por equipe designada; titular nominal UNASSIGNED | C → C | I → I | C → C | I → I |
| Política comercial do Marketplace | A → A-D0 em P03 | C → C | R* → R na preparação/recomendação; não aprova a política | C → C | C → C | I → I |
| Submissão e atualização de oferta | I → I | I → I | A* → A lógico BO apenas para prontidão empresarial P06; não A sobre a verdade do Seller | C → C | I → I | R* → desmembrado: Seller A em P04/P05; Submitter autorizado R em P04/P05; Seller mantém accountability de conteúdo |
| Revisão documental da oferta | I → I | I → I | A* → A lógico BO do processo/recomendação P08; não é o Reviewer | C → C | R* → R do Offer Reviewer independente em P08; não decide aprovação final | C → C; não revisa a própria oferta |
| Avaliação de risco e incidente | A** → decisão/escalonamento D0 separado; não A D2 em P09 | C → C/apoio técnico | A* → C; removido como A de risco operacional | R* → R de execução operacional somente após instrução autorizada | R* → desmembrado: Risk Authority A em P09/P12; Incident Handler R; ambos UNASSIGNED | C → C/providencia evidência |
| Aprovação/publicação | A** → A-D0 exclusivo de aprovação/rejeição P10 | I → I | A* → C; não A de aprovação/publicação | R* → A lógico OP em P11 para execução de publicação; não decide mérito | C → R de recomendação em P10 ou C conforme escopo da revisão; sem decisão final | I → I |
| Retirada e arquivamento | A** → decisão reservada D0 somente se matéria reservada; sem ser A alternativo no processo D2 P14 | I → I | A* → C; não A administrativo por padrão | R* → R de execução após decisão válida P14; não decide retirada discricionária | C → R de revalidação quando aplicável P15 | R* → desmembrado: Seller A no pedido P13; Submitter autorizado R na transmissão; não arquiva nem libera bloqueio |
| Auditoria e readback | A → supervisão D0/I; não A da auditoria independente | C → C/fornece evidência | C → C/fornece evidência | I → I/fornece evidência | R* → R de leitura/revisão sob titularidade do Auditor independente A em P17 | I → I |
### 26.5 Matriz RACI atômica proposta v0.3
Papéis funcionais adicionais propostos: `PUB` = função técnica publicadora; `RISK` = autoridade operacional Risk/Trust; `IH` = Incident Handler; `ADA` = Administrative Decision Authority; `BRA` = Block Release Authority distinta do decisor original; `AA` = Access Approver; `AX` = Access Administrator; `AUD` = auditor independente; `AP` = Appeal Authority; `AR` = Appeal Reviewer independente; `SUB` = Offer Submitter autorizado. Todos esses papéis permanecem UNASSIGNED.
| Processo atômico | A lógico único proposto | R principal | Limite / estado do A efetivo |
| --- | --- | --- | --- |
| P01 Aprovar modelo, escopo, orçamento e políticas/gates estratégicos | CEO (D0) | BO/PO preparam propostas | CEO é autoridade final; não A operacional D2 |
| P02 Governança da plataforma compartilhada | Platform Owner | Equipe técnica de plataforma | UNASSIGNED nominalmente |
| P03 Aprovar política comercial do Marketplace | CEO (D0) | BO prepara/recomenda | CEO reservado; BO não aprova |
| P04 Preparar e submeter oferta em nome do Seller | Seller | SUB autorizado transmite | Seller A; SUB R; mandato/identidade UNASSIGNED |
| P05 Assegurar veracidade, completude e atualização de dados, preço e disponibilidade do Seller | Seller | SUB autorizado coleta/transmite correções | Seller A; SUB R; Seller não pode transferir accountability por delegação de envio |
| P06 Determinar prontidão empresarial da oferta para revisão | Marketplace Business Owner | Seller/SUB fornecem pacote | UNASSIGNED; BO não revisa sua própria oferta nem aprova publicação |
| P07 Administrar triagem de fila, metadados e catálogo | Marketplace Operator | Equipe de operação | UNASSIGNED; sem discricionariedade de aprovação |
| P08 Responder pela conclusão do processo de revisão e recomendação documental | Marketplace Business Owner | Offer Reviewer independente executa revisão | UNASSIGNED; BO A do processo, Reviewer R; Reviewer distinto de Seller/SUB e de decisor final |
| P09 Resposta operacional a risco, denúncia e incidente | Risk & Trust Authority | Incident Handler | UNASSIGNED; CEO apenas escalonamento D0 reservado |
| P10 Decidir aprovação/rejeição individual de oferta | CEO (D0, conforme D01 até delegação expressa) | Offer Reviewer emite recomendação | CEO é o único A lógico da decisão reservada; não delegada |
| P11 Executar publicação técnica após aprovação válida | Marketplace Operator | PUB executa a ação técnica | OP é o único A lógico do processo de publicação; PUB é R; decisão de aprovação não é repetida aqui |
| P12 Determinar/aplicar pausa ou suspensão preventiva sob regra autorizada | Risk & Trust Authority | IH/OP ou sistema autorizado executa bloqueio preventivo | UNASSIGNED; sistema não decide mérito nem remove bloqueio |
| P13 Validar legitimidade e registrar pedido de retirada do Seller | Seller | SUB autorizado transmite pedido | Seller A do pedido; SUB R; pedido não executa retirada |
| P14 Decidir retirada administrativa discricionária/rejeição administrativa/arquivamento D2 | Administrative Decision Authority | OP executa transição após decisão | UNASSIGNED; CEO não é A alternativo/fallback D2; assunto D0 reservado sai do fluxo e segue P01/P10 conforme natureza |
| P15 Decidir liberação de bloqueio após revalidação | Block Release Authority, distinta do decisor original e do solicitante | Reviewer/Risk revalida; OP executa transição autorizada | UNASSIGNED / HOLD; sem liberação automática |
| P16 Aprovar concessão/alteração/recertificação de acesso | Access Approver | Access Administrator executa tecnicamente | AA e AX distintos; ambos UNASSIGNED; solicitante não aprova o próprio acesso |
| P17 Realizar auditoria/readback independente de evidências e trilhas | Auditor independente | Read-only Reviewer | UNASSIGNED; CEO mantém supervisão, não substitui auditor |
| P18 Aprovar plano e accountability de campanhas/aquisição | Marketplace Business Owner | Prestador de marketing somente se futuramente contratado | UNASSIGNED; HUMANOVA não nomeada nem contratada |
| P19 Responder por preço, disponibilidade e verdade da transação externa sob controle do Seller | Seller | SUB transmite; OP encaminha sem validar mérito comercial | Seller A; identidade UNASSIGNED; Marketplace não assume transação externa |
| P20 Decidir recurso/contestação independente da decisão original | Appeal Authority | Appeal Reviewer independente | UNASSIGNED; distintos do decisor original, Seller/SUB, revisor inicial e auditor do mesmo caso |
| P21 Autorizar piloto, lançamento, produção, integração ou mudança material de gate | CEO (D0) | PO/RISK/BO/Legal apresentam evidências | CEO reservado; HOLD até autorização expressa e gates satisfeitos |
### 26.6 Resolução específica de P11 e P14
- **P11:** removida a alternativa `OP/função publicadora` como dois possíveis A. Marketplace Operator é o único A lógico pelo processo de publicação e pela integridade do workflow; função técnica publicadora (PUB) é R. P10 contém a decisão de aprovação; P11 apenas executa a publicação após decisão válida, estado elegível, ausência de bloqueio e autorização rastreável. OP/PUB permanecem UNASSIGNED.
- **P14:** removida a expressão ambígua `autoridade formalmente designada; CEO quando D0`. Administrative Decision Authority (ADA) é o único A lógico para decisão administrativa discricionária D2 de retirada/arquivamento; OP é R de execução. CEO não é A alternativo nem fallback por ausência de designação. Se o caso exigir decisão reservada D0, ele deixa o fluxo D2 e é encaminhado à decisão reservada aplicável, sem criar segundo A na mesma linha. ADA/OP permanecem UNASSIGNED e P14 permanece HOLD.
### 26.7 Seller versus Offer Submitter
- Seller é titular da oferta e A lógico pela veracidade, completude, atualização, preço, disponibilidade, autorização comercial e transação externa sob seu controle (P04/P05/P19).
- SUB é um papel de execução R: prepara, transmite e acompanha submissões/correções apenas dentro de mandato verificável. SUB pode ser a mesma pessoa que Seller quando o Seller é pessoa física ou representante legalmente autorizado, mas a equivalência deve ser demonstrada e registrada; não se presume.
- Se SUB for terceiro, a autorização deve ser verificável e limitada por escopo/validade. A transmissão por SUB não transfere a responsabilidade do Seller. SUB não pode revisar, aprovar, publicar, decidir recurso ou liberar bloqueio da própria oferta.
### 26.8 Limites de Business Owner, acesso e recurso
- BO é A lógico de prontidão empresarial (P06), accountability do processo de revisão/recomendação (P08) e campanhas/aquisição (P18). BO não é Reviewer, Risk Authority, autoridade de aprovação individual, Operator, publicador, administrador de acesso, auditor ou autoridade de recurso.
- Offer Reviewer executa a revisão (R em P08/P10), deve ser independente do Seller/SUB e declarar conflito. BO não pode substituir a revisão independente nem aprovar a própria recomendação.
- AA aprova acesso; AX implementa tecnicamente; solicitante não aprova a própria solicitação; AX não concede privilégios por iniciativa própria. Recertificação e revogação requerem AA. AA/AX permanecem UNASSIGNED.
- AP decide recurso; AR examina o recurso. Ambos devem ser distintos do decisor original e do revisor original; o auditor independente preserva papel separado. Não há recurso decidido pelo próprio Seller/SUB nem por quem tomou a decisão contestada. AP/AR permanecem UNASSIGNED.
### 26.9 Dependência das transições AC-02 e segregação
A proposta respeita o requisito de AC-04 §34.6: DRAFT, SUBMITTED, IN_REVIEW, CHANGES_REQUESTED, APPROVED, PUBLISHED, PAUSED, SUSPENDED, REJECTED, WITHDRAWAL_REQUESTED, ARCHIVED, EXPIRED e CANCELED necessitam ator autorizado, pré-condições, evidência, segregação, recurso quando aplicável e trilha auditável antes de implementação. Até nomeação e aprovação, ações discricionárias permanecem não delegadas. Bloqueios preventivos não liberam nem republicam automaticamente.
Os papéis lógicos A propostos por transição são: Seller/SUB para preparação e pedido; Operator para fila e execução técnica de publicação; Offer Reviewer para revisão/recomendação; CEO para decisão reservada APPROVED/REJECTED e gates D0; Risk & Trust Authority para pausa/suspensão operacional; Administrative Decision Authority para retirada/arquivamento D2; Block Release Authority para liberação após revalidação; Appeal Authority para recurso. Estados automáticos EXPIRED/alertas podem ser detectados pelo sistema sob regra futura aprovada, mas não conferem autoridade discricionária.
### 26.10 Controle de mudanças v0.2 → v0.3 e classificação
- P11: A único fixado em Marketplace Operator; PUB passa a R técnico. **DERIVED / PROPOSED**.
- P14: A único fixado em Administrative Decision Authority D2; CEO D0 removido como alternativa/fallback. **DERIVED / PROPOSED**.
- P04/P05/P19: Seller A e Offer Submitter R separados; mandato verificável necessário. **DERIVED / PROPOSED**, preservando a responsabilidade material do Seller na fonte.
- P16: Access Approver A e Access Administrator R segregados. **DERIVED / PROPOSED**.
- P20: Appeal Authority A e Appeal Reviewer R, independentes do decisor original. **DERIVED / PROPOSED**; AC-09 §35.10 continua não aprovado.
- P06/P08/P18: Business Owner limitado a prontidão, accountability de revisão/recomendação e campanhas; Reviewer independente executa revisão; BO não aprova nem publica. **PROPOSED**, alinhado à distinção de papéis de AC-04 §§34.2–34.5.
- Todas as linhas conservam um único A lógico. Isso não significa A efetivo atribuído; todos os papéis operacionais continuam UNASSIGNED.
### 26.11 Estado, dependências e gates
- AC-04 v0.3: PROPOSAL / NOT APPROVED; preparada para revisão independente, não baseline normativa.
- AC-09 v0.1: PROPOSAL / NOT APPROVED; preservada sem alteração. AC-09 continua dependência para nomeação, delegação, classes de decisão, incidentes, recurso, auditoria, acesso, recertificação e controles.
- A cobertura célula a célula aqui transcreve os 10 registros da seção 18 e 9 registros de AC-04 §34.4, com tratamento proposto por papel. A validação independente ainda precisa confirmar fidelidade, classificação e suficiência do crosswalk.
- Nenhuma pessoa/função operacional foi nomeada: Platform Owner nominal, BO, OP, PUB, SUB, Reviewer, Risk/Trust, IH, ADA, BRA, AA, AX, AUD, AP e AR permanecem UNASSIGNED.
- Nenhuma permissão foi concedida; nenhuma delegação foi emitida; nenhuma decisão de risco foi aceita.
- PA-01 permanece OPEN. PA-06 permanece BLOCKED até revisão independente elegível, validação da matriz por transição/célula, decisão expressa do CEO e resolução das dependências.
- T01–T40 e G01–G15 permanecem NOT_RUN. QA técnico, admissão de sellers, publicação, piloto, integração, operação e produção permanecem HOLD / NÃO AUTORIZADOS.
- Sem contratação externa, despesa, implementação, deployment, integração, ativação operacional ou Neon. Histórico preservado; nenhuma seção anterior sobrescrita.
**Conclusão:** AC-04 v0.3 corrige documentalmente as ambiguidades P11/P14, separa Seller de Offer Submitter, define fronteiras funcionais de BO, acesso e recurso e registra as células RACI originais com seu tratamento proposto. O documento permanece proposta não aprovada e não substitui a revisão independente nem a decisão do CEO.
### 26.12 Correções interpretativas append-only à proposta v0.3
Esta subseção esclarece duas fronteiras detectadas no readback da seção 26. A interpretação abaixo prevalece sobre formulações resumidas incompatíveis dentro da própria proposta, sem apagar o texto histórico.
- **HUMANOVA — célula R* em “Revisar conteúdo e disclosures” (seção 18):** a célula original não é convertida exclusivamente em R de campanhas. O tratamento correto é: R potencial de apoio à revisão de conteúdo/disclosures somente se houver escopo contratual futuro, competência, segregação, declaração de conflito e independência em relação ao Seller/SUB e à oferta avaliada. HUMANOVA não é nomeada nem contratada; sem contrato e controles, nenhum R é efetivo. A função Offer Reviewer mantém a responsabilidade de executar revisão independente e não pode ser substituída por prestador que tenha produzido ou comercializado o conteúdo avaliado.
- **P14 — limite do processo:** P14 cobre exclusivamente decisão administrativa discricionária D2 de retirada administrativa/arquivamento. Rejeição final de oferta pertence exclusivamente à decisão de aprovação/rejeição P10 (CEO D0 enquanto não houver delegação expressa), não a P14. O termo “rejeição administrativa” deve ser desconsiderado na descrição anterior de P14; não cria novo A nem novo fluxo.
- **P11 — limite do processo:** Marketplace Operator é o único A lógico pelo processo operacional de publicação; função publicadora técnica é R. O A lógico não é autorização atual: ambos os papéis continuam UNASSIGNED e a execução depende de decisão P10, pré-condições AC-02 e autorização rastreável.
- **Classificação:** estas clarificações são DERIVED / PROPOSED, não ratificadas. Não alteram AC-09, não atribuem papel, não concedem acesso e não fecham PA-01/PA-06.
## 27. AIO-MKT-IR-HANDOFF-AC04-v0.3 — Validação documental e atualização do pacote de revisão independente
**Registro:** AIO-MKT-IR-HANDOFF-AC04-v0.3-REV1 | **Base lida:** Blueprint AIO-MKT-BLUE-001 rev19; AC-02 v0.2 ratificada em 05/11/2026; AC-04 v0.3 proposta nas seções 26.1–26.12; AC-09 v0.1 §35.16; DEC-CEO D01–D06 rev1; TRACE-QA rev16 §§23, 25 e 26 | **Natureza:** validação documental pelo preparador; não é revisão independente.
### 27.1 Escopo e conclusão executiva
Foram confrontadas as duas matrizes RACI originais (seção 18 e AC-04 §34.4), os 21 processos propostos P01–P21, as transições de AC-02 v0.2 §31.3, as regras de autoridade D01/D02 e os conflitos C-01–C-08. A revisão encontrou cobertura nominal integral das células de origem, mas duas incompatibilidades materiais na proposta anterior: P11 contrariava D01 quanto à reserva de publicação ao CEO; P14 misturava arquivamento ordinário após retirada validada com decisão administrativa discricionária, que D01 mantém UNASSIGNED.
**Resultado:** 114/114 posições de célula RACI original estão representadas nas duas matrizes de crosswalk (10 linhas × 6 papéis + 9 linhas × 6 papéis). A cobertura de transcrição é completa no documento; a equivalência semântica e a autoridade por transição ainda são parcialmente validadas. A estrutura de 21 linhas possui um campo A lógico por processo; P11 e P14 exigem as correções normativas descritas nesta seção. Não existe A operacional designado para nenhum papel de Marketplace.
### 27.2 Validação das células RACI originais
| Fonte | Linhas | Papéis por linha | Células representadas | Resultado |
| --- | --- | --- | --- | --- |
| Blueprint §18 | 10 | 6 | 60 | 60/60 representadas; HUMANOVA R* e AIO-ARCH/MKT-OPS/TRUST em segurança exigem controles e independência |
| AC-04 §34.4 | 9 | 6 | 54 | 54/54 representadas; autoridade D01 prevalece sobre A*/R* conceituais conflitantes |
| **Total** | **19** | **6 por linha** | **114** | **114/114 slots transcritos e tratados; sem certificação independente** |
**Ressalvas semânticas:** (a) CEO A/R na governança não transforma CEO em executor operacional D2; (b) AIO-ARCH R* em segurança é apoio técnico de plataforma, não autoridade de risco, auditor ou autoridade jurídica; (c) MKT-OPS A/R* em catálogo/publicação é proposta subordinada à reserva D01 de publicação ao CEO; (d) HUMANOVA R* é apenas potencial e condicional, nunca nomeação/contrato; (e) TRUST C na seção 18 e Reviewer/Risk R* em §34.4 não são intercambiáveis sem decomposição funcional; (f) Seller A/R não transfere accountability a Submitter/representante; (g) CEO A** em risco/approval/withdrawal não cria delegação operacional nem A alternativo D2.
### 27.3 Teste dos 21 processos atômicos e correção de autoridade
O teste verifica um A lógico por linha, escopo atômico, conformidade com D01/D02 e situação de designação. As disposições abaixo corrigem a proposta da seção 26 sem apagar seu histórico.
| Processo | A lógico único após correção | Teste / ressalva | A efetivo operacional |
| --- | --- | --- | --- |
| P01 — modelo, escopo, orçamento e gates estratégicos | CEO D0 | PASS estrutural; separar governança de execução | CEO reservado; sem delegação D2 |
| P02 — governança da plataforma compartilhada | Platform Owner | PASS estrutural; AIO-ARCH R* não é nomeação | UNASSIGNED |
| P03 — política comercial | CEO D0 | PASS estrutural; BO apenas prepara/recomenda | CEO reservado; sem delegação |
| P04 — preparação/submissão da oferta | Seller | PASS; Seller A e SUB R sob mandato verificável | Seller/Submitter não admitidos; UNASSIGNED |
| P05 — verdade, completude, preço e disponibilidade | Seller | PASS; responsabilidade não se transfere ao Submitter | Seller não admitido; UNASSIGNED |
| P06 — prontidão empresarial | Marketplace Business Owner | PASS; não inclui revisão independente ou aprovação | UNASSIGNED |
| P07 — fila, metadados e catálogo | Marketplace Operator | PASS; não inclui decisão de mérito/publicação | UNASSIGNED |
| P08 — accountability do processo de revisão/recomendação | Marketplace Business Owner | PASS; Reviewer independente R; BO não autorrevisa | UNASSIGNED |
| P09 — resposta operacional a risco/incidente | Risk & Trust Authority | PASS estrutural; autoridade operacional não definida | UNASSIGNED / HOLD |
| P10 — aprovação/rejeição individual | CEO D0 | PASS; coerente com D01 enquanto não houver delegação | CEO reservado; não delegada |
| P11 — autorização de publicação | CEO D0 até delegação expressa | **CORREÇÃO OBRIGATÓRIA:** CEO é único A lógico/autoridade reservada; PUB é R técnico sob autorização rastreável; OP coordena workflow, não é A de publicação. A lógico OP da seção 26.5/26.6 fica superado. | CEO mantém reserva; PUB/OP UNASSIGNED; publicação não autorizada |
| P12 — pausa/suspensão preventiva sob regra autorizada | Risk & Trust Authority | PASS estrutural; bloqueio somente sob regra D03 autorizada | UNASSIGNED / HOLD; automação não ativada |
| P13 — pedido de retirada do Seller | Seller | PASS; pedido não equivale a arquivamento | Seller não admitido; UNASSIGNED |
| P14 — execução de ARCHIVED após retirada válida | Marketplace Operator | **CORREÇÃO DE ESCOPO:** OP é A lógico apenas para executar transição determinística após pedido validado. Decisão discricionária, pedido contestado/insuficiente e exceções ficam fora de P14 e permanecem UNASSIGNED/HOLD por D01. A redação anterior que atribuía ADA como A de decisão discricionária fica superada. | OP UNASSIGNED; nenhuma ação discricionária delegada |
| P15 — liberação de bloqueio após revalidação | Block Release Authority | PASS; distinta do solicitante e do decisor original | UNASSIGNED / HOLD |
| P16 — aprovação de acesso/recertificação | Access Approver | PASS; Access Administrator R; solicitante não aprova a si próprio | AA/AX UNASSIGNED |
| P17 — auditoria/readback independente | Auditor independente | PASS; supervisão CEO não substitui auditoria | UNASSIGNED / HOLD |
| P18 — plano e accountability de campanhas | Marketplace Business Owner | PASS; HUMANOVA apenas potencial prestador condicionado | BO UNASSIGNED; HUMANOVA não contratada |
| P19 — verdade da transação externa | Seller | PASS; Marketplace/Operator não assume verdade comercial | Seller não admitido; UNASSIGNED |
| P20 — decisão de recurso | Appeal Authority | PASS; distinta do decisor/revisor originais | UNASSIGNED / HOLD |
| P21 — piloto, lançamento, produção, integração e mudança material de gate | CEO D0 | PASS; decisão reservada sujeita a evidências e autorização expressa | CEO reservado; nenhum gate operacional concedido |
**Resultado do teste:** 21/21 linhas possuem exatamente um A lógico após as correções propostas; isso é teste estrutural/documental, não designação de A efetivo. P11 e P14 não podem ser considerados corrigidos no documento AC-04 até incorporação em versão documental proposta subsequente e readback.
### 27.4 Mapeamento de autoridade por transição AC-02 v0.2
A matriz cobre as 34 transições/casos descritos em §31.3, incluindo reabertura apenas por novo registro. `A lógico` indica proposta de autoridade; `A efetivo` permanece UNASSIGNED para todos os papéis operacionais. Quando a autoridade não decorre inequivocamente de D01/D02/AC-02, a transição permanece HOLD.
| # | Transição AC-02 | A lógico / ator autorizado proposto | R / execução e evidência | Estado de autoridade |
| --- | --- | --- | --- | --- |
| 1 | DRAFT → SUBMITTED | Seller; SUB somente com mandato verificado | SUB transmite pacote; OP registra versão/recibo | Seller/SUB não designados; HOLD para admissão |
| 2 | DRAFT → CANCELED | Seller pode solicitar; autoridade para validar/registrar transição não definida | OP registra motivo, ator e versão após validação | HOLD; não presumir auto-cancelamento discricionário |
| 3 | SUBMITTED → IN_REVIEW | Marketplace Operator para iniciar/encaminhar fila | Reviewer recebe pacote e registra início | OP/Reviewer UNASSIGNED; HOLD |
| 4 | SUBMITTED → CHANGES_REQUESTED | Marketplace Business Owner responde pelo processo P08 | Reviewer identifica lacuna e evidencia correção requerida | BO/Reviewer UNASSIGNED; HOLD |
| 5 | SUBMITTED → SUSPENDED | Risk & Trust Authority P09/P12, sob gatilho D03 autorizado | IH registra evidência; sistema pode apenas aplicar bloqueio preventivo autorizado | RISK/IH UNASSIGNED; sem ativação; HOLD |
| 6 | SUBMITTED → CANCELED | Seller pode solicitar; autoridade de validação/transição não definida | OP preserva motivo, evidência e histórico | HOLD; ação administrativa não delegada |
| 7 | IN_REVIEW → CHANGES_REQUESTED | Marketplace Business Owner P08 pela accountability do processo | Reviewer executa análise e recomenda alterações | BO/Reviewer UNASSIGNED; HOLD |
| 8 | IN_REVIEW → APPROVED | CEO D0 P10, conforme D01 | Reviewer fornece recomendação e checklist/evidência; decisão CEO rastreável | Reserva CEO; não delegada |
| 9 | IN_REVIEW → REJECTED | CEO D0 P10, decisão humana fundamentada | Reviewer fornece achados; registrar fundamento e evidência | Reserva CEO; não delegada |
| 10 | IN_REVIEW → SUSPENDED | Risk & Trust Authority P09/P12, sob gatilho D03 | IH registra incidente; bloqueio preventivo sem decisão de mérito | RISK/IH UNASSIGNED; HOLD |
| 11 | IN_REVIEW → CANCELED | Seller pode solicitar abandono; autoridade de validação/transição não definida | OP preserva histórico e vínculo de versão | HOLD; ação administrativa não delegada |
| 12 | CHANGES_REQUESTED → SUBMITTED | Seller P04/P05; SUB R com mandato verificado | SUB envia nova versão vinculada; Reviewer recebe novo ciclo | Seller/SUB UNASSIGNED; HOLD |
| 13 | CHANGES_REQUESTED → CANCELED | Seller pode solicitar abandono; autoridade de validação/transição não definida | OP registra motivo, ator e versão | HOLD |
| 14 | APPROVED → PUBLISHED | CEO D0 P11 até delegação expressa; publicação permanece reservada ao CEO por D01 | PUB R técnico somente após autorização CEO rastreável; OP coordena workflow; validar seller, destino, disclosure, validade e ausência de bloqueios | Reserva CEO; PUB/OP UNASSIGNED; publicação não autorizada |
| 15 | APPROVED → SUSPENDED | Risk & Trust Authority P12, sob gatilho D03 | IH/sistema registra e aplica bloqueio preventivo autorizado | RISK/IH UNASSIGNED; HOLD |
| 16 | APPROVED → WITHDRAWAL_REQUESTED | Seller P13 ou representante/SUB com mandato verificado | OP bloqueia encaminhamento após validação conforme regra AC-02; preservar evidência | Seller/OP UNASSIGNED; HOLD |
| 17 | APPROVED → EXPIRED | Marketplace Operator como A lógico da execução de expiração no workflow P07; regra temporal AC-02 | Sistema/relógio detecta valid_until; OP registra evento e ocultação/bloqueio | OP UNASSIGNED; relógio/automação não implementados; HOLD |
| 18 | PUBLISHED → PAUSED | Autoridade para pausa discricionária não definida; D01 mantém ações administrativas discricionárias UNASSIGNED | OP pode executar somente após autorização válida; registrar motivo e escopo | UNASSIGNED / HOLD; se gatilho D03 exigir bloqueio, avaliar SUSPENDED em vez de PAUSED |
| 19 | PUBLISHED → SUSPENDED | Risk & Trust Authority P12 sob gatilho D03 | IH/sistema aplica bloqueio preventivo autorizado; preserva precedência | RISK/IH UNASSIGNED; HOLD |
| 20 | PUBLISHED → WITHDRAWAL_REQUESTED | Seller P13 ou representante/SUB com mandato verificado | OP bloqueia encaminhamento após validação; registrar solicitante/autoridade | Seller/OP UNASSIGNED; HOLD |
| 21 | PUBLISHED → EXPIRED | Marketplace Operator A lógico de execução de expiração P07; regra temporal AC-02 | Sistema detecta valid_until; OP registra expiração e bloqueia encaminhamento | OP UNASSIGNED; automação não implementada; HOLD |
| 22 | PAUSED → IN_REVIEW | Block Release Authority P15, distinta do solicitante e do decisor original | Risk/Reviewer revalida evidência; OP executa retorno à revisão | BRA/RISK/Reviewer/OP UNASSIGNED; HOLD |
| 23 | PAUSED → SUSPENDED | Risk & Trust Authority P12 sob risco/bloqueio mais restritivo D03 | IH/sistema registra motivo e precedência; não libera bloqueio | RISK/IH UNASSIGNED; HOLD |
| 24 | PAUSED → ARCHIVED | Seller inicia pedido válido P13; OP executa arquivamento determinístico P14 | Verificar autoridade do Seller, pedido, ausência de bloqueio incompatível e preservar histórico | Seller/OP UNASSIGNED; HOLD até designação/controle |
| 25 | PAUSED → EXPIRED | Marketplace Operator A lógico de execução temporal P07 | Sistema detecta valid_until; OP registra expiração | OP UNASSIGNED; automação não implementada; HOLD |
| 26 | SUSPENDED → IN_REVIEW | Block Release Authority P15 após evidência de resolução | Risk/Reviewer revalida; OP executa retorno; bloqueios mais restritivos devem estar resolvidos | BRA/RISK/Reviewer/OP UNASSIGNED; HOLD |
| 27 | SUSPENDED → ARCHIVED | Seller inicia pedido válido P13; OP executa arquivamento determinístico P14 | Verificar titularidade/mandato e preservar histórico; nenhum bloqueio é removido por evento mais fraco | Seller/OP UNASSIGNED; HOLD |
| 28 | SUSPENDED → REJECTED | CEO D0 P10, decisão humana autorizada e fundamentada | Reviewer/Risk fornece evidência; registrar decisão e motivo | Reserva CEO; não delegada |
| 29 | REJECTED → novo DRAFT vinculado | Seller inicia novo registro P04; não é reabertura do registro rejeitado | SUB transmite se autorizado; manter vínculo e histórico | Seller/SUB UNASSIGNED; novo ciclo sujeito a gates |
| 30 | WITHDRAWAL_REQUESTED → ARCHIVED | Seller/representante com autoridade validada P13; OP A lógico de execução P14 | OP executa transição determinística; preservar pedido, validação, ator, evidência e estado anterior | Seller/OP UNASSIGNED; HOLD até designação/controle |
| 31 | WITHDRAWAL_REQUESTED → estado anterior (pedido inválido) | Autoridade para julgar pedido contestado/insuficiente permanece UNASSIGNED; não há retorno automático | Reviewer/Risk verifica evidência; manter bloqueio se houver risco/outro bloqueio | HOLD; decisão discricionária não delegada |
| 32 | EXPIRED → IN_REVIEW | Seller solicita revalidação; OP A lógico do encaminhamento de workflow P07 | Seller atualiza dados; Reviewer revalida seller, preço, disponibilidade, disclosure, URL, direitos e bloqueios | Seller/OP/Reviewer UNASSIGNED; HOLD |
| 33 | EXPIRED → ARCHIVED | Seller inicia retirada válida P13; OP executa arquivamento P14 | Validar autoridade e preservar histórico | Seller/OP UNASSIGNED; HOLD |
| 34 | ARCHIVED/CANCELED → novo DRAFT vinculado | Seller inicia novo ciclo P04; não existe reativação direta | SUB transmite se autorizado; vínculo com registro anterior | Seller/SUB UNASSIGNED; novo ciclo sujeito a gates |
**Regras transversais de transição:** (1) APPROVED e PUBLISHED não podem ocorrer sem decisão CEO rastreável enquanto não houver delegação expressa; (2) PUBLISHED não prevalece sobre SUSPENDED/EXPIRED/REJECTED/ARCHIVED/CANCELED; (3) bloqueio mais restritivo prevalece e não é removido por evento menos restritivo; (4) cessação de alerta não libera bloqueio; (5) liberação exige autoridade distinta e revalidação; (6) expiração usa valid_until e timezone verificáveis, falha de relógio opera fail-closed; (7) nenhum evento, timer ou automação cria autoridade discricionária; (8) ausência de ator, evidência ou autoridade = HOLD.
### 27.5 Revisão dos conflitos C-01–C-08
| Conflito | Resultado documental desta revisão | Estado residual / condição para fechamento |
| --- | --- | --- |
| C-01 — Seller/Submitter, prontidão, fila e Operator | Separação Seller A (oferta/verdade), SUB R (transmissão), BO A (prontidão), OP A (fila/catálogo) estruturada | PARCIAL; identidades/mandatos e revisão independente não designados; transições de submissão/cancelamento HOLD |
| C-02 — CEO D0 versus Risk/Trust D2 | CEO reservado a gates/decisões D0; RISK A lógico em resposta/pausa preventiva; IH R | PARCIAL/BLOCKED; Risk & Trust Authority e Incident Handler UNASSIGNED; escopo de privacidade/segurança requer matriz especializada |
| C-03 — aprovação versus publicação | P10 CEO A D0 para aprovação/rejeição; P11 corrigido para CEO A D0 de publicação até delegação; PUB R técnico | CORRIGIDO NO DESENHO; publicação permanece não autorizada e PUB/OP UNASSIGNED; requer correção formal da seção 26 em versão proposta subsequente |
| C-04 — pedido, arquivamento e ação administrativa | P13 Seller solicita; P14 OP executa somente arquivamento determinístico após pedido válido; discricionariedade/contestação continua UNASSIGNED | PARCIAL; P14 da seção 26 precisa correção formal; autoridade de exceções administrativas não definida; HOLD |
| C-05 — supervisão versus auditoria | P17 Auditor independente A lógico; CEO mantém supervisão; AUD distinto de preparador/decisor | BLOCKED; auditor UNASSIGNED, sem declaração de independência, competência ou parecer |
| C-06 — segurança, privacidade, incidentes, acesso e auditoria | PO técnico, RISK operacional, AA aprovação, AX administração, AUD auditoria separados no desenho | OPEN/BLOCKED; matriz granular de dados/segurança/privacidade e parecer jurídico/técnico não emitidos; funções UNASSIGNED |
| C-07 — BO, Operator, prestador e Seller | BO campanhas P18; HUMANOVA potencial prestador condicionado; Seller A de transação externa P19; OP sem mérito comercial | PARCIAL; BO/OP UNASSIGNED; HUMANOVA não contratada; jurisdição/contratos e limites de atividade pendentes |
| C-08 — um A por processo e segregação | 21/21 linhas possuem um único A lógico após correções propostas; RACI original transcrita em 114/114 posições | PARCIAL/BLOCKED; A efetivo operacional não atribuído; independência, exceções e conflitos exigem revisor distinto do preparador e decisão CEO |
### 27.6 Handoff atualizado para revisor independente
**Escopo solicitado:** revisão documental independente da AC-04 v0.3 proposta e das correções P11/P14 registradas neste handoff; confirmar 114 posições RACI, 21 processos, 34 transições AC-02, D01/D02, C-01–C-08, segregação, proveniência, classificação APPROVED/PROPOSAL/DERIVED e preservação dos gates.
**Pacote de entrada atualizado:** (1) Blueprint rev19 §18 e §§34.2–34.10; (2) AC-02 v0.2 §§31.2–31.8 e ratificação CEO §33; (3) AC-04 v0.3 proposta TRACE-QA §26.1–26.12 e este resultado §27; (4) AC-09 v0.1 §§35.1–35.16, sempre PROPOSAL; (5) DEC-CEO D01–D06 rev1; (6) TRACE-QA §§18–27, incluindo histórico de PA-01/PA-06 e crosswalk anterior.
**Tarefas do revisor:** conferir fidelidade célula a célula contra as duas fontes; conferir cada A/R/C/I e a razão de mudança; testar unicidade do A por processo; validar as 34 transições e ator/pré-condições/evidência/segregação/recurso/log; confirmar que D01 prevalece sobre RACI conceitual em P11; verificar a fronteira entre arquivamento determinístico e decisão discricionária em P14; testar C-01–C-08; confirmar que nenhuma proposta foi tratada como norma aprovada; registrar achados com documento/versão/seção/linha, evidência, impacto, recomendação e reteste.
**Critérios de independência mantidos:** revisor distinto do preparador; competência demonstrável; declaração de independência e conflito; não participação na elaboração; escopo e acesso somente leitura; aceite formal; evidência e parecer datados. Revisão feita pelo preparador é autoavaliação, não revisão independente.
**Aceite/atribuição:** reviewer_id=UNASSIGNED; nome=UNASSIGNED; competência=PENDING; declaração de independência=PENDING; conflito=PENDING; aceite do escopo=PENDING; data=PENDING; parecer=NOT_STARTED. Não há revisor elegível identificado ou designado neste registro; nenhuma revisão foi enviada ou realizada.
### 27.7 Estado, dependências e preservação
- AC-04 v0.3 permanece PROPOSAL / NOT APPROVED. As correções P11/P14 deste handoff são disposições propostas para incorporação em versão documental futura; não reescrevem a seção 26 nem aprovam AC-04.
- AC-09 v0.1 permanece PROPOSAL / NOT APPROVED, sem alteração. Não é política efetiva, não nomeia responsáveis, não delega poderes e não autoriza operação (Blueprint §35.16).
- AC-02 v0.2 permanece APROVADA PELO CEO somente como baseline documental de estados/transições/invariantes; sua ratificação não resolve AC-04/AC-09 nem autoriza implementação ou operação (Blueprint §33).
- Todos os papéis operacionais permanecem UNASSIGNED: Platform Owner nominal, BO, OP, PUB, Seller/Submitter, Reviewer, Risk/Trust, IH, autoridade administrativa de exceção, BRA, AA, AX, AUD, AP e AR. Nenhuma permissão/delegação foi emitida.
- PA-01 permanece OPEN. PA-06 permanece BLOCKED. Nenhum achado foi encerrado por esta autoavaliação; revisão independente e decisão expressa do CEO continuam necessárias.
- T01–T40 e G01–G15 permanecem NOT_RUN. QA, admissão de sellers, publicação, piloto, integração, tracking, operação e produção permanecem HOLD / NÃO AUTORIZADOS.
- Sem contratação externa, despesa, serviço pago, implementação, configuração, deployment, merge, integração, ativação operacional ou Neon. Nenhum risco foi aceito. Histórico preservado; seção nova append-only.
**Conclusão:** o pacote de revisão independente foi atualizado documentalmente e a validação preparatória identificou correções necessárias em P11 e P14. Cobertura das células originais: 114/114 representadas; processos: 21/21 com um A lógico após correções propostas; transições AC-02: 34 mapeadas com HOLD explícito onde a autoridade não está definida. A tarefa não constitui parecer independente, aprovação da AC-04, atribuição de papéis ou autorização operacional.

# 28. AIO-MKT-AC04-v0.3.1 — Proposta corrigida, matriz de autoridade por transição e reconciliação final
**Classificação:** PROPOSTA DOCUMENTAL / NÃO APROVADA. **Base:** AC-04 v0.3 §§26.1–26.12; handoff independente §27; Blueprint rev.19; AC-02 v0.2; DEC-CEO D01–D06 rev.1. **Método:** append-only; esta seção não substitui nem reescreve versões anteriores.
## 28.1 Objetivo, escopo e regra de precedência
Esta versão v0.3.1 consolida correções interpretativas identificadas na validação do handoff §27. Corrige a proposta de autoridade para P11 e P14, explicita a matriz das 34 transições/casos AC-02 e preserva os 114 slots RACI originais e os 21 processos atômicos como escopo de rastreabilidade.
A DEC-CEO D01 prevalece sobre qualquer atribuição operacional conflitante: aprovação e publicação permanecem reservadas ao CEO até delegação expressa; autoridade de liberação de bloqueio deve ser distinta; ações administrativas discricionárias permanecem sem titular; incerteza, ausência de evidência ou autoridade não verificável implica HOLD.
A DEC-CEO D02 exige exatamente um A lógico por processo, sem confundir accountability de governança do CEO com accountability operacional. A existência de A lógico na matriz não designa pessoa, equipe, operador ou permissão.
## 28.2 Correção vinculante dentro desta proposta — P11 publicação
**Disposição corrigida:** P11 — CEO (D0) é o único A lógico/reservado para a decisão de publicação enquanto não houver delegação expressa, específica, documentada e válida. PUB pode exercer R técnico somente após autorização rastreável do CEO e dentro do escopo autorizado. Marketplace Operator coordena o fluxo e não é A da decisão de publicar.
**Controle:** nenhuma aprovação implícita, aprovação técnica, passagem de estado, automação ou silêncio substitui autorização do CEO. Identidades CEO/PUB operacionais, permissões e eventual delegação permanecem não configuradas neste documento. Publicação continua NÃO AUTORIZADA.
## 28.3 Correção vinculante dentro desta proposta — P14 retirada e arquivamento
**Disposição corrigida:** P14 — Marketplace Operator é A lógico apenas para a transição determinística para ARCHIVED quando houver solicitação válida e verificável de retirada do Seller, cumprimento das pré-condições AC-02 e registro de evidências. A execução técnica pode ser R de função designada somente após designação e autorização próprias.
Decisões administrativas discricionárias, exceções, disputas, solicitações insuficientes ou inválidas, conflito de titularidade e qualquer caso que exija julgamento permanecem UNASSIGNED / HOLD. O papel lógico limitado de Operator em arquivamento determinístico não constitui nomeação de operador, concessão de acesso ou autorização para operar.
## 28.4 Matriz consolidada de autoridade — 34 transições/casos AC-02
A tabela registra a regra documental proposta. “HOLD” significa que a transição não pode ser executada até que autoridade, evidência, pré-condições e segregação estejam verificadas. Seller/Submitter pode preparar, corrigir ou solicitar retirada nos limites documentados; isso não lhe confere autoridade de revisão, aprovação ou publicação.
| # | Transição/caso | Autoridade/regra proposta | Disposição |
| --- | --- | --- | --- |
| 01 | DRAFT → SUBMITTED | Seller/Submitter solicita submissão; identidade e evidência verificáveis | HOLD até designação e controles |
| 02 | DRAFT → CANCELED | Seller/Submitter pode solicitar cancelamento do próprio rascunho | HOLD até autoridade/identidade verificadas |
| 03 | SUBMITTED → IN_REVIEW | Entrada em fila por função de intake designada | HOLD; função não designada |
| 04 | SUBMITTED → CHANGES_REQUESTED | Revisor designado, dentro do mandato | HOLD; revisor não designado |
| 05 | SUBMITTED → SUSPENDED | Autoridade de bloqueio conforme D03 e evidência | HOLD; autoridades não designadas |
| 06 | SUBMITTED → CANCELED | Cancelamento conforme regra de titularidade e estado | HOLD até verificação |
| 07 | IN_REVIEW → CHANGES_REQUESTED | Revisor designado; motivo e evidência registrados | HOLD; revisor não designado |
| 08 | IN_REVIEW → APPROVED | CEO reservado conforme D01; sem delegação vigente | HOLD; não aprovado operacionalmente |
| 09 | IN_REVIEW → REJECTED | CEO reservado conforme D01; motivo rastreável | HOLD; não aprovado operacionalmente |
| 10 | IN_REVIEW → SUSPENDED | Autoridade de bloqueio aplicável, conforme D03 | HOLD; autoridade não designada |
| 11 | IN_REVIEW → CANCELED | Regra de cancelamento e titularidade verificadas | HOLD até verificação |
| 12 | CHANGES_REQUESTED → SUBMITTED | Seller/Submitter reenvia correções | HOLD até identidade/evidência verificadas |
| 13 | CHANGES_REQUESTED → CANCELED | Seller/Submitter solicita cancelamento nos limites aplicáveis | HOLD até verificação |
| 14 | APPROVED → PUBLISHED | CEO é A reservado; PUB apenas R técnico após autorização rastreável | NÃO AUTORIZADO / HOLD |
| 15 | APPROVED → SUSPENDED | Autoridade de bloqueio conforme D03 | HOLD; autoridade não designada |
| 16 | APPROVED → WITHDRAWAL_REQUESTED | Seller solicita retirada; verificar titularidade e evidência | HOLD até verificação |
| 17 | APPROVED → EXPIRED | Regra determinística de expiração, com evidência temporal | HOLD até controle/validação |
| 18 | PUBLISHED → PAUSED | Autoridade competente de pausa/bloqueio conforme D03 | HOLD; autoridade não designada |
| 19 | PUBLISHED → SUSPENDED | Autoridade de bloqueio conforme precedência D03 | HOLD; autoridade não designada |
| 20 | PUBLISHED → WITHDRAWAL_REQUESTED | Seller solicita retirada; verificar identidade e titularidade | HOLD até verificação |
| 21 | PUBLISHED → EXPIRED | Regra determinística de expiração, com registro | HOLD até controle/validação |
| 22 | PAUSED → IN_REVIEW | Reentrada em revisão por função designada; não libera bloqueio | HOLD; revisão e BRA não designados |
| 23 | PAUSED → SUSPENDED | Aplicar bloqueio de maior precedência quando cabível | HOLD; autoridade não designada |
| 24 | PAUSED → ARCHIVED | Somente retirada válida e fluxo determinístico de arquivamento | HOLD; pré-condições não verificadas |
| 25 | PAUSED → EXPIRED | Expiração determinística não remove bloqueios superiores | HOLD até controle/validação |
| 26 | SUSPENDED → IN_REVIEW | Revalidação humana; não equivale a liberar suspensão | HOLD; autoridade de revisão/BRA não designada |
| 27 | SUSPENDED → ARCHIVED | Somente retirada válida e condições AC-02 verificadas | HOLD; pré-condições não verificadas |
| 28 | SUSPENDED → REJECTED | Decisão reservada ao CEO conforme D01 | HOLD; decisão não emitida |
| 29 | REJECTED → novo DRAFT vinculado | Seller/Submitter inicia novo registro vinculado; sem reabrir o anterior | HOLD até identidade e vínculo verificados |
| 30 | WITHDRAWAL_REQUESTED → ARCHIVED | Operator A lógico apenas para arquivamento determinístico após retirada válida e verificada | HOLD; Operator não designado |
| 31 | WITHDRAWAL_REQUESTED → estado anterior se pedido inválido | Reversão somente após validação formal; decisão discricionária sem titular | HOLD; não presumir restauração automática |
| 32 | EXPIRED → IN_REVIEW | Revalidação humana e critérios de elegibilidade; não reativa automaticamente | HOLD; autoridade não designada |
| 33 | EXPIRED → ARCHIVED | Arquivamento determinístico conforme política e evidência | HOLD até autoridade/pré-condições verificadas |
| 34 | ARCHIVED/CANCELED → novo DRAFT vinculado | Novo registro, vínculo e histórico preservados; não reativa o anterior | HOLD até verificação |
**Regra transversal:** a tabela não concede autorização para qualquer transição. D03 mantém precedência de bloqueios, idempotência de duplicatas, preservação do estado mais restritivo em concorrência e proibição de reativação automática. Cessação de alerta não libera bloqueio. Liberação exige autoridade distinta (BRA), decisão humana, revalidação e evidência; BRA permanece UNASSIGNED.
## 28.5 Reconciliação das 114 células RACI originais
O escopo de origem permanece integral: Blueprint §18 = 10 linhas × 6 papéis = 60 posições; AC-04 §34.4 = 9 linhas × 6 papéis = 54 posições; total = 114 slots. O crosswalk e a representação das 114 posições estão registrados em §§26.2–26.4 e a validação de cobertura em §27.2.
A cobertura estrutural 114/114 não equivale a validação semântica independente. As interpretações devem observar: (a) governança CEO D0 não é execução operacional D2; (b) AIO-ARCH presta apoio técnico e não assume autoridade de risco; (c) qualquer RACI de MKT-OPS para publicação subordina-se à reserva D01; (d) HUMANOVA R* é condicional e não representa nomeação, contrato ou mandato; (e) Seller não se confunde com Offer Submitter; (f) CEO A** não delega automaticamente autoridade operacional. Células originais, divergências e justificativas permanecem preservadas no crosswalk.
## 28.6 Preservação dos 21 processos atômicos
P01–P21 permanecem o universo de processos atômicos testado em §27.3. O teste estrutural identificou um A lógico por processo após as disposições corrigidas; isso não significa titular efetivo designado. P11 e P14 devem ser lidos exclusivamente conforme §§28.2–28.3 desta versão corrigida. Para todos os demais processos, atribuições operacionais permanecem condicionadas à validação independente, definição de mandato, segregação e designação formal.
## 28.7 Conflitos C-01 a C-08 — estado preservado
C-01: parcialmente resolvido no desenho; mandatos e titulares ainda não designados. C-02: parcial/bloqueado; Risk & Trust Authority e Incident Handler UNASSIGNED. C-03: correção de P11 incorporada nesta proposta; publicação continua não autorizada. C-04: correção de P14 incorporada nesta proposta; exceções discricionárias permanecem UNASSIGNED. C-05: bloqueado; auditor independente UNASSIGNED. C-06: aberto/bloqueado; matriz detalhada de privacidade, segurança, jurídico e revisão técnica pendentes. C-07: parcial; BO/OP UNASSIGNED, HUMANOVA não contratada, jurisdições e contratos em aberto. C-08: parcial/bloqueado; um A lógico por linha não substitui A operacional efetivo; revisão independente obrigatória.
## 28.8 Segregação, designações e controles negativos
Permanecem UNASSIGNED: Platform Owner, Business Owner (BO), Marketplace Operator (OP), Publisher (PUB), Seller/Submitter em capacidade operacional, Reviewer, Risk & Trust Authority, Incident Handler, autoridade para ações administrativas discricionárias, Block Release Authority (BRA), AA, AX, AUD, AP e AR. Nenhuma permissão, delegação, contrato, contratação ou aceite de risco é criado por esta proposta.
O revisor independente deve ser distinto do preparador, demonstrar competência, declarar independência e conflitos, aceitar escopo read-only e registrar opinião fundamentada. O handoff §27.6 permanece preparado documentalmente, mas não enviado; reviewer_id continua UNASSIGNED; opinião NOT_STARTED. Não declarar revisão independente concluída.
## 28.9 Controle de mudanças v0.3 → v0.3.1
1. Corrigida a autoridade lógica de P11: CEO D0 reservado como A para publicação; PUB apenas R técnico após autorização rastreável; Operator não é A de publicação.
2. Delimitado P14: Operator A lógico somente para arquivamento determinístico após pedido válido e verificável de retirada; decisões discricionárias e exceções permanecem UNASSIGNED/HOLD.
3. Consolidada em uma matriz legível a referência aos 34 casos/transições AC-02 e suas condições de autoridade/HOLD.
4. Preservados o crosswalk de 114 posições RACI, os 21 processos P01–P21, os conflitos C-01–C-08 e o pacote de revisão independente.
5. AC-09 v0.1 permanece PROPOSAL / NOT APPROVED, sem alteração e sem promoção de G01–G15.
## 28.10 Estado, gates e conclusão documental
**Estado desta versão:** AC-04 v0.3.1 = PROPOSTA CORRIGIDA / NÃO APROVADA. Não é política vigente, nomeação de responsáveis, delegação, autorização de transição, nem autorização de operação.
AC-09 v0.1 = PROPOSTA / NÃO APROVADA. PA-01 = OPEN. PA-06 = BLOCKED. T01–T40 e G01–G15 = NOT_RUN. Revisão independente = NOT_STARTED. QA, admissão de Seller, aprovação, publicação, piloto, integrações, tracking, operações e produção = HOLD / NÃO AUTORIZADOS.
**Critério para avanço:** revisão independente efetivamente aceita e concluída; validação semântica das 114 células; confirmação dos 21 processos e dos 34 casos/transições contra as fontes integrais; resolução formal dos conflitos e achados; decisões CEO específicas quando necessárias; atualização de estados somente com evidência e readback.
Nenhum serviço pago, contratação, despesa, integração externa, configuração, implementação, teste operacional, deploy, merge, ativação, permissão, delegação ou Neon foi iniciado ou autorizado. Preservar versões anteriores e histórico; qualquer correção futura deve ser append-only e baseada em recibo/readback verificáveis.
# 29. AUD-AC04-v0.3.1 — Auditoria de consistência contra fontes originais
**Classificação:** AUDITORIA DOCUMENTAL INTERNA / NÃO INDEPENDENTE. **Resultado:** PARCIAL — DIVERGÊNCIAS ABERTAS; AC-04 v0.3.1 NÃO APROVADA. **Base consultada:** Blueprint rev.19 §§18, 31.2–31.8, 33, 34.4; DEC-CEO D01–D06 rev.1; TRACE-QA §§26–28. **Método:** leitura direta das fontes, comparação de texto e estrutura; append-only.
## 29.1 Resultado executivo e limites da verificação
A comparação confirmou a existência e a cobertura estrutural das 34 transições/casos AC-02, dos 114 slots RACI de origem (60 na seção 18 + 54 na seção 34.4) e dos 21 processos P01–P21. Entretanto, a verificação semântica não pode ser declarada PASS: foram identificadas divergências entre a matriz consolidada §28.4, o crosswalk §26.3–§26.4 e as fontes AC-02/DEC-CEO. As divergências abaixo permanecem abertas e impedem fechamento documental.
A contagem 114/114 significa que as posições das duas matrizes foram representadas; não comprova que cada valor proposto seja semanticamente correto ou que cada célula tenha sido ratificada. A contagem 21/21 confirma o inventário e a atribuição de um A lógico no teste estrutural §27.3; não confirma autoridade operacional nem validação independente.
## 29.2 Achados de auditoria — divergências e lacunas
| ID | Severidade | Referência comparada | Achado | Tratamento/estado |
| --- | --- | --- | --- | --- |
| AUD-AC04-01 | ALTA | §§26.3–26.4, 27.3, 28.2 versus D01 | O crosswalk ainda atribui A lógico de publicação ao Operator/OP em P11; §27.3 e §28.2 corrigem para CEO D0 reservado, PUB apenas R técnico após autorização rastreável. A correção não foi refletida célula a célula no crosswalk original. | OPEN — produzir delta explícito das células afetadas; publicação continua não autorizada |
| AUD-AC04-02 | ALTA | §26.4, 27.3, 28.3 versus AC-02 §31.7 | A linha original de retirada/arquivamento mantém Operator como R* no crosswalk, enquanto P14 é depois definido como OP A lógico para arquivamento determinístico. A alteração de R para A não está reconciliada célula a célula nem fundamentada expressamente como autoridade de execução. | OPEN — documentar a alteração de papel e distinguir validação do pedido, decisão discricionária e execução determinística |
| AUD-AC04-03 | ALTA | §28.4 itens 04 e 07 versus §27.4 itens 04 e 07; AC-02 §31.3 | A matriz §28.4 apresenta Reviewer como autoridade para CHANGES_REQUESTED. A matriz detalhada §27.4 atribui A lógico ao Marketplace Business Owner (P08) e Reviewer como executor/analisador R. | OPEN — corrigir autoridade da matriz consolidada para BO A lógico; Reviewer R independente, sem autorrevisão |
| AUD-AC04-04 | ALTA | §28.4 item 18 versus §27.4 item 18, AC-02 §31.3 e D01/D03 | PUBLISHED → PAUSED foi descrito como autoridade de pausa/bloqueio conforme D03. A fonte de autoridade §27.4 declara a pausa discricionária UNASSIGNED; quando um gatilho D03 exigir bloqueio, deve-se avaliar SUSPENDED, não presumir autoridade para PAUSED. | OPEN — remover a atribuição implícita de autoridade D03 para PAUSED; manter HOLD até autoridade válida |
| AUD-AC04-05 | MÉDIA | §28.4 item 33 versus AC-02 §31.3 e §31.7 | EXPIRED → ARCHIVED foi descrito genericamente como arquivamento determinístico conforme política/evidência. A AC-02 especifica retirada validada; Seller inicia retirada P13 e OP executa arquivamento P14. | OPEN — restringir a transição a retirada válida/verificada; sem arquivamento genérico por expiração |
| AUD-AC04-06 | MÉDIA | §28.4 itens 02, 06, 11 e 13 versus AC-02 §31.3/§31.7 e D01 | A matriz atribui ao Seller/Submitter solicitação de cancelamento. A fonte exige abandono/cancelamento validado e autoridade verificada ou procedimento administrativo futuro autorizado; D01 não atribui expressamente ao Submitter autoridade de cancelamento. | OPEN — não atribuir autoridade de cancelamento ao Submitter sem mandato; validação/transição permanece HOLD |
| AUD-AC04-07 | MÉDIA | §28.4 itens 22 e 26 versus §27.4 itens 22 e 26; D01/D02 | A matriz resumida não explicita de forma suficiente que PAUSED/SUSPENDED → IN_REVIEW depende da Block Release Authority (BRA) distinta, com revalidação, e que reentrada em revisão não libera por si só o bloqueio. | OPEN — explicitar BRA como autoridade necessária e preservar bloqueios até liberação válida |
| AUD-AC04-08 | MÉDIA | §§28.5–28.6 versus §§26.3–26.4 e §27.3 | O documento afirma cobertura estrutural de 114 células e 21 processos, mas as correções P11/P14 ainda geram divergências no crosswalk. Logo, não é possível declarar reconciliação semântica integral das 114 células nem validação integral dos 21 processos. | OPEN — reconciliação célula a célula após correções; revisão independente obrigatória |
| AUD-AC04-09 | MÉDIA | P14 §27.3/§28.3 versus D01 e AC-02 §31.7 | A atribuição de OP como A lógico para arquivamento determinístico é uma interpretação de desenho. AC-02 define o resultado após retirada validada, mas não nomeia expressamente o Operator como autoridade accountable; D01 mantém ações administrativas discricionárias UNASSIGNED. | OPEN — distinguir autorização de execução determinística de decisão administrativa; confirmar o limite em revisão independente/decisão competente antes de aprovação |
| AUD-AC04-10 | BAIXA | §28.4 itens 17, 21, 25 e 33 versus AC-02 §31.8 e §27.4 | A matriz resumida omite controles operacionais documentais de valid_until, timezone verificável, fail-closed diante de falha de relógio e o A lógico OP para execução temporal P07; item 33 também contém o desvio AUD-AC04-05. | OPEN — acrescentar referência explícita aos controles temporais; nenhum timer/automação está implementado |
## 29.3 Reconciliação D01–D06
**D01 — autoridade por estado/transição:** P11 corrigido em §28.2 e coerente com reserva CEO; crosswalk §26.3–§26.4 ainda contém atribuição conflitante. P14 limitado no texto, mas a autoridade OP como A lógico para execução determinística continua interpretação a validar. Cancelamento, pausa discricionária e pedido inválido permanecem HOLD/UNASSIGNED quando a autoridade não estiver definida.
**D02 — RACI:** um A lógico por processo é requisito de desenho; A operacional continua UNASSIGNED. Governança CEO D0 não substitui accountability operacional. Cobertura estrutural não é ratificação semântica.
**D03 — bloqueios e precedência:** regra transversal de preservação do estado mais restritivo, idempotência, concorrência e não liberação por cessação de alerta foi mantida. A matriz não pode converter gatilho de bloqueio em autoridade discricionária para PAUSED; BRA permanece UNASSIGNED.
**D04 — incidentes, recursos, conflitos e auditoria:** preservação de evidências, segregação, declaração de conflito e ausência de reativação automática permanecem requisitos. Reviewer, Incident Handler, Risk & Trust Authority e Auditor independente não estão designados; não há revisão independente.
**D05 — dependências jurídicas, técnicas e de privacidade:** jurisdição, mercados e operador permanecem não definidos; análises jurídica, tributária, privacidade, segurança e técnica permanecem abertas. Nenhuma conclusão de conformidade pode ser inferida.
**D06 — cenários, evidência e gates QA:** T01–T40 e G01–G15 permanecem NOT_RUN. Inventário documental não é execução. Não há ambiente isolado, dados sintéticos, rollback ou autorização específica registrados como evidência de teste.
## 29.4 Resultado por escopo solicitado
| Escopo | Resultado auditado | Classificação |
| --- | --- | --- |
| 34 transições/casos AC-02 | 34 identificados e comparados com §31.3; divergências/lacunas AUD-01, 03–07 e 10 | COBERTURA CONFIRMADA; SEMÂNTICA PARCIAL / OPEN |
| 114 células RACI originais | 60 + 54 posições confirmadas; crosswalks contêm mapeamentos, mas P11/P14 não reconciliados célula a célula | COBERTURA ESTRUTURAL CONFIRMADA; SEMÂNTICA NÃO PASS |
| 21 processos atômicos | P01–P21 e um A lógico por linha constam de §27.3; P11/P14 e autoridade de P14 exigem reconciliação | TESTE ESTRUTURAL 21/21; VALIDAÇÃO SEMÂNTICA PARCIAL |
| D01–D06 | Princípios reconciliados; conflitos e dependências registrados acima | PARCIAL; SEM FECHAMENTO |
## 29.5 Gates, status e preservação
AC-04 v0.3.1 permanece PROPOSTA CORRIGIDA / NÃO APROVADA. AC-09 v0.1 permanece PROPOSTA / NÃO APROVADA. Achados AUD-AC04-01 a AUD-AC04-10 permanecem OPEN. Reviewer independente permanece UNASSIGNED / NOT_STARTED; PA-01 OPEN; PA-06 BLOCKED; T01–T40 e G01–G15 NOT_RUN.
Nenhuma célula RACI, processo ou transição é considerada aprovada operacionalmente. Não houve contratação, despesa, parecer externo, implementação, configuração, integração, teste operacional, deploy, merge, ativação, concessão de permissão ou uso de Neon. Esta seção é append-only e não altera as fontes, §26, §27 ou §28.
**Próxima ação documental permitida:** preparar AC-04 v0.3.2 como proposta de correção, incorporando os achados AUD-AC04-01 a AUD-AC04-10, com delta explícito das células RACI afetadas, matriz de transições alinhada literalmente à AC-02 v0.2 e preservação do gate de revisão independente. Não aprovar, não nomear papéis e não liberar operações.
## 30. AIO-MKT-AC04-v0.3.2 — Reconciliação documental após AUD-AC04-01 a 10
**Natureza:** proposta documental corrigida, não aprovada. Base: Blueprint rev.19 §§18, 31.2–31.8, 33 e 34.4; DEC-CEO D01–D06 rev.1; TRACE-QA §§26–29. Esta seção não substitui nem reescreve fontes anteriores.
**Resultado executivo:** os dez achados foram tratados individualmente. Oito recebem disposição corretiva; AUD-AC04-02 e AUD-AC04-09 permanecem OPEN quanto à titularidade A de P14, pois as fontes não autorizam atribuí-la com segurança. AC-04 v0.3.2 permanece PROPOSTA / NÃO APROVADA.
### 30.1 Disposição dos dez achados
| Achado | Disposição v0.3.2 | Estado |
\| --- | --- | --- |
| AUD-AC04-01 — P11 | CEO D0 é A lógico reservado para a decisão/publicação até delegação expressa; PUB é R técnico após autorização rastreável. Operator coordena workflow e não é A da publicação. Corrigir células CEO/Operator do crosswalk. | DISPOSTO; revisão independente pendente |
| AUD-AC04-02 — P14 | Não atribuir A ao Operator por inferência. Seller valida/inicia pedido em P13; Operator pode executar como R a transição determinística após retirada válida. Decisão discricionária, disputa e exceção ficam UNASSIGNED/HOLD. A lógico único de P14 continua por resolver conforme D02. | OPEN |
| AUD-AC04-03 — transições 04 e 07 | Marketplace Business Owner é A lógico de P08; Reviewer é R de análise/recomendação independente. A efetivo e funções permanecem UNASSIGNED. | DISPOSTO |
| AUD-AC04-04 — PUBLISHED→PAUSED | Removida inferência de autoridade D03 para pausa discricionária. PAUSED exige autoridade específica, hoje UNASSIGNED. Gatilho D03 pode exigir SUSPENDED conforme política; não converter em PAUSED. | DISPOSTO — HOLD |
| AUD-AC04-05 — EXPIRED→ARCHIVED | Somente retirada válida/verificada e pré-condições AC-02 permitem ARCHIVED. Expiração isolada não autoriza arquivamento genérico. | DISPOSTO |
| AUD-AC04-06 — cancelamento | Seller pode solicitar; SUB apenas transmite com mandato verificável. Autoridade para validar/executar CANCELED não foi concedida expressamente; HOLD até procedimento autorizado. | DISPOSTO — HOLD |
| AUD-AC04-07 — BRA | PAUSED/SUSPENDED→IN_REVIEW exige BRA distinta, revalidação e evidência. Reentrada não libera bloqueio; liberação é ato separado da BRA. BRA permanece UNASSIGNED. | DISPOSTO — HOLD |
| AUD-AC04-08 — 114 células/21 processos | Preservar 60+54 células e P01–P21; deltas explícitos nesta versão. Cobertura estrutural não equivale a validação semântica independente. P14 impede PASS integral. | PARCIAL |
| AUD-AC04-09 — A de P14 | Não inferir A operacional nem usar CEO como fallback D2. Exige decisão competente/revisão independente sobre autoridade de P14. | OPEN |
| AUD-AC04-10 — temporalidade | Casos 17, 21, 25 e 33 exigem valid_until, timezone verificável e fail-closed diante de falha de relógio. Operator é A lógico de execução temporal P07 no desenho, mas titular operacional/automação não designados. Caso 33 exige retirada válida. | DISPOSTO; sem automação |
### 30.2 Reconciliação explícita das células RACI — 114 posições
A cobertura de origem permanece 60 células (Blueprint §18: 10×6) + 54 células (Blueprint §34.4: 9×6) = 114. As matrizes originais e crosswalks §§26.2–26.4 são preservados. Deltas identificados:
| Fonte / linha original | Células afetadas e disposição v0.3.2 |
\| --- | --- |
| Blueprint §18 — Administrar catálogo e publicação | Separar fila/catálogo P07 da decisão/publicação P10/P11. CEO A-D0 reservado; PUB R técnico autorizado; Operator coordena workflow, não é A da publicação; Seller R apenas em seus dados. |
| Blueprint §18 — Revisar conteúdo e disclosures | BO A lógico de P08; Reviewer R independente; HUMANOVA não é Reviewer e não revisa oferta própria; TRUST C conforme risco. |
| Blueprint §18 — Tratar denúncia e moderação | Risk & Trust Authority A lógico P09/P12; Incident Handler R; Operator executa apenas instrução autorizada. Papéis não designados. |
| Blueprint §18 — Privacidade, segurança e incidentes | Separar governança D0, apoio técnico Platform Owner, Risk & Trust Authority A operacional e Incident Handler R; auditoria independente distinta. Nenhuma nomeação inferida. |
| AC-04 §34.4 — Avaliação de risco e incidente | Remover A operacional do CEO/BO; RISK é A lógico de resposta operacional, IH R, OP executor condicionado. CEO conserva somente decisão/escalonamento D0 reservado. |
| AC-04 §34.4 — Aprovação/publicação | CEO A-D0 exclusivo até delegação; BO C; PUB R técnico após autorização; OP não decide mérito nem é A da publicação. |
| AC-04 §34.4 — Retirada e arquivamento | Seller A lógico do pedido P13; SUB R de transmissão se autorizado; OP R de execução após retirada validada. A de P14 não resolvido; sem fallback CEO/OP. |
| AC-04 §34.4 — Auditoria e readback | Auditor independente A lógico P17; Reviewer read-only R; CEO mantém supervisão D0, não substitui auditor. Auditor não designado. |
| AC-04 §34.4 — Submissão e atualização | Separar prontidão empresarial P06 (BO A lógico) de conteúdo/veracidade P04/P05/P19 (Seller A lógico; SUB R com mandato). |
**Controle:** as 114 células permanecem rastreáveis, mas não constituem validação semântica independente. Nenhuma célula significa pessoa nomeada, acesso, contrato, delegação ou autoridade operacional.
### 30.3 Matriz corrigida de autoridade — 34 transições/casos AC-02 (1–17)
| # | Transição/caso | Autoridade lógica / regra corrigida | Controle e disposição |
\| --- | --- | --- | --- |
| 01 | DRAFT→SUBMITTED | Seller solicita; SUB somente com mandato verificado | Identidade/evidência e designação pendentes — HOLD |
| 02 | DRAFT→CANCELED | Seller pode solicitar; autoridade de validação não atribuída | Sem auto-cancelamento; HOLD |
| 03 | SUBMITTED→IN_REVIEW | Operator, A lógico de fila P07 | Reviewer recebe; ambos não designados — HOLD |
| 04 | SUBMITTED→CHANGES_REQUESTED | Marketplace Business Owner, A lógico P08 | Reviewer R independente; funções não designadas — HOLD |
| 05 | SUBMITTED→SUSPENDED | Risk & Trust Authority sob gatilho D03 autorizado | IH registra; bloqueio sem decisão de mérito — HOLD |
| 06 | SUBMITTED→CANCELED | Seller pode solicitar; autoridade de validação não atribuída | Sem auto-cancelamento; HOLD |
| 07 | IN_REVIEW→CHANGES_REQUESTED | Marketplace Business Owner, A lógico P08 | Reviewer R independente; sem autorrevisão — HOLD |
| 08 | IN_REVIEW→APPROVED | CEO D0 reservado conforme D01 | Reviewer recomenda; decisão CEO rastreável exigida — HOLD |
| 09 | IN_REVIEW→REJECTED | CEO D0, decisão humana fundamentada | Evidência/motivo registrados — HOLD |
| 10 | IN_REVIEW→SUSPENDED | Risk & Trust Authority sob gatilho D03 | IH registra; bloqueio preventivo sem decisão de mérito — HOLD |
| 11 | IN_REVIEW→CANCELED | Seller pode solicitar; autoridade de validação não atribuída | Sem auto-cancelamento; HOLD |
| 12 | CHANGES_REQUESTED→SUBMITTED | Seller; SUB transmite com mandato verificável | Nova versão vinculada e nova revisão — HOLD |
| 13 | CHANGES_REQUESTED→CANCELED | Seller pode solicitar; autoridade de validação não atribuída | Sem auto-cancelamento; HOLD |
| 14 | APPROVED→PUBLISHED | CEO D0 A reservado até delegação expressa | PUB R técnico após autorização rastreável; OP coordena; publicação NÃO AUTORIZADA |
| 15 | APPROVED→SUSPENDED | Risk & Trust Authority sob gatilho D03 | IH/sistema autorizado aplica bloqueio preventivo — HOLD |
| 16 | APPROVED→WITHDRAWAL_REQUESTED | Seller/representante/SUB com mandato verificável inicia pedido | Validar titularidade; bloquear encaminhamento durante validação — HOLD |
| 17 | APPROVED→EXPIRED | Operator A lógico de execução temporal P07 | valid_until/timezone verificáveis; fail-closed; automação não implementada — HOLD |
### 30.4 Matriz corrigida de autoridade — 34 transições/casos AC-02 (18–34)
| # | Transição/caso | Autoridade lógica / regra corrigida | Controle e disposição |
\| --- | --- | --- | --- |
| 18 | PUBLISHED→PAUSED | UNASSIGNED; pausa discricionária sem autoridade definida | D03 não autoriza PAUSED. Se gatilho exigir bloqueio, avaliar SUSPENDED; HOLD |
| 19 | PUBLISHED→SUSPENDED | Risk & Trust Authority sob gatilho D03 | IH/sistema autorizado aplica bloqueio; preservar precedência — HOLD |
| 20 | PUBLISHED→WITHDRAWAL_REQUESTED | Seller/representante/SUB com mandato verificável inicia pedido | Bloquear encaminhamento durante validação — HOLD |
| 21 | PUBLISHED→EXPIRED | Operator A lógico de execução temporal P07 | valid_until/timezone verificáveis; fail-closed; sem automação — HOLD |
| 22 | PAUSED→IN_REVIEW | BRA distinta autoriza reentrada após revalidação | Reentrada não libera bloqueio; BRA/Reviewer/OP não designados — HOLD |
| 23 | PAUSED→SUSPENDED | Risk & Trust Authority quando D03 exigir estado mais restritivo | IH registra; preservar bloqueio mais restritivo — HOLD |
| 24 | PAUSED→ARCHIVED | Somente retirada válida/verificada; A de P14 não resolvido | Seller inicia; OP R de execução após validação; HOLD |
| 25 | PAUSED→EXPIRED | Operator A lógico de execução temporal P07 | Expiração não remove bloqueio superior; fail-closed — HOLD |
| 26 | SUSPENDED→IN_REVIEW | BRA distinta após resolução comprovada e revalidação | Reentrada não libera suspensão; liberação é ato BRA separado — HOLD |
| 27 | SUSPENDED→ARCHIVED | Somente retirada válida/verificada e condições AC-02 | Seller inicia; OP R condicionado; P14 A UNASSIGNED — HOLD |
| 28 | SUSPENDED→REJECTED | CEO D0, decisão humana fundamentada | Risk/Reviewer fornece evidência; sem decisão automática — HOLD |
| 29 | REJECTED→novo DRAFT vinculado | Seller inicia novo registro; não reabre o anterior | SUB transmite se autorizado; preservar vínculo/histórico — HOLD |
| 30 | WITHDRAWAL_REQUESTED→ARCHIVED | Pedido validado; A de P14 não resolvido | OP R de execução determinística após validação; sem decisão discricionária presumida — HOLD |
| 31 | WITHDRAWAL_REQUESTED→estado anterior se pedido inválido | Autoridade para julgar pedido contestado/insuficiente UNASSIGNED | Sem reversão automática; manter bloqueio/risco — HOLD |
| 32 | EXPIRED→IN_REVIEW | Seller solicita revalidação; Operator A lógico do encaminhamento P07 | Revalidar seller, preço, disponibilidade, disclosure, URL, direitos e bloqueios — HOLD |
| 33 | EXPIRED→ARCHIVED | Somente retirada válida/verificada, não expiração isolada | Seller inicia; OP R após validação; temporalidade registrada; P14 A UNASSIGNED — HOLD |
| 34 | ARCHIVED/CANCELED→novo DRAFT vinculado | Seller inicia novo ciclo completo | Novo registro vinculado; sem reativação direta — HOLD |
**Invariantes:** D03 mantém precedência, idempotência, concorrência pelo estado mais restritivo e proibição de liberação por cessação de alerta. BRA é distinta e não designada. Ausência de autoridade, evidência ou pré-condição implica HOLD. Nenhuma transição foi executada.
### 30.5 Verificação dos 21 processos atômicos
| Processo | A lógico proposto após reconciliação | Resultado da verificação |
\| --- | --- | --- |
| P01 — modelo, escopo, orçamento e gates estratégicos | CEO D0 | Coerente; governança, não execução D2 |
| P02 — governança da plataforma compartilhada | Platform Owner | Lógico; titular nominal UNASSIGNED |
| P03 — política comercial | CEO D0 | Coerente; BO prepara/recomenda |
| P04 — preparação/submissão da oferta | Seller | SUB R somente com mandato |
| P05 — veracidade, completude, preço e disponibilidade | Seller | Accountability não transferida ao SUB |
| P06 — prontidão empresarial | Marketplace Business Owner | BO UNASSIGNED |
| P07 — fila, metadados, catálogo e execução temporal | Marketplace Operator | OP UNASSIGNED; relógio/automação não implementados |
| P08 — processo de revisão e recomendação | Marketplace Business Owner | Reviewer R independente; ambos UNASSIGNED |
| P09 — resposta operacional a risco/incidente | Risk & Trust Authority | RISK/IH UNASSIGNED |
| P10 — decisão de aprovação/rejeição individual | CEO D0 | Reserva CEO; não delegada |
| P11 — autorização/publicação | CEO D0 até delegação expressa | Corrigido; PUB R após autorização; OP não é A da decisão |
| P12 — bloqueio preventivo sob política autorizada | Risk & Trust Authority | Não ativado; funções UNASSIGNED |
| P13 — validar/registrar pedido de retirada do Seller | Seller | SUB R condicionado a mandato |
| P14 — decisão administrativa/arquivamento | UNASSIGNED | Não resolvido: falta A lógico único compatível com D02 sem inferir autoridade. HOLD |
| P15 — liberação de bloqueio após revalidação | Block Release Authority | BRA UNASSIGNED; distinta do solicitante/decisor original |
| P16 — aprovar concessão/alteração/recertificação de acesso | Access Approver | AA/AX distintos e UNASSIGNED |
| P17 — auditoria/readback independente | Auditor independente | Auditor não designado |
| P18 — plano e accountability de campanhas | Marketplace Business Owner | BO UNASSIGNED; HUMANOVA não contratada |
| P19 — verdade da transação externa sob controle do Seller | Seller | Marketplace não assume transação externa |
| P20 — decisão de recurso independente | Appeal Authority | Autoridade/revisor não designados |
| P21 — piloto, lançamento, produção, integração ou mudança material de gate | CEO D0 | Reserva CEO; nenhuma autorização operacional |
**Resultado P01–P21:** 20 processos têm A lógico identificável nesta proposta; P14 permanece sem A lógico resolvido. O requisito D02 de exatamente um A por processo NÃO PASSA para o conjunto completo. A efetividade operacional dos 21 permanece UNASSIGNED.
### 30.6 Reconciliação D01–D06 e gates preservados
- **D01:** reserva CEO de aprovação/publicação; ações discricionárias sem titular; BRA distinta; incerteza = HOLD. P14 e cancelamentos não recebem autoridade presumida.
- **D02:** exatamente um A lógico por processo; governança D0 separada de operação D2. P14 é exceção aberta e impede PASS integral.
- **D03:** catálogo BL-01 a BL-08, precedência, idempotência, concorrência e bloqueio mais restritivo preservados. Gatilho de bloqueio não cria autoridade discricionária para PAUSED.
- **D04:** evidência original/histórico, incidentes, recursos, conflitos, recusa e auditoria preservados; sem reativação automática; revisor/auditor/autoridades não designados.
- **D05:** jurisdição, mercados, operador e análises jurídica/tributária/privacidade/segurança/técnica continuam abertos; sem parecer ou conclusão de conformidade.
- **D06:** T01–T40 e G01–G15 permanecem NOT_RUN; nenhum teste operacional, ambiente, dado sintético, rollback ou autorização específica foi produzido por esta atualização.
### 30.7 Estado, dependências e conclusão
**AC-04 v0.3.2 = PROPOSTA DOCUMENTAL CORRIGIDA / NÃO APROVADA.** Não é política vigente, nomeação, delegação, concessão de acesso ou autorização de transição.
**AC-09 v0.1 = PROPOSTA / NÃO APROVADA.** Revisão independente = NOT_STARTED. Operator, Platform Owner, Business Owner, Reviewer, Risk & Trust Authority, Incident Handler, BRA, PUB, SUB, ADA, AA, AX, Auditor e Appeal Authority permanecem sem nomeação operacional.
**Achados:** AUD-01, 03–08 e 10 tratados documentalmente, sujeitos à revisão independente; AUD-02 e AUD-09 permanecem OPEN por conflito de autoridade de P14. **RACI:** 114/114 posições preservadas e deltas identificados; validação semântica independente pendente. **Transições:** 34/34 cobertas e corrigidas conservadoramente; todas HOLD, sem execução. **Processos:** 20 A lógicos identificáveis; P14 aberto; requisito D02 global não PASS.
**Restrições preservadas:** sem contratação, despesa, serviço pago, integração, configuração externa, implementação, teste operacional, merge, deploy, piloto, admissão de Seller, publicação, operação, produção, ativação, permissão, delegação ou Neon. Nenhuma aprovação nova foi inferida.
**Critério para próxima revisão:** resolver P14 por decisão expressa competente sem fallback implícito; submeter deltas RACI, 34 transições e P01–P21 a revisor independente efetivamente designado; atualizar estados somente com evidência, decisão autorizada e readback.
## 31. P14 — Briefing de decisão de autoridade e pacote de revisão independente
**Natureza:** preparação documental; não constitui decisão do CEO, delegação, nomeação, aprovação de AC-04/AC-09 ou autorização operacional. Fontes: DEC-CEO D01–D06; Blueprint §§18, 31.2–31.8, 33 e 34.4; TRACE-QA §§26–30. Histórico preservado.
### 31.1 Questão executiva
Quem detém o A lógico único (D02) de P14 — decisão administrativa e arquivamento — e qual a fronteira entre decisão discricionária, validação de retirada e execução determinística? Estado: P14 = UNASSIGNED / HOLD; AUD-AC04-02 e AUD-AC04-09 = OPEN; nenhum papel operacional está nomeado.
D02 exige exatamente um A lógico por processo. D01 reserva decisões discricionárias não delegadas. AC-04 v0.3.2 separa Seller como iniciador do pedido em P13 e Operator como possível executor R após validação, mas não há base suficiente para atribuir A de P14. Não inferir A para Operator nem usar CEO D0 como fallback operacional D2.
### 31.2 Limites preservados
- Seller pode iniciar pedido de retirada; isso não lhe concede decisão administrativa ou arquivamento unilateral.
- SUB transmite somente com mandato verificável; transmissão não transfere accountability.
- Operator pode executar como R tarefa determinística após decisão válida, evidência íntegra e pré-condições; execução não equivale a A decisório.
- CEO conserva reservas D0 de D01, sem se tornar automaticamente A operacional D2.
- D03 mantém bloqueios e precedência; D04 preserva incidentes, recursos, conflitos e auditoria; BRA distinta libera bloqueio; D05/D06 e gates permanecem abertos.
### 31.3 Alternativas para deliberação — nenhuma selecionada
| Alternativa | Desenho | Condição / risco |
\| --- | --- | --- |
| A — decompor P14 (recomendação técnica para avaliação) | P14a: decisão administrativa/exceções, com A expressamente designado; P14b: execução determinística, Operator R; Seller mantém P13. | Confirmar compatibilidade com AC-02 e definir A único de P14a. Não resolve automaticamente o A atual. |
| B — processo único | CEO delibera expressamente uma função administrativa como A único; Operator R de execução. | Exige limites, independência, conflitos, recurso e separação D0/D2. |
| C — manter HOLD | P14 permanece UNASSIGNED até haver base competente. | Evita autoridade presumida; D02 continua sem PASS global e AC-04 não avança para aprovação final. |
**Recomendação:** avaliar A; manter C como estado de segurança até decisão formal e definição de A único. Esta recomendação não é aprovação. A decisão é do CEO.
### 31.4 Minuta para decisão expressa
**DEC-P14 — minuta não aprovada:** “Decido [A/B/C]. P14 será [único/decomposto/em HOLD]. A lógico único da decisão administrativa: [função, preencher somente após aprovação]. R da execução determinística: [função, se aplicável], condicionado a decisão válida, evidência, pré-condições AC-02 e ausência de bloqueio impeditivo. BRA permanece distinta. Esta decisão [altera/não altera] AC-02 e exige atualização de [artefatos]. Nenhuma nomeação individual, concessão de acesso ou ativação decorre deste ato sem autorização separada.”
Campos de controle: DEC-P14-ID; data/hora/timezone; alternativa; escopo/exclusões; A; R; autoridade de validação; BRA; recurso/recusa; documentos afetados; justificativa; aprovador; evidência/recibo; parecer independente.
### 31.5 Pacote de revisão independente — escopo e protocolo
**Objetivo:** avaliar coerência documental, autoridade, rastreabilidade e lacunas antes de qualquer aprovação de AC-04 v0.3.2. A revisão não concede poderes nem executa processos.
**Revisor:** NOT_DESIGNATED. Deve ser independente da autoria e da responsabilidade operacional dos itens examinados; declarar competência e conflitos, e registrar recusa quando aplicável conforme D04. Não se presume contratação, disponibilidade ou autorização de despesa.
**Itens obrigatórios:** (1) Blueprint §§18, 31.2–31.8, 33, 34.4 e AC-02 §31.3; (2) DEC-CEO D01–D06; (3) TRACE-QA §§26–30 e achados AUD-AC04-01…10; (4) 114 células RACI originais (60+54), cada célula confrontada com fonte, delta e justificativa; (5) 34 transições/casos, autoridade, R, pré-condições, D03, BRA, temporalidade e HOLD; (6) P01–P21, exatamente um A lógico, separação D0/D2 e estado de designação; (7) AC-09 proposta, T01–T40/G01–G15 NOT_RUN e restrições operacionais.
**Método mínimo:** comparar linha a linha com a fonte original; registrar para cada observação referência, célula/transição/processo, conclusão CONFORME / NÃO CONFORME / NÃO EVIDENCIADO, severidade, justificativa, correção sugerida e evidência. Conferir contagem, duplicidade, lacunas e consistência cruzada. Não alterar documentos-fonte.
**Saídas exigidas:** relatório independente identificado; matriz de comentários e disposições; achados abertos; recomendação PASS / PASS WITH CONDITIONS / FAIL quanto à qualidade documental; declaração de independência/conflitos; versões e recibos das fontes examinadas. Parecer não equivale à aprovação do CEO.
### 31.6 Índice do pacote e cobertura
| Artefato | Conteúdo para revisão | Estado |
\| --- | --- | --- |
| Blueprint | Fontes originais, responsabilidades e processos | Fonte preservada; rev.19 |
| DEC-CEO D01–D06 | Autoridade, RACI, bloqueios, incidentes, dependências e QA | Registro controlado rev.1 |
| TRACE-QA §29 | Auditoria AC-04 v0.3.1 e dez achados | Registrado |
| TRACE-QA §30.1 | Disposição AUD-01…10 | Proposta v0.3.2 |
| TRACE-QA §30.2 | Deltas RACI 114 posições | Preparados; validação independente pendente |
| TRACE-QA §§30.3–30.4 | 34 transições | Matriz preparada; HOLD; não executada |
| TRACE-QA §30.5 | P01–P21 | 20 A lógicos identificáveis; P14 aberto |
| TRACE-QA §§30.6–30.7 | D01–D06 e gates | Preservados; AC-09 proposta; testes NOT_RUN |
| TRACE-QA §31 | Briefing P14 e minuta | Preparado; decisão pendente |
**Limite de evidência:** este pacote é briefing e pauta, não parecer independente. Não afirma revalidação dos originais nesta operação além das referências e readbacks previamente registrados.
### 31.7 Dependências e critérios de encerramento
- P14 e AUD-AC04-02/09: OPEN; decisão competente pendente.
- Revisor independente: NOT_DESIGNATED; revisão NOT_STARTED.
- RACI semântico: NOT_VERIFIED_INDEPENDENTLY; 114 células sem status PASS.
- AC-04 v0.3.2 e AC-09 v0.1: PROPOSAL / NOT_APPROVED.
- Papéis operacionais: UNASSIGNED; sem delegação ou permissão.
- T01–T40/G01–G15: NOT_RUN; sem ambiente, automação, integração, implantação ou ativação.
- D05: jurisdição e mercados undecided; parecer jurídico/tributário/privacidade/segurança não emitido.
**Critérios de saída:** (1) decisão CEO sobre P14 ou manutenção expressa de HOLD; (2) revisor independente designado por processo autorizado, com declaração de independência; (3) disposição rastreável de cada uma das 114 células, 34 transições e 21 processos; (4) achados atualizados somente com evidência e autoridade; (5) readback confirma persistência e preservação dos documentos-fonte.
**Estado final da seção:** BRIEF PREPARADO / PACOTE ORGANIZADO / REVISOR NÃO DESIGNADO / DECISÃO P14 PENDENTE. AC-04 e AC-09 permanecem propostas. Sem implementação, contratação, despesa, teste operacional, integração, deploy, ativação, concessão de acesso ou Neon.
# 32. Registro de posição do CEO — DEC-P14: não decidido
**Data do registro:** 05/11/2026
**Origem:** instrução expressa do CEO nesta interação: `--record-ceo-position=NOT_DECIDED_YET`.
**Posição registrada:** `NOT_DECIDED_YET` — o CEO informou “Não saber” quanto à seleção entre as alternativas A, B ou C para a autoridade de P14. Esta posição registra ausência de decisão neste momento; não constitui aprovação de alternativa, delegação, designação de responsável ou aceitação de risco.
**Estado de P14:** `UNASSIGNED / HOLD`. Nenhum responsável lógico A é inferido ou designado. As alternativas A e B permanecem não selecionadas. A alternativa C descreve a manutenção provisória do HOLD, sem convertê-la em decisão definitiva do CEO.
**Controles preservados:** D01–D06 permanecem inalterados; todos os achados anteriormente abertos permanecem abertos; AC-04 v0.3.2 e AC-09 v0.1 continuam propostas não aprovadas; revisor independente não designado e revisão independente não iniciada.
**Restrições vigentes:** sem implementação, testes, implantação, ativação operacional, contratação/designação de revisor, serviços pagos, Neon ou alterações externas. Nenhuma permissão ou autoridade operacional é concedida por este registro.
**Critério de atualização:** somente nova manifestação expressa do CEO, identificando uma alternativa ou uma proposta substituta e seus limites de autoridade, poderá alterar o estado decisório. Até lá, manter `NOT_DECIDED_YET` e `UNASSIGNED / HOLD`.
**Classificação e limite:** registro documental append-only da posição comunicada; não é DEC-P14 aprovado, não encerra AUD-AC04-02 ou AUD-AC04-09 e não altera fontes normativas.
**Status após registro:** POSIÇÃO DOCUMENTADA; DECISÃO PENDENTE; P14 EM HOLD.
# 33. Auditoria de continuidade — AUD-AC04-01 a 10 e dependências de P14
**Data:** 05/11/2026. **Classificação:** revisão documental interna de continuidade, não independente. **Base:** TRACE-QA §§29–32, especialmente §30.1 e §30.7, §31.1–31.7 e §32. Esta revisão classifica estados e próximos trabalhos documentais; não reabre fontes originais, não valida semanticamente as 114 células, não executa testes e não substitui revisão independente.
## 33.1 Resultado executivo
AUD-AC04-02 e AUD-AC04-09 dependem diretamente da definição da autoridade A de P14 e permanecem OPEN. AUD-AC04-08 é PARCIAL: a cobertura estrutural RACI e a reconciliação documental podem continuar, mas a validação semântica independente e qualquer PASS global permanecem bloqueados por P14 e pela ausência de revisor. Os demais achados têm trabalho documental residual que pode avançar sem decidir P14, mas suas disposições não equivalem a fechamento independente nem autorizam operação.
## 33.2 Matriz de dependência e trabalho possível
| Achado | Estado registrado | Dependência direta de P14 | Trabalho documental não bloqueado | Limite / condição de fechamento |
\| --- | --- | --- | --- | --- |
| AUD-AC04-01 — P11 | DISPOSTO; revisão independente pendente | Não | Conferir referências D01, reserva D0, papel PUB como R técnico condicionado à autorização e consistência das células P11 | Não declarar fechado sem revisão independente e evidência fonte a fonte |
| AUD-AC04-02 — P14 | OPEN | Sim — central | Apenas manter trilha de decisão, alternativas e evidências; não atribuir A nem redesenhar como aprovado | Bloqueado até decisão competente sobre P14 e autoridade única D02 |
| AUD-AC04-03 — P08 / transições 04 e 07 | DISPOSTO | Não | Conferir distinção entre Business Owner como A lógico proposto e Reviewer como R; manter designações operacionais vazias | Revisão independente e confirmação nas fontes originais |
| AUD-AC04-04 — PUBLISHED→PAUSED | DISPOSTO — HOLD | Não diretamente | Documentar separação entre pausa discricionária e bloqueios D03 que possam exigir SUSPENDED; preservar precedência e fail-closed | Autoridade para PAUSED segue UNASSIGNED; não ativar transição |
| AUD-AC04-05 — EXPIRED→ARCHIVED | DISPOSTO | Não | Conferir pré-condições de retirada válida, expiração e arquivo; manter proibição de arquivamento por expiração isolada | Sem execução; revisão independente e evidência de cada pré-condição |
| AUD-AC04-06 — cancelamento | DISPOSTO — HOLD | Não diretamente | Documentar pedido do Seller, mandato verificável de SUB e ponto de validação/autorização ainda não atribuído | Autoridade de validação/execução continua sem designação; não executar cancelamento |
| AUD-AC04-07 — BRA | DISPOSTO — HOLD | Não diretamente | Clarificar evidência, revalidação, segregação e separação entre retorno a IN_REVIEW e liberação de bloqueio | BRA permanece UNASSIGNED; nenhum desbloqueio ou reativação |
| AUD-AC04-08 — RACI 114 / processos 21 | PARCIAL | Sim, para PASS global por P14; não para organização estrutural | Consolidar índice de evidência por célula, delta, processo e fonte; marcar explicitamente itens não evidenciados | Sem PASS semântico ou global; revisor independente ausente e P14 aberto |
| AUD-AC04-09 — titular A de P14 | OPEN | Sim — central | Preservar minuta e alternativas sem seleção; manter log de perguntas e dependências | Bloqueado até decisão competente; CEO D0 não é fallback automático para A operacional D2 |
| AUD-AC04-10 — temporalidade | DISPOSTO; sem automação | Não diretamente | Especificar valid_until, timezone verificável, falha de relógio fail-closed, idempotência e casos de retirada válida; manter testes NOT_RUN | Sem automação, ambiente ou execução; revisão independente e testes autorizados continuam necessários |
## 33.3 Classificação das dependências
**Bloqueio P14 direto:** AUD-AC04-02 e AUD-AC04-09. Nenhuma alternativa foi escolhida; a posição do CEO está documentada como NOT_DECIDED_YET na §32; P14 permanece UNASSIGNED / HOLD.
**Bloqueio P14 parcial/global:** AUD-AC04-08. Pode avançar o inventário e a organização da evidência das 114 células e 21 processos, mas não se pode declarar conformidade semântica global enquanto P14 estiver sem A e a revisão independente não ocorrer.
**Sem dependência direta de P14 para trabalho documental:** AUD-AC04-01, 03, 04, 05, 06, 07 e 10. Isso permite apenas análise, crosswalk, especificação de controles e organização de evidências; não significa que estejam aprovados, operacionalmente atribuídos ou encerrados.
**Bloqueio transversal independente de P14:** revisão independente ainda NOT_DESIGNATED / NOT_STARTED; AC-04 v0.3.2 e AC-09 v0.1 permanecem PROPOSAL / NOT_APPROVED; D05 mantém pareceres jurídico, tributário, privacidade, segurança e jurisdição/mercados em aberto; T01–T40 e G01–G15 permanecem NOT_RUN.
## 33.4 Próximas ações documentais autorizadas
1. Preparar índice de evidências por achado para AUD-AC04-01, 03–07 e 10, apontando fonte, seção, célula/transição/processo, evidência existente e lacuna — sem alterar fontes.
2. Preparar crosswalk de 114 células RACI e 21 processos com rótulos explícitos `EVIDENCIADO`, `NÃO EVIDENCIADO`, `DEPENDENTE DE P14` ou `AGUARDA REVISÃO INDEPENDENTE`; não usar PASS.
3. Preparar matriz de controles documentais para D03/BRA e temporalidade, mantendo estados de execução `NOT_RUN` e autoridades operacionais `UNASSIGNED`.
4. Manter AUD-AC04-02 e AUD-AC04-09 em OPEN; não transformar a manutenção do HOLD em seleção definitiva da alternativa C.
5. Manter AC-04 e AC-09 como propostas não aprovadas; não designar revisor; não conceder permissões; não executar transições, testes, integrações, implantação ou ativação.
## 33.5 Critérios de controle e encerramento
Nenhum achado muda para CLOSED apenas por esta classificação. Cada disposição futura exige fonte e evidência identificáveis, autoridade competente, justificativa, revisão aplicável e readback. A revisão independente requer designação autorizada e declaração de independência; não será presumida nem criada por este registro.
**Estado após esta seção:** AUD-AC04-02/09 OPEN; AUD-AC04-08 PARCIAL; demais disposições mantidas conforme §30.1, sujeitas às condições indicadas; P14 UNASSIGNED / HOLD; posição CEO NOT_DECIDED_YET; D01–D06 preservados; nenhum revisor designado; nenhuma implementação, implantação, teste, ativação operacional, serviço pago ou Neon.
# 34. Índice de evidências — AUD-AC04-01, 03, 04, 05, 06, 07 e 10
**Data:** 05/11/2026. **Natureza:** índice documental interno, derivado de leitura direta das fontes identificadas abaixo. **Limite:** não é revisão independente, parecer jurídico, validação semântica completa da RACI, teste ou aprovação de AC-04/AC-09. As fontes originais permanecem inalteradas.
## 34.1 Convenções de classificação
`EVIDENCIADO` = a fonte citada contém regra, papel ou controle textual que sustenta a disposição documental. `NÃO EVIDENCIADO` = não foi localizado, nas fontes lidas para este índice, comprovante de execução, nomeação, autoridade operacional ou validação independente. `AGUARDA REVISÃO INDEPENDENTE` = exige exame independente e reconciliação com a fonte integral. `DEPENDENTE DE P14` = exige resolução da titularidade A de P14; não se aplica como bloqueio direto aos sete achados deste índice, mas permanece bloqueio transversal para PASS global.
## 34.2 Índice por achado
| Achado | Evidência documental localizada | Lacuna / evidência não localizada | Classificação atual |
\| --- | --- | --- | --- |
| AUD-AC04-01 — P11 / aprovação e publicação | TRACE-QA §30.1 linha do achado 01; Blueprint rev.19 §18 (RACI provisória, funções futuras com asterisco não atribuídas); §34.4 (CEO A/R de modelo e gates; aprovação/publicação CEO A**; Operator R*); DEC-CEO D01 (aprovação/publicação reservadas ao CEO até delegação expressa) e D02 (um A efetivo; A/R operacional UNASSIGNED). | Não localizada delegação expressa, nomeação operacional de PUB/Operator, evidência de autorização rastreável ou validação independente célula a célula. A disposição de §30.1 não prova execução nem encerramento. | EVIDENCIADO — regra de reserva; NÃO EVIDENCIADO — delegação/execução; AGUARDA REVISÃO INDEPENDENTE |
| AUD-AC04-03 — P08 / transições 04 e 07 | TRACE-QA §30.1 linha do achado 03; Blueprint rev.19 §34.4 (Business Owner A* em revisão e Operator R* em linhas de avaliação/risco); DEC-CEO D02 (A único e A/R operacional UNASSIGNED); AC-04 v0.3.2 §30.1 registra Business Owner como A lógico proposto e Reviewer como R de análise/recomendação. | Não localizada nomeação efetiva de Business Owner ou Reviewer, designação operacional, prova de segregação real nem parecer independente que confirme as duas transições e resolva eventuais múltiplos A nas versões históricas. | EVIDENCIADO — desenho lógico e ressalvas; NÃO EVIDENCIADO — nomeação/segregação exercida; AGUARDA REVISÃO INDEPENDENTE |
| AUD-AC04-04 — PUBLISHED→PAUSED | TRACE-QA §30.1 linha do achado 04; Blueprint rev.19 §31.3 (PAUSED exige pausa autorizada; SUSPENDED cobre risco/bloqueios); DEC-CEO D01 (ações discricionárias UNASSIGNED; dúvida implica HOLD) e D03 (bloqueios aprovados, precedência e sem autorização para ativar bloqueios/automações). | Não localizada autoridade específica para PAUSED, política aprovada que atribua essa decisão, procedimento de autorização nem evidência de transição executada. D03 não deve ser usado como concessão implícita de autoridade discricionária para PAUSED. | EVIDENCIADO — separação documental entre pausa e bloqueio; NÃO EVIDENCIADO — autoridade/execução; AGUARDA REVISÃO INDEPENDENTE |
| AUD-AC04-05 — EXPIRED→ARCHIVED | TRACE-QA §30.1 linha do achado 05; Blueprint rev.19 §31.7 (retirada validada conduz a ARCHIVED após publicação; preservar histórico) e §31.8 (validade explícita, expiração, fail-closed e revalidação somente para IN_REVIEW); DEC-CEO D01 (retirada sujeita à verificação de autoridade e HOLD em dúvida). | Não localizada evidência de caso real com pedido válido, verificação de autoridade, pré-condições satisfeitas, trilha de decisão e arquivo executado. A expiração isolada não sustenta arquivamento genérico. | EVIDENCIADO — pré-condições e restrições textuais; NÃO EVIDENCIADO — caso executado; AGUARDA REVISÃO INDEPENDENTE |
| AUD-AC04-06 — cancelamento / CANCELED | TRACE-QA §30.1 linha do achado 06; Blueprint rev.19 §31.7 (cancelamento pré-publicação sujeito a autoridade validada ou procedimento administrativo futuro autorizado; registrar motivo, ator, evidência e versão); §21 SOP-03 (registro, preservação, decisão e encerramento rastreável); DEC-CEO D01 (Seller pode solicitar retirada, ações administrativas discricionárias UNASSIGNED) e D04 (preservação de evidência e autoridade rastreável). | Não localizada designação da autoridade que valida/executa CANCELED, procedimento administrativo autorizado, mandato SUB verificável em caso real, nem registro de cancelamento executado. Solicitação do Seller não prova autoridade de execução. | EVIDENCIADO — pedido e controles documentais; NÃO EVIDENCIADO — autoridade/procedimento/caso; AGUARDA REVISÃO INDEPENDENTE |
| AUD-AC04-07 — BRA / retorno de PAUSED ou SUSPENDED para IN_REVIEW | TRACE-QA §30.1 linha do achado 07; Blueprint rev.19 §31.3 (retorno a IN_REVIEW exige risco resolvido e evidência revisada; liberação apenas de bloqueios comprovadamente resolvidos); §21 SOP-03 (evidência, escalonamento e encerramento); DEC-CEO D01 (liberação por autoridade distinta do solicitante e evidência de resolução/revalidação) e D04 (recurso não reativa automaticamente; análise distinta e sem conflito quando viável). | Não localizada nomeação de BRA, delegação específica, procedimento aprovado de revalidação/liberação, evidência de independência/ausência de conflito ou caso de retorno executado. Retorno a IN_REVIEW não equivale à liberação do bloqueio. | EVIDENCIADO — separação de reentrada e liberação; NÃO EVIDENCIADO — BRA nomeada/procedimento/caso; AGUARDA REVISÃO INDEPENDENTE |
| AUD-AC04-10 — validade, relógio e expiração | TRACE-QA §30.1 linha do achado 10; Blueprint rev.19 §31.8 (valid_until e timezone explícitos; fail-closed sem relógio/timezone verificável; expiração oculta e bloqueia encaminhamento; revalidação só para IN_REVIEW); DEC-CEO D03 (BL-06 expiração e precedência; sem ativação automática); D06 (T01–T40 e G01–G15 NOT_RUN; sem evidência não há PASS). | Não localizada implementação de relógio, fonte temporal confiável, política de timezone, logs de execução, ensaios de falha, resultados de idempotência, evidência de automação ou testes executados. O desenho textual não comprova comportamento técnico. | EVIDENCIADO — requisito documental; NÃO EVIDENCIADO — implementação/teste; AGUARDA REVISÃO INDEPENDENTE |
## 34.3 Inventário consolidado de lacunas transversais
- **Nomeações e delegações:** não há evidência de nomeação operacional de Operator, Reviewer, BRA, PUB, SUB, Business Owner ou autoridade discricionária PAUSED nas fontes examinadas; papéis com asterisco são funções futuras propostas.
- **Execução:** não foram localizados logs, casos reais, transições executadas, evidência de ambiente, artefatos de teste ou resultados que permitam classificar os sete achados como IMPLEMENTED, TESTED ou VERIFIED.
- **Revisão independente:** não designada e não iniciada; nenhuma disposição deste índice pode ser tratada como parecer independente.
- **Governança e conformidade:** D05 mantém jurisdição, mercados, operador, pareceres jurídicos/tributários, privacidade, segurança e requisitos técnicos em aberto; este índice não conclui conformidade.
- **P14 e RACI global:** P14 permanece UNASSIGNED / HOLD e DEC-P14 NOT_DECIDED_YET; AUD-AC04-02 e AUD-AC04-09 continuam OPEN; AUD-AC04-08 continua PARCIAL. O índice dos sete achados não elimina esses bloqueios.
- **QA:** DEC-CEO D06 confirma 55 IDs de teste/cenários NOT_RUN e exige baseline, autoridade/RACI, revisão de segurança e privacidade, ambiente isolado, dados sintéticos, rollback e autorização específica antes de execução.
## 34.4 Rastreabilidade das fontes lidas
1. TRACE-QA `AIO-MKT — Matriz de Rastreabilidade e Pacote de Prontidão QA — v0.1`, revisão 29: §§29–30 e §33; especialmente §30.1 e §30.7. A seção 34 é acrescentada a este documento sem alterar os registros anteriores.
2. Blueprint `AIO-MKT-BLUE-001`, revisão 19: §7 (estados); §18 (RACI provisória); §19–21 (SOPs conceituais); §31.3 (transições); §31.7 (retirada/cancelamento); §31.8 (expiração/relógio); §34.4 (RACI documental preliminar). Documento consultado em leitura, sem alteração.
3. Registro controlado `AIO-MKT-DEC-CEO-001`, revisão 1: D01–D06, lidos diretamente. D01–D06 preservados e não alterados.
4. AC-04 v0.3.2, TRACE-QA §30.1/§30.7: proposta corrigida, não aprovada. AC-09 v0.1: proposta, não aprovada.
## 34.5 Estado e conclusão
O índice foi preparado com evidência textual rastreável nas fontes consultadas e lacunas explicitamente identificadas. Isso confirma apenas a existência e o conteúdo documental dessas fontes; não confirma execução, eficácia, nomeação ou aprovação. Os sete achados permanecem nas disposições registradas na §30.1, sujeitos à revisão independente. Nenhum achado foi fechado por esta seção.
**Controles preservados:** fontes originais inalteradas; D01–D06 preservados; P14 UNASSIGNED / HOLD; DEC-P14 NOT_DECIDED_YET; AC-04 v0.3.2 e AC-09 v0.1 não aprovados; nenhum revisor designado; nenhum teste executado; nenhuma implementação, implantação, ativação operacional, serviço pago, integração, contratação ou Neon.
## 35. Rastreabilidade claim-to-source — AUD-AC04-01, 03, 04, 05, 06, 07 e 10
**Escopo e método:** reconciliação documental das afirmações registradas em TRACE-QA §§30.1, 30.7 e 34.2 contra o Blueprint AIO-MKT-BLUE-001 rev.19 e o registro AIO-MKT-DEC-CEO-001 rev.1. Referências a linhas abaixo indicam linhas do corpo das seções lidas, não páginas. A análise confirma apenas suporte textual nas fontes examinadas; não constitui revisão independente, aprovação, prova de execução ou encerramento.
### 35.1 Matriz claim-to-source por achado
| Achado / afirmação rastreada | Fontes exatas de suporte | Resultado da comparação | Limite / lacuna |
\| --- | --- | --- | --- |
| AUD-AC04-01 — CEO mantém aprovação/publicação reservadas até delegação; PUB seria R técnico após autorização; Operator coordena workflow, não é A de publicação. | TRACE-QA §30.1 linha 3; Blueprint rev.19 §18 linhas 1–2, 7 e 15; AC-04 §34.4 linhas 1, 10 e 13; AC-04 §34.6 linha 1; DEC-CEO D01 linhas 1–6 e D02 linhas 1–4. | **Parcialmente suportado.** A reserva CEO e a ausência de delegação são explícitas em D01; a RACI conceitual marca CEO A** e Operator R*. | PUB não aparece como função nomeada na RACI lida; “PUB R técnico” é uma interpretação/derivação de desenho, não nomeação ou delegação. Não há evidência de autorização rastreável, titular PUB/Operator ou publicação executada. A afirmação “Operator não é A” é consistente com a proposta, mas não comprova titular operacional. |
| AUD-AC04-03 — Business Owner é A lógico de P08; Reviewer é R de análise/recomendação; A efetivo e funções permanecem UNASSIGNED. | TRACE-QA §30.1 linha 5; Blueprint rev.19 §34.4 linhas 1, 8 e 13; §34.6 linha 1; AC-04 v0.3.2 §30.2–30.5 (crosswalk/RACI e processos); DEC-CEO D02 linhas 1–4. | **Suporte textual com ressalva.** Business Owner A* e Reviewer R* são papéis-alvo; D02 mantém A/R operacional UNASSIGNED. | A designação “A lógico” é apenas proposta. Não há nomeação, exercício, prova de segregação, parecer independente ou evidência de execução das transições 04 e 07. A conformidade global com um único A efetivo não está demonstrada. |
| AUD-AC04-04 — PUBLISHED→PAUSED requer autoridade específica; D03 não concede autoridade discricionária para PAUSED. | TRACE-QA §30.1 linha 6; Blueprint rev.19 §31.3 linha 6; §34.6 linha 1; DEC-CEO D01 linhas 2, 4 e 6; D03 linhas 1–5. | **Suportado.** A regra PAUSED é “pausa autorizada”; o achado 30.1 rejeita expressamente inferir essa autoridade de D03. | Não há autoridade PAUSED nomeada, procedimento aprovado ou caso de transição executado. O catálogo D03 é baseline documental e não autoriza ativação de bloqueios/automações. |
| AUD-AC04-05 — EXPIRED→ARCHIVED somente após retirada válida/verificada e pré-condições; expiração isolada não autoriza arquivamento genérico. | TRACE-QA §30.1 linha 7; Blueprint rev.19 §31.3 linhas 7 e 11; §31.7 linhas 1 e 3; §31.8 linhas 1–2; DEC-CEO D01 linhas 1 e 6. | **Suportado.** As fontes condicionam ARCHIVED a retirada validada e separam expiração de retirada. | Não há caso real com autoridade verificada, pré-condições, decisão, trilha de evidência e arquivamento executado. Não inferir que o evento temporal por si só arquiva. |
| AUD-AC04-06 — Seller pode solicitar retirada/cancelamento; SUB apenas transmite com mandato verificável; autoridade para validar/executar CANCELED não concedida. | TRACE-QA §30.1 linha 8; Blueprint rev.19 §31.7 linhas 1–3; §21 SOP-03; AC-04 §34.6 linha 1; DEC-CEO D01 linhas 1–2 e 6; D04 linhas 1–5. | **Suporte textual com ressalva.** O Seller pode solicitar retirada; cancelamento pré-publicação exige autoridade validada ou procedimento administrativo futuro autorizado. | A afirmação sobre SUB e mandato verificável é registrada em TRACE-QA §30.1, mas não foi localizada nomeação ou mandato SUB em fonte primária. Não há procedimento administrativo aprovado, autoridade designada nem caso CANCELED executado. |
| AUD-AC04-07 — retorno PAUSED/SUSPENDED→IN_REVIEW exige BRA distinta, revalidação e evidência; reentrada não libera bloqueio. | TRACE-QA §30.1 linha 9; Blueprint rev.19 §31.3 linhas 7–8; §21 SOP-03; DEC-CEO D01 linha 5 e D04 linhas 2–4; AC-04 §34.6 linha 1. | **Parcialmente suportado.** O Blueprint exige risco resolvido/evidência revisada; D01 exige autoridade distinta para liberar bloqueio; D04 impede reativação automática. | “BRA” como função distinta e seu mandato específico aparecem na disposição de auditoria, mas a fonte primária lida não comprova nomeação, delegação ou procedimento aprovado de BRA. Não há caso de reentrada/liberação executado. |
| AUD-AC04-10 — valid_until e timezone explícitos; fail-closed sem relógio/timezone verificável; Operator como A lógico temporal P07 no desenho, sem titular/automação designados. | TRACE-QA §30.1 linha 12; Blueprint rev.19 §31.8 linhas 1–3; DEC-CEO D03 linhas 1–5 e D06 linhas 1–5; AC-04 §34.6 linha 1. | **Requisito temporal suportado; atribuição operacional apenas proposta.** O Blueprint especifica validade, timezone, fail-closed e revalidação; D06 registra 55 cenários NOT_RUN. | Não há relógio/fonte temporal implementados, logs, política operacional de timezone, testes, idempotência ou automação. “Operator A lógico” não é A operacional nomeado nem autorização para automatizar. |
### 35.2 Conflitos, tensões e ambiguidades identificados
1. **RACI com múltiplos A indicados (tensão material a resolver):** Blueprint §34.4 linhas 9–11 apresenta CEO A** e Business Owner A* em linhas de avaliação de risco/incidente, aprovação/publicação e retirada/arquivamento. Os asteriscos e a nota da linha 13 indicam papéis futuros não atribuídos, e a mesma seção proíbe múltiplos A efetivos; ainda assim, a leitura conjunta não demonstra uma única accountability efetiva por processo. D02 exige exatamente um A efetivo e mantém A/R operacional UNASSIGNED. Exige reconciliação explícita antes de qualquer ratificação; não tratar a matriz como RACI operacional válida.
2. **RACI histórica versus RACI AC-04:** Blueprint §18 linhas 2 e 7–15 usa MKT-OPS, HUMANOVA e TRUST; §34.4 usa Platform Owner, Business Owner, Operator e Reviewer/Risk. Ambas se declaram provisórias/futuras, mas não foi localizada uma tabela de equivalência formal que explique migração de nomes, escopo e autoridade. Não presumir que MKT-OPS = Business Owner ou Operator, nem que HUMANOVA/TRUST herdaram funções.
3. **PAUSED versus SUSPENDED/bloqueio D03:** Blueprint §31.3 linha 6 descreve PUBLISHED→PAUSED por pausa autorizada e PUBLISHED→SUSPENDED por risco; TRACE-QA §30.1 linha 6 e D01/D03 impedem usar gatilho D03 como autoridade discricionária para PAUSED ou como autorização de ativação. A separação conceitual está registrada, mas o ator, evento e mecanismo de cada transição ainda não estão operacionalmente definidos.
4. **Reentrada versus liberação de bloqueio:** Blueprint §31.3 linhas 7–8 admite retorno a IN_REVIEW após risco resolvido/evidência revisada; D01 exige autoridade distinta para liberar bloqueio e D04 impede reativação automática. A transição para IN_REVIEW não pode ser interpretada como liberação, republicação ou reativação. Falta especificar e evidenciar o ato separado de liberação.
5. **EXPIRED→ARCHIVED:** Blueprint §31.3 linha 11 e §31.7 linha 3 condicionam arquivamento a retirada validada. §31.8 linha 1 determina EXPIRED e bloqueio quando valid_until é atingido. Não há conflito se as condições forem cumulativas; seria contraditório arquivar automaticamente apenas pela expiração. Essa interpretação automática fica expressamente rejeitada.
6. **PUB/SUB/BRA e demais siglas de função:** TRACE-QA §30.1 atribui funções conceituais a PUB, SUB e BRA, mas as fontes lidas não contêm nomeações, mandatos ou delegações efetivas para esses papéis. AC-04 §34.4 e §34.6 mantém funções com asterisco sem atribuição. Tratar tais funções como proposta/necessidade de desenho, nunca como atores disponíveis.
7. **Operator como A lógico temporal:** TRACE-QA §30.1 linha 12 descreve Operator como A lógico de execução temporal P07, enquanto D02 exige A/R operacional formalmente designado e a própria disposição declara titular/automação não designados. Não é contradição se “A lógico” for estritamente conceitual; é ambiguidade material se lido como accountability efetiva. Manter UNASSIGNED até decisão e nomeação formal.
### 35.3 Afirmações não comprovadas ou não sustentadas pelas fontes lidas
- **Não comprovado:** existência de PUB, SUB, BRA, Operator, Business Owner, Reviewer ou autoridade PAUSED efetivamente nomeados, habilitados ou delegados. As fontes descrevem funções-alvo ou registram ausência de nomeação.
- **Não comprovado:** execução real de qualquer uma das sete transições/decisões, publicação autorizada, cancelamento, arquivamento, retorno a IN_REVIEW, liberação de bloqueio ou expiração automática.
- **Não comprovado:** segregação de funções efetivamente aplicada, ausência de conflito, revisão independente, parecer independente ou validação semântica final da RACI.
- **Não comprovado:** comportamento de relógio, timezone, automação temporal, logs, idempotência, concorrência, fail-closed implementado ou resultados de testes. D06 mantém T01–T40 e G01–G15 NOT_RUN.
- **Não comprovado:** que a proposta AC-04 v0.3.2 ou AC-09 v0.1 tenha sido aprovada, convertida em política vigente ou delegue poderes. TRACE-QA §30.7 linhas 1–2 as classifica expressamente como propostas não aprovadas.
- **Não comprovado:** conformidade jurídica, tributária, privacidade, segurança ou adequação jurisdicional. D05 mantém essas dependências abertas.
### 35.4 Resultado e disposição
A rastreabilidade claim-to-source foi documentada para os sete achados. O suporte textual é forte para os requisitos de reserva CEO, condicionamento de transições, retirada validada e validade temporal; é parcial para atribuições lógicas de Business Owner/Reviewer/Operator e para as funções PUB/SUB/BRA. Foram identificadas tensões de RACI, nomenclatura e separação entre transição, bloqueio e liberação. Nenhuma lacuna de execução foi convertida em evidência positiva.
**Estado:** DOCUMENTARY TRACEABILITY APPENDED — revisão independente pendente. AUD-AC04-01, 03, 04, 05, 06, 07 e 10 permanecem sem fechamento; AC-04 v0.3.2 e AC-09 v0.1 continuam não aprovadas; P14 permanece UNASSIGNED / HOLD e DEC-P14 NOT_DECIDED_YET.
**Preservação e limites:** fontes originais e D01–D06 não alterados; append-only; nenhum reviewer nomeado; nenhum teste executado; nenhuma implementação, implantação, integração, configuração externa, ativação operacional, contratação, despesa, serviço pago ou Neon. Esta seção não constitui aprovação nem autorização.
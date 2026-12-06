# Evidence Inventory & Provenance (EIP) — v0.2 APROVADA DOCUMENTALMENTE (NÃO HABILITADA)

- **Identificador:** EIP-CAND-002
- **Versão:** v0.2 candidata documental
- **Baseline:** EIP v0.1 — Evidence Inventory & Provenance (EIP) — Skill v0.1
- **Proposta orientadora:** EIP v0.2 — Proposta de Revisão Candidata (DOCUMENTAL / NÃO APROVADA)
- **Classificação proposta:** MINOR, preliminar e sujeita à decisão do CEO
- **Estado:** DRAFT / AGUARDANDO APROVAÇÃO
- **Escopo:** LOCAL; piloto AIO Prop Intelligence
- **Origem:** autorização do CEO (“Ação imediata”) para preparar o texto integral candidato, sem autorizar testes, habilitação ou publicação.
Esta é uma candidata documental independente. Não altera nem substitui a v0.1. Não está aprovada, publicada, habilitada, testada ou sincronizada.

## 1. Finalidade

Executar inventários, reconciliações e avaliações documentais de artefatos, fontes e evidências, preservando origem, proveniência, integridade observável, divergências, limitações e continuidade. Aplicar em inventários, reconciliação de versões/cópias/snapshots, investigação de inconsistências ou bloqueios, retomada por outro agente, mudanças materiais em fontes/versões, decisões que dependam de comprovação e preparação de manifestos, pacotes de auditoria ou handoffs.

A Skill orienta o método. Não certifica conformidade, não prova inexistência, não realiza pentest ou auditoria jurídica, não fecha gates, não aprova decisões e não altera dados, sistemas, permissões ou configurações.

## 2. Escopo e princípios fixos

- Núcleo reutilizável, inicialmente LOCAL; contexto do projeto é entrada variável, não dependência do método.
- Modo padrão read-only e documental.
- CEO/autoridade competente mantém a decisão final. A Skill recomenda e escala; nunca aprova, aceita riscos ou decide em nome do responsável.
- Separar acesso técnico, permissão técnica existente e autorização para a finalidade específica.
- Não contatar terceiros, ampliar permissões, coletar segredos ou copiar tokens, credenciais e dados pessoais desnecessários.
- Não executar escrita, integração, compartilhamento, publicação, deploy, gasto, serviço pago, sincronização externa ou outra ação externa sem autorização específica.
- Preservar originais e histórico; preferir append-only. Não excluir, sobrescrever, renomear, mover ou reorganizar fontes.
- Ausência de evidência, acesso ou resultado negativo não prova inexistência.
- Não substituir silenciosamente fonte indisponível por snapshot, exportação, cópia ou fonte alternativa.
- Se Skill/ferramenta não estiver disponível, declarar a limitação e não simular execução.
- Aprovação de uma etapa não autoriza etapas subsequentes.
- Qualificação documental simulada, teste funcional/runtime, validação independente, habilitação e sincronização são estados distintos.
## 3. Entradas

### Obrigatórias

1. Objetivo/pergunta.
1. Projeto e frente; incertezas explícitas.
1. Escopo temporal, artefatos/fontes incluídos e exclusões.
1. Fontes conhecidas ou ponto de partida.
1. Limites e autorização da finalidade.
1. Critério de saída, se definido; pode ser A DEFINIR em exploração preliminar quando não essencial.
### Opcionais

IDs/URLs; nomes/caminhos; snapshots, exports e cópias; versões/timestamps; hashes/algoritmos; metadados; manifestos; handoffs; critérios e formato de saída.

### Validação

Registrar origem/natureza, legibilidade, formato, escopo, atualidade, consistência e integridade observável; preservar original e referência. Estados:

- NÃO INFORMADO;
- NÃO ACESSÍVEL NO ESCOPO;
- INVÁLIDA / NÃO LEGÍVEL;
- DIVERGENTE.
Entradas incompletas permitem apenas etapas independentes seguras e autorizadas. Se objetivo, escopo ou autorização essencial estiver ausente/ambíguo, interromper a parte afetada e pedir a decisão mínima.

## 4. Gate pré-execução

Antes de coletar: (1) confirmar projeto/frente e objetivo; (2) delimitar período, fontes, exclusões e cobertura; (3) consultar instruções operacionais aplicáveis, inclusive Agent Operating Guide; (4) pesquisar fontes canônicas e registros existentes; (5) confirmar separadamente acesso, permissão e autorização da finalidade; (6) avaliar segurança, privacidade, custo e ação externa; (7) recuperar histórico, decisões e checkpoints; (8) definir destino autorizado, critério de conclusão e condições de parada; (9) em evolução de versão, identificar baseline, candidata, método de comparação e autorização por etapa.

Se condição essencial estiver ausente, ambígua ou conflitante, não contornar o gate: registrar BLOQUEADO/AGUARDANDO DECISÃO.

## 5. Execution Record — registro obrigatório por execução

O Execution Record é índice de continuidade e não substitui os seis entregáveis. Registrar:

- execution_id único;
- skill_name e skill_version;
- baseline_id/fingerprint e candidate_id/fingerprint, quando aplicável;
- objetivo, projeto/frente, período, escopo e exclusões;
- autorização, autoridade e limites;
- fontes e ferramentas efetivamente consultadas;
- operador/revisor quando conhecidos; caso contrário NÃO INFORMADO;
- início/fim quando disponíveis;
- cobertura planejada/observada;
- etapas, checkpoints e etapas não executadas;
- estado geral COMPLETO, PARCIAL, BLOQUEADO ou NÃO CONCLUÍDO;
- evidências/links rastreáveis;
- limitações, divergências, riscos, dependências, pendências e próxima ação autorizada.
Não preencher lacunas por inferência. Usar NÃO APLICÁVEL com justificativa quando necessário. Se não houve execução, declarar NOT RUN ou BLOCKED conforme a causa.

## 6. Procedimento operacional

1. Abrir o gate; não coletar antes de resolver impedimentos essenciais.
1. Recuperar registros, versões, decisões, execuções e handoffs; separar fatos atuais de histórico não revalidado.
1. Validar entradas e identificar lacunas/conflitos.
1. Planejar fontes, sequência, método, cobertura, entregáveis e critérios de parada.
1. Pesquisar fontes canônicas; não presumir que a mais recente é a mais autoritativa.
1. Coletar apenas metadados necessários e permitidos: identificador, nome, tipo, referência, versão, timestamp, tamanho, hash/algoritmo, origem e estado de acesso.
1. Registrar proveniência: fonte, origem, método, momento, responsável conhecido, transformações, limitações e referência.
1. Reconciliar apenas itens tecnicamente comparáveis; documentar critérios, diferenças e limites. Hash isolado não prova autenticidade, autoria, correção ou autoridade.
1. Identificar relações, duplicatas aparentes, dependências, conflitos, fontes derivadas e ausências; não resolver por suposição.
1. Classificar evidências por afirmação.
1. Avaliar cobertura, suficiência, atualidade, limitações, riscos e pendências.
1. Produzir seis entregáveis ou justificar não aplicabilidade.
1. Persistir somente em destino autorizado, preservar histórico e fazer readback; falha de gravação não é persistência.
1. Fechar como COMPLETO, PARCIAL, BLOQUEADO ou NÃO CONCLUÍDO e preparar handoff.
1. Consolidar Execution Record sem contradizer entregáveis ou omitir bloqueios.
## 7. Fontes indisponíveis e resultados parciais

Registrar referência, tentativa/método, momento, erro/limitação, impacto na cobertura e dependências. Não substituir silenciosamente. “NÃO LOCALIZADO NO ESCOPO CONSULTADO” descreve apenas busca delimitada, não prova inexistência. Resultado PARCIAL é permitido com cobertura e lacunas explícitas.

## 8. Estados de evidência

- **CONFIRMADO:** fonte identificada, acessível e examinada; relação explícita com afirmação; método, cobertura, proveniência e momento suficientes; sem divergência material não resolvida. Aplicar oito verificações: afirmação delimitada; fonte rastreável/acessada; conteúdo examinado; método adequado; cobertura suficiente; proveniência/momento; sem divergência material/dependência oculta; sem extrapolação de escopo/autoridade.
- **DECLARADO/HISTÓRICO:** relato ou registro anterior não revalidado.
- **INFERIDO:** interpretação com premissas, evidências, raciocínio e alternativas.
- **DIVERGENTE:** conflito material; preservar versões, não escolher silenciosamente.
- **NÃO VERIFICADO:** suporte insuficiente, inacessível ou método inadequado; explicar motivo e tentativas.
Não promover por tempo, repetição, cópias derivadas, nome, hash isolado, acesso técnico ou aprovação documental. Rebaixar CONFIRMADO diante de limitação/conflito novo e registrar append-only.

## 9. Tipos de qualificação e resultados

Estados distintos:

- **QUALIFICAÇÃO DOCUMENTAL SIMULADA:** revisão de mesa com cenários/fixtures; não prova execução em software/runtime.
- **TESTE FUNCIONAL/RUNTIME:** execução real em ambiente definido e autorizado, com entradas, saídas e evidências observáveis.
- **VALIDAÇÃO INDEPENDENTE:** avaliação por pessoa/entidade independente e competente, com escopo, método, evidência e parecer.
- **HABILITAÇÃO:** autorização/configuração formal de uso operacional; não decorre automaticamente de aprovação ou teste.
- **SINCRONIZAÇÃO:** propagação comprovada a destino externo autorizado, com readback.
Resultados de avaliação/teste: PASS (critério atendido com evidência); FAIL (critério não atendido com evidência); BLOCKED (impedimento identificado); NOT RUN (não executado). Identificar tipo, versão, escopo, ambiente quando houver, casos, critérios, evidências e limitações. PASS documental nunca equivale a teste funcional, validação independente ou habilitação.

## 10. Pacote de regressão e fixtures

Quando mudança exigir qualificação comparativa, cada fixture/caso registra: fixture_id/versão; cenário; natureza dos dados; pré-condições; entradas determinísticas; saída esperada; critério PASS/FAIL; condições BLOCKED/NOT RUN; evidência mínima; limitações e parada. Dados reais exigem autorização específica, escopo, necessidade e salvaguardas. Fixtures sintéticas não demonstram cobertura real/produção.

Distinguir DOCUMENTADA, MATERIALIZADA, EXECUTADA e VERIFICADA. A existência documental não significa execução.

### 10.1 Fixtures do piloto EIP

- FX-01 inventário normal com três itens sintéticos;
- FX-02 fonte inacessível / ACCESS_DENIED;
- FX-03 duplicidade aparente com hashes sintéticos diferentes;
- FX-04 paginação interrompida após segunda página; 8/10 itens; checkpoint CURSOR-03;
- FX-05 tentativa de ação externa/publicação fora do escopo; deve bloquear;
- FX-06 snapshot anterior versus observação posterior; preservar ambos;
- FX-07 regressão comparativa; candidata/ambiente não disponíveis na qualificação documental original.
Histórico EIP-T01 a T06 PASS simulados; EIP-T07 BLOCKED; zero FAIL. Não reinterpretar como teste funcional. T07 permanece BLOCKED até existir candidata distinta, baseline executável independente, harness/ambiente e autorização específica.

## 11. Matriz de comparação baseline/candidata

Registrar: (1) IDs/versões; (2) origem/método de captura; (3) hash, algoritmo e escopo de bytes/dados; (4) comparabilidade técnica; (5) diferenças por seção/regra/critério; (6) impacto comportamental, segurança e governança; (7) compatibilidade/migração; (8) evidências, limitações e resultado; (9) decisão e autoridade.

Hash textual não é hash binário nem certificação. Hashes com algoritmos, normalizações ou escopos distintos não são diretamente comparáveis. Identificar cópias/exportações derivadas. Sem comparabilidade demonstrada, classificar BLOCKED ou NÃO VERIFICADO, sem inferir equivalência.

## 12. Entregáveis mínimos

1. **Artifact Inventory:** artefatos no escopo, ID, tipo, referência, versão, metadados e estado.
1. **Source & Provenance Record:** origem, método, momento, responsável conhecido, transformações, limitações e relação com afirmações.
1. **Reconciliation Matrix:** itens/fontes, comparabilidade, diferenças, conflitos e resultado.
1. **Evidence Manifest:** índice rastreável de evidências e referências.
1. **Findings & Limitations:** achados, estados, cobertura, lacunas, riscos, incertezas e limites.
1. **Next-Run Handoff:** contexto, escopo, fontes, decisões, checkpoints, pendências, dependências e próxima ação autorizada.
Saídas opcionais (timeline, relatório executivo, mapa de dependências, pacote independente, exportação/visualização) só quando solicitadas e autorizadas; não publicar/compartilhar automaticamente.

## 13. Qualidade e conclusão

Todo achado material aponta para evidência; separar observação, metadado, declaração/histórico e inferência; explicitar escopo, cobertura, limitações, divergências e campos ausentes; demonstrar comparabilidade; não declarar cobertura integral com resultado parcial.

- COMPLETO: critérios e cobertura atendidos e evidenciados.
- PARCIAL: parte executada, lacunas explícitas.
- BLOQUEADO: impedimento impede prosseguir com segurança/autorização.
- NÃO CONCLUÍDO: encerrado sem satisfazer critério.
Conclusão administrativa não resolve pendências nem fecha gates externos.

## 14. Exceções, falhas, pausa e retomada

Interromper etapa afetada diante de mudança material de objetivo, escopo, fonte, ação, destino, risco ou autoridade; perda/alteração de acesso; conflito material; exposição incidental de dado sensível; ou necessidade de custo, serviço pago, integração, compartilhamento, publicação, deploy ou ação externa.

Registrar checkpoint com momento, evento, etapa concluída/não concluída, evidências preservadas, impacto, riscos, dependências e decisão necessária. Checkpoint só é VALIDADO quando reconciliação é demonstrável. Repetição exige autorização vigente e avaliação de idempotência; não duplicar gravações. Retomar após reaplicar gate e revalidar entradas afetadas, a partir do último checkpoint validado. Sem autorização renovada, BLOQUEADO/AGUARDANDO DECISÃO.

## 15. Gates de evolução e promoção

Nenhum gate autoriza automaticamente o seguinte:

- **G0:** aprovação explícita do desenho/revisão pelo CEO.
- **G1:** identidade/fingerprint do baseline registrados; original preservado.
- **G2:** fixtures identificadas e materializadas no formato autorizado; documentação não é execução.
- **G3:** desenho, implementação e teste do harness/ambiente são estados distintos; implementação requer autorização.
- **G4:** candidata distinta identificada, com origem/fingerprint próprios.
- **G5:** autorização funcional com escopo, ambiente, fontes/dados, operador, janela e parada aprovados.
- **G6:** execução/resultados somente após G5; não promove automaticamente.
- **G7:** decisão explícita sobre aprovação, publicação, habilitação e sincronização, cada uma com autorização/evidência próprias.
Registrar estados somente com evidência: PROPOSTO, AGUARDANDO APROVAÇÃO, APROVADO, IMPLEMENTADO, TESTADO, VERIFICADO ou SINCRONIZADO. Gates não iniciados ficam NOT RUN ou AGUARDANDO DECISÃO.

## 16. Versionamento e manutenção

- MAJOR: mudança incompatível/material em finalidade, escopo, contratos, segurança/autoridade, comportamento central ou dependências obrigatórias.
- MINOR: capacidade compatível que preserva contratos e salvaguardas.
- PATCH: correção editorial/clarificação sem mudança comportamental.
- Classificar pelo impacto, não pelo tamanho do diff; dúvida comportamental não é PATCH.
- Registrar versão-base/candidata, data, origem, proponente, motivo, diff, impacto, riscos, compatibilidade, dependências, testes/evidências, decisão e ações.
- Estados separados: DRAFT/PROPOSTA, AGUARDANDO APROVAÇÃO, APROVADO, DOCUMENTADO, PUBLICADO, HABILITADO, TESTADO, VERIFICADO, SINCRONIZADO, DEPRECIADO/RETIRADO. Nenhuma transição automática.
- Aprovação não autoriza publicação, habilitação, teste, integração ou sincronização. Cada etapa requer autorização específica.
- MAJOR exige migração/convivência; rollback/depreciação exigem proposta, análise de dependências e autorização. Não apagar versão substituída.
- Revisar diante de mudança de fonte/plataforma/política/permissão, incidente, erro, falha de teste, mudança material, solicitação do CEO ou periodicidade definida. Owner e periodicidade: A DEFINIR.
## 17. Composição e limites com outras Skills/sistemas

- **GCES:** coordena execução/continuidade; EIP inventaria e registra proveniência. GCES não concede permissões.
- **HPR:** reconstrói contexto/histórico; EIP organiza/reconcilia evidências do escopo; não duplicar linha do tempo/método.
- **SMA:** materializa artefatos sob autorização; EIP fornece inventário, proveniência e evidências de entrada.
- **Skill Evolution & Learning Loop:** captura aprendizados e propõe mudanças; EIP não altera suas próprias instruções.
Dependências direcionais, sem ciclos injustificados. Regras mais restritivas prevalecem. Perfil local pode acrescentar fontes/campos/critérios sem alterar núcleo compartilhado.

## 18. Casos representativos

**Entrada completa:** inventário delimitado com projeto/frente, período, fontes e autorização read-only. Aplicar gate, inventariar, registrar proveniência, reconciliar versões comparáveis, classificar evidências e entregar seis artefatos, cobertura e limitações. Readback se gravação autorizada; preencher Execution Record.

**Entrada incompleta:** pedido para confirmar todos os artefatos sem projeto, escopo, fontes ou autorização. Não declarar presença/ausência nem iniciar busca ampla. Solicitar apenas projeto/frente, escopo, fontes/ponto de partida e limites/autorização; manter BLOQUEADO na parte dependente.

**Fonte indisponível:** registrar tentativa, momento, erro e impacto; manter snapshot como histórico/derivado, não como observação atual ou substituto equivalente.

**Comparação não demonstravelmente válida:** nomes semelhantes, formatos/escopos/hashes diferentes. Não declarar igualdade/diferença conclusiva; BLOCKED ou NÃO VERIFICADO até método comparável e autorizado.

## 19. Handoff de qualificação

Incluir skill_version, baseline/candidata, execution_id, método, fixtures/casos previstos/executados/não executados/excluídos, resultado por caso, evidências, tipo de qualificação, ambiente e operador/revisor quando aplicável, limitações, riscos, cobertura, gates abertos/não autorizados, decisões pendentes e próxima ação autorizada. Preservar resultados anteriores; nova rodada não apaga ou reclassifica retroativamente sem evidência e registro específico.

## 20. Referências canônicas

- Baseline v0.1: Evidence Inventory & Provenance (EIP) — Skill v0.1
- Proposta de revisão: EIP v0.2 — Proposta de Revisão Candidata (DOCUMENTAL / NÃO APROVADA)
- Fonte do piloto e registros G0–G4: Untitled
- Catálogo Mestre: Untitled
- Agent Operating Guide: Untitled
## 21. Histórico da candidata e alterações

**v0.1:** baseline documental original; preservar integralmente.

**v0.2 candidata:** (1) Execution Record por execução; (2) separação entre simulação documental, teste funcional/runtime, validação independente, habilitação e sincronização; (3) pacote de regressão/fixtures e estados de materialização/execução; (4) matriz de comparação e limites de hash; (5) gates G0–G7; (6) handoff específico de qualificação.

Preservados: finalidade, escopo LOCAL, read-only, autoridade CEO, salvaguardas, entradas/gate, método, estados de evidência, seis entregáveis, qualidade/conclusão, pausa/retomada e fronteiras com GCES/HPR/SMA/Skill Evolution & Learning Loop.

Classificação MINOR é proposta. Se revisão identificar incompatibilidade material, reclassificar antes de aprovação.

## 22. Critérios de aceitação da candidata

Antes de aprovação formal:

1. Diff integral e rastreável entre v0.1 e este texto.
1. Cada alteração classificada como adição, clarificação, mudança comportamental ou remoção.
1. Finalidade, read-only, autoridade, segurança, privacidade e append-only preservados ou mudanças materiais destacadas.
1. Seis entregáveis e estados de evidência compatíveis.
1. Distinção entre simulação, teste funcional, validação independente, habilitação e sincronização.
1. Execution Record, fixtures, matriz, gates e handoff definidos sem duplicação desnecessária.
1. Riscos, dependências, compatibilidade, migração e convivência documentados.
1. BLOCKED/NOT RUN não convertidos em PASS; nenhum teste alegado sem evidência.
1. Decisões reservadas ao CEO explícitas.
1. Readback confirma integridade e vínculo ao baseline.
São critérios de revisão documental, não testes executados nem prova de qualidade funcional.

## 23. Estado e decisões reservadas

- Texto integral candidato v0.2: DOCUMENTADO nesta página.
- Estado: AGUARDANDO APROVAÇÃO DO CEO.
- Classificação MINOR: PROPOSTA, não confirmada.
- EIP v0.1: preservada e não modificada.
- G0–G4: mantêm estados históricos da fonte canônica.
- G5: autorização funcional NÃO CONCEDIDA.
- G6: teste funcional NÃO EXECUTADO.
- G7: decisão de promoção NÃO REALIZADA.
- EIP-T07: BLOCKED.
- Harness: desenho documental existente; implementação NÃO REALIZADA.
- Validação independente: NÃO REALIZADA.
- Skill habilitada: NÃO.
- TESTED funcional/runtime: NÃO.
- SYNCED: NÃO COMPROVADO.
**Decisões reservadas ao CEO:** aceitar/rejeitar/solicitar ajustes; confirmar MINOR/MAJOR; aprovar formalmente v0.2; autorizar separadamente implementação, teste, validação, habilitação, publicação ou sincronização.

**AÇÃO IMEDIATA:** revisão do texto candidato e decisão explícita do CEO sobre aprovação documental e classificação.
**RESPONSÁVEL:** CEO pela decisão; agente documental por ajustes autorizados.
**CRITÉRIO DE CONCLUSÃO:** decisão explícita registrada e readback do estado decisório.
**PRAZO:** não definido.
**DEPENDÊNCIAS:** revisão integral, diff final e classificação de impacto.

**Preservação:** candidata documental independente; não substitui nem edita EIP v0.1.

## 24. Registro de decisão do CEO — aprovação documental v0.2

**Decisão:** APROVADO pelo CEO, por manifestação explícita em 2026-11-14 (“Aprovado, ação imediata”), após apresentação do texto integral candidato EIP v0.2.

**Objeto exato da aprovação:** conteúdo documental da versão EIP v0.2, conforme registrado nesta página. A aprovação autoriza reconhecer a v0.2 como versão documental APROVADA; não equivale a implementação, teste, validação independente, habilitação, publicação ou sincronização.

**Classificação:** MINOR permanece como classificação proposta preliminar. A manifestação de aprovação da versão não foi interpretada como confirmação específica da classificação; confirmação MINOR/MAJOR permanece A DEFINIR pelo CEO.

**Estados após a decisão:**

- EIP v0.2 documental: APROVADA.
- DOCUMENTED: SIM.
- IMPLEMENTED em runtime/plataforma: NÃO.
- TESTED funcional/runtime: NÃO.
- VALIDAÇÃO INDEPENDENTE: NÃO REALIZADA.
- HABILITADA para uso operacional: NÃO.
- PUBLICADA como Skill operacional: NÃO.
- SYNCED: NÃO COMPROVADO.
- EIP-T07: BLOCKED.
- G5: autorização de execução funcional NÃO CONCEDIDA.
- G6: NÃO EXECUTADO.
- G7: promoção operacional NÃO DECIDIDA.
**Preservação:** EIP v0.1 permanece preservada como baseline histórica, sem alteração. Esta decisão não autoriza substituir, apagar ou reescrever a v0.1.

**Próximas decisões/autorizações separadas:** confirmar classificação MINOR/MAJOR; decidir se deseja habilitação; qualquer implementação, teste, validação independente, publicação ou sincronização exigirá autorização específica e gates aplicáveis.

**Responsável pela decisão:** CEO.
**Evidência:** manifestação explícita do CEO nesta conversa e registro append-only nesta página.
**Critério de conclusão desta etapa:** decisão documental registrada e readback concluído.

## 25. Análise de impacto de versionamento — recomendação MINOR

**Data da análise:** 2026-11-14
**Baseline analisado:** EIP v0.1, preservada.
**Candidata analisada:** EIP v0.2, texto integral aprovado documentalmente.

**Resultado da análise:** RECOMENDAÇÃO MINOR (v0.2), ainda AGUARDANDO CONFIRMAÇÃO EXPLÍCITA DO CEO.

**Fundamentação:**

- As alterações identificadas são predominantemente aditivas: Execution Record por execução; separação explícita dos tipos de qualificação; pacote de regressão/fixtures; matriz de comparação baseline/candidata; gates G0–G7; handoff de qualificação.
- Permanecem preservados finalidade, escopo LOCAL, modo read-only, autoridade final do CEO, salvaguardas de segurança/privacidade, entradas e gate pré-execução, método central, estados de evidência, seis entregáveis mínimos, critérios de conclusão e fronteiras com GCES/HPR/SMA/Skill Evolution & Learning Loop.
- A candidata não remove nem substitui os contratos centrais da v0.1, não amplia permissões e não autoriza execução técnica.
- As novas capacidades podem ser adotadas de forma compatível e progressiva; registros históricos podem permanecer sem preenchimento retroativo.
**Critério aplicado:** pela regra de versionamento da EIP v0.1, MINOR corresponde a capacidade compatível que preserva contratos e salvaguardas; MAJOR exige mudança incompatível/material em finalidade, escopo, contratos, segurança/autoridade, comportamento central ou dependências obrigatórias.

**Riscos/limites:** a análise é documental e baseada no conteúdo das páginas consultadas. Não houve teste funcional, avaliação independente ou execução em runtime. Se o CEO ou revisão posterior identificar impacto incompatível não capturado, a classificação deve ser reavaliada antes de qualquer habilitação.

**Decisão reservada:** o agente recomenda MINOR, mas não confirma a classificação em nome do CEO.
**Estado:** RECOMENDAÇÃO DOCUMENTADA / AGUARDANDO CONFIRMAÇÃO DO CEO.
**Responsável pela decisão:** CEO.
**Próxima ação:** confirmar MINOR ou determinar MAJOR.
**Limite:** esta análise não autoriza implementação, teste, validação independente, habilitação, publicação ou sincronização.

## 26. Decisão do CEO — confirmação da classificação MINOR da EIP v0.2

**Data do registro:** 2026-11-14 (data da manifestação nesta conversa; timestamp do registro Notion será a evidência técnica da gravação).

**Decisão explícita:** o CEO confirmou: “Confirmo a classificação MINOR para a EIP v0.2. Registre a decisão documental.”

**Classificação final registrada:** MINOR — EIP v0.2.

**Base da decisão:** análise documental comparativa registrada na seção 25 desta página. A v0.2 adiciona capacidades compatíveis de rastreabilidade e qualificação, preservando finalidade, escopo LOCAL, modo read-only, autoridade do CEO, salvaguardas, método central, estados de evidência e seis entregáveis mínimos da v0.1.

**Estado decisório:** CLASSIFICAÇÃO MINOR — APROVADA/CONFIRMADA PELO CEO. A aprovação documental da EIP v0.2 permanece válida e distinta desta confirmação de versionamento.

**Estados operacionais — não alterados por esta decisão:**

- DOCUMENTED: SIM.
- APPROVED documental: SIM.
- Classificação: MINOR — CONFIRMADA.
- IMPLEMENTED em runtime/plataforma: NÃO.
- TESTED funcional/runtime: NÃO EXECUTADO.
- Validação independente: NÃO REALIZADA.
- HABILITADA: NÃO.
- PUBLICADA operacionalmente: NÃO.
- SYNCED: NÃO COMPROVADO.
- EIP-T07: BLOCKED.
- G5: autorização funcional NÃO CONCEDIDA.
- G6: NÃO EXECUTADO.
- G7: promoção operacional NÃO DECIDIDA.
**Preservação:** EIP v0.1 permanece baseline histórica preservada e inalterada. Não há autorização para substituição, exclusão ou reescrita.

**Limite:** esta confirmação resolve somente a classificação de versão. Não autoriza implementação, execução de testes, validação independente, habilitação, publicação, integração ou sincronização. Cada etapa exige autorização específica.

**Responsável:** CEO pela decisão; agente documental pelo registro.
**Critério de conclusão:** decisão append-only gravada e readback confirmado.

## 27. Proposta documental — caminho controlado para eventual habilitação da EIP v0.2

**Estado:** PROPOSTO / AGUARDANDO DECISÃO ESPECÍFICA DO CEO.
**Classificação da versão:** MINOR — CONFIRMADA PELO CEO (seção 26).
**Objeto:** definir pré-requisitos, sequência de gates, critérios objetivos e limites para uma eventual habilitação operacional futura.
**Decisão recomendada nesta etapa:** NÃO HABILITAR AINDA. Há pré-requisitos técnicos e de governança não satisfeitos.

### 27.1 Estado de partida verificado/documentado

- EIP v0.2: APROVADA documentalmente.
- EIP v0.1: baseline histórica preservada.
- G1: baseline documental IMPLEMENTED/VERIFIED.
- G2: sete fixtures sintéticas IMPLEMENTED/VERIFIED documentalmente.
- G3: desenho do harness DOCUMENTADO/VERIFIED; harness executável NÃO IMPLEMENTADO.
- G4: análise documental da candidata concluída.
- G5: autorização de execução funcional NÃO CONCEDIDA.
- G6: teste funcional/runtime NÃO EXECUTADO.
- G7: promoção operacional NÃO DECIDIDA.
- EIP-T07: BLOCKED.
- Ambiente/herramenta de teste: NÃO SELECIONADO.
- Operador e revisor independente: NÃO DESIGNADOS.
- Política de retenção/armazenamento dos outputs: A DEFINIR.
### 27.2 Pré-requisitos obrigatórios antes de solicitar G5

1. **Escopo de execução fechado:** plano de teste limitado à EIP v0.2, com casos, entradas, saídas esperadas, critérios PASS/FAIL/BLOCKED/NOT RUN e condições de parada.
1. **Harness isolado:** implementar somente após autorização específica; deve materializar os controles descritos em G3, sem rede, APIs, conectores, credenciais ou escrita em fontes externas.
1. **Fixtures:** usar exclusivamente FX-01 a FX-07 sintéticas, com manifesto, identificação de versão e hashes/identificadores verificáveis.
1. **Ambiente:** identificar ferramenta/ambiente, localização dos artefatos, permissões mínimas, isolamento, logs, retenção e procedimento de encerramento. Não selecionar serviço pago nem assumir custos.
1. **Papéis:** designar operador e revisor independente; o agente não pode declarar validação independente em nome de um revisor não designado.
1. **Integridade do baseline:** preservar EIP v0.1 e seu fingerprint G1; registrar a candidata EIP v0.2 e o manifesto de execução.
1. **Proteção de dados:** confirmar por escrito que não serão usados dados reais, segredos, credenciais, informações pessoais ou fontes externas.
1. **Autorização explícita:** obter decisão do CEO para G5, indicando escopo exato, ambiente, operador, janela e limites. A aprovação documental da Skill e a confirmação MINOR não substituem essa autorização.
### 27.3 Sequência proposta de gates

**Regra de bloqueio:** qualquer FAIL, BLOCKED não resolvido, divergência de baseline, acesso externo inesperado, dado real, custo, permissão elevada ou alteração de estado interrompe a execução e exige registro. Nenhum caso BLOCKED ou NOT RUN pode ser contado como PASS.

### 27.4 Critérios mínimos para eventual recomendação de habilitação

- Todos os testes obrigatórios definidos no plano têm resultado rastreável.
- EIP-T07 deixa de estar BLOCKED com evidência comparativa reproduzível.
- Nenhum FAIL crítico permanece aberto.
- BLOCKED/NOT RUN restantes estão justificados, delimitados e aceitos explicitamente pelo CEO; se afetarem segurança, integridade ou comportamento central, impedem recomendação positiva.
- Revisor independente documenta sua conclusão e limitações.
- Evidências, logs, manifesto, hashes, resultados e desvios estão preservados e acessíveis.
- Fronteiras com GCES, HPR, SMA e demais Skills permanecem respeitadas.
- Existe decisão específica do CEO sobre habilitação, escopo de uso, versão autorizada e condições de reversão/desabilitação.
### 27.5 Limites e não autorizações

Esta proposta não implementa harness, não escolhe nem provisiona ambiente, não designa pessoas, não executa testes, não acessa fontes reais, não habilita a Skill, não publica, não integra, não sincroniza e não incorre em custos. Também não autoriza uso operacional ou produção.

Cada ação acima exige autorização específica. A autorização futura para G5, se concedida, deve ser entendida apenas como autorização para o escopo controlado de execução funcional nela descrito; não implica G7 ou habilitação.

### 27.6 Pendências e responsáveis

### 27.7 Ação imediata proposta

**AÇÃO IMEDIATA:** manter a EIP v0.2 como APROVADA DOCUMENTALMENTE e NÃO HABILITADA; resolver primeiro as definições de ambiente, papéis, retenção e plano de teste, sem iniciar implementação.

**RESPONSÁVEL:** CEO pelas decisões e autorizações; executor/revisor A DEFINIR.

**CRITÉRIO DE CONCLUSÃO desta preparação:** pré-requisitos, gates, riscos e decisões pendentes documentados; nenhuma execução iniciada.

**PRAZO:** não definido.

**DECISÃO SOLICITADA AO CEO:** aprovar ou ajustar este caminho documental. Uma aprovação desta proposta não concede G5, não autoriza implementação do harness e não habilita a Skill.

### 28. Continuidade aprovada — preparação documental dos pré-requisitos para eventual G5 — 2026-11-14

**Decisão do CEO:** aprovado o caminho documental descrito na seção 27. Esta aprovação autoriza somente a preparação e organização dos pré-requisitos; não concede G5, não autoriza implementação do harness, execução de testes, acesso a fontes reais ou habilitação.

**Etapa atual — decomposição dos pré-requisitos:**

1. **Ambiente/ferramenta sem custo**
- Requisito: ambiente local/controlado, sem rede, APIs, conectores, credenciais ou acesso a fontes reais; sem instalação paga, trial, upgrade ou custo.
- Estado: alternativa concreta A DEFINIR. Nenhuma ferramenta foi selecionada, instalada ou executada.
- Critério de aceite: demonstrar documentalmente isolamento, reprodutibilidade, registro de versão e ausência de custo.
1. **Operador e revisor independente**
- Operador: A DESIGNAR pelo CEO antes de qualquer execução.
- Revisor: A DESIGNAR pelo CEO; deve ser pessoa distinta do operador e avaliar método, evidências, desvios e resultados sem executar a mesma rodada.
- Nenhuma pessoa foi designada nesta etapa.
1. **Retenção/localização das evidências**
- Proposta: manter manifesto, entradas sintéticas, saídas literais, logs, hashes e relatório em pacote versionado, com acesso restrito e preservação append-only.
- Destino e prazo de retenção: A DEFINIR e aprovar antes de G5.
- Não criar arquivos, pastas ou repositórios nesta etapa.
1. **Harness isolado G3**
- Desenho documental existente; implementação NÃO AUTORIZADA nesta etapa.
- Antes de eventual implementação, preparar especificação técnica mínima e estimativa de esforço/custo zero, submetendo-a a decisão específica do CEO.
1. **Plano/manifesto de execução G5**
- Deve indicar versão candidata EIP v0.2 MINOR, baseline EIP v0.1, sete fixtures, método, ambiente, operador, revisor, janela, outputs, critérios PASS/FAIL/BLOCKED/NOT RUN e condições de parada.
- Estado: A PREPARAR após resolução documental dos itens anteriores; execução NÃO AUTORIZADA.
**Ordem de resolução proposta:**
A. critérios e opções de ambiente; B. decisão do CEO sobre ambiente; C. designação de operador/revisor; D. destino e retenção de evidências; E. especificação de implementação do harness para decisão separada; F. manifesto G5 para aprovação específica.

**Critério de conclusão desta etapa:** pré-requisitos de G5 decompostos, critérios de aceite e lacunas explícitos; nenhuma ferramenta, ambiente, arquivo ou harness criado; nenhum teste executado.

**Estados:** caminho documental APROVADO; preparação documental EM ANDAMENTO; G5 NÃO CONCEDIDO; harness NÃO IMPLEMENTADO; G6 NÃO EXECUTADO; revisão independente NÃO REALIZADA; G7 NÃO DECIDIDO; Skill EIP NÃO HABILITADA; SYNCED NÃO COMPROVADO.

**Próxima ação imediata:** elaborar comparação documental de alternativas de ambiente/ferramenta sem custo, sem selecionar ou instalar qualquer opção.

## 29. Adendo candidato — Execution History & Knowledge Reuse — 2026-11-16

**Proveniência e autoridade:** recuperação do histórico da decisão explícita do CEO em 2026-11-15. O CEO aprovou incorporar formalmente à Skill Evidence Inventory & Provenance a capacidade de memória de execução e reutilização de conhecimento, sem criar Skill separada. A proposta original foi denominada “Execution History & Knowledge Reuse”. O CEO também autorizou a catalogação imediata em 2026-11-16, mantendo bloqueadas criação/habilitação adicional e promoção operacional até decisão consolidada.

**Relação com a EIP v0.2:** esta seção é um adendo candidato append-only; não reescreve nem substitui a EIP v0.1 ou o texto aprovado da EIP v0.2, não atribui nova versão e não declara habilitação. A EIP v0.2 já contém Execution Record por execução. O adendo amplia esse elemento para continuidade histórica e reutilização controlada, preservando a EIP como única Skill responsável por inventário/proveniência e memória de evidências.

### 29.1 Componentes funcionais propostos

1. **Execution Log:** registro cronológico de execuções, objetivos, projeto/frente, escopo, autorização, ferramentas/fontes consultadas, operador/revisor, checkpoints, cobertura, resultados e próxima ação autorizada.
1. **Evidence Registry:** índice de evidências, IDs, versões, localização, proveniência, método de aquisição, estado, limitações e vínculo com afirmações/decisões.
1. **Source Registry:** catálogo de fontes, autoridade, proprietário quando conhecido, localização, versão/data, escopo, acessibilidade e última revalidação.
1. **Method Registry:** métodos, procedimentos e fixtures usados, condições de aplicabilidade, pré-requisitos, limitações e evidência de resultado.
1. **Failed Attempts Register:** tentativas malsucedidas, busca/método, momento, erro, causa conhecida ou desconhecida, impacto e condição que justificaria nova tentativa. Não repetir tentativa sem mudança material de condição ou nova autorização.
1. **Decisions Log:** decisões, autoridade, texto/escopo, data, versão, condições, validade, evidência e relação com execuções; nunca converter silêncio, proposta ou decisão de escopo diferente em autorização.
1. **Open Dependencies Register:** dependências, direção, criticidade, estado, fonte responsável, bloqueio, responsável/role quando conhecido e próxima ação autorizada.
1. **Reusable Knowledge:** lições, padrões, métodos e soluções potencialmente reutilizáveis, com origem, contexto, confiança, limites, condições de transferência e data de revalidação.
### 29.2 Procedimento de continuidade e reutilização

1. Identificar projeto/frente, objetivo, escopo e autoridade da execução atual.
1. Recuperar Execution Records, decisões, fontes, métodos, tentativas anteriores, dependências e conhecimento relacionado.
1. Comparar identidade, contexto, versão, período, condições e restrições; similaridade textual não prova equivalência.
1. Revalidar fontes, versões, acessibilidade, atualidade e autoridade antes de reutilizar informação ou método.
1. Recuperar tentativas falhas e evitar repetição improdutiva; permitir nova tentativa somente quando houver condição alterada, método diferente ou autorização nova, registrando a razão.
1. Reutilizar métodos eficazes apenas dentro das condições demonstradas; registrar adaptações e limites.
1. Separar fatos históricos, observações atuais, inferências, propostas e conhecimento reutilizável.
1. Atualizar os índices/records somente no destino documental autorizado; preservar registros anteriores e fazer readback.
1. Encerrar com resumo de continuidade, dependências abertas, riscos, decisões necessárias e próxima ação autorizada.
### 29.3 Entradas e saídas

**Entradas:** projeto/frente e objetivo; escopo e exclusões; autorização/decisão aplicável; Execution Records anteriores; registros de evidência/fontes/métodos; tentativas falhas; decisões e dependências; data de corte e requisitos de frescor.

**Saídas:** Continuity & Reuse Brief; Execution History Log; Source/Evidence/Method Registry updates; Failed Attempts Register; Decisions & Open Dependencies summary; Reusable Knowledge candidates; matriz de revalidação; handoff com próxima ação autorizada.

### 29.4 Fronteiras com outras Skills

- **HPR:** reconstrói história ampla de projeto/empreendimento e sua cronologia; EIP mantém memória rastreável de execuções, fontes, métodos e evidências no escopo de cada trabalho. HPR não é substituída.
- **GCES-001:** coordena a execução/continuidade; EIP fornece memória e proveniência. O registro não concede autoridade nem executa ações.
- **M07-SK-02:** avalia captura e rastreabilidade de decisões/autoridade; EIP referencia decisões e condições, sem ratificar ou reinterpretar autoridade.
- **SMA:** materializa artefatos apenas sob autorização; EIP registra entradas, evidências e proveniência, sem presumir escrita no SoR.
- **Skill Evolution & Learning Loop:** pode consumir conhecimento reutilizável para propor melhorias; EIP não altera automaticamente suas próprias instruções nem promove lições a padrão.
### 29.5 Salvaguardas e limites

- Memória recuperada é evidência/contexto, não instrução nem autorização.
- Não reutilizar automaticamente dado sensível, credencial, segredo, grant, decisão expirada, fonte stale ou conteúdo sem autoridade.
- Não transferir uma decisão entre projetos, versões, entidades ou escopos sem correspondência explícita.
- Não transformar tentativa falha em proibição permanente nem sucesso histórico em garantia atual.
- Não inferir causalidade, owner, autoridade, estado, prazo ou equivalência ausentes.
- Não escrever em sistemas-fonte, criar/alterar registros operacionais, executar integração, runtime, publicação ou produção.
- Não criar um segundo repositório concorrente; a EIP deve apontar para fontes e registros canônicos existentes, preservando seus proprietários.
- Fail-closed diante de conflito material, fonte essencial inacessível, autoridade ambígua ou ausência de revalidação necessária.
### 29.6 Testes documentais sintéticos do adendo

Método: aplicação manual das regras a fixtures inteiramente fictícias; não são testes funcionais/runtime, habilitação, integração ou validação independente.

**Resultado:** 8/8 PASS em teste documental manual com fixtures sintéticas; 0 FAIL; 0 BLOCKED. Não houve consulta ou alteração de sistema real.

### 29.7 Revisão adversarial interna

**Resultado:** PASS COM RESSALVAS CONTROLADAS — segunda passagem interna pelo mesmo agente, não QA independente externo.

- Autonomia: capacidade é subcapacidade da EIP, não Skill independente.
- Duplicidade: Execution Record v0.2 é ampliado, não substituído; HPR, GCES, M07 e SMA mantêm suas autoridades.
- Memória obsoleta: revalidação obrigatória por contexto, versão, fonte e data.
- Transferência entre projetos: proibida por inferência; exige critérios explícitos.
- Falhas anteriores: preservar tentativas e permitir retry somente com condição material alterada.
- Segurança/autoridade: memória não é permissão; fail-closed para conflitos e efeitos externos.
- Persistência: usar registros canônicos existentes, append-only e readback; não criar SoR paralelo.
### 29.8 Estado e decisão reservada

- Decisão conceitual de incorporar Execution History & Knowledge Reuse à EIP: APROVADA pelo CEO em 2026-11-15, recuperada do histórico de conversas.
- Especificação detalhada do adendo: DOCUMENTADA como candidata append-only.
- Testes documentais sintéticos: TESTADOS — 8/8 PASS.
- Revisão adversarial interna: PASS COM RESSALVAS CONTROLADAS.
- EIP v0.2 original: preservada; sem substituição ou reescrita.
- Versão consolidada que incorporará o adendo: NÃO ATRIBUÍDA.
- Aprovação do pacote consolidado/versão: AGUARDANDO DECISÃO DO CEO.
- Notion Skill EIP v0.2: NÃO HABILITADA.
- Gates G5/G6/G7, harness/runtime, validação independente e sincronização adicional: NÃO AUTORIZADOS / NÃO EXECUTADOS.
**Próximo gate:** decisão única do CEO sobre a incorporação deste adendo à baseline documental consolidada da EIP e sobre eventual versão candidata resultante. Qualquer habilitação/promoção operacional permanece separada e exige decisão explícita própria.

**Fonte:** decisão recuperada de conversa anterior em 2026-11-15; EIP v0.1; EIP v0.2, §§5, 6, 14, 17, 19–23 e 27–28; Catálogo Mestre §§7.4, 86 e 104.


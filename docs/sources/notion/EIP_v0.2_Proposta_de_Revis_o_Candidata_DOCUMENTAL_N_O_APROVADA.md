# EIP v0.2 — Proposta de Revisão Candidata (DOCUMENTAL / NÃO APROVADA)

- **Identificador:** EIP-REV-002
- **Artefato:** proposta documental de revisão candidata da Evidence Inventory & Provenance (EIP)
- **Versão-alvo proposta:** v0.2
- **Versão-base:** EIP Skill v0.1
- **Estado:** PROPOSTA DOCUMENTAL — AGUARDANDO DECISÃO DO CEO
- **Classificação de mudança sugerida:** MINOR, sujeita à confirmação na revisão final do diff
- **Data:** 2026-11-14
- **Origem:** aprovação explícita do CEO para preparar a proposta documental EIP v0.2, sem modificar a v0.1 e sem executar testes.
Esta página é uma proposta de revisão, não uma nova versão publicada da Skill. A página EIP v0.1 permanece inalterada e continua sendo o baseline documental congelado EIP-BL-001. Nenhum conteúdo desta proposta deve ser interpretado como aprovado, implementado na Skill, habilitado, testado ou sincronizado.

## 1. Resumo executivo

A proposta v0.2 busca tornar a EIP mais reproduzível e mais clara no controle de execução e de evolução, incorporando aprendizados da preparação documental G0–G4. O núcleo read-only, a autoridade do CEO, a preservação append-only, os estados de evidência, os seis entregáveis mínimos e os limites de segurança permanecem preservados.

A revisão proposta concentra-se em cinco melhorias:

1. tornar explícito um registro padronizado por execução, com identificação do procedimento, baseline, escopo, fontes, cobertura, checkpoints e resultado;
1. separar de forma inequívoca qualificação documental simulada, teste funcional/runtime, validação independente e habilitação;
1. formalizar o pacote de regressão documental com fixtures identificáveis, critérios de avaliação e tratamento de BLOCKED/NOT RUN;
1. explicitar o protocolo de comparação entre baseline e candidata, incluindo comparabilidade, limitações de hashes e preservação de resultados anteriores;
1. reforçar os gates de promoção de versão, exigindo decisão separada para aprovação, publicação, habilitação, teste e sincronização.
A proposta não recomenda alterar a finalidade, o modo padrão read-only, a classificação LOCAL, a autoridade decisória, nem as relações de fronteira com GCES, HPR, SMA e Skill Evolution & Learning Loop.

## 2. Baseline e proveniência

**Baseline documental:** Evidence Inventory & Provenance (EIP) — Skill v0.1
**Página canônica:** Evidence Inventory & Provenance (EIP) — Skill v0.1
**Fingerprint textual de referência:** SHA-256 `9c61adc1a49fbfdbe4024872ea4a60ad89d191779eb214b81ff366a8c9d31ee4`
**Captura registrada:** 2026-11-15T01:48:16.393Z
**Tamanho capturado:** 14.766 bytes UTF-8.

O fingerprint identifica o conteúdo textual Notion-flavored Markdown retornado na captura indicada. Não é hash de exportação binária, prova de autoria, certificação da plataforma ou comprovação de correção. A proposta não recalcula nem substitui o fingerprint do baseline.

**Referências de evolução e evidência:**

- Fonte canônica do piloto e registros G0–G4: Untitled
- Catálogo Mestre de Skills: Untitled
- Desenho documental G3: harness isolado EIP-HR-001, ainda não implementado.
- G4: única versão materializada identificada no escopo consultado foi a própria v0.1; nenhuma candidata distinta foi encontrada antes desta proposta.
## 3. Diff proposto — v0.1 → candidata v0.2

### 3.1 Conteúdo que permanece sem mudança

- Finalidade de inventariar, reconciliar e avaliar proveniência dentro de escopo autorizado.
- Modo padrão read-only e documental.
- Autoridade final do CEO e proibição de decisões automáticas.
- Separação entre acesso técnico, permissão técnica e autorização da finalidade.
- Minimização de dados, proteção de segredos e restrições de privacidade.
- Preservação de originais, histórico e atualizações append-only.
- Proibição de ampliar permissões, contornar controles ou realizar ações externas sem autorização específica.
- Estados de evidência CONFIRMADO, DECLARADO/HISTÓRICO, INFERIDO, DIVERGENTE e NÃO VERIFICADO.
- Os seis entregáveis mínimos: Artifact Inventory; Source & Provenance Record; Reconciliation Matrix; Evidence Manifest; Findings & Limitations; Next-Run Handoff.
- Critérios de conclusão COMPLETO, PARCIAL, BLOQUEADO e NÃO CONCLUÍDO.
- Fronteiras com GCES, HPR, SMA e Skill Evolution & Learning Loop.
- Escopo inicial LOCAL; nenhuma promoção para SPECIALIZED ou UNIVERSAL é proposta.
## 4. Especificação das alterações propostas

### 4.1 Execution Record — registro mínimo por execução

Adicionar um registro único por execução com os campos abaixo. Campos indisponíveis devem ser marcados como NÃO INFORMADO ou NÃO APLICÁVEL, nunca preenchidos por inferência.

- execution_id;
- skill_name e skill_version;
- baseline_id/fingerprint quando houver comparação;
- candidate_id/fingerprint quando houver candidata;
- objetivo, projeto/frente, período, escopo e exclusões;
- autorização aplicável e limites;
- fontes e ferramentas efetivamente consultadas;
- operador/revisor quando conhecido;
- momento de início/fim quando disponível;
- cobertura planejada e cobertura observada;
- checkpoints e falhas;
- estado geral: COMPLETO, PARCIAL, BLOQUEADO ou NÃO CONCLUÍDO;
- evidências e links rastreáveis;
- pendências, decisão necessária e próxima ação autorizada.
O Execution Record é um índice de continuidade e não substitui os seis entregáveis mínimos.

### 4.2 Separação dos tipos de qualificação

A proposta inclui definições operacionais explícitas:

- **QUALIFICAÇÃO DOCUMENTAL SIMULADA:** avaliação de mesa com cenários/fixtures sintéticos; não prova execução em software ou runtime.
- **TESTE FUNCIONAL/RUNTIME:** execução real em ambiente definido e autorizado, com entradas, saídas e evidências observáveis.
- **VALIDAÇÃO INDEPENDENTE:** avaliação por pessoa/entidade independente e competente, com escopo, método e parecer identificados.
- **HABILITAÇÃO:** autorização e configuração formal para uso operacional; não decorre de aprovação documental ou teste.
- **SINCRONIZAÇÃO:** propagação comprovada para destino externo autorizado, com readback correspondente.
No relatório, os estados devem ser declarados separadamente. Um resultado PASS em simulação documental não pode ser rotulado TESTED funcionalmente, nem habilitar a Skill.

### 4.3 Pacote de regressão documental

Adicionar um anexo de avaliação opcional para mudanças de versão, com estrutura mínima por fixture:

- fixture_id e versão;
- finalidade/cenário;
- natureza dos dados (sintéticos ou reais, com autorização explícita para qualquer uso real);
- pré-condições;
- entradas determinísticas;
- resultado esperado;
- critério PASS/FAIL;
- condições BLOCKED/NOT RUN;
- evidência mínima;
- limitações e dependências.
Para a proposta atual, as sete fixtures EIP-FX-001 já descritas na fonte canônica são referência documental. Não serão copiadas como se tivessem sido executadas. A fixture de regressão EIP-T07 permanece BLOCKED enquanto não houver candidata comparável, baseline executável independente, harness/ambiente e autorização específica.

### 4.4 Matriz de comparação

Para cada comparação baseline/candidata, registrar:

1. identificadores e versões exatas;
1. origem e método de captura;
1. fingerprint/hash, algoritmo e escopo dos bytes quando disponíveis;
1. compatibilidade técnica do método;
1. diferenças por seção/regra/critério;
1. impacto comportamental e de segurança;
1. compatibilidade e migração;
1. evidências, limitações e resultado;
1. decisão e autoridade responsável.
Hash textual de conteúdo capturado não deve ser apresentado como hash binário nem como certificação. Hashes de algoritmos ou escopos diferentes não são diretamente comparáveis.

### 4.5 Gates de evolução

A proposta recomenda manter gates separados:

- **G0 — Aprovação do desenho/revisão:** decisão explícita do CEO sobre a proposta e seus limites.
- **G1 — Baseline:** identidade e fingerprint do baseline capturados e registrados; sem alterar o original.
- **G2 — Fixtures:** pacote de avaliação identificado e materializado no formato autorizado; a existência documental não significa execução.
- **G3 — Harness/ambiente:** desenho, implementação e teste são estados distintos; qualquer implementação/ambiente requer autorização específica.
- **G4 — Candidata:** versão candidata distinta, identificada, com origem e fingerprint próprios.
- **G5 — Autorização de avaliação funcional:** escopo, ambiente, fontes/dados, operador, janela e critérios de parada aprovados.
- **G6 — Execução e resultados:** somente após G5; registrar resultados sem promover automaticamente a versão.
- **G7 — Decisão de promoção:** decisão explícita sobre aprovação/publicação/habilitação/sincronização, cada uma com autorização e evidência próprias.
A sequência acima é uma proposta de governança, não uma autorização presente para executar qualquer gate.

## 5. Justificativa e benefício esperado

- **Rastreabilidade:** uma execução passa a ter identidade e índice próprio, facilitando auditoria e recuperação.
- **Precisão semântica:** simulação, teste, validação, habilitação e sincronização deixam de ser estados intercambiáveis.
- **Reprodutibilidade:** fixtures e critérios explícitos permitem repetir avaliações futuras quando houver autorização e ambiente adequado.
- **Comparabilidade:** a matriz reduz risco de comparação tecnicamente inválida.
- **Governança:** gates impedem que uma autorização limitada seja interpretada como autorização para etapas subsequentes.
- **Continuidade:** handoffs registram bloqueios e resultados não executados sem apagar histórico.
## 6. Riscos, controles e efeitos adversos

## 7. Compatibilidade e impacto

**Compatibilidade proposta:** aditiva e compatível, desde que as alterações permaneçam como registros e anexos condicionais e não modifiquem o contrato read-only, os estados de evidência, os seis entregáveis ou a autoridade.

**Classificação sugerida:** MINOR (v0.2), por adicionar capacidade documental de rastreabilidade/qualificação sem substituir o método central. Esta classificação é preliminar. A decisão final depende do diff integral e de avaliação de impacto.

**Migração:** nenhuma migração obrigatória para registros antigos. Execuções anteriores podem permanecer sem Execution Record padronizado; não preencher retroativamente campos não conhecidos. Quando retomadas, usar o novo registro apenas se a versão v0.2 vier a ser aprovada e adotada.

**Rollback/convivência:** manter v0.1 preservada e identificável. Se v0.2 for futuramente aprovada, definir qual versão rege cada execução. Não sobrescrever v0.1 nem reclassificar retroativamente resultados anteriores.

## 8. Critérios de aceitação da proposta candidata

A proposta somente estará pronta para decisão final de versão quando todos os critérios abaixo forem atendidos:

1. Diff completo e rastreável entre a página v0.1 e o texto candidato integral v0.2.
1. Cada alteração classificada como adição, clarificação, mudança comportamental ou remoção; remoções devem ser justificadas e explicitamente submetidas à decisão.
1. Finalidade, read-only, autoridade, segurança, privacidade e preservação append-only permanecem intactos ou qualquer mudança é destacada como potencial MAJOR.
1. Os seis entregáveis mínimos e estados de evidência permanecem compatíveis.
1. Estados de simulação documental, teste funcional, validação independente, habilitação e sincronização estão separados.
1. Execution Record, fixtures, matriz de comparação e gates têm campos/condições definidos, sem duplicar registros existentes.
1. Riscos, dependências, compatibilidade, migração e convivência com v0.1 estão documentados.
1. Nenhum resultado BLOCKED/NOT RUN é convertido em PASS; nenhum teste é alegado sem evidência de execução.
1. A proposta identifica explicitamente tudo que ainda depende de decisão do CEO.
1. Readback documental confirma a integridade do registro candidato e sua vinculação ao baseline.
**Limite atual:** estes critérios são critérios de aceitação da proposta para uma revisão futura. Não foram executados como testes, nem demonstram que uma versão v0.2 integral foi produzida.

## 9. Escopo desta aprovação e exclusões

**Autorizado agora:** preparar e registrar esta proposta documental, preservando a v0.1.

**Não autorizado por esta aprovação:**

- modificar ou substituir a página EIP v0.1;
- declarar a EIP v0.2 aprovada, publicada ou habilitada;
- implementar harness, ambiente, código, fixtures em repositório ou ferramenta;
- executar teste funcional/runtime, validação independente ou certificação;
- acessar fontes reais adicionais, credenciais ou dados pessoais;
- publicar, compartilhar, integrar ou sincronizar;
- promover a Skill para SPECIALIZED ou UNIVERSAL;
- encerrar EIP-T07 ou qualquer gate por inferência.
## 10. Decisões reservadas ao CEO

Após eventual revisão do diff integral, o CEO poderá decidir separadamente:

1. aceitar, rejeitar ou solicitar ajustes nesta proposta;
1. confirmar ou alterar a classificação MINOR/MAJOR;
1. autorizar a produção de um texto candidato integral v0.2;
1. aprovar formalmente a versão documental v0.2;
1. autorizar, em etapa própria, qualquer implementação, teste, validação, habilitação ou sincronização.
Nenhuma dessas decisões posteriores é presumida nesta página.

## 11. Estado e continuidade

- **Proposta EIP v0.2:** DOCUMENTADA nesta página; AGUARDANDO DECISÃO DO CEO.
- **EIP v0.1:** preservada como baseline; nenhuma alteração realizada nesta ação.
- **G0–G4 anteriores:** mantêm os estados registrados na fonte canônica.
- **G5:** autorização de execução funcional NÃO CONCEDIDA.
- **G6:** teste funcional NÃO EXECUTADO.
- **EIP-T07:** BLOCKED.
- **Skill EIP:** NÃO HABILITADA.
- **TESTED funcional/runtime:** NÃO.
- **VALIDAÇÃO INDEPENDENTE:** NÃO REALIZADA.
- **SYNCED:** NÃO COMPROVADO.
**AÇÃO IMEDIATA:** revisar a proposta e, se aprovada, decidir separadamente se deve ser produzido o texto integral candidato v0.2.
**RESPONSÁVEL:** CEO pela decisão; agente documental pela preparação de ajustes autorizados.
**CRITÉRIO DE CONCLUSÃO:** decisão explícita sobre a proposta e, se aplicável, diff integral aprovado como base para candidato.
**PRAZO:** não definido.
**DEPENDÊNCIAS:** revisão do diff, classificação final de impacto e decisões reservadas ao CEO.

**Registro de preservação:** a EIP v0.1 não foi editada, substituída ou promovida. Esta página registra uma proposta, não uma nova versão operacional.

## 12. Texto integral candidato produzido

Em atendimento à autorização posterior do CEO (“Ação imediata”), foi preparado o texto integral candidato EIP v0.2 em página separada: Evidence Inventory & Provenance (EIP) — v0.2 CANDIDATA INTEGRAL (AGUARDANDO APROVAÇÃO).

A proposta desta página permanece como racional/diff de origem. A candidata integral é documental e aguarda decisão do CEO. A v0.1 permanece preservada. Nenhum teste funcional, validação independente, implementação de harness, habilitação, publicação ou sincronização foi realizado/autorizado.

## 13. Decisão posterior do CEO — candidata documental aprovada

Em 2026-11-14, o CEO aprovou o texto integral EIP v0.2. A candidata passa a **APROVADA — DOCUMENTAL**, conforme registro na página integral EIP v0.2.

A proposta original permanece como documento de racional/diff, sem alteração retroativa. A EIP v0.1 permanece inalterada. A aprovação não autoriza implementação, teste funcional, validação independente, habilitação, publicação ou sincronização. A classificação MINOR permanece preliminar/A DEFINIR.


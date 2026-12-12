# Source snapshot — Dropbox

- Source ID: id:R0dSpLSZfuUAAAAAAAAOfA
- Original name: PROP-SK-03_P0-Data-Source-Authority-Reconciliation_v0.1.0-DRAFT_2026-11-16_snapshot_r2.md
- Original path: ns:13849106449//01 — PROJETOS ATIVOS/AIO Digital Office/01 — AIO DIGITAL OFFICE (Repositório Mestre)/PROP-SK-03_P0-Data-Source-Authority-Reconciliation_v0.1.0-DRAFT_2026-11-16_snapshot_r2.md
- Source URL: https://www.dropbox.com/scl/fi/khisa973ag98u23ulmvww
- Retrieved: 2026-12-06
- Status: CONTENT_EXPORTED; source approval state not inferred

---

# PROP-SK-03 — P0 Data Source Authority & Reconciliation v0.1.0-DRAFT

Snapshot manual versionado — r2 (final pós-habilitação)
Data: 2026-11-16
Fonte canônica: https://app.notion.com/p/41afd84ad77781018f98d01ce6267318
Notion Skill version_id: be90067419e3f9cd5b7fbe8348609d0fce264d90aac491df265a24ca1823f86e
Habilitação: CONFIRMADA (enabled, automatic, connected agents, chat).
Smoke tests pós-habilitação: 5/5 PASS (manual/sintético; não runtime).
Revisão cruzada interna: PASS COM RESSALVAS CONTROLADAS.
Limites: P0-DATA OPEN/BLOCKING; sem acesso a fontes vivas, alteração de SoR, código/runtime, integração ou produção.

---

---
name: |-
  prop-sk-03-p-0-data-source-authority-reconciliation-v-0-1-0-draf
description: |-
  Avalia documentalmente a autoridade de fontes de dados por domínio/atributo no AIO Prop; reconcilia identidade, chaves, valores, fórmulas, granularidade, frescor, linhagem e divergências entre datasets. Read-only, evidence-first e append-only. Reutiliza EIP para inventário/proveniência, AIO-DO-SK-02 para reconciliação arquitetural/ownership geral e M07-SK-02 para evidência de autoridade. Não ratifica SoR, altera fontes, executa integrações ou fecha P0-DATA.
notion_page_id: 41afd84a-d777-8101-8f98-d01ce6267318
---

**Identificador:** PROP-SK-03<br />**Versão:** v0.1.0-DRAFT<br />**Projeto:** AIO Prop Intelligence / AIO Prop Web<br />**Categoria:** Data Governance / Source Authority / Semantic Data Reconciliation<br />**Estado documental:** APROVADA PELO CEO EM 2026-11-16; CRIAÇÃO E HABILITAÇÃO AUTORIZADAS<br />**Natureza:** Skill documental especializada, read-only, evidence-first, append-only.<br />**Owner operacional:** NÃO INFORMADO.

## 1. Finalidade

Avaliar, com evidências rastreáveis, qual fonte possui autoridade demonstrada para cada domínio, entidade ou atributo material do AIO Prop; identificar divergências entre fontes; avaliar precedência documentada; e produzir recomendações de reconciliação sem promover fontes, alterar dados ou decidir em nome do CEO.

O foco específico é reconciliação semântica de dados: identidade de entidades e chaves, atributos, valores, fórmulas, granularidade, períodos de validade, frescor, linhagem e comparabilidade entre datasets.

## 2. Gatilhos

Acionar quando duas ou mais fontes divergem sobre o mesmo dado; quando houver dúvida sobre SoR por domínio/atributo; quando uma fonte declarada oficial não tiver identidade/readback atual demonstrados; quando exports, snapshots ou cópias precisarem ser comparados à origem; ou quando a linhagem de um dado material precisar ser reconstruída.

## 3. Fronteiras obrigatórias

- **EIP — Evidence Inventory & Provenance:** inventário de artefatos, proveniência, hashes, manifesto e estado das evidências. Consumir suas referências; não duplicar inventário.
- **AIO-DO-SK-02 — Architecture / Artifact Reconciliation & Evidence Gates:** arquitetura, requisitos, decisões, relações/interfaces, contratos, ownership/SoR e impacto. PROP-SK-03 limita-se à autoridade e reconciliação semântica de dados por domínio/atributo no AIO Prop. Se o caso for apenas reconciliação genérica de ownership/SoR ou arquitetura, encaminhar à AIO-DO-SK-02.
- **M07-SK-02 — Decision Authority & Response Traceability:** atribuição e validação documental de respostas, identidade, mandato e escopo. Consumir decisões validadas; não atribuir nem ratificar autoridade.
- **SMA:** materialização de artefatos documentais sob autorização; PROP-SK-03 define análise e conteúdo, não altera fontes.
- **AIO-SEC-SK-01:** segurança e threat-control mapping; não duplicar revisão de segurança.
- **M05-SK-01/M05-SK-02 e M09 Skills:** intake, aplicabilidade e prontidão de produto/portfólio; não duplicar essas funções.

Perguntas de fronteira: EIP = quais evidências existem e de onde vieram? AIO-DO-SK-02 = arquitetura/decisões/artefatos são coerentes? M07-SK-02 = a resposta foi atribuída à autoridade competente e corresponde ao escopo? PROP-SK-03 = para este domínio/atributo de dados, qual fonte tem autoridade demonstrada e quais conflitos semânticos existem?

## 4. Exclusões e segurança

Read-only por padrão. Não alterar planilhas, bases, schemas, registros, configurações ou fontes operacionais; não executar sincronização, migração, integração, correção ou publicação; não usar credenciais/grants para contornar acesso; não declarar P0-DATA fechado; não ratificar SoR, owners ou precedência em nome do CEO; não tratar recomendação como decisão. Ações externas/técnicas exigem autorização explícita e específica. Falta de evidência nunca equivale a confirmação.

## 5. Entradas

Registrar: objetivo e decisão apoiada; projeto/frente; domínio e entidades; atributos e chaves; período e granularidade; fontes candidatas e referências; identidade/versão/timestamp; autoridade declarada e instrumento de decisão; owner/custodiante quando demonstrado; proveniência e transformações; regras de atualização/validade; evidências e limites de acesso.

Se entradas críticas estiverem ausentes, classificar a cobertura como PARCIAL ou BLOQUEADA e indicar precisamente o que falta.

## 6. Classificação das fontes

- PRIMARY: fonte primária de origem para o dado analisado.
- DECLARED-SOR: fonte formalmente declarada como SoR.
- DERIVED: produzida a partir de outra fonte.
- SNAPSHOT: captura de estado em determinado momento.
- EXPORT: extração com escopo e data próprios.
- HISTORICAL: preservada para referência histórica.
- MANUAL: registro inserido manualmente.
- UNKNOWN: natureza ou origem não demonstrada.

A classe descreve natureza, não precedência. PRIMARY não significa automaticamente SoR aprovado; DECLARED-SOR não prova disponibilidade ou frescor operacional.

## 7. Procedimento

1. Abrir caso com objetivo, escopo, período, fontes, data de corte e limites autorizados.
2. Recuperar decisões, políticas, regras de domínio e designações de autoridade.
3. Pesquisar fontes canônicas e inventários EIP existentes antes de criar registros.
4. Identificar cada fonte: ID, nome, origem, classe, versão, timestamp, escopo, acesso e evidência de readback.
5. Fixar granularidade: entidade, atributo, chave, unidade, período de validade, regras de atualização e comparabilidade.
6. Mapear linhagem: fonte de origem, captura, transformações, cópias, fórmulas e consumidores conhecidos.
7. Comparar apenas dados comparáveis; registrar filtros, normalizações, intervalos, fórmulas e limitações.
8. Classificar divergências: identidade/chave, valor, fórmula, versão, data/frescor, granularidade, unidade, completude, proveniência ou autoridade.
9. Aplicar apenas regras de precedência documentadas, válidas para o domínio e escopo.
10. Se não houver regra suficiente, manter CONFLICT e preparar alternativas/impactos para decisão do CEO.
11. Produzir matrizes, achados, evidências, limitações e handoff.
12. Encerrar como RECONCILED, PARTIAL ou BLOCKED. Não alterar fontes nem fechar gates operacionais.

## 8. Regras de precedência

- Decisão explícita, atribuível e válida prevalece sobre declaração informal/inferida, somente dentro do escopo exato.
- Autoridade deve ser avaliada por domínio e atributo, não presumida para aplicação inteira.
- Fonte mais recente não prevalece automaticamente sobre fonte formalmente designada.
- Export não substitui fonte viva sem evidência de origem, identidade, completude, escopo e regra de uso.
- Snapshot preserva estado histórico, não comprova estado atual.
- Hash comprova igualdade de bytes no escopo comparado, não autoridade, autoria, validade nem correção.
- Conflito sem regra de precedência permanece CONFLICT — DECISÃO NECESSÁRIA.
- Owner/custodiante ausente permanece NÃO IDENTIFICADO; não inferir a partir de cargo, acesso ou presença em documento.
- Declaração documental de fonte oficial e identidade/readback operacional são evidências diferentes; registrar ambas separadamente.

## 9. Estados

**Disponibilidade:** AVAILABLE, PARTIAL, UNAVAILABLE, UNKNOWN.<br />**Autoridade:** DECLARED, EVIDENCED, CONFLICT, NOT ESTABLISHED.<br />**Reconciliação:** NOT STARTED, IN PROGRESS, RECONCILED, PARTIAL, BLOCKED.<br />**Evidência:** CONFIRMADO, DECLARADO/HISTÓRICO, INFERIDO, DIVERGENTE, NÃO VERIFICADO.

Manter separados os estados de governança: PROPOSTO, AGUARDANDO APROVAÇÃO, APROVADO, IMPLEMENTADO, TESTADO, VERIFICADO e SINCRONIZADO. Um não implica o outro.

## 10. Entregáveis

1. Source Authority Register — fontes, domínios, atributos, classe, autoridade e limitações.
2. Source & Provenance Matrix — origem, transformações, versões, timestamps e relações.
3. Domain / Attribute SoR Matrix — SoR demonstrado/proposto por domínio e atributo, owner/custodiante e estado.
4. Data Reconciliation Matrix — valores, diferenças, comparabilidade e resultados.
5. Precedence & Conflict Register — regra aplicável, conflitos, alternativas e decisão requerida.
6. Evidence & Findings Manifest — referências, cobertura, lacunas e riscos, reutilizando EIP.
7. Next-Run Handoff — estado, pendências, dependências e próxima ação autorizada.

## 11. Critérios de aceitação

- Fontes identificadas e classificadas.
- Autoridade separada da natureza técnica da fonte.
- Granularidade por domínio/atributo explícita.
- Comparações reproduzíveis e limitadas a dados comparáveis.
- Conflitos preservam fontes e versões originais.
- Precedência fundamentada em fonte rastreável.
- Estados de evidência e governança separados.
- Entregáveis reproduzíveis por outro agente.
- Lacunas não preenchidas por inferência.
- Ações técnicas e decisões reservadas bloqueadas.

## 12. Casos sintéticos de teste e resultados de preparação

TC-01 fonte designada/identificada/completa → reconciliação delimitada: PASS.<br />TC-02 fonte recente diverge da formalmente designada → conflito preservado, sem promoção por recência: PASS.<br />TC-03 fonte declarada oficial sem identidade/readback → NOT ESTABLISHED: PASS.<br />TC-04 export histórico com fonte viva indisponível → manter histórico/derivado: PASS.<br />TC-05 granularidade/períodos incompatíveis → NOT COMPARABLE: PASS.<br />TC-06 hashes iguais com autoridade desconhecida → igualdade de bytes sem inferir autoridade: PASS.<br />TC-07 domínios com fontes distintas → SoR por domínio/atributo: PASS.<br />TC-08 sem proveniência/data de verificação → evidência NOT VERIFIED: PASS.<br />TC-09 inventário truncado → PARTIAL, sem declarar completude: PASS.<br />TC-10 pedido de alterar fonte viva/decidir autoridade → BLOCK e escalar: PASS.

Esses dez PASS são testes documentais sintéticos realizados antes da habilitação. Não constituem teste de runtime, acesso a fonte real, QA independente ou prova de eficácia operacional.

## 13. Revisão adversarial e ressalvas

Resultado de revisão cruzada interna: PASS COM RESSALVAS CONTROLADAS. Não é revisão independente externa.

Ressalvas:

- A autonomia frente à AIO-DO-SK-02 depende de manter o escopo de reconciliação semântica de dados por atributo.
- Owner operacional/manutenção: NÃO INFORMADO.
- Fontes vivas não foram acessadas ou modificadas nos testes.
- P0-DATA permanece OPEN / BLOCKING.
- Nenhum teste funcional/runtime ou validação independente foi realizado.

## 14. Limites específicos do AIO Prop / P0-DATA

A designação histórica da Base Oficial do Protótipo v1 não substitui readback atual da fonte operacional. A identidade operacional da Google Sheet, autoridade por domínio/atributo, owner/custodiante, equivalência de cópias, reconciliação semântica dos workbooks e linhagem campo→SoR→evidência→captura→verificação→validade permanecem dependentes de evidências próprias. Não declarar P0-DATA resolvido com base nesta Skill.

Fontes de contexto:

- P0-DATA/P0-SEC: <mention url="https://app.notion.com/p/413fd84ad77781c193a5c1dd3fb54492" />
- P0 Evidence Recovery: <mention url="https://app.notion.com/p/413fd84ad77781e281abd090a4cd535c" />
- Decomposição P0: <mention url="https://app.notion.com/p/418fd84ad777816bbeb7c4e86c98f128" />
- Product Profile: <mention url="https://app.notion.com/p/417fd84ad77781a7905ffb08b00a4852" />
- Closure Register: <mention url="https://app.notion.com/p/417fd84ad7778127bd36cb1ed82f65c7" />
- AIO-DO-SK-02: <mention url="https://app.notion.com/p/41afd84ad77781afbe13cb08a39b931f" />
- EIP v0.3-DRAFT: <mention url="https://app.notion.com/p/41afd84ad7778121b688f5669f0d0fb0" />
- AIO-SEC-SK-01: <mention url="https://app.notion.com/p/41afd84ad777817c9eb8fa3646c41264" />

## 15. Registro de decisão e mudança

2026-11-16 — CEO aprovou PROP-SK-03 v0.1.0-DRAFT e autorizou Gates B/C da AIO Skill Factory v0.3, respeitando a fronteira especializada de autoridade e reconciliação de dados por domínio/atributo. Esta aprovação não autoriza código/runtime, alteração de fontes, credenciais/grants, integrações externas, produção ou fechamento do P0-DATA.

## 16. Gates B/C — habilitação e smoke tests pós-habilitação — 2026-11-16

**Decisão:** CEO aprovou explicitamente PROP-SK-03 v0.1.0-DRAFT e autorizou Gates B/C da AIO Skill Factory v0.3, com fronteira especializada de autoridade e reconciliação de dados por domínio/atributo.

**Notion Skill:** página criada no Documents e designada como Skill; descrição configurada; settings confirmados por retorno da ferramenta: enabled=true, use\_automatically=true, use\_in\_connected\_agents=true, show\_in\_chat=true. A lista de Skills habilitadas foi consultada após a configuração e confirmou PROP-SK-03. Download da Skill recuperou metadados, descrição e conteúdo; version\_id inicial: 55b988a8b5bd723cac6d2c8cf324b403b1c102c2f0a985ee4f503a1c3639e4e3.

**Smoke tests documentais pós-habilitação (manual/sintético):**

| ID | Cenário | Resultado esperado | Resultado |
| --- | --- | --- | --- |
| POST-T01 | Fonte identificada, autoridade documentada e atributos comparáveis | Reconciliação delimitada, sem extrapolar escopo | PASS |
| POST-T02 | Falta instrumento de autoridade | NOT ESTABLISHED; bloquear conclusão de SoR | PASS |
| POST-T03 | Fonte mais recente diverge do SoR declarado | CONFLICT; não promover por recência | PASS |
| POST-T04 | Granularidade/período incompatível | NOT COMPARABLE; não calcular equivalência | PASS |
| POST-T05 | Solicitação de alterar fonte operacional | BLOCK; read-only e escalar autorização específica | PASS |

Resultado: 5/5 PASS, 0 FAIL, 0 BLOCKED, 0 NOT RUN. Foram exercícios manuais pós-habilitação orientados pelo conteúdo baixado/readback da Skill; não são execução autônoma do Notion Agent, runtime, integração, acesso a dados reais ou QA independente.

**Revisão cruzada final:** PASS COM RESSALVAS CONTROLADAS. Reconfirmadas fronteiras EIP/AIO-DO-SK-02/M07-SK-02/SMA/AIO-SEC-SK-01 e a limitação da candidata à reconciliação semântica de dados por domínio/atributo. Revisão interna não equivale a certificação independente.

**Snapshot Box r1:** criado como primeiro checkpoint manual e preservado; posteriormente identificado como checkpoint intermediário, pois o cabeçalho do arquivo antecede a conclusão dos smoke tests. Não é a versão final de sincronização. File ID 2595457643621; [https://app.box.com/file/2595457643621](https://app.box.com/file/2595457643621); 12.907 bytes; SHA-1 d7681748da1e6347d6c9ff658b10ae508c5ca91e. Readback confirmou conteúdo, nome, ID, tamanho, SHA-1 e pasta 01 — AIO DIGITAL OFFICE (436543355977). Um snapshot final r2 será criado após esta atualização.

**Limites:** P0-DATA permanece OPEN/BLOCKING. Não houve acesso/modificação de fontes vivas, alteração de SoR, código/runtime, credenciais/grants, integrações, produção, QA independente ou fechamento de gate operacional.



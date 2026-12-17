# Ordem Técnica — Investigação W0-P01 / Evidências N4
**ID:** AIO-N4-W0P01-TECH-INV-001  
**Data:** 2026-12-17  
**Projeto:** AIO Digital Office  
**Frente:** N4 — Baseline técnica, governança de evidências e QA  
**Destino técnico:** Orca Dev → OpenCode  
**Estado:** APPROVED para execução da investigação delimitada; NÃO DESPACHADA ao runtime local; NÃO EXECUTADA.

## 1. Objetivo

Produzir uma baseline técnica read-only, baseada nos repositórios, artefatos, testes e evidências realmente acessíveis, para esclarecer os gaps P01-G05, P01-G09, P01-G15 e P01-G17. Esta ordem deriva da reconciliação documental registrada no Notion e da decisão do CEO de transição do AIO Digital Office para evolução N4.

Não fechar gaps por inferência. Não converter decisão documental em prova de implementação, nomeação, QA ou integridade independente.

## 2. Fontes de autoridade e contexto

- Decisão CEO — transição para execução e evolução N4 (2026-12-13): https://app.notion.com/p/435fd84ad77781d8b15cfbf16ef171df
- AIO-GOV-PENDING-001 — reconciliação W0-P01 G05/G09/G15/G17 (2026-12-17): https://app.notion.com/p/409fd84ad77781628ee0c3bc87f0887b
- AIO-REC-MATRIX-001 — matriz de reconciliação técnica/documental: https://app.notion.com/p/409fd84ad777818c9b36ed1127be74c7
- AIO-BOUNDARY-OWNERSHIP-CLOSURE-001: https://app.notion.com/p/410fd84ad77781b8900ffa3f064a98b6
- AIO-AUTH-MATRIX-001: https://app.notion.com/p/410fd84ad7778105817ee91ebfe915f6
- AIO-DOC-INDEX-001: https://app.notion.com/p/409fd84ad77781038307e25aa2d8655f
- Repositório institucional: https://github.com/wfjajara/aio-digital-office
- Baseline histórica N4: docs/operations/CEO-N4-EXECUTION-HANDOFF-2026-12-13.md; docs/operations/n4-execution-report-2026-12-13.md; docs/architecture/module-mapping-2026-12-13.md.

## 3. Estado documental de entrada — não alterar por inferência

| Gap | Estado de entrada | Limite essencial |
|---|---|---|
| P01-G05 — Authority & Mandate | PARTIAL / OPEN | Framework documental aprovado; nomeações/aceites individualizados e SoR/System Owners continuam sem evidência. CEO não é owner/custodian universal por inferência. |
| P01-G09 — Portal / M01 Catalog / Hub enforcement | CONFLICT / OPEN | BOC-01/02 Alternative A aprovada apenas para os briefs v0.1 exatos; parecer técnico, Security independente, SoRs reais e enforcement por operação continuam abertos. T02-01..T02-12: NOT TESTED na baseline documental. |
| P01-G15 — Release / Compatibility / Artifact Provenance / QA | OPEN / NOT VERIFIED | X-06 REQUIRED; QA NOT STARTED / NOT VERIFIED; owner/reviewer/autoridade de aceite não designados/aceitos. M11-B06 liberou somente continuidade documental relativa ao binário histórico v0.7.7; bytes não recuperados/verificados. |
| P01-G17 — Provenance / Integrity / Readback | PARTIAL / OPEN | Readback textual documentado; metadata Notion unverified; sem cadeia completa, export/hash recalculado ou atestado independente; custodian formal/verifier não designados. |

## 4. Escopo de execução

### T0 — Baseline e preservação
1. Confirmar caminho local e repositório remoto correto: `wfjajara/aio-digital-office`.
2. Registrar branch, HEAD, status Git, alterações locais, stashes, tags, PRs e workflows relevantes.
3. Não descartar, limpar, resetar, fazer checkout destrutivo ou sobrescrever alterações locais.
4. Confirmar se o código-fonte do Portal continua não localizado; verificar apenas fontes e links existentes, sem comprar créditos Base44 ou criar substituto.
5. Identificar outros repositórios relevantes somente por evidência explícita; não atribuir repositórios a M01–M14 por semelhança de nome.

### T1 — P01-G09: Portal, catálogo M01 e fronteiras do AIO Hub
1. Confrontar implementação e documentação atuais com o mandato ratificado de M01: Catálogo Funcional e Coordenação de Módulos. Preservar a distinção entre M01, AIO Hub institucional e dispatcher/runtime.
2. Procurar evidência real de Portal registry, M01 catalog, Hub enforcement, policy/runtime/audit SoRs, owners e limites operacionais.
3. Localizar a matriz/casos T02-01..T02-12 e executar apenas testes existentes, locais, seguros e sem efeitos externos. Se não houver harness ou ambiente seguro, marcar BLOCKED / NOT TESTED e descrever a dependência.
4. Para cada operação alegadamente protegida, registrar o caminho de enforcement, ponto de decisão, identidade/autorização consumida, evento/audit gerado e teste correspondente. Ausência de código ou teste deve ser registrada como ausência de evidência, não como prova de inexistência global.

### T2 — P01-G15: M11, release, compatibilidade, proveniência e QA
1. Inspecionar fontes M11, registries de release, manifests, artefatos, compatibilidade, testes, workflows e histórico de commits disponíveis.
2. Identificar X-06 e o que ele exige; localizar owners, QA reviewer e autoridade de aceite apenas se houver evidência atribuível.
3. Distinguir artefato existente, artefato recuperado, artefato com bytes verificados, teste executado e QA aceito.
4. Não tratar a aceitação histórica da lacuna do binário v0.7.7 como recuperação/verificação do binário ou aprovação de release/QA.
5. Executar apenas testes locais existentes e não destrutivos; não emitir atestado de QA nem aprovação de release.

### T3 — P01-G17: integridade, proveniência e readback
1. Inventariar os artefatos locais relevantes e sua origem, caminho, versão, commit, data e mecanismo de obtenção.
2. Quando os bytes estiverem realmente disponíveis, calcular SHA-256 local e registrar comando, arquivo, tamanho e resultado; não fabricar hashes nem atribuir a hash de outro objeto.
3. Distinguir hash local calculado, comparação contra fonte confiável, exportação nativa, cadeia de custódia e atestado independente. São evidências diferentes.
4. Identificar controles existentes de retenção, imutabilidade, versionamento, auditoria e readback; documentar gaps.
5. Não designar Records Custodian ou Independent Integrity Verifier e não declarar certificação independente.

### T4 — P01-G05: autoridade, mandato, owners e SoRs
1. Fazer inventário read-only dos registros técnicos de ownership, manifests, CODEOWNERS, catálogos, configuração de módulos, documentação de SoR e mandatos existentes.
2. Mapear evidência por classe/escopo, distinguindo owner funcional, System Owner, Data Owner, Records Custodian, reviewer e operador técnico.
3. Para cada papel, registrar fonte, identidade explícita (se existente), mandato, escopo, aceite, validade e evidência; caso contrário, NOT IDENTIFIED / NOT ACCEPTED.
4. Não nomear, atribuir, conceder permissões ou inferir que o CEO ocupa todos os papéis.

## 5. Entregável obrigatório

Criar um relatório técnico datado no próprio repositório, preferencialmente em `docs/operations/reports/` se o diretório existir; caso contrário, propor caminho sem reorganizar diretórios. O relatório deve conter:

- ambiente, caminho local, repositório, branch, HEAD e estado inicial/final;
- fontes e arquivos efetivamente lidos, com paths e commits;
- inventário de evidências por gap;
- comandos e testes realmente executados, saídas/exit codes e limitações;
- hashes somente dos bytes efetivamente lidos;
- tabela de achados: ID, evidência, classificação (CONFIRMED / PARTIAL / CONFLICT / NOT FOUND IN SCOPE / BLOCKED), risco, dependência, recomendação e critério de aceite;
- decisão sobre cada gap: permanece aberto, pode ser reavaliado documentalmente ou depende de nomeação/aceite, Security/QA independente ou execução adicional;
- pacote de próximos passos com ordem, responsável funcional (sem inventar nomes), dependências e evidência requerida.

Não atualizar os estados oficiais dos gaps nem a maturidade N4/N5/N6 por iniciativa própria. Propor o delta e referenciar esta ordem.

## 6. Restrições e hard-offs

- Primeira passagem é READ-ONLY. Não editar código, documentos existentes, configurações, branches, PRs, workflows, permissões ou dados.
- Não criar branches, commits, PRs ou merges nesta ordem.
- Não instalar dependências ou ferramentas; usar o ambiente já disponível. Se faltar ferramenta, registrar o bloqueio.
- Sem custos, trials, upgrades, contratação, novos serviços, integrações externas, credenciais, secrets, grants, permissões, mensagens a terceiros, publicação, deployment ou produção.
- Não usar Neon.
- Não usar contas/brokers/ordens/capital reais; não acionar agentes ou serviços externos como parte de testes.
- Não imprimir, copiar ou persistir segredos. Não acessar arquivos de credenciais.
- Não apagar, mover, renomear, sobrescrever ou reorganizar arquivos.
- Não tratar sucesso de job/workflow como prova de sucesso funcional sem examinar os resultados.
- Não declarar VERIFIED, TESTED, SYNCED, QA-ACCEPTED ou gate CLOSED sem evidência específica.

## 7. Critérios objetivos de conclusão

A ordem só pode ser marcada como concluída quando:
1. Os quatro gaps tiverem inventário de evidências ligado a fontes concretas.
2. Cada teste executado tiver comando, ambiente, resultado e escopo registrados; os não executados tiverem motivo explícito.
3. O estado inicial/final do Git estiver preservado e documentado, sem alterações de arquivos.
4. O relatório indicar precisamente o que pode ser resolvido com evidência documental/técnica existente e o que depende de autoridade humana, owner/custodian, Security ou QA independente.
5. O relatório estiver salvo no repositório e seu commit/path forem informados, sem merge em main.
6. Nenhum gap ou nível de maturidade tiver sido promovido por inferência.

## 8. Retorno ao CEO / GPT

Após concluir, retornar no Orca com:
- resumo executivo de até 15 linhas;
- link/path do relatório;
- branch + commit SHA;
- tabela G05/G09/G15/G17 com evidência e estado recomendado (não alterado);
- testes executados e resultados;
- arquivos modificados (esperado: nenhum nesta ordem);
- bloqueios e próxima ordem recomendada.

**Não iniciar implementação subsequente nesta mesma ordem.** O CEO já aprovou a evolução N4 em geral, mas a próxima implementação específica deverá ser derivada do diagnóstico e dos gates próprios, sem assumir nomeações, aceite independente ou decisões técnicas pendentes.

## 9. Estado de autorização

- APPROVED: investigação read-only delimitada, encaminhamento técnico e produção de relatório em branch isolada após esta auditoria, sem alteração de arquivos existentes.
- IMPLEMENTED: não iniciado.
- TESTED: não iniciado.
- VERIFIED: não iniciado.
- SYNCED: não declarado.
- Responsável técnico: Orca Dev / OpenCode.
- Responsável documental: GPT.
- Prazo: não definido.

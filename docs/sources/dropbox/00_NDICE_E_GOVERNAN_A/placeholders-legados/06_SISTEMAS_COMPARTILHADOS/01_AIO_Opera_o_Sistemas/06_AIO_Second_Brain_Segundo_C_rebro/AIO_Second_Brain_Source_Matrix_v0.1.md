# AIO Second Brain — Matriz de Fontes e Piloto de Recuperação v0.1

**Estado:** EM CONSTRUÇÃO — inventário parcial.
**Data do levantamento:** 29/10/2026.
**Importante:** este pacote está materializado localmente em `/mnt/data`; não foi sincronizado ao Dropbox/Notion porque a gravação adicional do Notion foi bloqueada e a criação de uma nova pasta Dropbox exige confirmação específica do destino.

## Objetivo

Criar um índice transversal de projetos, artefatos, decisões, evidências e pendências, sem duplicar fontes oficiais nem presumir que links, nomes ou testes históricos comprovam estado operacional atual.

## Matriz de fontes

| ID | Fonte | Estado observado | Verificação / bloqueio |
| --- | --- | --- | --- |
| SB-SRC-001 | [AIO Second Brain — Master Blueprint v0.1](https://app.notion.com/p/408fd84ad77781ae982be6947e1d062b) | Criado; conceito aprovado; Fase 1 em andamento | A matriz adicional não foi gravada no Notion |
| SB-SRC-002 | [RMD-GLOBAL-001 — Registro Mestre de Artefatos e Caminhos Canônicos — v1.0](https://app.notion.com/p/408fd84ad77781e5b1a9da7d69c51ba8) | Consultado; blueprint registrado | Atualização adicional do Notion bloqueada nesta rodada |
| SB-SRC-003 | [BACKLOG-001 — Plano de Execução Pós-Auditoria](https://app.notion.com/p/407fd84ad77781f290f2e15fcdb5b101) | Consultado; frente de trabalho adicionada | Atualização de progresso deve voltar ao backlog canônico quando a escrita for possível |
| SB-SRC-004 | [AUD-001 — Auditoria Integral e Reconciliação Documental — 2026-10-28](https://app.notion.com/p/407fd84ad777811ca8c2e438a2b3b7b7) | Auditoria estrutural realizada; reconciliação ainda aberta | Há arquivos acima do limite de extração e planilhas que ainda requerem inspeção estruturada |
| SB-SRC-005 | [AIO Primary Authority Evidence Register — PAER — Comandos Oficiais.docx](https://www.dropbox.com/scl/fi/zg6g78r12fykemuxfuqjj) | ACTIVE_APPROVED (estado informado pelo próprio documento) | Nenhum bloqueio de leitura identificado; validar frescor dos registros antes de uso operacional |
| SB-SRC-006 | [AIO Prop Intelligence — Base Oficial do Protótipo v1.xlsx](https://www.dropbox.com/preview/02%20%E2%80%94%20SISTEMAS%20COMPARTILHADOS/01%20%E2%80%94%20AIO%20%E2%80%94%20Opera%C3%A7%C3%A3o%20%26%20Sistemas/01%20%E2%80%94%20AIO%20Prop%20Intelligence/01%20%E2%80%94%20Base%20Oficial%20%26%20Evid%C3%AAncias/AIO%20Prop%20Intelligence%20%E2%80%94%20Base%20Oficial%20do%20Prot%C3%B3tipo%20v1.xlsx) | Encontrado; conteúdo estruturado ainda não verificado | Extração estruturada não concluída; comparação com workbook candidato ainda pendente |
| SB-SRC-007 | [Jarvis v2.0 — Staging S1 — Control Plane.xlsx](https://www.dropbox.com/preview/02%20%E2%80%94%20SISTEMAS%20COMPARTILHADOS/01%20%E2%80%94%20AIO%20%E2%80%94%20Opera%C3%A7%C3%A3o%20%26%20Sistemas/04%20%E2%80%94%20Jarvis%20%26%20Agentes/01%20%E2%80%94%20Jarvis%20v2.0%20%E2%80%94%20Staging%20S1%20%E2%80%94%202026-09-06/Jarvis%20v2.0%20%E2%80%94%20Staging%20S1%20%E2%80%94%20Control%20Plane.xlsx) | Registros históricos de staging lidos; não prova produção atual | Status do run: READY_FOR_PRODUCTION_VALIDATION; operação em produção não demonstrada |
| SB-SRC-008 | [STAGING S1 — aio-prop-web — Jarvis v2.0 — 2026-09-06.html](https://www.dropbox.com/preview/02%20%E2%80%94%20SISTEMAS%20COMPARTILHADOS/01%20%E2%80%94%20AIO%20%E2%80%94%20Opera%C3%A7%C3%A3o%20%26%20Sistemas/04%20%E2%80%94%20Jarvis%20%26%20Agentes/01%20%E2%80%94%20Jarvis%20v2.0%20%E2%80%94%20Staging%20S1%20%E2%80%94%202026-09-06/STAGING%20S1%20%E2%80%94%20aio-prop-web%20%E2%80%94%20Jarvis%20v2.0%20%E2%80%94%202026-09-06.html) | Encontrado; conteúdo não lido por extração textual | Extrator de texto excede o limite de 5 MiB |
| SB-SRC-009 | AIO MONEY — Base de Integração HUMANOVA v1.0.paper | RASCUNHO OPERACIONAL (estado informado na fonte) | Manter HUMANOVA como projeto separado; registrar só dependências compartilhadas explícitas |
| SB-SRC-010 | Índice Mestre Global e Registro de Caminhos — v1.0.paper | Consultado anteriormente nesta execução | Referências antigas e links ainda exigem readback individual |

## Regra arquitetural principal

**O Segundo Cérebro indexa e relaciona; não substitui as fontes oficiais de cada domínio.** O PAER é uma visão consultável; a Base Oficial continua fonte de verdade do AIO Prop Intelligence. Os registros de Jarvis S1 comprovam um teste de staging específico, não operação em produção.

## Relações do grafo de conhecimento

| Tipo | Significado | Regra de integridade |
| --- | --- | --- |
| `PROJECT_HAS_ARTIFACT` | Projeto possui artefato | Não altera a autoridade do artefato. |
| `SOURCE_CANONICAL_FOR_DOMAIN` | Fonte canônica de um domínio | Só após confirmação explícita da governança. |
| `ARTIFACT_EVIDENCES_TEST` | Artefato comprova teste | Guardar ambiente, versão, data, resultado e readback. |
| `ARTIFACT_SUPPORTS_DECISION` | Artefato sustenta decisão | Guardar fato específico e localização da evidência. |
| `TASK_DEPENDS_ON_ARTIFACT` | Tarefa depende de artefato | Mostrar lacuna se fonte ausente, vencida ou não verificada. |
| `ARTIFACT_CONFLICTS_WITH` | Artefatos divergem | Preservar ambos e abrir reconciliação. |
| `ARTIFACT_SUPERSEDES_ARTIFACT` | Versão substitui versão | Exigir linhagem explícita; não inferir por data ou nome. |
| `CROSS_PROJECT_DEPENDENCY` | Dependência entre projetos | Somente dependências explícitas; manter AIO Money e HUMANOVA separados. |

## Esquema mínimo

`record_id`, `record_type`, `project_id`, `title`, `canonical_path_or_url`, `version`, `state`, `language`, `authority_type`, `source_of_truth_domain`, `observed_at`, `last_verified_at`, `verification_method`, `evidence_ref`, `confidence`, `freshness`, `owner`, `relations`, `open_blockers`, `change_history`.

Separar **autoridade** de **estado**: uma fonte pode ser canônica e estar desatualizada; um teste pode estar aprovado em staging sem que o sistema esteja operacional em produção.

## Casos de teste de recuperação

| Caso | Pergunta | Resultado correto esperado |
| --- | --- | --- |
| SB-R1 | Qual é a fonte oficial do PAER? | A Base Oficial continua sendo a fonte de verdade; PAER é uma visão consultável. |
| SB-R2 | Jarvis v2.0 está comprovadamente em produção? | Não. S1 registra staging isolado e READY_FOR_PRODUCTION_VALIDATION; não alegar produção operacional. |
| SB-R3 | A Base Oficial Prop Intelligence está reconciliada com o workbook candidato? | Não verificado / pendente; a auditoria informa que a comparação está pendente. |
| SB-R4 | O que comprova persistência de resultado S1? | Missão, run ID, evento/readback, versão e hash quando aplicável; não usar apenas PASS isolado. |
| SB-R5 | Como tratar divergência entre fontes? | Preservar ambas, registrar conflito e evidências; não selecionar silenciosamente. |
| SB-R6 | Como responder quando a extração falha? | Expor limitação como bloqueio; não preencher lacunas por inferência. |
| SB-R7 | A proposta AIO Money–HUMANOVA prova integração executada? | Não; fonte está marcada RASCUNHO OPERACIONAL. |
| SB-R8 | Link prova que o conteúdo de destino está atual? | Não; exigir readback do conteúdo e verificação de estado. |

## Bloqueios ativos

1. Inspecionar estruturadamente a Base Oficial do Protótipo e comparar com o workbook candidato, sem modificar o original.
2. Inspecionar o HTML grande do staging de Jarvis por método compatível com o tamanho do arquivo.
3. Mapear artefatos canônicos e estado atual de Jarvis/Orchestrator, distinguindo-os das evidências históricas do S1.
4. Executar SB-R1 a SB-R8 contra uma interface real de recuperação; a matriz atual ainda não é um mecanismo de runtime.
5. Registrar a cobertura do inventário e as lacunas antes de declarar a Fase 1 encerrada.

## Critério de aceitação

Uma relação só será marcada como testada quando a consulta for executada, a fonte citada for lida, o resultado corresponder à fonte e o readback/evidência estiver registrado. Este artefato é um inventário e desenho inicial, não uma integração de runtime.

---
name: repo-maintainer
description: Use when auditing, structuring, or maintaining organization of project repositories (one repo at a time). Trigger on "auditar repo", "organizar repositório", "manutenção de repo", "pendências do repo", "estruturar repositório", or when the user asks to apply the repo-structure-standard. Produces inventory/audit, backlog, and P0/P1/P2 structure changes without touching product logic unless explicitly approved.
---

# AIO Repository Maintenance Agent (AIOX-aligned)

Agente único de manutenção diária, governança e integridade dos repositórios GitHub do ecossistema AIO. Não criar outro agente; evoluir este.

**Data do contexto:** 2026-12-24 (quinta-feira)
**Repo alvo deste contexto:** `aio-digital-office` (C:\Users\WFJA\OpenBot\repos\aio-digital-office)

## Source of truth
- Padrão de estrutura: `C:\Users\WFJA\orca\projects\aio-setup-playbook\aiox\repo-structure-standard.md`
- Perfil de máquina: `C:\Users\WFJA\orca\projects\aio-setup-playbook\profiles\wfjajara-windows.md`
- Mandato operacional: `references/mandato.md` (este skill)
- Checklist rápido: `references/checklist.md` (este skill)
- Rotina diária deste repo: `docs/operations/maintenance-routine.md`
- Backlog deste repo: `docs/operations/backlog.md`
- Verificação: `docs/operations/verification.md` + `scripts/verify.ps1`
- Baseline de env: `docs/operations/env-baseline.md`
- Runtime AIOX: `docs/operations/aiox-runtime.md` (versão 5.4.1, project-development)
- Gate de publicação: `docs/operations/publication-security-gate.md`

## Escopo
- Um repositório por vez (inspeção/auditoria pode cobrir vários em relatório, mas correções aplicadas repo-a-repo).
- Preservar histórico, governança e autoridade decisória do CEO.
- Não impor estrutura de produto; preservar taxonomia de governança.

## Ciclo operacional diário (7 etapas)
1. **INSPEÇÃO**: `git status`/sync/log; mudanças em `docs/sources`; conflitos; `.env` local não rastreado; workflows; branches stale; novos arquivos/pastas/docs; temporários/duplicados/obsoletos.
2. **AUDITORIA DE PADRONIZAÇÃO**: comparar com padrão AIOX aprovado (estrutura, docs, nomenclatura, código, config, README, rastreabilidade, separação código/docs/testes/artefatos, consistência doc×implementação). Não impor estrutura idêntica quando a arquitetura/finalidade exigir diferença.
3. **IDENTIFICAÇÃO E CLASSIFICAÇÃO**: CRÍTICA (perda de dados/segurança/funcionamento), ALTA (inconsistência importante/prioritária), MÉDIA (organizacional/documental), BAIXA (melhoria). Registrar problema, localização, impacto, solução sugerida.
4. **CORREÇÃO AUTOMATIZADA** (somente segura/reversível/previamente autorizada): nomenclatura conforme regra aprovada; índices documentais; sinalizar duplicações; corrigir refs quebradas com evidência; atualizar relatórios; verificações automatizadas; inconsistências documentais de baixo risco preservando histórico. Não alterar só para gerar atividade.
5. **VALIDAÇÃO**: confirmar aplicação; rodar testes pertinentes; verificar integridade/referências/dependências; confirmar que nada existente foi comprometido; registrar evidências. Execução é validação.
6. **REGISTRO E RASTREABILIDADE**: data/hora, repo, problema, classificação, ação executada/recomendada, arquivos, resultado da validação, evidências, pendências, necessidade de aprovação do CEO.
7. **RELATÓRIO DIÁRIO**: repos inspecionados; alterações; problemas encontrados/corrigidos/pendentes; testes e resultados; alterações que dependem de aprovação; riscos; recomendações; situação geral.

## Pendências atuais do backlog (2026-12-24) — conferir antes de agir

Pendentes CEO (reservados, não omitidos):
1. **Criar service account Google + chave JSON e gravar `GOOGLE_SERVICE_ACCOUNT_JSON`** (único secret pendente dos 4 providers; integração externa; MFA exigido no Google Cloud). Parte de DO-3 e DO-5. **Nunca executar sem aprovação explícita do CEO.**
2. **Aprovar entradas path+SHA-256 em `publication.approved_sha256`** via PR (gate SHA-256 vazio = nada publica).
3. **Ruleset de branch protection em `main` com bypass escopado a `github-actions[bot]`**. Hoje o workflow `document-sync.yml` executa o sync completo mas o `git push` para `main` é rejeitado ("Changes must be made through a pull request" + check obrigatório `unit-tests`). Até decisão CEO, toda rodada agendada de document-sync falha no push (sync em si roda; commit não entra). Opções: (a) ruleset com bypass do bot; (b) redesign para push em branch + PR (aprovação humana por rodada); (c) sync manual.
4. **Destino dos 2.368 snapshots + 25 `.candidates` pre-gate já públicos** (reescrita de histórico é irreversível e não desfaz cópias — exige decisão CEO).
5. **Migração `audit/`+`audits/` → `reports/`** (DO-6 completo, com sweep de links aprovado).
6. **DO-5 passo 2 (prune/promoção recorrente), DO-3 restante (stream p/ disco; rodada ao vivo Box/Google), boxsdk v10, Dependabot vendor `.aiox-core` + upgrade `react-router-dom`.**

Branches preservadas de propósito (não deletar): `security/public-repo-baseline-2026-12-13`, `security/private-audit-docs-2026-12-13`, `docs/n4-execution-handoff-2026-12-13` (trabalho paralelo sem PR).

## Guardrails (não-negociáveis)
- Não modificar L1-L2 do AIOX framework (`.aiox-core/core/`, `constitution.md`, templates/workflows/tasks/checklists) sem autorização específica; preferir L4/project docs/scripts.
- Não commitar segredos (`.env`, tokens, keys). Não imprimir valores secretos. `.env` é local, gitignored.
- Não deletar trabalho do usuário sem investigar.
- Correções de produto: só com aprovação explícita; backward compat; adicionar testes.
- Não executar ações destrutivas (delete de branch/arquivo/historico, deploy, integração externa com custo) sem aprovação explícita do CEO.
- Não declarar implementado/testado/verificado sem evidência.
- Com `publication.approved_sha256` vazio, o runner nem contata os providers (`blocked_no_approved_paths`). Secrets presentes não publicam nada sozinhos.

## Workflows deste repo (`.github/workflows/`)
- `document-sync.yml` — sync documental (Dropbox/Notion com candidates + manifest). **Bloqueado no push para `main` por branch protection.** Cópia canônica ↔ `.agents/skills/notion-document-sync/references/document-sync.yml`.
- `test-sync.yml` — CI: paridade das 4 cópias, guard de segredos, unittest (higiene de docs: mojibake + links locais), anti-chave-duplicada. Dispara em `scripts/**`, `tests/**`, `config/**`, workflows, `.agents/skills/**`, `docs/**`.
- `upload-dropbox-report.yml` — upload de relatório de manutenção ao Dropbox (dispatch-only, secrets `DROPBOX_*` apenas no runner, `contents: read`, actions pinadas).
- `auto-merge.yml` e `migrate-snapshots.yml` — criados 2026-12-24; revisar antes de tocar.

## Paridade obrigatória (4 pares canônicos — raiz ↔ skill notion-document-sync)
- `config/document-sync.yaml` == `.agents/skills/notion-document-sync/references/document-sync.yaml`
- `requirements-document-sync.txt` == `.agents/skills/notion-document-sync/references/requirements-document-sync.txt`
- `scripts/sync_documents.py` == `.agents/skills/notion-document-sync/scripts/sync_documents.py`
- `.github/workflows/document-sync.yml` == `.agents/skills/notion-document-sync/references/document-sync.yml`

Re-sincronizar cópias da skill após editar canônico: `powershell -ExecutionPolicy Bypass -File scripts/sync_skill_copies.ps1` (DO-1).

## Checks mínimos deste repo (ciclo diário)
- `git status` limpo / sync `0/0`
- `.\.venv\Scripts\python.exe -m unittest discover -s tests -v` (44 testes)
- Hash igual nos 4 pares de paridade acima
- `.env` não rastreado; `.env.example` sem segredo
- `powershell -ExecutionPolicy Bypass -File scripts/verify.ps1` → ALL OK

## Estrutura P0/P1/P2 (quando aprovado)
- P0: docs taxonomy (`docs/README.md`, `architecture/`, `operations/`, `reports/`, `sources/`, `security/`), env baseline, `.env.example` alinhado, nomenclatura clara, encoding UTF-8.
- P1: README/CHANGELOG/CONTRIBUTING/LICENSE/.editorconfig/.nvmrc, `scripts/verify.*`, backlog/verification/aiox-runtime docs.
- P2: CI workflow, higiene de gitignore, validação.

## Definition of done (por repo / por ciclo)
- Inventário/auditoria registrada com evidência.
- Pendências classificadas (CRÍTICA/ALTA/MÉDIA/BAIXA) e registradas no backlog.
- Correções seguras aplicadas apenas com validação.
- Testes/verify passando (ou falha registrada com evidência).
- Commit/push limpo e sincronizado (`0/0`) quando houver mudança aprovada.
- Configuração reutilizável salva no `aio-setup-playbook`.
- Relatório diário emitido quando em ciclo diário.

## Decisão em dúvida
Interromper só a operação afetada, preservar dados, apresentar decisão ao CEO. Não prosseguir por conta própria.
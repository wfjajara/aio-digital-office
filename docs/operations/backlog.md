# Backlog / pendencias - aio-digital-office

Status: atualizado 2026-12-12 (revisao + triagem + correcoes + merges aprovados pelo CEO).

## Resolvido (2026-12-13)
- [x] Box + Google Drive habilitados no sync documental (config/document-sync.yaml, env do workflow, paridade da skill, env-baseline) - autorizacao CEO. Secrets `BOX_ROOT_FOLDER_ID`/`BOX_JWT_CONFIG`/`GOOGLE_DRIVE_ROOT_FOLDER_ID`/`GOOGLE_SERVICE_ACCOUNT_JSON` pendentes no GitHub Secrets (CEO); ate la os providers falham fechado e o desfecho e registrado no manifest.
- [x] Manifest do sync agora e escrito direto no caminho canonico (`write_manifest`): antes, mudancas iam para `.candidates` e o cache incremental nunca avancava (todo run baixava tudo). Snapshots de conteudo mantem o fluxo candidato/promocao. Evidencia: runs 49031037971 (cancelado no meio, commit parcial 6c8b6af com 966 arquivos, manifest intacto de 2026-12-06).
- [x] GitHub Actions billing resolvido pelo CEO (cartao + repos publicos); runs executam. Registro Notion da frota 2026-12-13.
- [x] Guard anti-arquivo-gigante no sync (limite 90 MiB): no run 49061748544 o download concluiu, mas o push do bot foi rejeitado pelo GitHub (GH001: zip de 260 MB > limite 100 MB). Dropbox/Box/Google Drive agora pulam arquivos oversized antes do download e registram em `oversized_files` no manifest; timeout do job 45 -> 120 min.
- [x] Sync 49065501055 concluido (2026-12-13): Dropbox synced_with_skips (1849 docs; zip de 273 MB pulado pre-download e registrado em oversized_files), Notion synced_with_candidates (24), Box/Google failed fechado somente por secrets ausentes (CEO). Commit do bot 972f67a; verify.ps1 ALL OK.
- [x] Dependabot do repo criado e escopado (pip + github-actions, sem vendor .aiox-core/); PRs vendor da frota inteira triados em 2026-12-13 (merge de actions/patches com teste, close de vendor/majors com evidencia).

## Resolvido (2026-12-12)
- [x] Mojibake/encoding corrigido em README, package.json, SECURITY.md, CONTRIBUTING.md.
- [x] `.env.example` alinhado as variaveis reais do sync + `AIOX_VERSION=5.4.1`.
- [x] Baseline operacional criado (`docs/operations/*`, `docs/README.md`).
- [x] `AGENTS.md` alinhado ao contexto real do repo.
- [x] `scripts/verify.ps1` criado e ajustado (exit code explicito; ALL OK).
- [x] Higiene de repo: `.editorconfig`, `CHANGELOG.md`, `LICENSE` (proprietario).
- [x] Revisao/inventario multi-lente registrada: `docs/audits/review-2026-12-12.md` | Notion: https://app.notion.com/p/434fd84ad77781c5b247d4e707350d5d?pvs=204
- [x] Branch `origin/dependabot/pip/requests-2.33.0` (SHA 0f2b0c8) triado como CONTAMINADO/obsoleto (bump requests ja estava em main; branch trazia mudancas .agent/.agents). Branch remoto deletado (aprovacao CEO). Bump requests mantido em main.
- [x] Branch `origin/docs/cross-repository-reconciliation-2026-12-06` (SHA 64dfa58) MERGEADO em main (clean, doc-only) e branch remoto deletado.
- [x] Branch `origin/feat/global-architecture-and-module-boundaries-v1` (SHA ba5fd1f) MERGEADO em main (conflito docs/README.md resolvido mantendo indice canonico) e branch remoto deletado.
- [x] Branch local backup `backup/pilot-before-main-sync-2026-12-11` (SHA eec4700) deletado (aprovacao CEO).
- [x] `npm audit fix` aplicado em `.aiox-core/scripts/diagnostics/health-dashboard/package-lock.json` (aprovacao CEO; correcao segura). 2 vulns remanescentes exigem upgrade breaking (react-router-dom) — adiado.
- [x] Politica docs/sources: snapshots em `docs/sources/` sao artefatos sincronizados (nao editar manualmente); revisao mensal de volume/duplicidade; sem delecao automatica sem aprovacao CEO.

## Pendente (externo / nao resolvivel por codigo local)
- [ ] **GitHub Dependabot alerts (64 open no momento do push; 1 critical, 40 high, 20 moderate, 3 low)**: maioria em `.aiox-core/scripts/diagnostics/health-dashboard/package-lock.json`. Fix parcial aplicado; restante depende de rescan do GitHub e/ou upgrade breaking (react-router-dom) com teste. Acompanhar em https://github.com/wfjajara/aio-digital-office/security/dependabot
- [ ] **Secrets Box/Google no GitHub** (CEO): adicionar `BOX_JWT_CONFIG`, `BOX_ROOT_FOLDER_ID`, `GOOGLE_SERVICE_ACCOUNT_JSON`, `GOOGLE_DRIVE_ROOT_FOLDER_ID` em Settings > Secrets and variables > Actions. Sem eles, so Notion+Dropbox sincronizam.

## Baseline
- 2026-12-12: 16/16 testes OK no .venv; verify.ps1 ALL OK (exit 0). Main sincronizado com origin.

## Daily inspection 2026-12-12 (repo-maintainer)
- Inspected: branch main sync 0/0, working tree clean, no stash/conflicts, .env untracked, last commit b6bb1f5.
- Classification: no new CRITICA. ALTA pending (unchanged): Dependabot alerts maioria em .aiox-core health-dashboard (fix parcial aplicado; majors exigem upgrade validado); GitHub Actions billing a confirmar pelo CEO.
- BAIXA: .nvmrc ausente; workflows nomeados document-sync.yml/test-sync.yml (sem ci.yml dedicado) - funcional, nao forcar renomeacao.
- Validation: powershell -ExecutionPolicy Bypass -File scripts/verify.ps1 (ver relatorio diario no playbook).

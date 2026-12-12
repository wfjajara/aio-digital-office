# Backlog / pendencias - aio-digital-office

Status: atualizado 2026-12-12 (revisao + triagem + correcoes + merges aprovados pelo CEO).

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
- [ ] **GitHub Actions billing**: confirmar estado real no GitHub (CEO). Nao resolvivel via codigo local.

## Baseline
- 2026-12-12: 16/16 testes OK no .venv; verify.ps1 ALL OK (exit 0). Main sincronizado com origin.

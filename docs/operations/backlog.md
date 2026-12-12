# Backlog / pendencias - aio-digital-office

Status: atualizado 2026-12-12 (revisao + triagem + correcoes seguras).

## Resolvido nesta rodada (2026-12-12)
- [x] Mojibake/encoding corrigido em README, package.json, SECURITY.md, CONTRIBUTING.md.
- [x] `.env.example` alinhado as variaveis reais do sync + `AIOX_VERSION=5.4.1`.
- [x] Baseline operacional criado (`docs/operations/*`, `docs/README.md`).
- [x] `AGENTS.md` alinhado ao contexto real do repo.
- [x] `scripts/verify.ps1` criado e ajustado (exit code explicito; ALL OK).
- [x] `npm test`/docs de verificacao apontam para fluxo canonico.
- [x] Rotina diaria registrada (repo-maintainer / playbook).
- [x] Revisao/inventario multi-lente registrada: `docs/audits/review-2026-12-12.md` | Notion: https://app.notion.com/p/434fd84ad77781c5b247d4e707350d5d?pvs=204
- [x] Higiene de repo (seguro): `.editorconfig`, `CHANGELOG.md`, `LICENSE` (proprietario) adicionados.

## Pendente (CEO/externo/decisao) - NAO executar sem aprovacao
- [ ] **Dependabot PR #8 / branch `origin/dependabot/pip/requests-2.33.0` (TRIADO - NAO MERGEAR COMO ESTA)**: branch contem bump `requests 2.32.3 -> 2.33.0` (1 commit) MAS tambem inclui mudancas em `.agent/` e `.agents/skills/*` (skills sync) divergentes do estado atual. Risco de regressao. Acao CEO: fechar PR/branch e recriar bump limpo, ou cherry-pick somente do bump de dependencia.
- [ ] **`origin/docs/cross-repository-reconciliation-2026-12-06` (TRIADO - aguardando decisao CEO)**: 10 commits de reconciliacao documental (Box/Dropbox/manifest/snapshots). Nao mergeado; pode conter trabalho documental util. Acao CEO: revisar e decidir merge/cherry-pick/fechar.
- [ ] **`origin/feat/global-architecture-and-module-boundaries-v1` (TRIADO - aguardando decisao CEO)**: 10+ commits de arquitetura/boundaries/governanca. Nao mergeado. Acao CEO: revisar e decidir merge/cherry-pick/fechar.
- [ ] **Branch local `backup/pilot-before-main-sync-2026-12-11`**: backup local. Nao apagar sem confirmacao CEO.
- [ ] **GitHub Actions billing**: confirmar estado real do billing/Actions no GitHub (CEO).
- [ ] **64 vulnerabilidades Dependabot no default branch** (1 critica, 40 high, 20 moderate, 3 low): triagem no GitHub Security/Dependabot (CEO). Bump limpo de requests pode ser parte da solucao, mas PR atual esta contaminado.
- [ ] **Monitorar `docs/sources`**: 247 arquivos de snapshots sincronizados; definir politica de retencao/ruido.

## Melhorias opcionais (baixo risco)
- [ ] Avaliar ruff/black/pyproject para tooling Python se o codigo crescer.
- [ ] Considerar `.nvmrc`/pinagem Node (package.json existe; runtime principal e Python).

## Baseline
- 2026-12-12: 16/16 testes OK no `.venv`; verify.ps1 ALL OK (exit 0). CI workflows presentes.

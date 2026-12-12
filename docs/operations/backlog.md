# Backlog / pend?ncias ? aio-digital-office

Status: atualizado 2026-12-12 (auditoria + estrutura??o aplicada).

## Resolvido nesta rodada
- [x] Mojibake/encoding corrigido em README, package.json, SECURITY.md, CONTRIBUTING.md.
- [x] `.env.example` alinhado ?s vari?veis reais do sync + `AIOX_VERSION=5.4.1`.
- [x] Baseline operacional criado (`docs/operations/*`, `docs/README.md`).
- [x] `AGENTS.md` alinhado ao contexto real do repo.
- [x] `scripts/verify.ps1` criado (usa `.venv`).
- [x] `npm test`/docs de verifica??o apontam para fluxo can?nico.
- [x] Rotina di?ria registrada (repo-maintainer / playbook).

## Pendente (CEO/externo/monitorar)
- [ ] **GitHub Actions billing**: CONTRIBUTING registra restri??o; confirmar estado real do billing/Actions no GitHub (CEO). At? l?, manter revis?o manual expl?cita.
- [ ] **Higiene de branches stale** (requer confirma??o antes de apagar remoto): locais `backup/pilot-before-main-sync-2026-12-11`, `docs/aiox-architecture-governance`, `docs/aiox-core-audit-2026-12-07`, `feat/install-aiox-core-v5.4.1`, `pilot/aiox-installation-smoke-test`; remotos `origin/docs/*`, `origin/dependabot/pip/requests-2.33.0`. N?o apagar sem evid?ncia de merge + aprova??o.
- [ ] **Dependabot PR #8 (`requests-2.33.0`)**: triagem/merge conforme pol?tica.
- [ ] **Monitorar `docs/sources`**: volume/ru?do de snapshots sincronizados.
- [ ] **Lint/format Python** (opcional): avaliar ruff/black/pyproject.
- [ ] **`.python-version`/pinagem local**: adicionar se aprovado (CI j? usa 3.12).

## Baseline
- 2026-12-12: 16/16 testes OK no `.venv`; falha no Python de sistema sem deps (registrado). CI workflow presente.

## Revisao 2026-12-12
- [x] Revisao/inventario multi-lente registrada: docs/audits/review-2026-12-12.md | Notion: https://app.notion.com/p/434fd84ad77781c5b247d4e707350d5d?pvs=204 (evidencia: verify.ps1 ALL OK, 16/16 testes; git limpo/sync).
- [ ] Pendencias CEO: triagem 3 branches remotos nao-mergeados + PR/dependabot/billing + politica docs/sources + decisao sobre branch backup local.



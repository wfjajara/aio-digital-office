# Backlog / pendencias - aio-digital-office

Status: atualizado 2026-12-12 (revisao + triagem + correcoes + merges aprovados pelo CEO).

## Resolvido (2026-12-13) — continuacao: correcao aplicada + limpeza de branches
- [x] PR #34 mergeado (6a98d88... via c9f718b): hardening do repo publico. Regressao pos-merge: chave `permissions:` duplicada no document-sync.yml (startup failure runs 49149388981/49149578986) — corrigida pelo PR #35 (fb195d8) e PR #36 (6d05f6b, teste de regressao anti-chave-duplicada, 25+ testes OK).
- [x] Limpeza de branches remotas com PR mergeado/encerrado (15 deletadas: 10 dependabot incl. vendor fechados #9/#15-#17/#20/#21/#24/#25, feat/n4 #33, feat/security #34, fix/document-sync #36, fix/security-workflow-permissions #35, security/sha256-publication-gate #37). Preservadas de proposito: `security/public-repo-baseline-2026-12-13`, `security/private-audit-docs-2026-12-13`, `docs/n4-execution-handoff-2026-12-13` (trabalho paralelo sem PR). Branches locais mergeadas tambem removidas.
- [x] Sessao paralela da frota mergiou o publication gate SHA-256 (#37, config `publication.mode: sha256_allowlist`, aprovações vazias = nada publica sem aprovacao) — ver `docs/operations/publication-security-gate.md`.
- [ ] **Nao resolvido por limite de autorizacao (nao e omissao)**: (1) secrets Box/Google — criar credencial/integracao nova e reservado (secao 11 da ordem N4); alem disso o Google Cloud exigia MFA na verificacao de 2026-12-13. (2) Branch protection ingenua em `main` bloquearia o push direto do bot de sync documental (`document-sync.yml` commita em main); protecao correta exige ruleset com bypass do bot — decisao/config especifica do CEO. (3) Fonte Base44 do portal — acesso/export nao disponivel. (4) Alertas Dependabot vendor `.aiox-core` (30) — congelado por politica; update exige ciclo proprio aprovado.

## Resolvido (2026-12-13) — seguranca do repo publico (branch feat/security-public-repo-2026-12-13)
- [x] Visibilidade **publica confirmada como intencional pelo CEO** (maximizar Actions gratuitos); nao retornar a privado sem decisao contraria. README e SECURITY.md alinhados.
- [x] Auditoria de segredos: `.env`/`*.pem`/`*.key` nunca commitados (log historico); nenhum padrao de alta confianca (ghp_/github_pat_/AKIA/chave privada/secret_ notion/JWT) na arvore atual, inclusive docs/sources.
- [x] **GitHub Secret Scanning + Push Protection habilitados** via API (2026-12-13). Limitacao: non-provider patterns e validity checks permanecem disabled pela conta.
- [x] Guard de padroes de segredo em `verify.ps1` + CI `test-sync.yml` (testado negativo: token fake em arquivo rastreado e detectado).
- [x] Workflows: permissoes minimas (`contents: read` default; write so no job de sync) e actions pinadas por SHA (checkout/setup-python v7). Paridade da copia da skill mantida.
- [x] `.gitignore` ampliado (.env.*, !.env.example, *.p12/*.pfx, *credentials*.json, *service-account*.json); `SECURITY.md` reescrito para repo publico (nunca expor + rotacao em caso de vazamento).
- [ ] PR `feat/security-public-repo-2026-12-13` aguardando revisao/merge do CEO. Branch protection em main e limpeza de branches dependabot seguem pendentes de decisao (item 5 original).

## Resolvido (2026-12-13) — execucao N4 em branch feat/n4-evolucao-2026-12-13
- [x] Placeholders de arquitetura corrigidos (docs/architecture/README.md: 14 modulos nomeados do catalogo oficial; M01 com mandato CEO-ratificado) - N4-BASE-03. Evidencia: docs/operations/n4-execution-report-2026-12-13.md.
- [x] Divergencia de visibilidade registrada (GitHub reporta public; README nao afirma mais private; nenhuma mudanca de visibilidade feita) - N4-BASE-07 aguarda confirmacao do CEO.
- [x] Handoff CEO-N4 criado (arquivo nao existia no repo) + mapa M01-M14 com estados NAO MAPEADO/NAO VERIFICADO preservados (docs/architecture/module-mapping-2026-12-13.md). Portal/Base44: codigo-fonte NAO localizado em GitHub nem nos clones locais (bloqueio registrado, nao resolvido).
- [x] DO-8 (parcial): dead code TEXT_SUFFIXES/google_export_mime removido; load_config valida schema (sources nao-vazio, providers e sync como mappings). Testes: 18 -> 24, verify.ps1 ALL OK.
- [x] DO-5 passo 1 (report-only): manifest ganha stale_files (detect_stale_files, omite provider failed/disabled) e candidate_files com idade (inventory_candidates). Nada deletado; prune segue desligado aguardando aprovacao.
- [x] DO-3 (parcial, codigo): cache incremental Box (modified_at) e Google (modifiedTime + size string normalizado p/ int, senao o guard oversized nunca disparava) via cache_hit fail-safe (size+modified+sha256 local); main passa cache aos 4 providers. Google TESTADO com fakes; Box NAO VERIFICADO ao vivo (sem secrets). Pendente: stream p/ disco + rodada real com secrets.

## Resolvido (2026-12-13)
- [x] Box + Google Drive habilitados no sync documental (config/document-sync.yaml, env do workflow, paridade da skill, env-baseline) - autorizacao CEO. Secrets `BOX_ROOT_FOLDER_ID`/`BOX_JWT_CONFIG`/`GOOGLE_DRIVE_ROOT_FOLDER_ID`/`GOOGLE_SERVICE_ACCOUNT_JSON` pendentes no GitHub Secrets (CEO); ate la os providers falham fechado e o desfecho e registrado no manifest.
- [x] Manifest do sync agora e escrito direto no caminho canonico (`write_manifest`): antes, mudancas iam para `.candidates` e o cache incremental nunca avancava (todo run baixava tudo). Snapshots de conteudo mantem o fluxo candidato/promocao. Evidencia: runs 49031037971 (cancelado no meio, commit parcial 6c8b6af com 966 arquivos, manifest intacto de 2026-12-06).
- [x] GitHub Actions billing resolvido pelo CEO (cartao + repos publicos); runs executam. Registro Notion da frota 2026-12-13.
- [x] Guard anti-arquivo-gigante no sync (limite 90 MiB): no run 49061748544 o download concluiu, mas o push do bot foi rejeitado pelo GitHub (GH001: zip de 260 MB > limite 100 MB). Dropbox/Box/Google Drive agora pulam arquivos oversized antes do download e registram em `oversized_files` no manifest; timeout do job 45 -> 120 min.
- [x] Sync 49065501055 concluido (2026-12-13): Dropbox synced_with_skips (1849 docs; zip de 273 MB pulado pre-download e registrado em oversized_files), Notion synced_with_candidates (24), Box/Google failed fechado somente por secrets ausentes (CEO). Commit do bot 972f67a; verify.ps1 ALL OK.
- [x] Dependabot do repo criado e escopado (pip + github-actions, sem vendor .aiox-core/); PRs vendor da frota inteira triados em 2026-12-13 (merge de actions/patches com teste, close de vendor/majors com evidencia).
- [x] PRs pip #26/#27 (actions), #28 (dropbox 12.2.5), #29 (google-auth 2.63.4), #30 (google-api-python-client 2.204.0) e #31 (requests 2.34.2) mergeados em 2026-12-13 com sync da copia espelhada da skill (parity). PR #32 (boxsdk 10.21.0) FECHADO sem merge: v10 e SDK gerado novo (`box_sdk_gen`, sem o pacote `boxsdk` legacy que o script importa). Main pinou `boxsdk>=4.23.0,<10.0.0` (ultima linha com `JWTAuth.from_settings_dictionary`, verificado no wheel).
- [x] Template do workflow na skill (`references/document-sync.yml`) atualizado do estado stale (v4/v5, 30 min) para o canonico (v6, 120 min, concurrency, promote) e promovido a 4o par de parity em `verify.ps1` + `test-sync.yml`.
- [x] Mojibake residual corrigido em `maintenance-routine.md`, `env-baseline.md`, `aiox-runtime.md` e `AGENTS.md` (acentos restaurados do contexto) + guard no `verify.ps1` (UTF-8 estrito + padrao letra-interrogacao-letra nos docs vivos, URLs ignoradas). Smoke doc sem flag `--once` inexistente; contagem de testes 16 -> 18.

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
- [ ] **Secrets Box/Google no GitHub** (CEO): adicionar `BOX_JWT_CONFIG`, `BOX_ROOT_FOLDER_ID`, `GOOGLE_SERVICE_ACCOUNT_JSON`, `GOOGLE_DRIVE_ROOT_FOLDER_ID` em Settings > Secrets and variables > Actions. Sem eles, so Notion+Dropbox sincronizam. Verificacao 2026-12-13 via navegador Orca (sessoes logadas): console de desenvolvedores do Box (`app.box.com/developers/console`) nao tem nenhum aplicativo criado e o Google Cloud exige MFA para abrir `console.cloud.google.com/iam-admin/serviceaccounts`; ou seja, nao ha credenciais existentes para apenas ler. Criar app JWT Box / service account Google = integracao externa nova, exige aprovacao explicita do CEO (AGENTS.md regra 5). Alternativas: CEO fornece os 4 valores ou autoriza a criacao controlada via UI. ATUALIZACAO 2026-12-13: CEO autorizou e aprovou explicitamente a criacao do zero via navegador (Orca/Chrome), sem adiar. App Box `AIO Digital Office Sync` (client id v24iw8muueghvnlvi20fdzzjukdzdvmp) criado no console; falta concluir chave JWT + scopes + salvar e gravar os secrets via `gh secret set`. Google Cloud: criar service account + chave JSON + habilitar Drive API na mesma rodada.

## Pendente (codigo, registrado 2026-12-13 - revisao de arquitetura)
- [ ] **DO-1 (medio) Single-source das copias da skill**: PRs pip do Dependabot bumpam so a copia raiz e quebram a parity ate alguem re-copiar (foi o caso dos PRs #28-#31). Avaliar skill copiar da canonica no install ou parity por conjunto de pins (nao byte-a-byte) para requirements.
- [ ] **DO-3 (alta, esforco M-L) Sync incremental completo**: contrato de cache implementado em 2026-12-13 (branch N4; ver Resolvido acima). Resta: stream para disco, teste ao vivo Box/Google com secrets, e hashing incremental Dropbox/Notion.
- [ ] **DO-5 (media) Lifecycle de stale/candidates**: passo 1 report-only implementado em 2026-12-13 (branch N4). Resta passo 2: prune de stale e promcao recorrente de candidates — ambos exigem aprovacao explicita.
- [ ] **DO-6 (media) Taxonomia docs**: `docs/audit/` vs `docs/audits/` (nomes quase iguais, fora do padrao `reports/`); `README-ADDENDUM-SOURCE-RECONCILIATION-v1.0.md` orfao; dois backlogs (`operations/backlog.md` vs `governance/implementation-backlog.md`). Documentar distincao + linkar addendum ja; migracao com sweep de links depois.
- [ ] **DO-8 (baixa/media) Dead code e cobertura**: dead code e schema-check resolvidos em 2026-12-13 (branch N4). Resta: testes de paginacao Box/Google/Dropbox e auditoria de chaves de config nao lidas.
- [ ] **boxsdk v10 (media)**: migrar `sync_box` para o SDK gerado `box_sdk_gen` (Box, `Authorizations`/JWT novo) em ciclo dedicado com testes; ate la o pin `<10` protege. PR #32 fechado com essa justificativa.

## Baseline
- 2026-12-12: 16/16 testes OK no .venv; verify.ps1 ALL OK (exit 0). Main sincronizado com origin.

## Daily inspection 2026-12-12 (repo-maintainer)
- Inspected: branch main sync 0/0, working tree clean, no stash/conflicts, .env untracked, last commit b6bb1f5.
- Classification: no new CRITICA. ALTA pending (unchanged): Dependabot alerts maioria em .aiox-core health-dashboard (fix parcial aplicado; majors exigem upgrade validado); GitHub Actions billing a confirmar pelo CEO.
- BAIXA: .nvmrc ausente; workflows nomeados document-sync.yml/test-sync.yml (sem ci.yml dedicado) - funcional, nao forcar renomeacao.
- Validation: powershell -ExecutionPolicy Bypass -File scripts/verify.ps1 (ver relatorio diario no playbook).

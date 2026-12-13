# Relatório de manutenção — continuação 2026-12-13 (equipe AIOX)

**Repo:** `aio-digital-office` · **Branch:** `docs/maintenance-continuation-2026-12-13` · **Base:** `main@90d0062`
**Método:** skill `repo-maintainer` (7 etapas) + padrão `aio-setup-playbook/aiox/repo-structure-standard.md` (P0/P1/P2).
**Equipe AIOX convocada (auditoria read-only em paralelo):** Arquitetura (Aria), Segurança, QA+DevOps (Quinn+Gage). Aplicação centralizada no agente principal para evitar conflito de escrita.

## 1. Inspeção (evidência)
- `main` limpo, sincronizado `0/0` com `origin`, sem PRs/issues abertos no início do ciclo.
- Secrets (somente nomes, via `gh secret list`): presentes `BOX_JWT_CONFIG`, `BOX_ROOT_FOLDER_ID`, `GOOGLE_DRIVE_ROOT_FOLDER_ID`, Dropbox e Notion; **ausente** `GOOGLE_SERVICE_ACCOUNT_JSON`.
- Baseline pré-ciclo: 29/29 testes OK + `verify.ps1` ALL OK — **mas** com falso-negativo de mojibake e 3 links mortos (ver achados).

## 2. Achados classificados (consenso das 3 auditorias)
| Sev | Achado | Evidência |
|---|---|---|
| ALTA | Links mortos pós-vault `90d0062` | README raiz (3), `documentation-status.md` (4), addendum (2) |
| ALTA | Mojibake: guard com falso-negativo; alegação "corrigido" falsa | `verify.ps1` regex antiga não casava `??`/borda; `?` literal em 3 living docs + skill `repo-maintainer` |
| ALTA | Guard de segredos não disparava em mudança só-docs | `test-sync.yml` sem `docs/**` nos paths |
| ALTA | Gate SHA-256: bug de prefixo Google + fail-open de biblioteca | destino `google-drive/` vs config `google_drive`; `write_file`/`promote` sem policy escreviam |
| MÉDIA | DO-1 paridade frágil; DO-8 paginação sem teste (Box/Dropbox); `verification.md` 3/4 pares; env stale | backlog DO-1/DO-8 |
| BAIXA | `.nvmrc` ausente; `LICENSE` diz "private" vs repo público; contagens stale | checklist P1 |

Nenhuma CRÍTICA confirmada (sem segredo rastreado; guard = 0 hits na árvore).

## 3. Correções aplicadas (seguras, reversíveis, com teste)
1. **Links**: mortos → nota "movido ao cofre privado em 2026-12-13" (sem restaurar registros internos ao repo público); addendum linkado no índice; novo `tests/test_repo_hygiene.py` trava regressão de links locais dos índices.
2. **Mojibake**: acentos restaurados em `maintenance-routine.md`, `env-baseline.md`, `aiox-runtime.md`, `repo-maintainer` (SKILL + references). Guard endurecido: regex `(?|letter?|?letter|U+FFFD)` + lista expandida nos dois lados (`verify.ps1` ↔ teste de higiene, mesma lista).
3. **Sync/gate** (`scripts/sync_documents.py` + cópia da skill): prefixo `google-drive` aceito; sentinel `REVIEW` removido; fail-closed de biblioteca (`ALLOW_UNGATED_WRITES=False` default; opt-in só em teste).
4. **Testes novos** (29 → 37): deny-by-default sem policy (write+promote), prefixo Google, rejeição de `REVIEW`, paginação Notion (cursor) e Google (`nextPageToken`), higiene (mojibake+links).
5. **CI**: `test-sync.yml` dispara em `docs/**` e docs raiz; `persist-credentials: false` no job de testes; `verify.ps1` falha se par de paridade tiver arquivo ausente.
6. **DO-1 curto prazo**: `scripts/sync_skill_copies.ps1` (raiz canônica → skill, 4 pares, confere hash). Direção documentada em `docs/architecture/document-sync.md`.
7. **Higiene**: `.nvmrc`=20; `LICENSE` "private"→"public, all rights reserved" (grant inalterado — aguarda ratificação do CEO); `.gitignore` +`*.jwt`/`id_rsa*`/`id_ed25519*`/`.envrc`/`token.json`; `verification.md` (+4º par, seção "Não coberto"); `CONTRIBUTING.md` sem billing/lint; `CHANGELOG.md` 2026-12-13; README com quickstart; env baseline/.example alinhados (Box secrets presentes; Google SA JSON ausente).

## 4. Validação (executado)
- `.\.venv\Scripts\python.exe -m unittest discover -s tests` → **37 testes OK**
- `powershell -ExecutionPolicy Bypass -File scripts/verify.ps1` → **ALL OK** (paridade 4/4, utf8+mojibake nos 17 living docs, secret guard limpo, arquivos requeridos)
- `scripts/sync_skill_copies.ps1` → cópias sincronizadas (idempotente)
- CI no PR (test-sync em `docs/**`) → ver checks do PR

## 5. Pendente — decisão/ação do CEO (não omitido)
1. `GOOGLE_SERVICE_ACCOUNT_JSON`: criar service account Google + chave (MFA registrado em sessão anterior) e gravar o secret.
2. Aprovações `publication.approved_sha256` (path+SHA exatos, via PR) — sem isso, sync é no-op por desenho.
3. Ruleset de branch protection em `main` com bypass escopado ao bot de sync.
4. Destino de 2.368 snapshots + 25 `.candidates` pré-gate já públicos (histórico não se apaga com rewrite).
5. `LICENSE`: ratificar troca "private"→"public".
6. DO-5 passo 2, DO-3 restante (stream p/ disco, rodada ao vivo Box/Google), boxsdk v10, Dependabot vendor `.aiox-core`, paginação Box/Dropbox, chaves de config não lidas.

## 6. Sequência reutilizável (para qualquer repo / qualquer sessão)
1. Inspeção: git status/sync/log, branches, PRs, nomes de secrets, baseline de testes/verify.
2. Auditoria em paralelo por lentes AIOX (arquitetura, segurança, QA/DevOps) — read-only, com evidência arquivo:linha.
3. Classificar CRÍTICA/ALTA/MÉDIA/BAIXA; separar seguro-agora de reservado-CEO.
4. Aplicar só correções seguras/reversíveis, com teste que falha antes e passa depois.
5. Validar: testes + verify do repo + BI do guard (negativo plantado quando aplicável).
6. Branch → PR → CI verde → merge; registrar no backlog do repo.
7. Salvar a lição reutilizável no `aio-setup-playbook` (report daily + padrão, com `build_index.py` + `validate.py --strict`) — segredos/dados internos nunca.
8. Registrar no Notion (página pública-segura do ciclo) e, quando houver canal de escrita, no Dropbox; dispatchar o workflow de sync quando aplicável e registrar o run id.
9. O que não avançou: deixar explícito no backlog com classificação e próximo passo — nunca declarar SYNCED/VERIFIED sem evidência.

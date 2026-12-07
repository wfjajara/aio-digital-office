# Smoke Test da Instalação AIOX Core v5.4.1 — Relatório do Piloto

- **Data:** 2026-12-07
- **Story:** `docs/stories/0.1.aiox-installation-smoke-test.md` (executor @dev)
- **Branch:** `pilot/aiox-installation-smoke-test` (base `f6d38e9`)
- **Fonte pinada:** repo próprio `aio-framework` @ `70456b3` (tag `v5.4.1`, upstream `SynkraAI/aiox-core`); binário reporta `5.4.0` via `package.json` (divergência de lockstep da release, já registrada na auditoria).
- **Método:** execução local somente-leitura dos diagnósticos oficiais + inventário de superfícies + suíte existente. Nenhum arquivo institucional preexistente foi alterado por este piloto (apenas esta story e este relatório).

## Resultados por Acceptance Criteria

| AC | Evidência | Resultado |
|---|---|---|
| AC1 — `aiox doctor` sem FAIL | `node ..\aio-framework\bin\aiox.js doctor` → **17 PASS · 1 WARN · 0 FAIL**, exit 0. Único WARN: `windows-npx-install` (advisory de cache npx no Windows; a instalação foi feita pelo binário local pinado, não por npx) | ✅ |
| AC2 — `aiox validate` PASSED | `node ..\aio-framework\bin\aiox.js validate` → **PASSED, integridade 100%, 1172/1172 arquivos válidos** (assinatura do manifest: NOT REQUIRED), exit 0 | ✅ |
| AC3 — Superfícies de IDE presentes | Contagens abaixo; arquivos-raiz de IDE todos presentes (`AGENTS.md`, `.github/copilot-instructions.md`, `.cursor/rules/aiox-global.mdc`, `.gemini/rules.md`, `.antigravity/rules.md`, `.grok/rules/aiox-core.md`) | ✅ |
| AC4 — Suíte existente verde | `.venv\Scripts\python.exe -m unittest discover -s tests` → **5 testes OK** | ✅ |
| AC5 — Proveniência e limites registrados | Este relatório (seção “Proveniência e limitações”) | ✅ |
| AC6 — Escopo/rollback seguros | Apenas story + este relatório tocados pelo piloto; `.env` ignorado pelo Git (verificado com `git check-ignore`); rollback = descartar a branch do piloto | ✅ |

## Detalhe do doctor (resumo)

PASS: settings-json (94 deny/9 allow) · rules-files · agent-memory (10/10) · entity-registry (~20.232 linhas) · git-hooks (pre-commit + pre-push) · core-config · claude-md · ide-sync (12/12 skills + 12/12 comandos legacy) · graph-dashboard · code-intel (RegistryProvider) · node-version · npm-packages (.aiox-core deps completas) · skills-count (27) · commands-count (22) · hooks-claude-count (4) · port-denylist (1103 arquivos) · framework-3way-diff (skipped: sem árvores irmãs hub/enterprise).
WARN: `windows-npx-install` — apenas advisory.

## Superfícies instaladas (contagem de arquivos)

| Superfície | Arquivos |
|---|---|
| `.aiox-core/` (excluindo `node_modules/`) | 1.193 (total em disco com dependências: 8.475) |
| `.claude/` | 107 |
| `.codex/agents/` + `.codex/skills/` | 12 + 12 |
| `.cursor/` | 13 |
| `.gemini/` | 33 |
| `.github/agents/` (+ `copilot-instructions.md`) | 12 (+1 na raiz de `.github`) |
| `.antigravity/` + `.agent/workflows/` | 26 + 12 |
| `.grok/` | 92 (validação strict separada aprovada na instalação) |
| `.kimi/` | 12 |
| `.husky/` | 19 em disco (2 hooks do projeto versionáveis + internos `_/` do Husky) |

## Proveniência e limitações

- **Fonte:** cópia gerada pelo instalador oficial executado a partir do repo próprio pinado `aio-framework@70456b3` (tag `v5.4.1`); remote `upstream` = `SynkraAI/aiox-core`. O instalador gravou `.aiox-core/install-manifest.yaml` (validado em 100% pelo `validate`).
- **Ambiente Node:** o npm bundled das instalações nvm locais (v20/v22/v26) está quebrado (`Cannot find module './definitions.js'`). O piloto usou, **apenas nas sessões de comando**, Node v22.23.4 no `PATH` + shim temporário `corepack npm` (npm 12.2.3). Nenhuma alteração global de Node foi feita.
- **OpenCode:** o instalador não gera pasta `.opencode/` (não há IDE “opencode” no catálogo do wizard); as personas seguem acessíveis pelos espelhos globais já instalados e pelas skills geradas do projeto (`.claude/skills`, `.codex/skills`).
- **CodeRabbit:** CLI ausente neste ambiente; `core-config.yaml` declara `graceful_degradation.skip_if_not_installed: true`, portanto a revisão deste piloto foi manual (doctor/validate/testes).
- **Code-intel:** o doctor reporta RegistryProvider ativo, mas a chamada direta `isCodeIntelAvailable()` retornou `false` sem contexto de projeto — etapa tratada como advisory/skip conforme a task de validação, sem impacto no veredito.
- **Template `AGENTS.md`:** o arquivo gerado pressupõe layout de framework-dev (`bin/`, `packages/` na raiz) que não é o layout deste projeto instalado (binário em `../aio-framework`, core em `.aiox-core/`) — divergência cosmética do template, registrada para limpeza futura via merge de config, não corrigida à mão no core (L1/L2 protegidos).

## Rollback

Descartar a branch `pilot/aiox-installation-smoke-test` (nenhum commit do piloto na `main`). A instalação base permanece na branch `feat/install-aiox-core-v5.4.1` (`f6d38e9`), separada deste piloto.

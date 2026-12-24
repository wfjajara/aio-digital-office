# Environment baseline — aio-digital-office

## Variáveis usadas pelo sync (`scripts/sync_documents.py` / `config/document-sync.yaml`)

| Variável | Obrigatória | Uso |
|---|---:|---|
| `NOTION_TOKEN` | quando notion enabled | Token de integração Notion |
| `NOTION_ROOT_PAGE_ID` | não (override) | Override do root page (default no config) |
| `DROPBOX_APP_KEY` | quando dropbox enabled | OAuth app key |
| `DROPBOX_APP_SECRET` | quando dropbox enabled | OAuth app secret |
| `DROPBOX_REFRESH_TOKEN` | quando dropbox enabled | OAuth refresh token |
| `DROPBOX_ROOT_FOLDER` | quando dropbox enabled | Pasta raiz Dropbox |
| `BOX_ROOT_FOLDER_ID` | quando box enabled | Pasta raiz Box (config habilitado; secret presente no GitHub desde 2026-12-13 — nomes verificados via `gh secret list`, valores nunca impressos) |
| `BOX_JWT_CONFIG` → `BOX_CLIENT_ID`, `BOX_CLIENT_SECRET`, `BOX_ENTERPRISE_ID` (migrado para boxsdk>=10 CCG auth) | quando box enabled | CCG credentials Box (secret presente no GitHub desde 2026-13; valores nunca impressos) |
| `GOOGLE_DRIVE_ROOT_FOLDER_ID` | quando gdrive enabled | Pasta raiz Drive (config habilitado; secret presente no GitHub desde 2026-12-13) |
| `GOOGLE_SERVICE_ACCOUNT_JSON` | quando gdrive enabled | Service account JSON (**ainda ausente** no GitHub em 2026-12-13 — único secret pendente dos 4 providers) |

> Nota (gate de publicação): com `publication.approved_sha256` vazio em `config/document-sync.yaml`, o runner nem contata os providers (`blocked_no_approved_paths`). Secrets presentes não publicam nada sozinhos; publicação exige aprovação exata path+SHA-256 (ver `publication-security-gate.md`).

## AIOX local
- `NODE_ENV=development`
- `AIOX_VERSION=5.4.1` (fonte real: `.aiox-core/version.json`)

## Regras
- `.env` é local, gitignored, nunca commitar. Não imprimir valores.
- `.env.example` contém apenas chaves reais do projeto + AIOX local.
- Segredos de CI ficam em GitHub Secrets (não no repo).

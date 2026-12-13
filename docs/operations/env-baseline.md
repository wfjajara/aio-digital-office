# Environment baseline ? aio-digital-office

## Vari?veis usadas pelo sync (`scripts/sync_documents.py` / `config/document-sync.yaml`)

| Vari?vel | Obrigat?ria | Uso |
|---|---:|---|
| `NOTION_TOKEN` | quando notion enabled | Token de integra??o Notion |
| `NOTION_ROOT_PAGE_ID` | n?o (override) | Override do root page (default no config) |
| `DROPBOX_APP_KEY` | quando dropbox enabled | OAuth app key |
| `DROPBOX_APP_SECRET` | quando dropbox enabled | OAuth app secret |
| `DROPBOX_REFRESH_TOKEN` | quando dropbox enabled | OAuth refresh token |
| `DROPBOX_ROOT_FOLDER` | quando dropbox enabled | Pasta raiz Dropbox |
| `BOX_ROOT_FOLDER_ID` | quando box enabled | Pasta raiz Box (habilitado 2026-12-13; secret pendente no GitHub) |
| `BOX_JWT_CONFIG` | quando box enabled | Config JWT Box |
| `GOOGLE_DRIVE_ROOT_FOLDER_ID` | quando gdrive enabled | Pasta raiz Drive (habilitado 2026-12-13; secret pendente no GitHub) |
| `GOOGLE_SERVICE_ACCOUNT_JSON` | quando gdrive enabled | Service account JSON |

## AIOX local
- `NODE_ENV=development`
- `AIOX_VERSION=5.4.1` (fonte real: `.aiox-core/version.json`)

## Regras
- `.env` ? local, gitignored, nunca commitar. N?o imprimir valores.
- `.env.example` cont?m apenas chaves reais do projeto + AIOX local.
- Segredos de CI ficam em GitHub Secrets (n?o no repo).

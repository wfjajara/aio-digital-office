# Environment baseline — aio-digital-office

## Variáveis usadas pelo sync (scripts/sync_documents.py / config/document-sync.yaml)

| Variável | Obrigatória | Uso |
|---|---:|---|
| NOTION_TOKEN | quando notion enabled | Token de integração Notion |
| NOTION_ROOT_PAGE_ID | não (override) | Override do root page (default no config) |
| DROPBOX_APP_KEY | quando dropbox enabled | OAuth app key |
| DROPBOX_APP_SECRET | quando dropbox enabled | OAuth app secret |
| DROPBOX_REFRESH_TOKEN | quando dropbox enabled | OAuth refresh token |
| DROPBOX_ROOT_FOLDER | quando dropbox enabled | Pasta raiz Dropbox |
| BOX_ROOT_FOLDER_ID | quando box enabled | Pasta raiz Box |
| BOX_JWT_CONFIG | quando box enabled | Configuração JWT Box |
| GOOGLE_DRIVE_ROOT_FOLDER_ID | quando gdrive enabled | Pasta raiz Drive |
| GOOGLE_SERVICE_ACCOUNT_JSON | quando gdrive enabled | Service account JSON |

## AIOX local
- NODE_ENV=development
- AIOX_VERSION=5.4.1 (fonte real: .aiox-core/version.json)

## Regras obrigatórias

- .env e variantes .env.* são locais, ignorados pelo Git e nunca devem ser commitados; .env.example é a única exceção versionada e contém nomes/placeholders sem credenciais reais.
- Segredos de CI ficam em GitHub Actions Secrets (ou secret manager aprovado), nunca em variáveis públicas, workflow YAML, arquivos versionados, prompts ou logs.
- Registrar apenas metadados de credenciais em inventário restrito; nunca registrar valores.
- Não imprimir ambiente completo, usar shell tracing em etapas com segredos ou gravar valores em artefatos.
- Rotacionar/revogar imediatamente credenciais possivelmente expostas; apagar o texto do commit não neutraliza uma credencial vazada.
- Ver docs/security/PUBLIC-REPOSITORY-SECURITY-BASELINE.md.

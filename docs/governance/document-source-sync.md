# Document Source Synchronization

**Status:** Configuration guide

## Scope

The synchronization runner imports approved documentation from:

- Notion
- Dropbox
- Box
- Google Drive

It does not migrate histories, overwrite external sources, or prune repository files in the initial implementation.

## Configuration

Edit `config/document-sync.yaml` to enable or disable providers and configure environment variable names. Provider content locations and credentials must not be committed when they contain sensitive values.

## GitHub Actions secrets

| Secret | Provider |
|---|---|
| `NOTION_TOKEN` | Notion integration token |
| `NOTION_ROOT_PAGE_ID` | Root Notion page |
| `DROPBOX_APP_KEY` | Dropbox app key |
| `DROPBOX_APP_SECRET` | Dropbox app secret |
| `DROPBOX_REFRESH_TOKEN` | Dropbox refresh token |
| `DROPBOX_ROOT_FOLDER` | Dropbox source folder |
| `BOX_CLIENT_ID`, `BOX_CLIENT_SECRET`, `BOX_ENTERPRISE_ID` | Box CCG (Client Credentials Grant) credentials (boxsdk>=10) |
| `BOX_ROOT_FOLDER_ID` | Box source folder ID |
| `GOOGLE_SERVICE_ACCOUNT_JSON` | Google service account JSON |
| `GOOGLE_DRIVE_ROOT_FOLDER_ID` | Google Drive source folder ID |

## Local execution

```bash
python -m pip install -r requirements-document-sync.txt
python scripts/sync_documents.py --config config/document-sync.yaml
```

Use `--dry-run` to validate configuration and provider access without writing snapshot files.

## Required provider setup

### Notion

The interactive Notion connection is active for workspace `Espaço de wfja jara`.

The synchronized root is:

- Title: `03 - AIO DIGITAL OFFICE`
- Page ID: `411fd84a-d777-8105-9be2-d99dd7e6c1b7`

For GitHub Actions, create a Notion internal integration and share the root page with it:

1. Open Notion integrations and create an integration.
2. In the Notion root page, open the sharing menu and grant access to the integration.
3. Copy the integration secret to the GitHub repository secret `NOTION_TOKEN`.
4. Run the workflow manually once and verify the generated files under `docs/sources/notion/`.

The Notion root page ID is already committed in `config/document-sync.yaml`; no secret is required for that value.

- Notion: create an integration and share the root page and descendants with it.
- Dropbox: create an app, authorize it, and generate a refresh token with access to the selected folder.
- Box: create a JWT application and grant access to the selected folder or use a service account with that folder shared.
- Google Drive: create a service account and share the source folder with its email.

## Safety rules

- Never commit credentials or refresh tokens.
- Review synchronized changes before merging when source content is sensitive.
- Keep source folders narrow; synchronize only approved documentation.
- Investigate any provider failure rather than accepting a partial snapshot as complete.

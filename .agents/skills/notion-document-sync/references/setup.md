# Notion Document Sync Setup

## Required GitHub Secret

Add `NOTION_TOKEN` in GitHub repository settings under Actions secrets.

## Canonical Configuration

Use a configuration shape with a Notion root page ID and a token environment variable:

```yaml
sources:
  notion:
    enabled: true
    root_page_id: "411fd84a-d777-8105-9be2-d99dd7e6c1b7"
    root_page_title: "03 - AIO DIGITAL OFFICE"
    token_env: "NOTION_TOKEN"
```

## Runtime Behavior

The runner exports the root page and nested child pages into Markdown under `docs/sources/notion/`. It also writes `docs/sources/manifest.json` with:

- Generation timestamp
- Dry-run state
- Per-provider status
- Root page ID
- Document count

## Local Validation

```bash
python scripts/sync_documents.py --config references/document-sync.yaml --dry-run
python -m unittest discover -s tests -v
```

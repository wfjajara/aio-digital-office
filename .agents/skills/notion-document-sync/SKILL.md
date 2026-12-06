---
name: notion-document-sync
description: Synchronize approved Notion documentation into a repository as Markdown snapshots. Use this skill when setting up or operating a Notion-to-Git integration, troubleshooting Notion API access or rate limits, configuring GitHub Actions synchronization, or updating the synchronized documentation workflow.
---

# Notion Document Sync

## Overview

Synchronize a Notion page subtree into `docs/sources/notion/` without treating Notion as an editable repository artifact. The existing sync runner is provider-independent and includes Notion authentication, recursive page extraction, Markdown conversion, manifest generation, retries for HTTP 429 responses, and dry-run support.

## Primary Workflow

1. Keep the Notion integration token in `NOTION_TOKEN`; never write it into configuration or source files.
2. Configure the exact Notion root page ID under `references/document-sync.yaml`.
3. Share the root page and required descendants with the Notion internal integration.
4. Run a local dry run:
   ```bash
   python -m pip install -r requirements-document-sync.txt
   python scripts/sync_documents.py --config references/document-sync.yaml --dry-run
   ```
5. Run the actual sync:
   ```bash
   python scripts/sync_documents.py --config references/document-sync.yaml
   ```
6. Review `docs/sources/notion/` and `docs/sources/manifest.json`.
7. Commit snapshots through the normal repository review process.

## GitHub Actions

Use `references/document-sync.yml` as the scheduler template. It:

- Runs daily at 06:00 UTC.
- Supports manual `workflow_dispatch` execution.
- Reads `NOTION_TOKEN` from GitHub Actions secrets.
- Commits new or changed files under `docs/sources`.
- Uses `git diff --porcelain` so newly generated files are committed.

When installing this skill into another repository, copy the workflow to `.github/workflows/document-sync.yml`, copy the YAML and requirements, and place `scripts/sync_documents.py` under `scripts/`.

## Notion Setup

Create an internal Notion connection and grant access through the connection's **Content access** page:

1. Create the connection in Notion Developer Tools.
2. Open **Content access**.
3. Add the canonical root page.
4. Copy the API token.
5. Store it in `NOTION_TOKEN`.

The canonical project root used in the bundled configuration is `411fd84a-d777-8105-9be2-d99dd7e6c1b7`.

## Troubleshooting

### HTTP 401

The token is invalid, stale, copied with whitespace, or not the current API token. Refresh or copy the token again and set `NOTION_TOKEN` without surrounding whitespace.

### HTTP 404

The integration does not have access to the configured page. Add the exact root page through **Content access** and ensure the page ID matches configuration.

### HTTP 429

The runner automatically retries with the Notion `Retry-After` header or exponential backoff. For a large subtree, increase the workflow timeout and avoid overlapping manual or scheduled runs.

### Workflow does not commit files

Check that `git add docs/sources` runs after synchronization. The workflow must detect untracked files before staging them.

## Safety Rules

- Never commit or log `NOTION_TOKEN`.
- Do not enable bidirectional writes or repository pruning.
- Keep pull-only synchronization as the source-of-truth boundary.
- Review generated changes before merging sensitive documentation.
- Preserve external page IDs and source links in generated metadata.

## Bundled Resources

- `scripts/sync_documents.py`: complete synchronization runner.
- `references/document-sync.yaml`: source and output configuration.
- `references/document-sync.yml`: GitHub Actions workflow template.
- `references/requirements-document-sync.txt`: Python dependencies.

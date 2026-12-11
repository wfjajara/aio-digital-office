# Document Source Synchronization Architecture

**Status:** Draft for implementation

## Purpose

This repository may ingest approved project documentation from Notion, Dropbox, Box, and Google Drive. External platforms remain content sources; this repository provides a governed, searchable Git snapshot.

## Architecture

```mermaid
flowchart LR
    Notion[Notion] --> Sync[Document Sync Runner]
    Dropbox[Dropbox] --> Sync
    Box[Box] --> Sync
    Drive[Google Drive] --> Sync

    Sync --> Normalize[Format and metadata normalization]
    Normalize --> Docs[docs/sources/<provider>/]
    Sync --> Manifest[docs/sources/manifest.json]
    Docs --> Git[Git commit and review]
    Manifest --> Git
```

## Components

- `scripts/sync_documents.py`: provider orchestration and file generation.
- `config/document-sync.yaml`: enabled sources, source locations, output directories, and synchronization policy.
- `.github/workflows/document-sync.yml`: scheduled and manual execution.
- `docs/sources/<provider>/`: generated snapshots.
- `docs/sources/manifest.json`: source IDs, timestamps, and synchronization status.

## Source behavior

| Provider | Primary format | Authentication |
|---|---|---|
| Notion | Markdown generated from page and block APIs | Integration token |
| Dropbox | Original text/file content; text formats retained as Markdown/text | OAuth refresh token |
| Box | Original text/file content; Markdown/text retained | Box JWT application |
| Google Drive | Google Docs to Markdown, Sheets to CSV, other files copied by MIME-compatible export/download | Service account |

## Security boundaries

- Credentials and refresh tokens are read only from environment variables or GitHub Actions secrets.
- Secrets must not appear in configuration, source files, logs, commits, or generated manifests.
- Source IDs and folder paths are configuration data, not credentials.
- The synchronizer does not delete source files or Git files during normal synchronization.
- Deleting stale Git copies requires a separate reviewed policy and approval.

## Conflict policy

Synchronization is pull-only for the initial implementation. External platforms are the source of truth for their content. Git contains a generated snapshot and must not be edited as an authoritative source.

## Core workflow

1. Load `config/document-sync.yaml`.
2. Authenticate only to enabled providers.
3. Download or export changed source documents.
4. Normalize supported text formats and generate provider manifests.
5. Commit only changed files.
6. Record failures by provider without exposing credentials.

## Test strategy

- Unit tests for path sanitization, Markdown conversion, and manifests.
- Mocked provider tests for pagination and download behavior.
- Configuration validation tests for missing source locations.
- Workflow validation for scheduled and manual execution.

## Incremental sync, candidates, and promotion (2026-12-11)

Implemented per ADR 0005 (`docs/adr/0005-candidate-promotion-and-incremental-sync.md`):

- **Candidates:** changed snapshots are written as hash-addressed files under `docs/sources/.candidates/`; canonical files are overwritten only by promotion.
- **Promotion:** `python scripts/sync_documents.py --promote-candidates` (hash-verified), also exposed as a `workflow_dispatch` input on the scheduled workflow.
- **Incremental cache:** the previous `manifest.json` records per-page (`last_edited_time`, sha256) and per-file (size, `server_modified`, sha256) state; unchanged Notion subtrees and Dropbox files are skipped without re-download/re-render.
- **Partial progress:** provider failures are isolated per source; the workflow commits whatever was produced (manifest included) and fails afterwards, preserving evidence instead of discarding the run.
- **Single source:** the skill copy under `.agents/skills/notion-document-sync/` is canonical; installed copies (`scripts/`, `config/`, `requirements-*.txt`) must be byte-identical — enforced by a step in the test workflow. The committed `dist/*.zip` snapshot was removed (package on demand).
- **Tests:** `tests/test_sync_documents.py` runs in `.github/workflows/test-sync.yml` without secrets.

# ADR 0004: Pull-Only Documentation Synchronization

- **Status:** Proposed
- **Date:** 2026-12-06

## Context

The project documentation exists across Notion, Dropbox, Box, and Google Drive. This repository needs a reproducible snapshot for search, review, and traceability without treating Git as a write-back target.

## Options

### Option A: Pull-only scheduled synchronization

Pros:
- Simple conflict model
- Preserves external source ownership
- Auditable generated changes

Cons:
- Git edits are not exported back
- External deletions require a separate stale-file policy

### Option B: Bidirectional synchronization

Pros:
- Edits can flow in both directions

Cons:
- Significant conflict resolution requirements
- Risk of overwriting approved source content
- Requires provider-specific write mappings

### Option C: Manual export and import

Pros:
- Minimal automation

Cons:
- Stale documentation
- High operational effort
- No reproducible schedule or evidence

## Decision

Use pull-only scheduled synchronization for the initial implementation. Add provider adapters independently so one source can fail without coupling the runner to another source.

The synchronization runner must not delete external or repository content. It may add or update snapshot files and generate a manifest.

## Consequences

- External platforms remain the authoritative sources.
- Git provides an indexed snapshot and review history.
- Stale repository copies remain visible until a separately approved pruning policy exists.
- Credential lifecycle remains provider-owned and is managed through GitHub Actions secrets.

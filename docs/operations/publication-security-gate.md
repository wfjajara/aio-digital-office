# Public snapshot publication security gate

Status: IMPLEMENTED, MERGED TO MAIN, AND POST-MERGE CI VERIFIED on 2026-12-13.

## Default-deny rule

The public documentation synchronizer accepts a snapshot only when both its exact repository-relative path and SHA-256 digest match `publication.approved_sha256` in `config/document-sync.yaml`.

The initial allowlist is intentionally empty:

```yaml
publication:
  mode: "sha256_allowlist"
  approved_sha256: {}
```

An empty map blocks all four providers from contacting source content or publishing snapshots. Existing committed snapshots are not deleted, hidden, or modified by this change.

## Approving a snapshot

1. Review the source document and confirm it is intentionally public.
2. Obtain its SHA-256 digest through a controlled review process.
3. Add the exact path and digest to `approved_sha256`.
4. Submit the config change through a pull request and obtain CEO approval before merge.
5. A later scheduled/manual sync can publish only the exact approved bytes. Any content change produces a blocked-publication metadata entry and does not overwrite the canonical snapshot.
6. Candidate promotion also requires the exact approved path and digest.

Never add credentials, private keys, personal data, live operational datasets, or confidential internal records to the allowlist.

## Scope and limitations

- This gate prevents new/unapproved snapshot bytes from being committed by the synchronizer; it does not remove historical content already public in Git history.
- Existing public snapshots remain public and require a separate, specifically authorized remediation decision if removal/history rewriting is considered.
- The allowlist is exact-path and exact-content, not a substitute for human classification or a full DLP scanner.
- The CI secret-pattern check remains a separate defense and does not prove a document is safe to publish.
- The default allowlist is empty, so no provider is contacted for content synchronization until an exact path has been approved.

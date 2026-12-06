# SMA — Hardening Resolution Blocker Inventory v1.0 — 2026-11-02

**Execution mode:** DISCOVER-REMEDIATE-VERIFY-REPEAT
**Result:** OPEN — FAIL-CLOSED — 100% NOT ACHIEVED
**Scope:** GitHub, Dropbox, Notion, Vercel
**Safety:** No main merge, no production deployment, no destructive actions, no credential exposure, no Neon connection.

## Confirmed provider readbacks

## GitHub root causes and required actions

1. Installation 159588196 reports repository_selection = all. Restrict the GitHub App installation to only the repositories explicitly required by SMA. Confirm the final selected repository list in GitHub settings and through a fresh installation readback.
1. Branch sma/continuous-sync-design-v1.0 is unprotected. Enable branch protection or an equivalent ruleset.
1. Require pull requests, at least one independent approval, dismissal of stale approvals, conversation resolution, and block force pushes and branch deletion.
1. Required CI checks cannot be configured safely until exact workflow check names are discovered from successful workflow runs. Do not invent check names.
1. Available GitHub connector exposes read-only branch fetch and does not expose installation-selection or branch-protection write actions. The repository collaborator permission is admin, but installation administration capability is not established. Administrative remediation must therefore be performed through GitHub settings or an authorized API path outside the currently exposed connector.
## Dropbox root cause and required action

The connected Dropbox identity and canonical Paper metadata are readable, but the connector catalog exposes no effective OAuth-scope inspection action. Obtain the effective scopes from the Dropbox app authorization/connected-app settings or an authorized app-management interface. Do not rotate, revoke, or replace credentials merely to make the audit pass.

## Notion root cause and required action

The two canonical pages are readable but explicitly marked unverified. The current connector catalog exposes page read/write operations but no integration capability/scope introspection action. An unverified page state must not be converted to verified as a substitute for integration capability evidence. Obtain integration capability and permission evidence from the Notion integration/workspace administration interface, then perform a genuine independent readback.

## Vercel root cause and required action

The project readback confirms staging READY and SSO protection enabled. The connected identity does not reveal the effective token scope, and the available project/environment actions do not establish it. Obtain token permission/scope evidence from Vercel account/team token management without exposing token values. Preserve the existing staging target and SSO configuration.

## Evidence identifiers

- GitHub repository: wfjajara/aio-hub
- GitHub branch: sma/continuous-sync-design-v1.0
- GitHub branch HEAD: 4acc3475e4313920e1c9e4d2be66da583ea128c5
- Dropbox canonical Paper revision: 0165f44204519a6000000033a429711
- Notion Global Register: 40cfd84ad777818c88e8c76d78109d20
- Notion Closure v1.3: 40cfd84ad777818aa4c2ea2b05c8480a
- Vercel project: sma-sistema-materializacao-artefatos
- Vercel staging deployment: dpl_AW2mZJrP9krrnuV5DFqCtPxFdYCa
## Closure gate

Close only when every applicable control has provider-side evidence, independent readback, and PASS status; all scopes/capabilities are verified; all blockers are resolved; and the final audit has zero unverified controls. No false-positive PASS.


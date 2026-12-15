# Repository Inventory

**Status:** Pending approved evidence

This inventory distinguishes module identity from repository topology. A repository is not assigned to a module until reconciliation and approval confirm the relationship.

| Repository | URL or location | Module or shared domain | Relationship | Evidence | Status |
|---|---|---|---|---|---|
| aio-digital-office | https://github.com/wfjajara/aio-digital-office | Global architecture and governance | Canonical governance | Repository README and commit `1225e31` | Identified |
| aio-hub | https://github.com/wfjajara/aio-hub | AIO Hub institutional capability; related to M01 | Project/architecture/governance repository | README and committed repository evidence; Notion M01 registry boundary note | Identified; one-to-one M01 mapping not established |
| Pending | Pending | M02 | Pending reconciliation | Pending | Unknown |
| Pending | Pending | M03 | Pending reconciliation | Pending | Unknown |
| Pending | Pending | M04 | Pending reconciliation | Pending | Unknown |
| Pending | Pending | M05 | Pending reconciliation | Pending | Unknown |
| Pending | Pending | M06 | Pending reconciliation | Pending | Unknown |
| Pending | Pending | M07 | Pending reconciliation | Pending | Unknown |
| Pending | Pending | M08 | Pending reconciliation | Pending | Unknown |
| Pending | Pending | M09 | Pending reconciliation | Pending | Unknown |
| Pending | Pending | M10 | Pending reconciliation | Pending | Unknown |
| Pending | Pending | M11 | Pending reconciliation | Pending | Unknown |
| Pending | Pending | M12 | Pending reconciliation | Pending | Unknown |
| Pending | Pending | M13 | Pending reconciliation | Pending | Unknown |
| Pending | Pending | M14 | Pending reconciliation | Pending | Unknown |
| aio-visual-atlas | https://github.com/wfjajara/aio-visual-atlas | Candidate navigation capability | Implementation/governance repository candidate | README and technical architecture proposal | Identified; module and shared-domain disposition pending |
| aio-prop-control-plane-dev | https://github.com/wfjajara/aio-prop-control-plane-dev | Candidate operational capability | Implementation repository with API evidence | README and route inventory | Identified; module disposition pending |
| gpt-openbot-bridge | https://github.com/wfjajara/gpt-openbot-bridge | Candidate integration capability | Integration repository | README and workflow inventory | Identified; shared/platform disposition pending |
| aiomoney | https://github.com/wfjajara/aiomoney | Candidate capability | Repository identity only | README | Scope pending |
| aio.io | https://github.com/wfjajara/aio.io | Candidate portal or experience capability | Repository identity; contents require reconciliation | Repository inventory | Scope pending |
| Shared platform candidates | Not mapped | Cross-cutting shared platform | Ownership pending | Repository inventory | Unknown |

## GitHub inventory snapshot — 2026-12-07

Complete remote inventory obtained with the GitHub CLI (`gh`) for account `wfjajara` ("aio.io", account created 2026-08-19T23:35:47Z). Sources cross-checked:

- GraphQL `viewer.repositories` with owner affiliations `OWNER`, `COLLABORATOR`, `ORGANIZATION_MEMBER`: **7 repositories**, **0 organizations**.
- `gh repo list wfjajara --limit 1000` (including languages, topics, homepage, sizes).
- REST `repos/{owner}/{repo}` plus `branches`, `tags`, `releases`, and `contributors` per repository (paginated).

Structured snapshot: `docs/governance/github-inventory-2026-12-07.json`.

Result: **7 repositories, all private; 0 public, 0 forks, 0 archived, 0 templates, 0 mirrors.** This confirms the seven repositories already listed in the table above — no remote repository exists outside that list, and the account belongs to no organization. Confirmation of the list does **not** establish any M01–M14 mapping (see "Mapping limitations").

| Repository | Default branch | Primary language | Size (KB) | Created (UTC) | Last push (UTC) | Branches | Tags / Releases | Contributors | Open issues* | Homepage | Description |
|---|---|---|---|---|---|---|---|---|---|---|---|
| aiomoney | main | — | 2 | 2026-08-26 | 2026-11-27 | 2 | 0 / 0 | 1 | 1 | — | — |
| aio-prop-control-plane-dev | main | JavaScript | 409 | 2026-09-06 | 2026-11-27 | 19 | 0 / 0 | 1 | 9 | aio-prop-control-plane-dev.vercel.app | — |
| aio-hub | main | JavaScript | 811 | 2026-10-30 | 2026-11-27 | 16 | 0 / 0 | 1 | 8 | aio-hub-rouge.vercel.app | — |
| aio-digital-office | main | Python | 7,461 | 2026-11-04 | 2026-12-07 | 6 | 0 / 0 | 2 | 2 | — | — |
| aio-visual-atlas | main | Batchfile | 287 | 2026-11-25 | 2026-11-27 | 5 | 0 / 0 | 1 | 1 | — | — |
| gpt-openbot-bridge | main | — | 51 | 2026-11-30 | 2026-12-07 | 3 | 0 / 0 | 2 | 1 | — | OpenBot agent specs and webhook automation |
| aio.io | master | — | 0 | 2026-12-05 | 2026-12-05 | 1 | 0 / 0 | 1 | 0 | — | — |

\* REST `open_issues_count`, which includes pull requests. Totals: 9,021 KB disk usage, 52 branches, 0 tags, 0 releases, 22 open issues/PRs, 0 stars, 0 forks, 0 watchers. No repository has a license, topics, wiki, pages, or discussions; issues and projects are enabled on all seven.

### Local clone cross-reference (2026-12-07)

Local `.git` scan under `C:\Users\WFJA` (depth ≤ 4, including `orca\projects`, `source`, and `Documents\GitHub`). Ahead/behind originally used pre-existing local remote-tracking refs — no `git fetch` was performed, so scan-time values were indicative only. **REST resolution (2026-12-07):** re-checked through pure REST endpoints (`GET /user/repos`, `GET /repos/{owner}/{repo}/branches|tags|releases|contributors`, and the compare API). The only remote drift against this snapshot was `aio-digital-office.pushed_at` (13:25:27Z → 18:00:22Z), caused by the push of inventory commit `9f4d65f` itself — that field advances on every later push, so it is inherently point-in-time. Clone sync below was resolved against REST branch tips; `source\aio-hub` was divergent with an unpublished local commit (preserved in the verified bundle backup taken before its removal — see Findings).

| Repository | Local clones | Notes |
|---|---|---|
| aiomoney | none found | No clone in the scanned roots |
| aio-prop-control-plane-dev | 1 | `orca\projects\…`, `main`, clean, last commit 2026-09-07 (`cc53fd5`) |
| aio-hub | 1 (canonical) | `orca\aio-hub` on `main`, 1 dirty entry (tracked doc). Duplicate `source\aio-hub` removed 2026-12-07 after verified bundle backup (see Findings) |
| aio-digital-office | 1 | `orca\projects\…`, `docs/aiox-architecture-governance`, in sync with REST tip `9f4d65f` (ahead 2 at scan; resolved by push), clean |
| aio-visual-atlas | 1 (canonical) | `orca\aio-visual-atlas` on `main`, clean. Duplicate root clone removed 2026-12-07 after verified bundle+patch backup |
| gpt-openbot-bridge | 1 (canonical) | `orca\gpt-openbot-bridge` on `fix/event-driven-webhook-hardening-2026-12-07`, clean. Duplicate root clone removed 2026-12-07 after verified bundle backup |
| aio.io | 1 (canonical) | `orca\projects\aio.io` on `master` at `30b83fc` (1 untracked entry: `.vscode/`). Duplicate `orca\aio.io` removed 2026-12-07; its Orca registration is hidden |

Third-party clones found locally (excluded from the totals above): `elder-plinius/G0DM0D3`, `xai-org/plugin-marketplace` (cache), and `NousResearch/hermes-agent`.

### Findings

- **Coverage confirmed:** the 7 remote repositories match the governance table exactly; no organization repositories exist for this account.
- **All private, none released:** 7 private, 0 public; 0 tags and 0 releases in every repository; no licenses or topics anywhere; descriptions missing in 6 of 7; homepages present in only 2.
- **Size concentrated:** `aio-digital-office` accounts for 7,461 of 9,021 KB (≈83%).
- **Branch sprawl:** 52 branches concentrated in `aio-prop-control-plane-dev` (19) and `aio-hub` (16).
- **Synchronized push cluster (observation only):** four repositories show `pushed_at` within minutes on 2026-11-27 (03:13:19Z–03:17:41Z); cause not established by this inventory.
- **`aio.io` anomaly:** size/disk usage 0 KB and no detected language, yet `isEmpty=false`, with `master` as the only non-`main` default branch.
- **Duplicate local clones — resolved 2026-12-07:** redundant clones (`source\aio-hub`, root `aio-visual-atlas`, root `gpt-openbot-bridge`, `orca\aio.io`) were removed after verified backups (`git bundle --all`, tracked-dirty patches, untracked/dirty file copies, per-clone `MANIFEST.json`) archived under `C:\Users\WFJA\archive-duplicate-clones-2026-12-07`. Exactly one clone per repository remains (6 total; `aiomoney` has none). The redundant `aio.io` Orca registration is hidden (Orca protects that path from `worktree rm`, and has no repo-remove command). Linked git worktrees (e.g. Orca `remora`, Grok detached worktrees) share the canonical `.git` and are not independent clones.
- **Dirty worktrees (post-resolution):** `orca\aio-hub` (1 tracked modification) and `orca\projects\aio.io` (1 untracked entry: `.vscode/`); all other canonical clones clean. Dirty state from the removed duplicates was preserved in the archive patches/copies.

## Confirmed local inventory

- Branch: `main`
- Origin: `https://github.com/wfjajara/aio-digital-office.git`
- Current tracked source: `README.md`
- Documentation branch files: architecture, governance, ADR, and contract Markdown
- Implemented application, package manifest, API specification, and contract schema: not found

## Mapping limitations

No implementation repository can be assigned to M01-M14 from the current evidence. No repository name, remote, module responsibility, or contract source establishes a mapping by itself.

## Repository classification

- **Architecture repository:** owns global architecture and governance.
- **Implementation repository:** implements one or more approved modules or shared capabilities.
- **Documentation repository:** owns governed documentation without implementation authority.
- **External repository:** an implementation or source repository not managed from this repository.

## Relationship rules

- A module may have one repository, several repositories, or share repositories only when approved.
- Repository ownership does not establish module ownership.
- Historical source repositories must be preserved and reconciled.
- Migrating or merging repository history requires separate approval.
- Repository creation does not authorize production deployment or external integration.


## Current GitHub inventory snapshot — 2026-12-15

**Status:** Read-only GitHub inventory refresh. This dated addendum supersedes the 2026-12-07 snapshot only for the current accessible repository count and visibility. The historical snapshot above is preserved unchanged.

**Method and scope:** GitHub repository listing for owner `wfjajara`, followed by recursive default-branch tree inspection and README review on 2026-12-15. All 14 listed repositories were non-archived and used `main` as default branch at the time of the query. This is not a complete branch/commit/issue inventory.

| Repository | Visibility | Current documented role | M01–M14 disposition |
|---|---|---|---|
| `aio-digital-office` | Public | Institutional architecture, governance, contracts, standards and evidence | Global institutional repository; not a module implementation |
| `aio-hub` | Public | AIO Hub platform with source, API, migrations and tests | Related to M01; one-to-one mapping not established |
| `aio-framework` | Public | AIOX framework, CLI, packages and installer | Shared engineering framework; no module assignment |
| `aiox-core` | Public | Fork of `SynkraAI/aiox-core` | Upstream framework fork; no module assignment |
| `aio.io` | Public | Placeholder identity/governance repository; no product source on main | Not the executable portal; no module assignment |
| `aio-visual-atlas` | Public | Visual navigation capability; main documentary, prototypes preserved on spike branches | Transversal candidate; no module assignment |
| `aio-prop-control-plane-dev` | Public | AIO Prop product Control Plane (Next.js/API/auth bridge) | Separate product; no Office module assignment |
| `aiomoney` | Public | AIO Money identity/governance placeholder | Separate project; no module assignment |
| `autonomous-genesis-network` | Public | AGN project; product prototype resides on a dedicated branch, not main | Separate product/project; no module assignment |
| `ai-business-studio` | Public | Local React/Vite + Fastify + SQLite workspace MVP | Separate product/project; no module assignment |
| `gpt-openbot-bridge` | Public | Agent spec transport/webhook and OpenBot result-return contract | Integration candidate; M08 not assigned |
| `ai-agent-bridge` | Public | Local-first task execution bridge with contracts, policy, runners and tests | Shared execution infrastructure candidate; no M03/M08 assignment |
| `aio-setup-playbook` | Private | Reproducible software configuration and troubleshooting playbook | Transversal operational documentation |
| `aio-private-vault` | Private | Internal documentation, audits and confidential evidence archive | Documentation/evidence repository; not a module implementation |

**Current listing totals:** 14 repositories; 12 public; 2 private; 0 archived; all default branches `main`.

### Tree inspection summary

- `aio-digital-office/main`: architecture/governance/contracts and tests; no application `src/`, `app/`, `api/` or `public/` tree at the repository root.
- `aio-hub/main`: `src/p0/`, `src/orchestrator/`, `api/`, `db/migrations/`, and `tests/`; this proves a platform codebase, not a one-to-one M01 implementation or the current Digital Office portal.
- `aio-visual-atlas/main`: documentation and verification script; prototype code remains on preserved spike branches.
- `aio-prop-control-plane-dev/main`: Next.js application routes, API routes, auth bridge and smoke tests; separate AIO Prop product.
- `ai-business-studio/main`: React/Vite client, Fastify server, SQLite database and tests; separate local MVP.
- `autonomous-genesis-network/main` and `aiomoney/main`: no product source tree on main according to README/tree evidence; their respective project notes describe separate product scopes.
- `aio-framework` and `aiox-core`: similar AIOX framework structures but distinct repository histories and blob/tree hashes; do not treat as exact duplicates or select a canonical source without provenance reconciliation.
- `gpt-openbot-bridge` and `ai-agent-bridge`: distinct bridge implementations with different transport/execution responsibilities; do not merge their scopes or assign them to M08/M03 by inference.
- The Base44 app `AIO Digital Office — Premium Prototype` (ID `6aed1a8ffd540df7ba6d60b2`) is recorded separately in Notion; no connected GitHub source repository was identified in the historical Base44 metadata readback.

### Mapping and limitations

- M01–M14 canonical implementation repository assignments remain **NOT ESTABLISHED** by the evidence reviewed.
- AIO Hub is related to M01 but is not proven to be its exclusive implementation repository.
- The historical GitHub portal prototype in `aio-hub` is a separate static HTML prototype on a branch 319 commits behind current main; it is not proven to be the Base44 application's source.
- This snapshot does not enumerate every branch, tag, release, PR, workflow, deployment or local clone. Those require separate inventory passes.
- No repository was assigned to a module, moved, renamed, made private/public, merged or deployed by this inventory refresh.
- The 2026-12-07 seven-repository snapshot above remains preserved as historical evidence; it is not deleted or rewritten.

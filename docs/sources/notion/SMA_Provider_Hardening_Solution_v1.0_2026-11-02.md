# SMA — Provider Hardening Solution v1.0 — 2026-11-02

**Date:** 2026-11-02
**Decision status:** SOLUTION IDENTIFIED — IMPLEMENTATION PARTIALLY BLOCKED BY PROVIDER AUTHORIZATION
**Scope:** GitHub, Dropbox, Notion, Vercel
**Safety:** Keep repository private; no merge to main; no production deployment; no destructive changes; no Neon.

## Executive diagnosis

The previous process treated all blockers as missing permissions. Fresh evidence shows three distinct root causes:

1. **GitHub plan/feature eligibility:** repository `wfjajara/aio-hub` is private. GitHub documents branch protection and branch rulesets for private repositories only on GitHub Pro, Team, or Enterprise; GitHub Free supports these controls for public repositories. The current branch is unprotected. The GitHub account plan has not yet been independently verified, so plan limitation is a likely cause, not a confirmed account fact.
1. **No CI exists to require:** the current branch tree has 49 entries and contains no `.github/workflows` directory, no `package.json`, and no test files beyond `tests/README.md`. Therefore there are no verified CI status-check names to require. Branch protection cannot require a real check until a workflow is implemented and has completed successfully.
1. **Connector scope introspection is not a universal provider capability:** current ChatGPT connectors expose useful read/write actions but not the underlying OAuth/API token itself. Dropbox does not document a token-scope introspection endpoint; the supported control is to inspect app-configured scopes in App Console and validate actual API operations. Notion connection access is managed through workspace Connections and page-level sharing; the operational capability matrix should be tested directly. Vercel API tokens can be restricted to selected teams when created; use a newly issued team-scoped token rather than trying to infer the scope of the existing connector token.
## Provider-by-provider solution

### 1. GitHub — repository access and protection

**Known facts**

- Repository: `wfjajara/aio-hub`, ID `1440114668`, visibility `private`.
- Installation ID `159588196`, currently `repository_selection = all`.
- Collaborator permission for `wfjajara`: `admin`.
- Branch `sma/continuous-sync-design-v1.0`: `protected = false`.
- GitHub connector's managed App installation connection excludes administration access and the connector does not expose the required branch-protection write methods.
**Solution**

- Keep the repository private.
- Verify whether the account has GitHub Pro. If it is GitHub Free, use GitHub Pro or a GitHub Team organization; do not make the repository public merely to obtain protection.
- In the installation settings, change the app from **All repositories** to **Only select repositories**, and select only `aio-hub`. The current installation settings URL is https://github.com/settings/installations/159588196.
- Add a branch ruleset for `sma/continuous-sync-design-v1.0` (and later `main` only when CEO authorizes): require pull requests, independent review, dismiss stale approvals, require conversation resolution, block force pushes, and block deletion.
- Do not configure required status checks until CI has run successfully and exact check names are observed.
**CI prerequisite**

- Add a branch-only GitHub Actions workflow and real test scripts. Start with a repository integrity check for the SMA manifest/package chunks and a static artifact validation job. Add functional runtime tests as executable modules become available.
- Run the workflow on the current feature branch, capture the exact check name, run ID, commit SHA, logs, and exit code, then add that exact check to the ruleset.
- Do not create a fake green check or require an invented status context.
### 2. Dropbox — prove scope through controlled app configuration and tests

**Known facts**

- Authenticated Dropbox identity and canonical Paper readback work.
- The connector does not expose effective OAuth scopes or its underlying token.
**Solution**

- Do not try to extract or decode the connected ChatGPT token.
- For a strict scope audit, use a dedicated SMA Dropbox API app with the narrowest required scopes. Inspect the app's Permissions tab in Dropbox App Console and record the configured scope set.
- Execute positive tests for every required action (metadata read, content read/write, Paper operations, sharing only if required) and negative tests for actions that must not be allowed.
- Store the dedicated credential in a server-side secret store; never paste it into chat or write it to a document.
- If the current ChatGPT Dropbox connector remains the operational path, report its scopes as **not introspectable** and rely only on its verified capability matrix. Do not label raw OAuth scopes as verified.
### 3. Notion — replace abstract scope claims with page-level capability evidence

**Known facts**

- Current connector can fetch pages and create pages.
- Global register, closure, and blocker inventory remain `verification.state = unverified`.
- Notion manages connections in Settings → Connections, with page-level connection sharing.
**Solution**

- Inspect the existing connection in Notion Settings → Connections → Manage.
- Restrict access to the SMA pages/databases that the integration needs; avoid broad workspace-wide sharing.
- Run a canary matrix: read an authorized SMA page, create a draft child page, update a harmless test page, and confirm a deliberately unshared page is inaccessible.
- Record each operation separately as PASS/FAIL/BLOCKED. This proves effective capabilities without inventing a token-scope field that the API does not expose.
- Preserve `verification.state = unverified` on existing canonical records until the evidence set is complete.
### 4. Vercel — replace unknown connector token with a team-scoped credential

**Known facts**

- Staging deployment is READY and SSO protection is enabled for all deployment types.
- Current Vercel connector can read the project but does not reveal the effective scope of its internal token.
**Solution**

- Keep the existing staging deployment and SSO protection unchanged.
- Create a dedicated Vercel access token scoped only to the SMA team, not all personal/team resources.
- Use a least-privilege Vercel team member role compatible with the required project operations.
- Store the token only as a Vercel encrypted environment variable in staging or in an approved secret manager. Never expose it in logs, documents, or chat.
- Validate required operations against the selected team and verify that access to an unrelated team is denied. Record the token creation scope and observed API results as the evidence package.
## Recommended operating architecture

Create a small **SMA Provider Control Plane** in the existing Vercel staging project, using dedicated provider credentials rather than depending on the ChatGPT connectors' hidden OAuth grants. It should:

- keep credentials server-side and encrypted;
- use separate provider adapters and least-privilege identities;
- support read-only discovery, explicit dry-run, and separately approved write actions;
- record provider response IDs, timestamps, request outcomes, and SHA-256 evidence;
- perform independent provider-side readback after each change;
- stop on 401/403, unknown permission, unexpected state, or scope drift;
- never merge to `main` or deploy to production automatically.
This is the durable solution to the connector limitation. It still requires one-time provider authorization for dedicated app credentials; that is a provider security boundary, not a task that can be bypassed safely.

## Immediate execution order

1. Recover and verify the GitHub account plan and exact app installation identity.
1. Determine GitHub Pro/Team eligibility for private repository rulesets.
1. Implement a genuine branch-only CI workflow and tests; do not yet require unobserved checks.
1. Prepare the GitHub ruleset configuration and restrict the app installation to `aio-hub`.
1. Prepare dedicated Dropbox, Notion, and Vercel authorization flows with least-privilege access.
1. Execute positive and negative capability tests, then independent provider readback.
1. Close only when every required control has direct evidence. Raw token-scope introspection must be marked NOT SUPPORTED where the provider does not expose it; replace it only with CEO-approved, documented capability-based assurance.
## Exact external destinations

- GitHub installation: https://github.com/settings/installations/159588196
- GitHub rulesets: https://github.com/wfjajara/aio-hub/settings/rules
- GitHub branch settings: https://github.com/wfjajara/aio-hub/settings/branches
- Dropbox connected apps: https://www.dropbox.com/account/connected_apps
- Dropbox App Console: https://www.dropbox.com/developers/apps
- Notion Connections: https://www.notion.so/my-integrations
- Vercel account tokens: https://vercel.com/account/tokens
## Acceptance boundary

**Current state remains OPEN.** This solution is designed and documented; it is not a claim that provider settings have been changed. No credential was created, exposed, or rotated. No repository protection was changed. No main merge, production deployment, or Neon connection occurred.

## Primary provider documentation

- GitHub branch protection API and plan eligibility: https://docs.github.com/en/rest/branches/branch-protection
- GitHub ruleset availability: https://docs.github.com/en/repositories/configuring-branches-and-merges-in-your-repository/managing-rulesets/about-rulesets
- GitHub app installation selection: https://docs.github.com/en/apps/using-github-apps/installing-a-github-app-from-a-third-party
- Dropbox OAuth scopes: https://docs.dropboxapi.com/dropbox-api/docs/get-started/quick-start
- Notion connection management and page-level access: https://www.notion.com/help/add-and-manage-connections-with-the-api
- Vercel access token team scoping: https://vercel.com/kb/guide/how-do-i-use-a-vercel-api-access-token
## Additional repository-level evidence recovered on 2026-11-02

- Recursive Git tree for commit `4acc3475e4313920e1c9e4d2be66da583ea128c5` returned 49 entries, `truncated=false`.
- No `.github/workflows` directory exists.
- No `package.json` exists.
- `tests/README.md` explicitly states that no tests have been executed by this repository scaffold.
- Therefore the repository currently has no CI workflow and no real status-check context to configure as required.
- The manifest's `github_branch` field names `sma/global-sync-v1.0`, while the current continuous-sync architecture branch is `sma/continuous-sync-design-v1.0`. Both branches exist; they must not be conflated.
- `sma/global-sync-v1.0` HEAD is `42529adf4f7d80beabd7c17acb275f002cd74778`; it is also unprotected.
- `sma/continuous-sync-design-v1.0` HEAD is `4acc3475e4313920e1c9e4d2be66da583ea128c5`; it is also unprotected.
## Revised root-cause conclusion

The GitHub protection blocker has two separate prerequisites: (a) plan eligibility for private-repository rulesets and (b) a real CI pipeline with actual passing checks. Even with repository admin permission, a private repository on GitHub Free cannot use branch rulesets; GitHub Pro, Team, or Enterprise is required. The connected managed GitHub App also explicitly excludes administration access, so the connector cannot create branch protections.

## Revised implementation sequence

1. Preserve private visibility. Verify plan eligibility before attempting ruleset creation.
1. Build and test CI on the isolated feature branch first. Initial checks must validate the SMA manifest, all three transport segments, decoded archive byte count and SHA-256, and static artifact structure. Do not claim runtime functional tests from package-integrity checks.
1. Recover the exact GitHub Actions check names from successful workflow runs.
1. Apply the branch ruleset only after the actual checks exist. Keep the ruleset limited to the isolated branch; do not touch `main`.
1. Restrict the GitHub App installation to `aio-hub` through the installation configuration screen.
1. For Dropbox, Notion, and Vercel, implement dedicated least-privilege provider authorization and action-level positive/negative tests. Where raw token introspection is not provided, mark that specific measurement NOT SUPPORTED and preserve the evidence-backed capability result separately.
This addendum supersedes any assumption that the GitHub blocker is solely an unavailable connector write method.

## Immediate execution evidence — CI integrity workflow

**Implementation status:** IMPLEMENTED / TESTED / VERIFIED on the isolated GitHub branch.

- Repository: `wfjajara/aio-hub`
- Branch: `sma/continuous-sync-design-v1.0`
- Workflow: `.github/workflows/sma-package-integrity.yml`
- Final implementation commit: `a11fdd41ce4e423129698a3db3212b5cef771c09`
- Workflow file blob SHA: `cccca16b9623c4613f6dd063800b0535c820acae`
- Workflow run 1: `41415763077`, completed SUCCESS before action pinning.
- Workflow run 2: `41415862200`, completed SUCCESS after action pinning.
- Run 2 job: `Verify canonical package`, job ID `125179418040`, conclusion SUCCESS.
- Exact GitHub Actions check name observed: `Verify canonical package`.
- The workflow's third-party actions are pinned to immutable commit SHAs, based on the resolved SHAs observed in the first successful run.
- Validation confirmed: 3 ordered transport segments; 30,620 encoded characters; 22,963 decoded bytes; 13 archive members; gzip/tar structure valid; no unsafe archive paths; SHA-256 `6781bd06c237fd7ef772814aad7c09461b3adca3e2ae3dee52ca5558d943a6f7`.
- The run is isolated to `sma/continuous-sync-design-v1.0`; no main merge or production deployment.
**Scope limitation:** This is a package-integrity CI check, not runtime functional validation of the 50 SMA relationships. It does not protect the branch; branch protection remains disabled. Do not mark the full SMA hardening closure as complete.


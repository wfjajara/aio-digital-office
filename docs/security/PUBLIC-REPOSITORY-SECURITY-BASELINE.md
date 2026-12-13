# Public Repository Security Baseline — AIO Digital Office

**Status:** Approved for implementation in an isolated branch; documentation baseline only
**Version:** 0.1
**Date:** 2026-12-13
**Scope:** Public GitHub repositories in the AIO Digital Office ecosystem, with this repository as the first reference implementation
**Authority:** CEO decision to keep repositories public temporarily to use available free GitHub Actions resources

## 1. Operating decision

The repository is intentionally PUBLIC. This is a cost-management decision, not permission to publish internal information, credentials, customer data, or operational records.

Assume every committed file, branch, tag, issue, pull request, workflow definition, artifact, and commit-history object can be read by anyone. A later visibility change cannot undo prior copies, forks, caches, or exposure.

This baseline does not change repository visibility, purchase services, create credentials, configure external integrations, or authorize production operations.

## 2. Four information zones

| Zone | Classification | Permitted content | Prohibited content |
|---|---|---|---|
| Z1 — Public source | PUBLIC | Source code, approved architecture, tests, safe examples, public workflow definitions | Secrets, personal data, customer records, private exports, live operational datasets |
| Z2 — Runtime secrets | RESTRICTED | Credentials held in GitHub Actions Secrets or an approved secret manager; metadata references only | Secret values in Git, prompts, source files, artifacts, issues, PRs, screenshots, or logs |
| Z3 — Internal records | INTERNAL / CONFIDENTIAL | Private decisions, operational registers, customer/partner data, internal evidence in approved private systems | Copying sensitive records into public repositories or public workflow artifacts |
| Z4 — Automated execution | CONTROLLED | Actions jobs with explicit triggers, minimal permissions, reviewed dependencies, bounded inputs and auditable outputs | Unreviewed privileged workflows, broad tokens, untrusted code receiving secrets, implicit production authority |

Classification follows the data itself, not the repository. When uncertain, treat content as INTERNAL and do not commit it.

## 3. Secret handling rules

1. Never commit API keys, passwords, access tokens, refresh tokens, private keys, certificates containing private material, service-account JSON, database URLs with credentials, session cookies, or recovery codes.
2. Do not place secrets in source code, environment examples, prompts, agent specifications, workflow YAML, test fixtures, generated documentation, issue/PR text, artifacts, screenshots, or logs.
3. Keep local values in ignored .env files or an approved local secret store. The tracked .env.example contains variable names and safe placeholders only.
4. For GitHub Actions, use repository-level Actions Secrets only when a workflow in that repository needs the credential. Use environment-level secrets for separately approved protected environments when appropriate. Do not create organization-wide secrets by default.
5. Give each token/credential the smallest available scope, shortest practical lifetime, and one purpose. Prefer separate credentials per repository/integration over a shared personal token.
6. Prefer short-lived workload identity / OIDC over long-lived static credentials when the external provider supports it. Setting up OIDC or a new provider integration requires separate authorization.
7. Never print secrets or dump complete environment variables. Avoid shell tracing (set -x) in secret-bearing steps. Masking is a secondary safeguard, not permission to log a secret.
8. Never pass secrets to workflows triggered by untrusted fork code. Do not use pull_request_target to check out and execute untrusted pull-request code.
9. A secret name, credential reference, owner, purpose, scope, expiry, rotation date, and status may be recorded in a restricted inventory; the value itself must never be recorded.
10. If a secret may have reached a public repository, assume compromise: revoke/rotate it at the issuing provider, inspect usage, remove the exposure from active files, and preserve incident evidence. Deleting a visible line or rewriting Git history alone does not revoke the credential.

## 4. GitHub Actions minimum controls

- Define permissions explicitly. Start with no permissions or read-only permissions and add only the exact write permission needed by a job.
- Set permissions at job level where practical. Separate jobs that need external credentials from jobs that need repository write access.
- Do not expose GITHUB_TOKEN or external secrets to steps that do not require them.
- Use persist-credentials: false on checkout when later authenticated Git operations are not needed. If authenticated pushes are required, isolate and document the exact step that needs them.
- Pin third-party Actions to verified full-length commit SHAs. Confirm the SHA belongs to the intended upstream repository; a mutable tag is not an immutable dependency.
- Minimize third-party Actions and review their source, maintainers, permissions, network behavior, and release provenance.
- Keep pull-request validation read-only and secret-free. Treat PR titles, branch names, commit messages, changed files, issue comments, and workflow inputs as untrusted data.
- Use explicit timeouts, concurrency controls, path filters, input validation, and bounded artifact retention.
- Do not allow a workflow to promote candidates, publish, deploy, or write to external systems unless the exact operation has a separate approved gate.
- Review workflow changes as security-sensitive code. A workflow edit can change what code runs with secrets or write permissions.

## 5. Public repository safeguards

- Enable and periodically verify GitHub secret scanning and push protection where available for free public repositories.
- Review Dependabot alerts and dependency update PRs; do not merge major or risky updates without compatibility review and tests.
- Evaluate branch protection/rulesets for required review and required checks. Do not claim they are configured until verified.
- Avoid publishing internal source exports, production data, customer information, credentials, private documents, or unredacted incident evidence.
- Keep private records in approved private source systems and publish only sanitized references or summaries when authorized.
- Public visibility means repository history is public too. A later switch to private visibility does not undo forks, caches, or copies.

## 6. Current repository observations — 2026-12-13

Read-only inspection of wfjajara/aio-digital-office found:

- The repository is PUBLIC by intentional CEO decision.
- .gitignore excludes .env, .env.local, .env.*.local, *.key, and *.pem; the baseline should also cover other .env.* variants and common private-key container formats without ignoring the tracked .env.example.
- .env.example contains variable names and no populated credential values in the inspected version.
- test-sync.yml declares contents: read and has no secrets in the inspected workflow.
- document-sync.yml declares repository-level contents: write and injects multiple external integration secrets into the synchronization step. The same job subsequently commits and pushes synchronized files. This is a priority candidate for a later least-privilege refactor: separate the secret-bearing read/sync job from the repository-write job, pass only sanitized/validated outputs, and ensure the write job has no external integration secrets.
- Both inspected workflows reference Actions by mutable version tags (for example, @v7). Verify upstream SHAs and pin immutable commit references in a separately tested workflow change.
- The repository inventory previously showed unprotected branches. Main-branch rules and required checks need an explicit live settings review; this document does not claim they are enabled.
- SECURITY.md described the repository as private and must be aligned with the public disclosure model.

These are inspection findings, not proof that credentials have leaked. No secret values were retrieved or recorded in this review.

## 7. Credential inventory — metadata only

Maintain a restricted inventory outside this public repository. Never place secret values in the inventory.

Required metadata:
- Credential ID (non-secret identifier)
- Provider and service
- Purpose and consuming repository/workflow
- Credential type and owner
- Granted scopes/permissions
- Storage location (reference only)
- Created/last-rotated/expiry dates, when known
- Rotation and revocation procedure
- Status: PROPOSED / REQUESTED / ACTIVE / ROTATION DUE / REVOKED / UNKNOWN
- Last verification evidence

Unknown fields remain UNKNOWN. Do not invent owners, scopes, expiry dates, or verification status.

## 8. Incident response — suspected public exposure

1. Stop the affected workflow or integration if it can continue using the exposed credential.
2. Revoke or rotate the credential at the issuing provider immediately; do not wait for a Git cleanup.
3. Review provider access logs and GitHub Actions runs for unexpected use.
4. Identify affected repositories, branches, commits, artifacts, logs, forks, and downstream systems.
5. Remove the secret from current files and prevent recurrence. History cleanup is a separate carefully reviewed operation and does not replace rotation.
6. Record the incident without copying the secret: type/provider, affected reference, discovery time, containment action, evidence, and follow-up.
7. Re-enable the workflow only after the replacement credential and permissions are verified.

## 9. Implementation sequence

| ID | Action | Priority | State |
|---|---|---|---|
| SEC-PUB-01 | Align public repository README and disclosure policy | HIGH | DOCUMENTATION IN THIS BRANCH |
| SEC-PUB-02 | Strengthen ignore rules for local secret files | HIGH | DOCUMENTATION/CONFIG IN THIS BRANCH |
| SEC-PUB-03 | Verify secret scanning and push protection settings on each public repository | HIGH | PENDING LIVE SETTINGS REVIEW |
| SEC-PUB-04 | Inventory credential metadata and owners without collecting values | HIGH | PENDING |
| SEC-PUB-05 | Refactor document-sync workflow to isolate secrets from write permissions | HIGH | PENDING REVIEW AND TEST |
| SEC-PUB-06 | Verify/pin all third-party Actions by immutable upstream SHA | HIGH | PENDING |
| SEC-PUB-07 | Review main branch protection, required checks, and bypass permissions | MEDIUM | PENDING LIVE SETTINGS REVIEW |
| SEC-PUB-08 | Scan current files and available history for accidental secrets; triage alerts | HIGH | PENDING |
| SEC-PUB-09 | Apply the baseline to other public AIO repositories using per-repository evidence | MEDIUM | NOT STARTED |

## 10. Acceptance criteria

This baseline is implemented only when:
- the public status and disclosure model are accurately documented;
- local secret files are ignored without hiding safe templates;
- no credential values are present in tracked files or examples;
- workflows are reviewed for secret exposure, trigger trust, token permissions, dependency pinning, and write boundaries;
- GitHub secret scanning/push protection and branch rules are checked in live settings;
- the credential metadata inventory is complete enough to identify owner, purpose, scope, storage reference, and rotation/revocation path;
- tests and readback evidence are attached to each technical change.

**Current status:** DOCUMENTED IN ISOLATED BRANCH; not yet merged, not a complete security verification, and not proof that all 13 public repositories are secure.

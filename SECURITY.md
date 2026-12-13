# Security Policy

## Repository visibility

This repository is PUBLIC by intentional CEO decision (2026-12-13) to use the available free GitHub Actions resources. Public visibility does not authorize publishing credentials, private records, personal data, customer data, or live operational datasets.

Assume all committed content and Git history are publicly readable. A later visibility change cannot undo copies, forks, caches, or prior exposure.

## Reporting a vulnerability

Please do not open a public issue or pull request containing exploit details, personal data, or credentials.

Use the maintainer's GitHub profile to request a private reporting channel: https://github.com/wfjajara

If GitHub's private vulnerability reporting option is available on this repository, use that channel. Do not include a live secret in a report; identify only the provider, credential type, affected repository/path/commit, and a safe redacted indicator.

No response-time SLA is currently declared. This policy does not promise a security bounty or paid support.

## Supported versions

| Version | Support |
|---|---|
| Default branch | Security fixes and review |
| Historical branches/releases | No support commitment; report vulnerabilities affecting them |

## Scope

Report suspected:
- exposure of secrets in code, workflows, Actions logs, artifacts, issues, or pull requests;
- abuse of GitHub Actions tokens or workflow permissions;
- authentication/authorization bypass;
- unsafe execution of untrusted pull-request input;
- dependency or supply-chain compromise;
- unintended disclosure of personal, customer, or operational data.

## Safe handling

- Never publish a real token, password, private key, session cookie, or credential in a report.
- If a credential may be exposed, revoke/rotate it with the issuing provider immediately and then notify the maintainer.
- Do not access, modify, delete, or exfiltrate data beyond what is necessary to demonstrate the issue.
- Preserve minimal evidence with secrets and personal data redacted.

## Additional security guidance

See [Public Repository Security Baseline](docs/security/PUBLIC-REPOSITORY-SECURITY-BASELINE.md) for secret handling, GitHub Actions controls, credential metadata, incident response, and the staged security implementation plan.

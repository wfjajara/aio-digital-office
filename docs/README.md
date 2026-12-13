# Docs index — aio-digital-office

## Operação (fonte viva)
- [Backlog / pendências](operations/backlog.md)
- [Verification](operations/verification.md)
- [Environment baseline](operations/env-baseline.md)
- [AIOX runtime policy](operations/aiox-runtime.md)
- [Rotina de manutenção diária (repo-maintainer)](operations/maintenance-routine.md)
- [Publication security gate (SHA-256 allowlist)](operations/publication-security-gate.md)
- [Index addendum — source reconciliation](README-ADDENDUM-SOURCE-RECONCILIATION-v1.0.md)
- [CEO N4 execution handoff](operations/CEO-N4-EXECUTION-HANDOFF-2026-12-13.md)
- [N4 execution report 2026-12-13](operations/n4-execution-report-2026-12-13.md)
- [Module mapping M01–M14 (2026-12-13)](architecture/module-mapping-2026-12-13.md)

## Arquitetura
- [Architecture overview](architecture/README.md)
- [Module catalog](architecture/module-catalog.md)
- [Shared platform](architecture/shared-platform.md)
- [Document sync](architecture/document-sync.md)

## Governança
- [Documentation/status index](governance/documentation-status.md)
- [Source reconciliation](governance/source-reconciliation.md)
- [Shared platform ownership](governance/shared-platform-ownership.md)
- [Engineering standards](governance/engineering-standards.md)
- [Approval gates](governance/approval-gates.md)
- [Traceability matrix](governance/traceability-matrix.md)
- [Data ownership](governance/data-ownership.md)

## Segurança e evidência histórica
- [SECURITY (reporte de vulnerabilidade)](../SECURITY.md)
- [Publication security gate](operations/publication-security-gate.md)
- Evidência datada: `audit/` e `audits/` — ver exceção declarada em [reports/README.md](reports/README.md). O backlog vivo é `operations/backlog.md`; `governance/implementation-backlog.md` é registro histórico, não o backlog vivo.

## Contratos / ADR / QA / Auditorias / Stories / Sources
- [Contracts](contracts/README.md)
- [ADRs](adr/README.md)
- `audit/` = pacotes de revisão/auditoria v1.0 pontuais; `audits/` = auditoria estruturada em pastas datadas (ex.: `audits/aiox-core-2026-12-07/`). Os dois nomes coexistem por histórico — ver nota no fim. Migração para uma taxonomia única (`reports/`) é a pendência DO-6 do backlog e exige varredura de links aprovada.
- `qa/`, `stories/`, `sources/` (snapshots sincronizados; ver rotina de manutenção).

> Convenção: `operations/` = docs vivas de operação; `sources/` = snapshots externos sincronizados (não editar manualmente como fonte de verdade).

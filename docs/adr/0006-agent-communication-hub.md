# ADR 0006: Single communication hub for inter-tool agent messaging

- **Status:** Accepted
- **Date:** 2026-12-17
- **Approval authority:** CEO (explicit authorization in session, 2026-12-17)

## Context

The AIO ecosystem uses multiple AI tools that must exchange work: ChatGPT (GPT web),
OpenBot routines, Orca/OpenCode local executors, and planned integrations for
Claude and Cloud. An earlier plan considered one repository per communication
pair (e.g., separate bridges for GPT↔OpenBot, GPT↔Orca, Claude↔OpenBot). That
would duplicate shared concerns — message contracts, claim/result ledgers,
spec schemas, routing rules — across repos and force cross-repo versioning of
contracts.

Operational evidence already existed in three repositories:

- `wfjajara/gpt-openbot-bridge` — Canal 1 (GPT web → OpenBot via signed webhook +
  `agents/specs/` → `results/` ledger) and the local Orca→OpenBot CLI channel.
- `wfjajara/ai-agent-bridge` — Canal 2 (`ORCA_LOCAL` specs executed by Orca,
  `gpt result@1` export adapter).
- `wfjajara/aio-comms-hub` — documentation-only index of all channels
  (`CHANNELS.md`, per-channel narratives), created 2026-12-17.

## Options

### Option A: One repository per tool pair

Pros:
- Isolated blast radius per integration.

Cons:
- Duplicated contracts and ledgers; drift between copies (already observed as a
  risk class in ADR 0005 for the sync skill copies).
- N² growth as tools are added; no single answer to "where do I look for
  communication status?".

### Option B: Single monorepo containing all bridge code

Pros:
- One place for everything communication-related.

Cons:
- Mixes runtime code, CI secrets surface, and docs governance in one repo;
- Couples release/CI of independent channels; larger secret exposure per repo.

### Option C: Documentation hub + owner repos per channel (adopted)

`aio-comms-hub` is the single index of all channels (who talks to whom, status,
last reviewed). Each channel's mutable runtime artifacts — specs, results,
claims, contracts, CI — stay in its owner repo (`gpt-openbot-bridge`,
`ai-agent-bridge`, future channel repos). The hub never duplicates mutable
contracts; it indexes and points to the source of truth.

Pros:
- One answer to "where is communication documented" without centralizing
  secrets or runtime.
- New tools add a channel entry + an owner repo (or adapter) — no N² bridge repos.
- Preserves existing ledgers, SHAs, and evidence chains in place.

Cons:
- Status of the whole system requires reading multiple repos (mitigated by the
  hub matrix and per-channel `last reviewed` dates).

## Decision

Adopt Option C:

1. `aio-comms-hub` is the canonical, documentation-only registry of all
   inter-tool communication channels. Its scope is locked by `AGENTS.md`:
   no runtime code, no specs, no secrets.
2. Channel owners keep their code, contracts, and audit ledgers. Planned
   channels (Claude → Orca/OpenBot = Canal 3, Cloud → OpenBot = Canal 4) must
   follow the checklist in `aio-comms-hub/CONTRIBUTING.md` before going live.
3. When a channel's runtime grows into a product (not just messaging), it may
   be extracted to its own repo later; until then, channels live in the
   existing bridge repos.

## Consequences

- The earlier "three bridge repos" plan is superseded: there is no per-pair
  bridge repo proliferation. New integrations extend the hub matrix, not the
  repo count.
- `aio-comms-hub` CI (lychee link check + gitleaks) is currently blocked by
  GitHub Actions billing on the account — a CEO-level account action, not a
  repo defect.
- Contract violations in owner repos remain enforced by each repo's own
  verifier (e.g., `scripts/verify.mjs` in `gpt-openbot-bridge`), not by the hub.

## Required evidence

- `aio-comms-hub` commits `8d81efc` (initial hub) and `CHANNELS.md` matrix.
- Bridge repos' `results/STATUS.md` ledgers as per-channel audit sources.
- This ADR plus backlog entries in `docs/operations/backlog.md`.

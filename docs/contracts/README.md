# AIO Digital Office Contract Catalog

**Status:** Pending source reconciliation

This catalog is the global index of public interfaces between the unified portal, modules, and shared platform capabilities.

## Contract classes

| Class | Purpose | Typical owner |
|---|---|---|
| Portal-module contract | Navigation and cross-module interaction | Portal and owning module |
| Module-to-module contract | Approved cross-domain collaboration | Both owners |
| Module-platform contract | Consumption of shared capabilities | Module and platform owner |
| Event contract | Asynchronous facts and notifications | Publishing owner |
| Integration contract | External system or legacy exchange | Integration owner |

## Contract rules

- Every contract must have one canonical owner.
- Contract names must not expose implementation details.
- Consumers depend on documented versions, not internal models.
- Breaking changes require compatibility analysis and approval.
- Cross-module data access requires an explicit authorization decision.
- Event contracts must identify ordering, delivery, and idempotency expectations.
- External integration contracts require threat and privacy review.

## Catalog register

| Contract ID | Name | Class | Owner | Consumers | Version | Evidence | Status |
|---|---|---|---|---|---|---|---|
| PEND-001 | Portal-to-module contract standard | Portal-module | Pending | Unified portal and modules | Pending | Pending | Template only |
| PEND-002 | Shared identity contract | Module-platform | Pending | Approved modules | Pending | Pending | Template only |
| PEND-003 | Shared integration contract | Module-platform | Pending | Approved modules | Pending | Pending | Template only |
| PEND-004 | Observability contract | Module-platform | Pending | Approved modules | Pending | Pending | Template only |
| PROP-SYNC-001 | AIO Prop sync status | Integration or module-platform | AIO Prop control plane | AIO Prop clients | Implemented route; version not established | `wfjajara/aio-prop-control-plane-dev` | Route evidenced; normative contract pending |
| OPENBOT-SPEC-001 | OpenBot agent spec updated event | Integration event | GPT-OpenBot bridge | OpenBot webhook | Implemented workflow; version not established | `wfjajara/gpt-openbot-bridge` | Workflow evidenced; acceptance not verified |
| AIO-BOX-INTEGRATION-001 | Box.com file storage integration | Integration contract | Pending (M08 candidate) | Unified portal, M01, M08 | 0.1 | `docs/contracts/box-integration-scope.md` | Escopo aprovado pelo CEO; implementação aguarda Gate G3 |

## Confirmed contract inventory

No machine-readable API specification or contract implementation was found in this checkout:

- OpenAPI or Swagger: not found
- GraphQL schema: not found
- Protocol Buffers: not found
- Package or application manifest: not found
- Implemented HTTP endpoints in this checkout: not found

Evidence update:

- `aio-prop-control-plane-dev` contains `GET /api/sync-status?build=<AIO_PROP_BUILD_ID>`.
- `gpt-openbot-bridge` contains a workflow that validates changed agent specs and sends a signed `agent.spec.updated` event.
- These observations do not ratify the contracts, data schemas, authentication, delivery guarantees, or module ownership.

The `PEND-*` entries are proposed contract categories, not discovered contracts. Their presence does not mean that an interface exists or is approved.

No contract is considered approved solely because it appears in this catalog.

Use [the contract record template](contract-record-template.md) before implementation or integration.

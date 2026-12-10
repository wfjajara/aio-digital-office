# AIO-DOC-SYNC-RECON-001 — ADDENDUM 15
## Retificação de precedência — política vigente dos repositórios — 2026-12-10

The apparent conflict between the 2026-11-12 storage instruction and the 2026-11-17 Balanced Workspace Skill is resolved by later CEO-approved append-only decisions in the Agent Operating Guide.

## 1. Current approved repository roles

1. **Dropbox — primary working repository for GPT/ChatGPT.** New artifacts in the GPT flow are worked/saved in Dropbox first, subject to the canonical project folder and available capacity.
2. **Box — functional complementary repository.** Used for archive, documentary support, selective redundancy, and specialized capabilities. It is not a passive mirror and not a mandatory destination for every draft.
3. **Google Drive — repository used by other LLMs** according to their own connections and permissions. GPT must not claim direct access without an effective verified connector.
4. **Notion — governance, shared memory, decisions, provenance, history, states, and file references.** It does not replace source files.

## 2. Precedence

- The 2026-11-12 instruction that made Box the default destination and Dropbox read-only was explicitly superseded by the CEO-approved storage policy correction on 2026-11-17.
- The 2026-11-17 Balanced Workspace rule confirmed task-first selection between Dropbox and Box, without vendor exclusivity.
- The CEO's 2026-11-27 repository redundancy policy reaffirmed Dropbox primary for GPT, Box complementary, Google Drive for other LLMs, and Notion for governance. It requires independent readback and prohibits assuming automatic synchronization.

## 3. Current operating rule

Start with Dropbox for ordinary file operations when its available capability fully meets the task. Use Box directly when Dropbox lacks the needed capability or Box has a clear functional advantage. Duplicate selectively only when there is a concrete reason. If both destinations are required, perform two separate writes and verify each independently. Record source IDs, paths, versions, provenance, and states in Notion.

## 4. State and limits

- Repository hierarchy: APPROVED by CEO on 2026-11-17 and reaffirmed 2026-11-27.
- Documentary precedence: reconciled by this addendum.
- Technical synchronization across Dropbox, Box, and Google Drive: NOT VERIFIED.
- No bulk copy, move, overwrite, deletion, sharing change, permission change, or integration was performed by this addendum.

**Sources:** Agent Operating Guide sections “Retificação executiva da política de armazenamento — 2026-11-17”, “Regra operacional complementar — uso equilibrado de Dropbox e Box — 2026-11-17”, “Política de repositórios em redundância — ratificação e contexto do CEO — 2026-11-27”, and “Retificação operacional — redundância Dropbox, Box e Google Drive — 2026-11-27”.

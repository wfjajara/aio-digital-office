# AIOX runtime policy ? aio-digital-office

- **Vers?o instalada:** 5.4.1 (`project-development`).
- **Fonte:** Synkra AIOX (`aiox-core install --quiet --merge --ide claude-code`).
- **Diret?rios versionados pelo install:** `.aiox-core/`, `.claude/`, `.codex/`, `.cursor/`, `.gemini/`, `.antigravity/`, `.github/agents/` e artefatos correlatos.
- **Pol?tica:** n?o editar manualmente artefatos gerados do runtime (L1-L2). Mudan?as de produto/docs do repo v?o em `docs/`, `scripts/`, `config/`, `tests/`.
- **AGENTS.md:** manter alinhado ao contexto real deste repo (governan?a/arquitetura + sync documental Python). N?o reintroduzir refer?ncias a bin/packages/lint/typecheck inexistentes.
- **Verifica??o:** `type .aiox-core\version.json`.

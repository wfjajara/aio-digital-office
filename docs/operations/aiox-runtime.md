# AIOX runtime policy — aio-digital-office

- **Versão instalada:** 5.4.1 (`project-development`).
- **Fonte:** Synkra AIOX (`aiox-core install --quiet --merge --ide claude-code`).
- **Diretórios versionados pelo install:** `.aiox-core/`, `.claude/`, `.codex/`, `.cursor/`, `.gemini/`, `.antigravity/`, `.github/agents/` e artefatos correlatos.
- **Política:** não editar manualmente artefatos gerados do runtime (L1-L2). Mudanças de produto/docs do repo vão em `docs/`, `scripts/`, `config/`, `tests/`.
- **AGENTS.md:** manter alinhado ao contexto real deste repo (governança/arquitetura + sync documental Python). Não reintroduzir referências a bin/packages/lint/typecheck inexistentes.
- **Verificação:** `type .aiox-core\version.json`.

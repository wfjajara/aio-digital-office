# Contribuindo

- Branches curtas a partir da branch padrão (`feat/<slug>`, `fix/<slug>` ou `docs/<slug>`); PRs pequenos e com prazo.
- Nunca commite segredos, tokens ou arquivos `.env` (repo público — ver SECURITY.md).
- Rode a verificação local antes de abrir o PR: `.\.venv\Scripts\python.exe -m unittest discover -s tests -v` e `powershell -ExecutionPolicy Bypass -File scripts/verify.ps1` (não há lint/typecheck neste repo; o gate é teste + paridade + guards).
- Merge somente com checks verdes. Se o GitHub Actions estiver indisponível, exigir revisão manual explícita do mantenedor (CEO) e registrar a evidência no PR.

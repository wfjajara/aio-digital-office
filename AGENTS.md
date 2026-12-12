# AGENTS.md - AIO Digital Office

## Contexto real do repo
Repositorio institucional de arquitetura/governanca do AIO Digital Office + automacao de sincronizacao documental (Notion/Dropbox/Box/Google Drive).

## Regras
1. Preservar historico, IDs, versoes, evidencias e rastreabilidade (ver README/SECURITY/CONTRIBUTING).
2. Nao commitar segredos (`.env`, tokens, credenciais). `.env` local e gitignored.
3. Mudancas pequenas, auditaveis e reversiveis; nao sobrescrever conteudo sem evidencia.
4. Distinguir APPROVED / IMPLEMENTED / TESTED / VERIFIED / SYNCED.
5. Nao executar acoes destrutivas (delete de branch/arquivo/historico, deploy, integracao externa com custo) sem aprovacao explicita do CEO.

## Mapa do projeto
- `docs/architecture/`, `docs/governance/`, `docs/contracts/`, `docs/adr/` - arquitetura e governanca.
- `docs/operations/` - backlog, verificacao, env baseline, rotina de manutencao.
- `docs/sources/` - snapshots sincronizados (nao editar manualmente como fonte de verdade).
- `scripts/sync_documents.py` - sync documental.
- `config/document-sync.yaml` - config de sync.
- `tests/` - testes unittest.
- `.agents/skills/notion-document-sync/` - copia da skill/sync (manter em paridade com config/requirements/script).

## Comandos (Windows, can?nico)
```powershell
# testes (usar venv)
.\.venv\Scripts\python.exe -m unittest discover -s tests -v

# verificacao completa (testes + paridade de copias)
powershell -ExecutionPolicy Bypass -File scripts/verify.ps1
```

## AIOX
- Runtime: `.aiox-core` 5.4.1 (`project-development`). Nao editar L1-L2 manualmente.
- Manutencao diaria: usar skill `repo-maintainer` e padrao em `C:\Users\WFJA\orca\projects\aio-setup-playbook\aiox\repo-structure-standard.md`.

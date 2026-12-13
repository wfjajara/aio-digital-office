# Rotina de manuten??o diária ? aio-digital-office

**Agente responsável:** `repo-maintainer` (?nico, todos os repos; um por vez).  
**Padrão:** `C:\Users\WFJA\orca\projects\aio-setup-playbook\aiox\repo-structure-standard.md`  
**Mandato:** `C:\Users\WFJA\orca\projects\aio-setup-playbook\aiox\repo-maintenance-agent.md`

## Padrão de organiza??o a manter (este repo)
- Raiz: `README.md`, `AGENTS.md` (contexto real), `CONTRIBUTING.md`, `SECURITY.md`, `.env.example` (alinhado), `config/`, `scripts/`, `tests/`, `docs/`.
- Docs: `architecture/ governance/ contracts/ adr/ qa/ audits/ stories/ sources/ operations/` + `docs/README.md` ?ndice.
- `operations/` = fonte viva (backlog, verification, env-baseline, aiox-runtime, maintenance-routine).
- `sources/` = snapshots sincronizados (não editar manualmente; mudanças via sync/promote controlado).
- Não impor estrutura de produto; preservar taxonomia de governança.

## Ciclo diário (7 etapas)
1. **Inspe??o**: git status/sync/log; mudanças em `docs/sources`; conflitos; .env local não rastreado; workflows; branches stale.
2. **Auditoria**: comparar com padrão AIOX adaptado; checar `AGENTS.md`/env/README coerentes; cópias config/requirements/script em sincronia.
3. **Classifica??o**: CRÍTICA/ALTA/MÉDIA/BAIXA (local, impacto, a??o sugerida).
4. **Corre??o segura (auto)**: apenas refs/?ndices/docs de baixo risco com evidência; atualizar backlog/relatório. **Sem** deletar branches/arquivos, sem sobrescrever conteúdo, sem mexer em credenciais/histórico, sem promote/deploy.
5. **Valida??o**: `powershell -ExecutionPolicy Bypass -File scripts/verify.ps1` (ou `.venv` + unittest + hash compare).
6. **Registro**: atualizar `docs/operations/backlog.md`; relatório diário em `aio-setup-playbook/reports/daily/YYYY-MM-DD.md`.
7. **Escalar ao CEO**: billing Actions, exclusão de branches, mudanças de arquitetura/governança, promote candidates, integra??o externa/custo.

## Checks mínimos deste repo
- `git status` limpo / sync `0/0`
- `.\.venv\Scripts\python.exe -m unittest discover -s tests -v` (18 testes)
- Hash igual: `config/document-sync.yaml` == `.agents/skills/notion-document-sync/references/document-sync.yaml`
- Hash igual: `requirements-document-sync.txt` == `.agents/skills/notion-document-sync/references/requirements-document-sync.txt`
- Hash igual: `scripts/sync_documents.py` == `.agents/skills/notion-document-sync/scripts/sync_documents.py`
- `.env` não rastreado; `.env.example` sem segredo

## Defini??o de pronto (ciclo)
- Achados classificados e registrados.
- Corre??es seguras validadas (ou nenhuma).
- Backlog atualizado.
- Relatório diário salvo.

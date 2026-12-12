# Rotina de manuten??o di?ria ? aio-digital-office

**Agente respons?vel:** `repo-maintainer` (?nico, todos os repos; um por vez).  
**Padr?o:** `C:\Users\WFJA\orca\projects\aio-setup-playbook\aiox\repo-structure-standard.md`  
**Mandato:** `C:\Users\WFJA\orca\projects\aio-setup-playbook\aiox\repo-maintenance-agent.md`

## Padr?o de organiza??o a manter (este repo)
- Raiz: `README.md`, `AGENTS.md` (contexto real), `CONTRIBUTING.md`, `SECURITY.md`, `.env.example` (alinhado), `config/`, `scripts/`, `tests/`, `docs/`.
- Docs: `architecture/ governance/ contracts/ adr/ qa/ audits/ stories/ sources/ operations/` + `docs/README.md` ?ndice.
- `operations/` = fonte viva (backlog, verification, env-baseline, aiox-runtime, maintenance-routine).
- `sources/` = snapshots sincronizados (n?o editar manualmente; mudan?as via sync/promote controlado).
- N?o impor estrutura de produto; preservar taxonomia de governan?a.

## Ciclo di?rio (7 etapas)
1. **Inspe??o**: git status/sync/log; mudan?as em `docs/sources`; conflitos; .env local n?o rastreado; workflows; branches stale.
2. **Auditoria**: comparar com padr?o AIOX adaptado; checar `AGENTS.md`/env/README coerentes; c?pias config/requirements/script em sincronia.
3. **Classifica??o**: CR?TICA/ALTA/M?DIA/BAIXA (local, impacto, a??o sugerida).
4. **Corre??o segura (auto)**: apenas refs/?ndices/docs de baixo risco com evid?ncia; atualizar backlog/relat?rio. **Sem** deletar branches/arquivos, sem sobrescrever conte?do, sem mexer em credenciais/hist?rico, sem promote/deploy.
5. **Valida??o**: `powershell -ExecutionPolicy Bypass -File scripts/verify.ps1` (ou `.venv` + unittest + hash compare).
6. **Registro**: atualizar `docs/operations/backlog.md`; relat?rio di?rio em `aio-setup-playbook/reports/daily/YYYY-MM-DD.md`.
7. **Escalar ao CEO**: billing Actions, exclus?o de branches, mudan?as de arquitetura/governan?a, promote candidates, integra??o externa/custo.

## Checks m?nimos deste repo
- `git status` limpo / sync `0/0`
- `.\.venv\Scripts\python.exe -m unittest discover -s tests -v` (16 testes)
- Hash igual: `config/document-sync.yaml` == `.agents/skills/notion-document-sync/references/document-sync.yaml`
- Hash igual: `requirements-document-sync.txt` == `.agents/skills/notion-document-sync/references/requirements-document-sync.txt`
- Hash igual: `scripts/sync_documents.py` == `.agents/skills/notion-document-sync/scripts/sync_documents.py`
- `.env` n?o rastreado; `.env.example` sem segredo

## Defini??o de pronto (ciclo)
- Achados classificados e registrados.
- Corre??es seguras validadas (ou nenhuma).
- Backlog atualizado.
- Relat?rio di?rio salvo.

# Verification ? aio-digital-office

## Local (Windows, can?nico para este repo)
Usar o venv do projeto (evita falha por deps ausentes no Python do sistema).

```powershell
# testes
.\.venv\Scripts\python.exe -m unittest discover -s tests -v

# paridade de c?pias (mesmo check do CI)
Compare-Object (Get-FileHash config\document-sync.yaml).Hash (Get-FileHash .agents\skills\notion-document-sync\references\document-sync.yaml).Hash
Compare-Object (Get-FileHash requirements-document-sync.txt).Hash (Get-FileHash .agents\skills\notion-document-sync\references\requirements-document-sync.txt).Hash
Compare-Object (Get-FileHash scripts\sync_documents.py).Hash (Get-FileHash .agents\skills\notion-document-sync\scripts\sync_documents.py).Hash

# smoke
.\.venv\Scripts\python.exe -c "import scripts.sync_documents as m; print('ok')"
```

Ou usar o script: `powershell -ExecutionPolicy Bypass -File scripts/verify.ps1`

## CI
- `.github/workflows/test-sync.yml`: instala deps, compara c?pias, roda unittest (Python 3.12).
- `.github/workflows/document-sync.yml`: sync agendado/manual (06:00 UTC).

## O que N?O cobre
- Execu??o real contra Notion/Dropbox/Box/Drive (requer segredos/rede).
- Estado de billing do GitHub Actions (verificar no GitHub).

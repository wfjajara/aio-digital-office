# Verification — aio-digital-office

## Local (Windows, canônico para este repo)
Usar o venv do projeto (evita falha por deps ausentes no Python do sistema).

```powershell
# testes
.\.venv\Scripts\python.exe -m unittest discover -s tests -v

# paridade de cópias (mesmo check do CI)
Compare-Object (Get-FileHash config\document-sync.yaml).Hash (Get-FileHash .agents\skills\notion-document-sync\references\document-sync.yaml).Hash
Compare-Object (Get-FileHash requirements-document-sync.txt).Hash (Get-FileHash .agents\skills\notion-document-sync\references\requirements-document-sync.txt).Hash
Compare-Object (Get-FileHash scripts\sync_documents.py).Hash (Get-FileHash .agents\skills\notion-document-sync\scripts\sync_documents.py).Hash

# script canônico
powershell -ExecutionPolicy Bypass -File scripts/verify.ps1
```

## CI
- `.github/workflows/test-sync.yml` roda em push/PR para paths relevantes.
- Se CI estiver bloqueado por billing (ver CONTRIBUTING.md), registrar verificação local + revisão manual.

## Smoke (opcional, seguro)
```powershell
.\.venv\Scripts\python.exe scripts\sync_documents.py --config config\document-sync.yaml --once --dry-run
```

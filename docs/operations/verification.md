# Verification — aio-digital-office

## Local (Windows, canônico para este repo)
Usar o venv do projeto (evita falha por deps ausentes no Python do sistema).

```powershell
# testes
.\.venv\Scripts\python.exe -m unittest discover -s tests -v

# paridade de cópias (4 pares; mesmo check do CI)
Compare-Object (Get-FileHash config\document-sync.yaml).Hash (Get-FileHash .agents\skills\notion-document-sync\references\document-sync.yaml).Hash
Compare-Object (Get-FileHash requirements-document-sync.txt).Hash (Get-FileHash .agents\skills\notion-document-sync\references\requirements-document-sync.txt).Hash
Compare-Object (Get-FileHash scripts\sync_documents.py).Hash (Get-FileHash .agents\skills\notion-document-sync\scripts\sync_documents.py).Hash
Compare-Object (Get-FileHash .github\workflows\document-sync.yml).Hash (Get-FileHash .agents\skills\notion-document-sync\references\document-sync.yml).Hash

# script canônico
powershell -ExecutionPolicy Bypass -File scripts/verify.ps1
```

Para re-sincronizar as cópias da skill após editar um arquivo canônico (DO-1):
`powershell -ExecutionPolicy Bypass -File scripts/sync_skill_copies.ps1`

## CI
- `.github/workflows/test-sync.yml` roda em push/PR para `scripts/**`, `tests/**`, `config/**`, workflows, `.agents/skills/**` e `docs/**`: paridade das 4 cópias, guard de segredos, unittest (inclui higiene de docs: mojibake + links locais) e anti-chave-duplicada em workflows.
- Se o CI estiver indisponível (billing), registrar verificação local + revisão manual (ver CONTRIBUTING.md).

## Não coberto (honestidade de escopo)
- Paginação multi-página testada para Notion (cursor) e Google Drive (`nextPageToken`); Dropbox (cursor) e Box (offset) seguem **sem** teste de paginação (resto do DO-8).
- Box/Google **ao vivo**: só roda quando houver entrada aprovada em `publication.approved_sha256`; rodada real com secrets é pendência registrada (DO-3), não cobertura atual.
- `scripts/verify.ps1` é Windows/PowerShell; o CI Linux cobre os mesmos guards via `cmp`, `git grep` e unittest, mas não executa o `.ps1`.
- Conteúdo de `docs/sources/` (snapshots já públicos) não é revalidado retroativamente pelo gate SHA-256.

## Smoke (opcional, seguro)
```powershell
.\.venv\Scripts\python.exe scripts\sync_documents.py --config config\document-sync.yaml --dry-run
```

# Re-sync skill copies from canonical repo-root files (DO-1 short-term mitigation).
# Canonical direction: repo root -> .agents/skills/notion-document-sync/
# Run from anywhere; resolves the repo root from this script's location.
$ErrorActionPreference = 'Stop'
$root = Split-Path -Parent $PSScriptRoot
$pairs = @(
  @('config\document-sync.yaml', '.agents\skills\notion-document-sync\references\document-sync.yaml'),
  @('requirements-document-sync.txt', '.agents\skills\notion-document-sync\references\requirements-document-sync.txt'),
  @('scripts\sync_documents.py', '.agents\skills\notion-document-sync\scripts\sync_documents.py'),
  @('.github\workflows\document-sync.yml', '.agents\skills\notion-document-sync\references\document-sync.yml')
)
foreach ($p in $pairs) {
  $src = Join-Path $root $p[0]
  $dst = Join-Path $root $p[1]
  if (-not (Test-Path $src)) { Write-Error "Missing canonical file: $($p[0])"; exit 1 }
  Copy-Item $src $dst -Force
  $a = (Get-FileHash $src).Hash
  $b = (Get-FileHash $dst).Hash
  if ($a -ne $b) { Write-Error "Parity mismatch after copy: $($p[0])"; exit 1 }
  Write-Host "OK synced $($p[0]) -> $($p[1])"
}
Write-Host 'ALL COPIES SYNCED'

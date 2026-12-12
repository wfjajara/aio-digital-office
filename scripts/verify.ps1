$ErrorActionPreference = 'Continue'
$root = Split-Path -Parent $PSScriptRoot
Set-Location $root

function Ok($name, $cond, $detail='') {
  if ($cond) { Write-Host "OK  $name $detail" } else { Write-Host "FAIL $name $detail"; $script:failed = $true }
}
$script:failed = $false

# python
$py = Join-Path $root '.venv\Scripts\python.exe'
if (-not (Test-Path $py)) { $py = 'python' }
Write-Host "Using python: $py"

# tests (unittest writes progress to stderr; do not treat as script failure)
& $py -m unittest discover -s tests -v 2>&1 | ForEach-Object { $_.ToString() }
$testExit = $LASTEXITCODE
Ok 'unit tests' ($testExit -eq 0) "exit=$testExit"

# copy parity
$pairs = @(
  @('config\document-sync.yaml', '.agents\skills\notion-document-sync\references\document-sync.yaml'),
  @('requirements-document-sync.txt', '.agents\skills\notion-document-sync\references\requirements-document-sync.txt'),
  @('scripts\sync_documents.py', '.agents\skills\notion-document-sync\scripts\sync_documents.py')
)
foreach ($p in $pairs) {
  $a = (Get-FileHash (Join-Path $root $p[0])).Hash
  $b = (Get-FileHash (Join-Path $root $p[1])).Hash
  Ok "parity $($p[0])" ($a -eq $b)
}

# required files
$required = @('README.md','AGENTS.md','docs/README.md','docs/operations/backlog.md','docs/operations/verification.md','docs/operations/env-baseline.md','config/document-sync.yaml','scripts/sync_documents.py')
foreach ($r in $required) { Ok "exists $r" (Test-Path (Join-Path $root $r)) }

if ($script:failed) { Write-Error 'FAILED'; exit 1 }
Write-Host 'ALL OK'

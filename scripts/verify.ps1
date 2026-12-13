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
  @('scripts\sync_documents.py', '.agents\skills\notion-document-sync\scripts\sync_documents.py'),
  @('.github\workflows\document-sync.yml', '.agents\skills\notion-document-sync\references\document-sync.yml')
)
foreach ($p in $pairs) {
  $a = (Get-FileHash (Join-Path $root $p[0])).Hash
  $b = (Get-FileHash (Join-Path $root $p[1])).Hash
  Ok "parity $($p[0])" ($a -eq $b)
}

# mojibake guard: strict UTF-8 + no '?' where an accented letter was lost
$livingDocs = @('README.md','AGENTS.md','docs/README.md','docs/operations/backlog.md','docs/operations/verification.md','docs/operations/env-baseline.md','docs/operations/maintenance-routine.md','docs/operations/aiox-runtime.md')
$utf8Strict = New-Object System.Text.UTF8Encoding($false, $true)
foreach ($d in $livingDocs) {
  $p = Join-Path $root $d
  if (-not (Test-Path $p)) { continue }
  try { $txt = $utf8Strict.GetString([System.IO.File]::ReadAllBytes($p)) } catch { Ok "utf8 $d" $false 'decode error'; continue }
  Ok "utf8 $d" $true
  $clean = $txt -replace 'https?://\S+', ''
  Ok "mojibake $d" ($clean -notmatch '[A-Za-z]\?[A-Za-z]')
}

# secret-pattern guard (public repo): high-confidence credential shapes in tracked files.
# Lists filenames only, never content. Zero matches today (verified 2026-12-13).
$secretHits = git grep -I -l -E 'ghp_[A-Za-z0-9]{20,}|github_pat_[A-Za-z0-9_]{20,}|AKIA[0-9A-Z]{16}|BEGIN (RSA |EC |OPENSSH )?PRIVATE KEY|secret_[A-Za-z0-9]{20,}' 2>$null
Ok 'secret-pattern guard' ($null -eq $secretHits -or @($secretHits).Count -eq 0) ($(if ($secretHits) { 'hits: ' + (@($secretHits) -join ', ') } else { 'clean' }))

# required files
$required = @('README.md','AGENTS.md','docs/README.md','docs/operations/backlog.md','docs/operations/verification.md','docs/operations/env-baseline.md','config/document-sync.yaml','scripts/sync_documents.py')
foreach ($r in $required) { Ok "exists $r" (Test-Path (Join-Path $root $r)) }

if ($script:failed) { Write-Error 'FAILED'; exit 1 }
Write-Host 'ALL OK'

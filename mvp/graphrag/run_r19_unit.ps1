$ErrorActionPreference = 'Stop'
Set-Location $PSScriptRoot
$stamp = Get-Date -Format 'yyyyMMdd-HHmmss-fff'
$out = Join-Path $PSScriptRoot "evidence\EXP-19\unit-$stamp"
New-Item -ItemType Directory -Path $out -Force | Out-Null
$log = Join-Path $out 'unit-tests.log'
$commit = git rev-parse HEAD
if ($LASTEXITCODE -ne 0) { throw 'Cannot identify commit' }
$dirty = @(git status --porcelain --untracked-files=no)
$version = python --version
if ($LASTEXITCODE -ne 0) { throw 'Python unavailable' }
$old = $ErrorActionPreference
try {
    $ErrorActionPreference = 'Continue'
    python -m unittest discover -s tests -p test_r19_stream.py -v 2>&1 | Tee-Object -FilePath $log
    $code = $LASTEXITCODE
} finally {
    $ErrorActionPreference = $old
}
$report = [ordered]@{
    experiment = 'EXP-19'
    scope = 'UNIT_SYNTHETIC'
    timestamp = (Get-Date).ToUniversalTime().ToString('o')
    commit = "$commit"
    tracked_changes = $dirty
    python = "$version"
    exit_code = $code
    status = $(if ($code -eq 0) {'PASS'} else {'FAIL'})
    log_sha256 = (Get-FileHash $log -Algorithm SHA256).Hash
    qualification = 'NOT_PERFORMED'
}
$report | ConvertTo-Json -Depth 4 | Set-Content (Join-Path $out 'REPORT.json') -Encoding UTF8
Start-Process explorer.exe -ArgumentList ('"' + $out + '"')
if ($code -ne 0) { throw "Unit tests failed: $code" }

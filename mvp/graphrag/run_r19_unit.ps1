$ErrorActionPreference = 'Stop'
Set-Location $PSScriptRoot
$stamp = Get-Date -Format 'yyyyMMdd-HHmmss-fff'
$out = Join-Path $PSScriptRoot "evidence\EXP-19\http-$stamp"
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
    $proc = Start-Process -FilePath (Get-Command python -CommandType Application | Select-Object -First 1).Source -ArgumentList @('-m','unittest','discover','-s','tests','-p','test_r19*.py','-v') -NoNewWindow -Wait -PassThru -RedirectStandardOutput (Join-Path $out 'stdout.log') -RedirectStandardError (Join-Path $out 'stderr.log')
    $code = $proc.ExitCode
    Get-Content (Join-Path $out 'stdout.log'), (Join-Path $out 'stderr.log') | Tee-Object -FilePath $log
} finally {
    $ErrorActionPreference = $old
}
$report = [ordered]@{
    experiment = 'EXP-19'
    scope = 'UNIT_AND_HTTP_CONTROLLED'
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

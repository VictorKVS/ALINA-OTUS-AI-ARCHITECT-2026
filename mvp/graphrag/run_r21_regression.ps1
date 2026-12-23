$ErrorActionPreference = "Continue"
Push-Location $PSScriptRoot
try {
    $venv = Join-Path $PSScriptRoot ".venv-r19\Scripts\python.exe"
    if (-not (Test-Path $venv)) { throw "Required .venv-r19 is missing; do not install automatically" }
    $py = $venv
    & $py .\src\r21_regression.py --self-test
    if ($LASTEXITCODE -ne 0) { throw "Runner self-test failed" }

    $stamp = Get-Date -Format "yyyyMMdd-HHmmss"
    $out = Join-Path $PSScriptRoot "evidence\EXP-21\regression-$stamp"
    if (Test-Path $out) { throw "Output folder already exists" }
    New-Item -ItemType Directory -Path $out -ErrorAction Stop | Out-Null
    try {
        $commit = git rev-parse HEAD
        if ($LASTEXITCODE -ne 0) { throw "Git version lookup failed" }
        $commit | Set-Content "$out\COMMIT.txt" -Encoding ASCII
        $tracked = @(git status --porcelain --untracked-files=no)
        if ($LASTEXITCODE -ne 0) { throw "Git status lookup failed" }
        if ($tracked.Count -eq 0) { "CLEAN_TRACKED" | Set-Content "$out\TRACKED_STATUS.txt" -Encoding UTF8 }
        else { $tracked | Set-Content "$out\TRACKED_STATUS.txt" -Encoding UTF8 }
        & $py --version | Set-Content "$out\PYTHON.txt" -Encoding ASCII
        & $py .\src\r21_regression.py --out "$out\REGRESSION_REPORT.json"
        $code = $LASTEXITCODE
        if (Test-Path "$out\REGRESSION_REPORT.json") {
            (Get-FileHash "$out\REGRESSION_REPORT.json" -Algorithm SHA256).Hash |
                Set-Content "$out\SHA256.txt" -Encoding ASCII
        }
        Write-Host "REGRESSION EXIT CODE: $code"
        if ($code -ne 0) { throw "Regression failed or requires review; preserve evidence" }
    } finally {
        Start-Process explorer.exe -ArgumentList ('"' + $out + '"')
    }
} finally {
    Pop-Location
}

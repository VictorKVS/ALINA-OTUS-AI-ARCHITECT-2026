param([switch]$Live)
$ErrorActionPreference = "Continue"
Push-Location $PSScriptRoot
try {
    $venv = Join-Path $PSScriptRoot ".venv-r19\Scripts\python.exe"
    if (Test-Path $venv) {
        $py = $venv
    } else {
        $py = Get-Command python -CommandType Application |
            Select-Object -First 1 -ExpandProperty Source
    }
    if (-not $py) { throw "Python not found" }

    & $py -m unittest discover -s tests -p test_r20_judge.py -v
    if ($LASTEXITCODE -ne 0) { throw "Offline tests failed" }
    & $py .\src\r20_judge.py
    if ($LASTEXITCODE -ne 0) { throw "Fixture validation failed" }
    if (-not $Live) {
        Write-Host "OFFLINE PASS. No model calls. Use -Live for calibration." -ForegroundColor Green
        return
    }

    $stamp = Get-Date -Format "yyyyMMdd-HHmmss"
    $out = Join-Path $PSScriptRoot "evidence\EXP-20\calibration-$stamp"
    if (Test-Path $out) { throw "Output folder already exists" }
    New-Item -ItemType Directory -Path $out -ErrorAction Stop | Out-Null
    try {
        $commit = git rev-parse HEAD
        if ($LASTEXITCODE -ne 0) { throw "Git version lookup failed" }
        $commit | Set-Content "$out\COMMIT.txt" -Encoding ASCII
        git status --porcelain --untracked-files=no |
            Set-Content "$out\TRACKED_STATUS.txt" -Encoding UTF8
        & $py --version | Set-Content "$out\PYTHON.txt" -Encoding ASCII
        & $py .\src\r20_judge.py --live --out "$out\JUDGE_REPORT.json"
        $code = $LASTEXITCODE
        if (Test-Path "$out\JUDGE_REPORT.json") {
            (Get-FileHash "$out\JUDGE_REPORT.json" -Algorithm SHA256).Hash |
                Set-Content "$out\SHA256.txt" -Encoding ASCII
        }
        Write-Host "CALIBRATION EXIT CODE: $code"
        if ($code -ne 0) { throw "Calibration failed or requires review; preserve evidence" }
    } finally {
        Start-Process explorer.exe -ArgumentList ('"' + $out + '"')
    }
} finally {
    Pop-Location
}

# ALINA R18: native Windows online deployment/acceptance entry point.
# No admin, no global changes, no deletion, no existing model download by default.
[CmdletBinding()]
param(
    [switch]$PrepareModels,
    [switch]$NoDownloads
)

$ErrorActionPreference = 'Stop'
if ($PrepareModels -and $NoDownloads) {
    throw 'PrepareModels and NoDownloads cannot be combined.'
}

function Invoke-Checked {
    param([string]$Program, [string[]]$Arguments)
    & $Program @Arguments
    if ($LASTEXITCODE -ne 0) {
        throw "$Program failed with exit code $LASTEXITCODE"
    }
}

Push-Location $PSScriptRoot
try {
    Write-Host '=== ALINA R18: PREFLIGHT ===' -ForegroundColor Cyan
    foreach ($name in @('docker', 'ollama')) {
        if (-not (Get-Command $name -ErrorAction SilentlyContinue)) {
            throw "$name not found. Install or start it separately."
        }
    }

    $dockerOs = & docker info --format '{{.OSType}}'
    if ($LASTEXITCODE -ne 0 -or $dockerOs -ne 'linux') {
        throw 'Start Docker Desktop with the Linux engine and retry.'
    }
    Invoke-Checked 'docker' @('compose','version')

    foreach ($name in @('POSTGRES_PASSWORD','NEO4J_PASSWORD','QDRANT_API_KEY')) {
        if (Test-Path "Env:$name") {
            throw "Remove the inherited $name variable in this shell before running R18."
        }
    }

    $modelList = & ollama list
    if ($LASTEXITCODE -ne 0) {
        throw 'Local Ollama service is not ready.'
    }
    $modelList | Out-Host
    $missing = @()
    foreach ($model in @('bge-m3:latest','qwen3:8b')) {
        $pattern = '^' + [regex]::Escape($model) + '\s'
        if (-not ($modelList | Where-Object { $_ -match $pattern })) {
            $missing += $model
        }
    }
    if ($missing.Count -gt 0) {
        if (-not $PrepareModels) {
            throw ("Missing local models: " + ($missing -join ', ') + ". Retry with -PrepareModels only if downloads are allowed.")
        }
        foreach ($model in $missing) {
            Invoke-Checked 'ollama' @('pull',$model)
        }
    }

    Write-Host '=== PYTHON ===' -ForegroundColor Cyan
    $python = Join-Path $PSScriptRoot '.venv\Scripts\python.exe'
    if (-not (Test-Path $python -PathType Leaf)) {
        if (-not (Get-Command py -ErrorAction SilentlyContinue)) {
            throw 'Python 3.12 launcher py was not found.'
        }
        Invoke-Checked 'py' @('-3.12','-m','venv','.venv')
    }
    Invoke-Checked $python @('-c','import sys; assert sys.version_info[:2] == (3,12), sys.version')
    # Check exact direct pins before resolving any downloads.
    & $python check_pins.py
    if ($LASTEXITCODE -ne 0) {
        if ($NoDownloads) {
            throw 'Pinned dependencies are missing; prepare the venv before offline execution.'
        }
        Invoke-Checked $python @('-m','pip','install','-r','requirements.txt')
        Invoke-Checked $python @('check_pins.py')
    }
    Invoke-Checked $python @('-m','pip','check')
    Invoke-Checked $python @('-m','unittest','discover','-s','tests','-v')

    Write-Host '=== R18 DATA PLANE ===' -ForegroundColor Cyan
    # Loss of credentials must not cause implicit destructive volume reset.
    if (-not (Test-Path '.env' -PathType Leaf)) {
        $oldVolumes = @(& docker volume ls --filter 'label=com.docker.compose.project=alina-r18' --format '{{.Name}}')
        if ($LASTEXITCODE -ne 0) { throw 'Unable to inspect R18 volumes.' }
        if ($oldVolumes.Count -gt 0) {
            throw 'R18 volumes exist but .env is missing. Restore the original .env; no volume deletion performed.'
        }
    }
    Invoke-Checked $python @('setup_env.py')
    $compose = @('compose','--project-name','alina-r18','--env-file','.env','-f','docker-compose.yml')
    Invoke-Checked 'docker' ($compose + @('config','--quiet'))
    $pull = 'missing'
    if ($NoDownloads) { $pull = 'never' }
    Invoke-Checked 'docker' ($compose + @('up','-d','--wait','--wait-timeout','180','--no-build','--pull',$pull))
    Invoke-Checked 'docker' ($compose + @('ps'))

    Write-Host '=== LOOPBACK PORT CHECK ===' -ForegroundColor Cyan
    $bindings = @(
        @{ Service = 'postgres'; Target = '5432'; Expected = '127.0.0.1:25432' },
        @{ Service = 'neo4j'; Target = '7687'; Expected = '127.0.0.1:27687' },
        @{ Service = 'qdrant'; Target = '6333'; Expected = '127.0.0.1:26333' }
    )
    foreach ($b in $bindings) {
        $actual = @(& docker @compose port $b.Service $b.Target)
        if ($LASTEXITCODE -ne 0 -or $actual.Count -ne 1 -or $actual[0].Trim() -ne $b.Expected) {
            throw ("Missing or incorrect loopback mapping for " + $b.Service + ". Expected " + $b.Expected)
        }
        Write-Host ($b.Service + ': ' + $b.Expected + ' PASS')
    }
    Invoke-Checked $python @('check_ports.py')

    Write-Host '=== LIVE GRAPHRAG ACCEPTANCE ===' -ForegroundColor Cyan
    Invoke-Checked $python @('run_live.py')
    Write-Host 'R18 LIVE ACCEPTANCE: PASS' -ForegroundColor Green
    Write-Host "Reports: $PSScriptRoot\evidence"
}
finally {
    Pop-Location
}

# ALINA — актуальный сценарий демонстрации преподавателю (R18–R21)

23.12.2026. Статус **CANDIDATE / REHEARSAL_PENDING**. [Сверка архитектуры](../../reviews/EXP-21/MVP_ARCHITECTURE_AUDIT.md) · [Замечания](../../reviews/EXP-18/TEACHER_FINDINGS.csv) · [Историческая демонстрация R14](DEMO_RUNBOOK.md). Цель — показать работающий, ограниченный GraphRAG MVP, а не промышленный продукт. Функции Agent Lab после сдачи.

## Перед демонстрацией
В уже подготовленном Windows окружении владельца (.venv-r19, Python 3.10.11). Только учебный проект alina-r18, синтетические данные, локальные модели. Откройте репозиторий ветки feature/r21-architecture-audit; если локальные tracked изменения имеются, сначала согласуйте их, не сбрасывайте. Не копируйте .env, токены, реальные данные в материалы защиты. Старые R18 инструкции DEPLOY.ps1 используют .venv Python 3.12; не пересоздаём проверенную .venv-r19.

Проверка без новых вызовов LLM:
```powershell
& {
    Set-Location "F:\ALINA-OTUS-AI-ARCHITECT-2026\mvp\graphrag" -ErrorAction Stop
    git rev-parse HEAD
    if ($LASTEXITCODE -ne 0) { return }
    $tracked = @(git status --porcelain --untracked-files=no)
    if ($LASTEXITCODE -ne 0 -or $tracked.Count -ne 0) { throw "Review tracked changes first" }
    if (-not (Test-Path '.env' -PathType Leaf)) { throw "Restore original local .env; no volume deletion" }
    foreach ($name in @('POSTGRES_PASSWORD','NEO4J_PASSWORD','QDRANT_API_KEY')) {
        if (Test-Path "Env:$name") { throw "Review inherited $name before Compose" }
    }
    $py = ".\.venv-r19\Scripts\python.exe"
    if (-not (Test-Path $py)) { throw "Existing venv missing" }
    & $py --version
    & $py .\check_pins.py
    if ($LASTEXITCODE -ne 0) { return }
    & $py -m pip check
    if ($LASTEXITCODE -ne 0) { return }
    docker info --format '{{.ServerVersion}}'
    if ($LASTEXITCODE -ne 0) { return }
    docker compose ps
    if ($LASTEXITCODE -ne 0) { return }
    foreach ($binding in @(@('postgres','5432','127.0.0.1:25432'), @('neo4j','7687','127.0.0.1:27687'), @('qdrant','6333','127.0.0.1:26333'))) {
        $actual = @(docker compose port $binding[0] $binding[1])
        if ($LASTEXITCODE -ne 0 -or $actual.Count -ne 1 -or $actual[0].Trim() -ne $binding[2]) { throw "Unexpected mapping: $($binding[0])" }
    }
    $models = @(ollama list)
    if ($LASTEXITCODE -ne 0) { return }
    $models | Out-Host
    foreach ($model in @('bge-m3:latest','qwen3:8b')) {
        if (-not ($models -match ('^' + [regex]::Escape($model) + '\s'))) { throw "Missing local model: $model" }
    }
    & $py .\check_ports.py
    if ($LASTEXITCODE -ne 0) { return }
    Write-Host 'Local preflight PASS (not air-gap proof)'
}
```
Если Docker остановлен, штатно запустить через Docker Desktop/CLI; ждать Engine. Только для уже подготовленного проекта с исходным .env, после проверки отсутствия постороннего workload при необходимости `docker compose up -d --wait --wait-timeout 180 --no-build --pull never`. Не пересоздавать секреты, не скачивать модели, не удалять volumes. Проверить loopback mappings Postgres 25432, Neo4j 27687, Qdrant 26333; Ollama list проверяет доступность локальной службы, runner дополнительно обращается к фиксированному localhost:11434. Закрыть показ при неготовности. Предупреждение Qdrant API key over HTTP — локальная граница, не скрывать. Не использовать реальную конфиденциальную информацию.

## Доказательства в правильном порядке
1. Цель: аналитический черновик с источником, разрешения прежде поиска/выдачи.
2. [Схема реального стенда и запрос](../../reviews/EXP-21/MVP_ARCHITECTURE_AUDIT.md), показать src и Compose в mvp/graphrag, а не искать исходники в архивах.
3. [R18 live](../../reviews/EXP-18/R18_02_LIVE_ACCEPTANCE.md): одинаковый вопрос про синтетический Orion. A vector-only недостаточно доказательств (expansion=0); A graph находит дополнительное разрешённое доказательство (expansion=1, REVIEW_REQUIRED, S2); B тот же вопрос — отказ, A после отзыва — отказ. Проверка 5/5 и cleanup. Не утверждаем, что эта выдача универсальна.
4. [R19](../../reviews/EXP-19/BENCHMARK_ANALYSIS.md): сравнение JSON / проверенный SSE / PROCESSING+SSE. 54/54, 18 блоков, 18 denied без canary; статус за 0,97 мс не означает текст ответа (438,39 мс до первого проверенного ответа, медианы n=15). Опционально показать уже сохранённые доказательства. Не повторять 54 запроса для защиты.
5. [R20](../../reviews/EXP-20/PROMPT_RESULT.md), [R21](../../reviews/EXP-21/REGRESSION_RESULT.md): P0–P2 по 12/12 на синтетической компонентной выборке, P0 оставлен; 76/76 controlled на одном коммите. Judge ещё требует независимой проверки; не суммировать наборы.
6. [Экономическое обоснование](../12-economics/ECONOMICS_DEFENSE.md): цена запроса и принятой справки, сценарный эффект, чувствительность, фактического коммерческого пилота нет.
7. [Что дальше](../11-production/AGENT_LAB_CONCEPT.md): метрики, испытательный стенд, A/B и улучшение рабочих стратегий после сдачи.

## Опциональный один свежий live-прогон — только если нужен для репетиции/показа
Проверка предыдущего раздела должна быть успешной; заранее подготовить сервисы, модели и время холодного старта; в отчёте только синтетические факты. Не запускать одновременно другие R18 тесты. Используем имеющийся `run_live.py`, проверенный R18 5/5; его код не менялся от исходного live коммита до аудита. Это не новый R19 benchmark.
```powershell
& {
    Set-Location "F:\ALINA-OTUS-AI-ARCHITECT-2026\mvp\graphrag" -ErrorAction Stop
    $py = ".\.venv-r19\Scripts\python.exe"
    if (-not (Test-Path $py)) { throw "Existing venv missing" }
    $commit = git rev-parse HEAD
    if ($LASTEXITCODE -ne 0) { return }
    $tracked = @(git status --porcelain --untracked-files=no)
    if ($LASTEXITCODE -ne 0 -or $tracked.Count -ne 0) { throw "Review tracked changes first" }
    $before = @(Get-ChildItem .\evidence -Directory -ErrorAction SilentlyContinue | Select-Object -ExpandProperty FullName)
    & $py .\run_live.py
    $code = $LASTEXITCODE
    $new = @(Get-ChildItem .\evidence -Directory -ErrorAction SilentlyContinue |
        Where-Object { $_.FullName -notin $before -and (Test-Path (Join-Path $_.FullName "R18_LIVE_REPORT.json")) })
    if ($new.Count -eq 1) {
        $commit | Set-Content (Join-Path $new[0].FullName "COMMIT.txt") -Encoding ASCII
        "CLEAN_TRACKED" | Set-Content (Join-Path $new[0].FullName "TRACKED_STATUS.txt") -Encoding UTF8
        & $py --version | Set-Content (Join-Path $new[0].FullName "PYTHON.txt") -Encoding ASCII
        Start-Process explorer.exe -ArgumentList ('"' + $new[0].FullName + '"')
    } else {
        Write-Host "Fresh report not uniquely identified. Review evidence directory."
        Start-Process explorer.exe -ArgumentList ('"' + (Join-Path (Get-Location).Path "evidence") + '"')
    }
    Write-Host "R18 LIVE EXIT CODE: $code"
}
```
Не считать 5/5 до факта; report status, tests, cleanup, source hashes сохраняются скриптом. Новый PowerShell блок составлен по существующему runner, в этой сессии Windows не выполнялся. При сбое честно показать ранний верифицированный отчёт, обозначить повтор FAIL/NOT_RUN. Не менять модель/секреты/права ради PASS. Повтор полной 76-test regression нужен после изменения product code или по запросу преподавателя; команда `powershell -NoProfile -ExecutionPolicy Bypass -File .\run_r21_regression.ps1`. При документарных изменениях достаточно прежнего отчёта и Git diff.

## Отдельная демонстрация интерфейса (по желанию)
[Исторический R14 runbook](DEMO_RUNBOOK.md) для локального сайта и Studio; frozen offline preview и R18/R19 live harness — разные контуры. Не выдавать preview за работающий live GraphRAG. Проверить презентацию/видео в их фактических версиях и не менять исходные R14 хеши.

## После
Сохранить версию, фактический отчет, режим и ограничения; остановить только собственные процессы/контейнеры при необходимости, без удаления volume. Решение владельца на передачу и решение преподавателя — отдельно.

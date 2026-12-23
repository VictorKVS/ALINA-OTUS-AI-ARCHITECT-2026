# ALINA R18 — живой GraphRAG MVP

[Главная](../../README.md) · [Рецензия и план R18](../../reviews/EXP-18/CHANGE_PLAN.md) · [Снимок M1](../../sources/demo/docs/defense/M1_BASELINE_20261213-164109-021531/source_snapshot)

**Актуальное состояние на 23.12.2026:** R18 live 5/5 на Windows ([результат](../../reviews/EXP-18/R18_02_LIVE_ACCEPTANCE.md)), R19 ограниченные JSON/SSE/progress испытания ([сравнение](../../reviews/EXP-19/BENCHMARK_ANALYSIS.md)), R20 сравнение промптов ([результат](../../reviews/EXP-20/PROMPT_RESULT.md)), единая контролируемая регрессия R21 76/76 ([доказательства](../../reviews/EXP-21/REGRESSION_RESULT.md)). Не production, не независимый clean-machine/air-gap test. Studio V04 и исторический M1 — отдельные демонстрации. Указания ниже относятся к историческому R18, не подменяют более поздние результаты.

## 1. Что запускается

- Control Plane (на хосте): loopback HTTP, серверное назначение ролей A/B, ACL, LangGraph StateGraph, проверка доказательств, черновик/отказ.
- Data Plane: отдельные PostgreSQL (25432), Neo4j (27687), Qdrant (26333) в Compose; локальный Ollama на 11434, модели bge-m3 и qwen3:8b. Compose использует отдельную bridge-сеть проекта и привязку TCP-портов к 127.0.0.1. В R18.1b внутренний режим сети отключён ради совместимости с публикацией портов Docker 29; нужен отдельный egress-control для доказательства air-gap.
- Источники синтетические: публичная классификация проекта и отдельный закрытый код. Только публичный seed помещается в векторный индекс; код доступен как отдельное структурированное графовое доказательство. Это контролируемый тест графового обхода, не сравнительный benchmark качества полноценного dense RAG. Новая тестовая идентичность/namespace каждый запуск; исторические данные не трогаем.
- Локальная LLM извлекает намерение из вопроса, в модель не отправляется сформированный список доказательств; CMP13 детерминированно проверяет и отображает только доказанный факт. В исходном R18 отсутствует streaming; R19 добавил два защищенных SSE маршрута. Нет обученных знаний и OCR/LLM extraction в этом harness. Исторический документный сценарий M1 описан отдельно.

## 2. Предварительные требования

Windows 11 + Docker Desktop / Compose, Python 3.12 x64, локальный Ollama с уже установленными моделями. Python на Linux 3.12 проверен в исходном R18; Windows впоследствии проверен владельцем, включая R21 Python 3.10.11. Инструкции ниже сохраняют исходный вариант 3.12, существующую .venv-r19 не нужно пересоздавать для регрессии. Не запускать против рабочих БД или на хосте с занятыми указанными портами.

PowerShell из корня репозитория:

```powershell
Set-Location .\mvp\graphrag
py -3.12 --version
docker version
docker compose version
ollama list
```

Если моделей нет, подготовить их отдельным согласованным сетевым шагом (`ollama pull bge-m3`, `ollama pull qwen3:8b`). При использовании существующих моделей повторная загрузка не нужна.

## 3. Подготовка окружения (первый запуск требует сети или заранее подготовленного пакета)

```powershell
py -3.12 -m venv .venv
.\.venv\Scripts\python.exe -m pip install -r requirements.txt
.\.venv\Scripts\python.exe -m pip check
.\.venv\Scripts\python.exe -m pip freeze | Set-Content -Encoding utf8 .\requirements-windows-local.txt
.\.venv\Scripts\python.exe setup_env.py
docker compose config --quiet
docker compose pull
docker compose up -d --wait
docker compose ps
```

Для Linux 3.12 можно использовать `requirements-linux-py312.lock.txt` (получен фактической установкой). Windows разрешает платформенные зависимости по requirements.txt; сохранить freeze, затем wheelhouse и хеши. Не путать pin прямых пакетов с полным строгим cross-platform lock. Образы закреплены digest из registry manifest, загрузка/запуск ещё не проверены; `.env` создаётся случайно локально и никогда не публикуется. Не выводить `docker compose config` без --quiet (может раскрыть секреты).

Для автономного контура заранее загрузить Python wheels для конкретной ОС/версии (`pip download`), OCI образы (`docker save/load`) и модельный cache. Во время испытания отключить сетевой egress на уровне контролируемого стенда. Уже подготовленные сервисы и модели не требуют сетевого API. Нужен отдельный замер/протокол air-gap.

## 4. Испытания и протокол

```powershell
.\.venv\Scripts\python.exe -m unittest discover -s tests -v
.\.venv\Scripts\python.exe run_live.py
```

Ожидаемые критерии (**это не фактический результат живого запуска**):

| ID | Проверка |
|---|---|
| R18-PRE-01 | PostgreSQL ACL A видит seed и restricted, B только seed |
| R18-GR-01 | A vector-only — отказ, A GraphRAG — новая связь и правильный цитируемый факт (graph_expansion > 0) |
| R18-GR-02 | B не получает закрытый граф, контекст или ответ; отказ |
| R18-GR-03 | После отзыва A не получает закрытый факт |
| R18-ACL-04 | Нет токена и подмена роли/identity — отказ |
| Cleanup | rollback SQL, удалены только собственные graph nodes и collection |

Результат всегда записывается в `evidence/<UTC-run>/R18_LIVE_REPORT.json` + SHA-256. Никаких PASS до фактического выполнения. При ошибке прислать отчёт и состояние compose; не присылать .env. Отчёт содержит искусственный canary, не реальные сведения.

```powershell
docker compose stop
```

Команда сохраняет локальные тома. Не выполнять down -v над чужим проектом; не удалять существующие модели.

## 5. Происхождение и ограничения

[Детализация адаптера](../../reviews/EXP-18/R18_01_IMPLEMENTATION.md) · [локальные результаты](../../reviews/EXP-18/R18_01_TEST_REPORT.txt). Старый runner и source_snapshot неизменны. Исторический HTTP-адаптер имел отсутствующие импорты; новый вариант требует явного защищённого executor. Телеметрия не экспортируется наружу. Разграничение конкурентного отзыва, node-level inference, кеш, полноценное LLM extraction и нагрузки остаются вне этого синтетического теста.

## Быстрый запуск одной командой (R18.1a)

После установки Python 3.12, запуска Docker Desktop и локального Ollama:

```powershell
.\DEPLOY.ps1
```

Скрипт проверяет локальные модели и версии зависимостей, запускает unit-тесты и отдельный проект Compose alina-r18, затем реальный run_live.py. Успех только при exit code 0. Повторный запуск сохраняет .env и существующие тома. Если моделей нет, только по явному разрешению: ` .\DEPLOY.ps1 -PrepareModels`. Для уже подготовленного окружения: ` .\DEPLOY.ps1 -NoDownloads` (запрет pip/Compose pulls, не доказательство air-gap). Docker Desktop, Ollama и Python остаются prerequisites. Ошибки не скрываются; cleanup рабочих томов не выполняется. Полный автономный архив для облачной доставки ещё не собран, сначала требуется успешный live test.

На 22.12.2026 пользователь передал вывод Windows: pip check без ошибок, 13/13 unit/HTTP PASS. Это сообщение владельца, не независимый хешированный протокол. PowerShell entry point добавлен после этого; его выполнение на Windows пока NOT_RUN.

## R18.1b — исправление подключения Docker 29

По консольному выводу пользователя от 22.12.2026 контейнеры были Running, но PORTS содержал только 5432/tcp, 7687/tcp, 6333/tcp; run_live.py завершился ConnectionTimeout. Проблема соответствует описанию [Moby #53256](https://github.com/moby/moby/discussions/53256). Для Windows host-side runner выбран обычный bridge + строго loopback port mappings согласно [Docker Desktop networking](https://docs.docker.com/desktop/features/networking/). Исходящие соединения контейнеров не блокируются этой сетью автоматически, поэтому air-gap не подтверждён.

При переходе со старой сети остановить только проект alina-r18 командой `docker compose --project-name alina-r18 down` (без -v), затем получить новую ревизию и выполнить DEPLOY.ps1. Именованные тома и .env сохраняются. Перед живым тестом DEPLOY проверяет фактические host mappings и TCP. Если ошибка, сообщается имя сервиса, без вывода секретов. Повторный запуск ожидается.

## Фактическое испытание R18.2 (22.12.2026)

Выполнено на Windows владельца: 5/5 PASS, graph_expansion=1 для A, B и отзыв A — отказ. [Отчёт, ограничения и SHA-256](../../reviews/EXP-18/R18_02_LIVE_ACCEPTANCE.md). Исторические указания NOT_RUN выше относятся к прежним ревизиям. Независимый clean machine и offline kit ещё не проверены.

## Актуальная сдача R18–R21
[Схема фактического MVP и контракт](../../reviews/EXP-21/MVP_ARCHITECTURE_AUDIT.md) · [Инструкция для защиты на имеющейся .venv-r19](../../stages/14-defense/DEMO_CURRENT_MVP.md). Исторические указания выше сохранены. Новые испытания только при конкретной необходимости; не подменять доказанные результаты полным production qualification.

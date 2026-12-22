# 10 — Испытания и доказательная квалификация ALINA

**R10 — отчёт о проверенном объёме. Не сертификат готовности к Production.** 2026-12-16T17:06:42.743174+03:00.

[Главная](../../README.md) · [Инструкция преподавателю](../09-mvp/QUICKSTART.md) · [Требования](../03-requirements/ACCEPTANCE_CASES.csv) · [Безопасность](../08-security/README.md) · [Дневники архитектора](../../ARCHITECT_DIARY.md) и [разработчика](../../DEVELOPMENT_DIARY.md).

## 1. Результаты по отдельным контурам

| Набор | Статус в отчёте | PASS/total | Согласованность списка | Доказательство |
|---|---|---:|---|---|
| M1_HISTORICAL | PASS | 14/14 | CASE_COUNTS_MATCH | [Отчёт](../../sources/demo/docs/defense/M1_BASELINE_20261213-164109-021531/evidence/m1_final_report.json) |
| CMP04_HISTORICAL | PASS | 15/15 | CASE_COUNTS_MATCH | [Отчёт](../../sources/demo/docs/defense/M1_BASELINE_20261213-164109-021531/evidence/cmp04_m1_report.json) |
| CMP13_HISTORICAL | PASS | 65/65 | SUMMARY_ONLY_OR_PARTIAL_LIST | [Отчёт](../../sources/demo/docs/defense/M1_BASELINE_20261213-164109-021531/evidence/cmp13_http_retest_report.json) |
| STUDIO_HISTORICAL | PASS | 25/25 | CASE_COUNTS_MATCH | [Отчёт](../../sources/demo/releases/ALINA_STUDIO_V04_20261213-214327-395211/evidence/studio_v04_acceptance_report.json) |
| STUDIO_R09 | PASS | 26/26 | CASE_COUNTS_MATCH | [Отчёт](../09-mvp/STUDIO_OFFLINE_REPORT.json) |
| DATA_REFERENCE_R07 | NOT_STATED | 15/15 | SUMMARY_ONLY_OR_PARTIAL_LIST | [Отчёт](../07-knowledge/reference/REFERENCE_CHECK_REPORT.json) |
| SECURITY_REFERENCE_R08 | NOT_STATED | 13/13 | SUMMARY_ONLY_OR_PARTIAL_LIST | [Отчёт](../08-security/reference/SECURITY_REFERENCE_REPORT.json) |
| HTTP R10 | PASS | 38/38 | Фактический loopback smoke | [Отчёт](HTTP_SMOKE_REPORT.json) |

Не складывать эти числа: наборы частично пересекаются, имеют разные инсталляции, версии и оракулы. В частности, M1 и CMP04 — исторические протоколы; R09 и повтор Studio при старте R10 — детерминированные функции frozen source, а HTTP R10 — smoke адаптера. R07/R08 — собственные учебные reference implementations, не runtime ALINA. Браузер, модель, OCR, графовая/векторная БД и полный M1 здесь не повторялись.

[Реестр evidence с SHA256](EVIDENCE_REGISTER.csv) · [Индивидуальные записи испытаний, где они присутствуют](CASE_RESULTS.csv) · [Проверка идентичности](EVIDENCE_IDENTITY.json). Не выдаём архивные отчёты с одинаковым именем за одинаковые версии: используем именно зарегистрированный freeze. Копии отчётов на сайте не считаются дополнительным независимым прогоном.

- Сопоставление хеша M1 runner с отчётом: True; prior CMP04: True.
- Сопоставление source Studio с архивным acceptance: True.
- Совпадение baseline M1 по R09: True. Любое несовпадение требует расследования; даже совпадение не доказывает текущую работоспособность.
- Действия и результаты M1: [ART-0003](../../sources/demo/docs/defense/M1_BASELINE_20261213-164109-021531/M1_TRACEABILITY.md), [ART-0013](../../sources/demo/docs/defense/M1_BASELINE_20261213-164109-021531/evidence/m1_final_report.json); исторический исходный runner [ART-0017](../../sources/demo/docs/defense/M1_BASELINE_20261213-164109-021531/source_snapshot/ALINA_M1_FINAL_RETEST_2.py). Не смешивать с более ранними одноимёнными неуспешными протоколами.

## 2. Повторяемый HTTP smoke

Режимы site и studio запущены только через R09 launcher в отдельных временных каталогах, на случайно выбранных loopback портах, без браузера. Проверяются точные байты зарегистрированных статических файлов сайта, отказ по неизвестному пути/чужому Host, Studio HTML и CSP, отсутствие local model в preview, запрет действий analysis/model-check и пробных POST к training/validation, минимальные trace guards. Реальные действия каждого сценария фиксирует [отчёт](HTTP_SMOKE_REPORT.json).

Диагностические HTTP roundtrip_ms не являются benchmark или SLA; не было реального inference. Пробные POST к неразрешённым путям подтверждают ограничение launcher, но не полный список методов и не защищённость ALINA. Оригинальный main, внешние дневники и .env не используются; не доказана OS-level sandbox/air-gap. Завершаются только созданные дочерние процессы. Родительская ревизия неизменна.

## 3. Приёмка требований

[Матрица квалификации](QUALIFICATION_MATRIX.csv): 34 SR/TC, для каждого позитивный и негативный оракул R03 и исторический контекст, если есть. Все новые TC остаются NOT_RUN_AS_FULL_SR_ACCEPTANCE, пока полный критерий не выполнен на согласованном контуре. [Негативные проверки ИБ](SECURITY_QUALIFICATION_GAPS.csv): 17 planned SEC-TC, отдельная связь с TC/SR. [Реестр незакрытых условий](QUALIFICATION_GAPS.csv).

## 4. Следующий безопасный повтор M1

[Gate](M1_RETEST_GATE.json) · [Инструкция восстановления стенда](M1_RETEST_RUNBOOK.md). R09 preflight зафиксировал Python 3.10.11; отсутствующие package specs: neo4j, qdrant_client. Не доказано, что другие Python окружения отсутствуют. Не запускать исходный retest против неизвестных БД, не переносить секреты. Сначала идентификация стенда и разрешение оператора.

## 5. Оценка качества и производительности

[Программа экспериментов](BENCHMARK_PROTOCOL.md) · [План RAG evaluation](../07-knowledge/KNOWLEDGE_EVALUATION.md) · [KPI бизнеса](../02-business/KPI_AND_EXPERIMENT.md). Историческое время одного публичного сценария не равно p95/нагрузочному тесту. Финансовая оценка этапа 12 обязана применять сценарные допущения, пока нет измерений.

## R18.2 — отдельный живой тест GraphRAG (22.12.2026)

5/5 PASS по [R18.2](../../reviews/EXP-18/R18_02_LIVE_ACCEPTANCE.md), SHA-256 проверен. Не суммировать с M1, CMP04, Studio и 13 unit/HTTP. A graph expansion=1; B и после отзыва A не получают закрытое доказательство; cleanup подтверждён. Qualification NOT_PERFORMED.

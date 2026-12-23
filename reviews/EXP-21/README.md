# EXP-21 — комплексный аудит архитектуры и MVP ALINA

Дата: 23.12.2026. Базовая линия [EXP-20.03, commit 2e4ee11](https://github.com/VictorKVS/ALINA-OTUS-AI-ARCHITECT-2026/commit/2e4ee11f460c94105d76099ad9f76e49dcea8088). Статус: **AUDIT_IN_PROGRESS / CONTROLLED_REGRESSION_PASS / NOT_QUALIFIED**. Ветка продолжает R18–R20, основная ветка не изменяется.

## Цель
Сопоставить заявленные бизнес/системные требования, архитектуру (FULL и MVP), алгоритмы и API, реализованные модули, тесты, доказательства и материалы защиты. Не превращать ограниченный локальный MVP в новый промышленный проект. Экономику не расширяем; реальные заказы, стоимость и рентабельность относятся к будущему бизнес-пилоту.

## Этапы
| ID | Проверка | Критерий/выход |
|---|---|---|
| A21-01 | Полная контролируемая регрессия на одном коммите | 76/76 без пропусков, уникальные ID, tracked working tree, SHA256; не live qualification |
| A21-02 | Архитектурный аудит и трассировка | Требования и ADR ↔ компоненты/схемы ↔ алгоритмы/API ↔ реализация и evidence. Каждое несоответствие — defect или обоснованное DESIGN_ONLY |
| A21-03 | Аудит ИБ | Угрозы, ACL, resolver/grounding, trust boundary, post-check, ревокация и журналы; явно разделить controlled/live/production |
| A21-04 | Воспроизводимость локального MVP | Runbook, зависимости, Compose и модельные manifest, полный повторяемый пользовательский сценарий; только при необходимости повторить live |
| A21-05 | Курс OTUS и защита | Сверить действительные материалы курса и teacher findings с демонстрацией; отсутствующий источник не считать подтверждённым |
| A21-06 | Финальная сборка | Связать актуальные файлы и версию, defect register, RTM, manifest и краткий доклад; независимая оценка и решение владельца отдельно |

[Матрица аудита](AUDIT_MATRIX.csv) — исходный план, не полный выполненный аудит. Исторические копии не переписываем.

## A21-01 — контролируемая регрессия
Пререгистрировано 76 test methods: R18 core 13, R19 HTTP 9, progress 10, stream/gate 15, R20 judge 10, prompt 12, новые EXP-21 adversarial 7. Все на одной версии кода, не суммируем результаты прошлых разновременных прогонов. Новые проверки проходят через реальные loopback HTTP-обработчики, R18 LangGraph и R19 gate/stream, с синтетическим Fake data plane и контролируемым model adapter. Проверяем три маршрута (legacy JSON, post-check SSE, progress + post-check SSE):
- одинаковый вопрос от authorized/denied principal; согласованный статус и отсутствие canary;
- suffix injection даже при разрешенной роли, неверное намерение, лишние поля LLM, malformed model output с имитацией SSE;
- неожиданная выборка за границей ACL — отказ перед model adapter;
- контролируемый executor failure — без эха чувствительных синтетических маркеров в ответе, stdout/stderr и root logging capture.

Zero Ollama calls, без Docker или БД; fake model calls — лишь контролируемые заглушки. Это не proof устойчивости всех prompt injection, независимости полного trace, конкурентной внешней ревокации, сетевого side channel или отсутствия утечек во всех production logs. ST03/ST14 остаются частичными даже при PASS; ST13 — полная controlled R18 regression на финальном baseline, не новая live regression. Открытые R19 gaps и R20 JG06/human agreement сохраняются.

[Код runner](../../mvp/graphrag/src/r21_regression.py), [новые тесты](../../mvp/graphrag/tests/test_r21_adversarial.py), [Windows runner](../../mvp/graphrag/run_r21_regression.ps1). Runner фиксирует список тестов, статусы и классы ошибок без сырых исключений и результатов модели; несовпадение числа/модулей, ошибки загрузки, пропуски и дубликаты — FAIL_OR_REVIEW. Все 76 должны пройти; на failure сохранить результат и локально воспроизвести конкретный test ID. Не скачиваем зависимости автоматически.
Помощником выполнены Python syntax check и self-test агрегации тестовых результатов на Python 3.12.16; [протокол](evidence/RUNNER_PRECHECK.txt). Полная suite здесь не запускалась: нет LangGraph. На момент подготовки Windows runner ещё не тестировался. Фактический последующий результат владельца: [76/76 PASS на Windows](REGRESSION_RESULT.md).
Из mvp/graphrag:

```powershell
powershell -NoProfile -ExecutionPolicy Bypass -File .\run_r21_regression.ps1
```

Сохраняются REGRESSION_REPORT.json, COMMIT.txt, TRACKED_STATUS.txt, PYTHON.txt, SHA256.txt; каталог автоматически открывается. Ожидается CLEAN_TRACKED. Если рабочая копия изменена, хеш коммита сам по себе не подтверждает точную версию. Не очищать рабочую копию автоматически.

## Открытые позиции
TR-04A partial bounded streaming, TR-04B partial deterministic + judge calibration. JG06 независимая человеческая проверка ([лист](../EXP-20/HUMAN_REVIEW.md)) не пройдена; не подменять внутренней или модельной оценкой. Экономика TR-03 остается сценарной, без реального коммерческого пилота. R19 race check/write, sequential HTTPServer, loopback TLS, браузер, load/SLA — границы MVP, не скрывать. README/mvp/graphrag README и старые тестовые документы содержат в том числе исторические статусы; при A21-02 сверить и явно отделить снимок от актуального состояния. 


## Решение владельца — сдача MVP прежде расширения
[Карта приоритетов сдачи](MVP_DELIVERY_FOCUS.md), [перспективный Agent Lab](../../stages/11-production/AGENT_LAB_CONCEPT.md). EXP-22–25 после сдачи; новые функции и экономика сейчас не расширяются. A21-01 PASS_CONTROLLED; архитектурная сверка продолжается. TR-04A/B P2 после защиты, не объявлять закрытыми.

## EXP-21.03 — сверка архитектуры с реальным MVP
[Актуальные схемы и контракты](MVP_ARCHITECTURE_AUDIT.md) · [34 SR](MVP_REQUIREMENT_EVIDENCE.csv) · [17 threats](MVP_SECURITY_EVIDENCE.csv) · [Сценарий демонстрации](../../stages/14-defense/DEMO_CURRENT_MVP.md). Static scope reconciled, full qualification remains open. Git compare подтверждает отсутствие изменений исполняемых файлов после 76/76. 31 тема сопоставлена ранее, первичные материалы 30 занятий не подтверждены. Следующий шаг — подготовленность стенда и сверка пакета защиты, без расширения MVP.

## EXP-21.04 — единый вход преподавателю
[Пакет исправлений](../../stages/14-defense/TEACHER_PACKET.md) · [Текст доклада](../../stages/14-defense/DEFENSE_CURRENT_TALK.md). По уточнённой цитате владельца рекомендации streaming/judge — развитие; основные задачи навигация/Compose и экономика, а R18 graph expansion реализован в узком сценарии. Код, экономика и историческая презентация/видео не изменены. Подготовлено для повторного review, решение преподавателя, репетиция и визуальный review открыты.

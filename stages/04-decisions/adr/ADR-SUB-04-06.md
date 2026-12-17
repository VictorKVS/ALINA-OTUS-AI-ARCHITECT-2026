# ADR-SUB-04-06 — Ограниченный агентный workflow

**Статус: PROPOSED / REVIEW_REQUIRED.** Дата: 2026-12-16T16:06:57.416571+03:00. Целевые этапы: M2/M3.

[К реестру решений](../README.md) · [Техническое задание](../TECHNICAL_SPECIFICATION.md) · [R03 RTM](../../03-requirements/REQUIREMENTS_TRACEABILITY.csv) · [Дневник архитектора](../../../ARCHITECT_DIARY.md).

## Контекст и требования

SR-FR-08, SR-FR-10, SR-FR-11, SR-FR-12, SR-FR-15, SR-FR-16, SR-NFR-03, SR-NFR-05, SR-NFR-07, SR-NFR-08.

## Альтернативы

Простой детерминированный pipeline; LangGraph; автономный агент без жёстких переходов.

## Предпочтительный вариант для дальнейшей проверки

Сохранить управляемую цепочку LangGraph как историческую реализацию с явными состояниями/лимитами. M3 добавить checkpoint, версионные prompt/RAG профили, registry и scoped agent API.

## Обоснование и компромиссы

Для задач с определённым процессом детерминированность предпочтительна; stateful workflow нужен при условных шагах, отказе и review.

## Риски и ограничения

Циклы, повторные действия, скрытая смена конфигурации, tool injection; checkpoint не равен авторизации.

## Как принять или отклонить

Проверка таймаута, cancel, лимита шагов, возобновления и idempotency; запрет инструмента, повторная авторизация и версии при replay.

Связанные приёмочные случаи: TC-FR-08, TC-FR-10, TC-FR-11, TC-FR-12, TC-FR-15, TC-FR-16, TC-NFR-03, TC-NFR-05, TC-NFR-07, TC-NFR-08 — план R03, не результаты новых тестов.
До выполнения экспериментов и согласования владельцем решение остаётся предложением. При несоответствии — ADR с новой редакцией и повторные испытания.

## Экономические последствия

Оркестрация, state storage, LLM-вызовы, тестирование переходов. Ставки, количество и длительность определить в модели M2–M5; здесь не расчёт стоимости.

## Источники и пределы применимости

Исторические артефакты: [ART-0037](../../../sources/demo/docs/defense/M1_BASELINE_20261213-164109-021531/source_snapshot/docs/architecture/ALINA_PROGRAM_BLOCKS_AND_BUILD_PLAN_v0.1.md) · [ART-0039](../../../sources/demo/docs/defense/M1_BASELINE_20261213-164109-021531/source_snapshot/docs/architecture/FATHER_ALINA_L3_SEQUENCE_DFD_ER_DEPLOYMENT_v0.1.md) · [ART-0008](../../../sources/demo/docs/defense/M1_BASELINE_20261213-164109-021531/evidence/ADR-DEMO-M1-BRIDGE.md) · [ART-0091](../../../sources/audit/ARCHITECTURE_IMPLEMENTATION_REVIEW.md). Реестр исследовательских источников: [RES-10 / RES-14](../../01-research/SOURCE_REGISTER.csv). Включение источника не означает проверенной совместимости конкретного релиза. Исторический M1 не квалифицирует весь выбор.

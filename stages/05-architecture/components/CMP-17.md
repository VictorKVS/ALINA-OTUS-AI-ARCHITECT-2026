# CMP-17 — Observability / Audit

[Альбом](../ARCHITECTURE_ALBUM.md) · [Компоненты](../COMPONENT_NAVIGATION.md) · [ТЗ](../../04-decisions/TECHNICAL_SPECIFICATION.md) · [RTM](../ARCHITECTURE_TRACE.csv) · [Главная](../../../README.md).

| Поле | Значение |
|---|---|
| Группа | Audit & provenance |
| Исторический scope проектирования | MVP |
| Исторический статус M1 по R03 | PARTIAL |
| Цель квалификации требования | M4 |
| Логическое размещение-кандидат | Restricted audit |
| Требование / ТЗ | SR-FR-17 / TZ-CAND-FR-17 |
| Приёмочный кейс | TC-FR-17 (NOT_RUN) |

## Назначение, интерфейс и граница ИБ

Историческая проектная строка: **Events+Trace → AuditReceipt/Metrics**.

Граница: minimization, no sensitive prompts in logs.

Требование R03: Коррелировать действия запроса, политики, retrieval, генерации и оценки с обезличенным аудитом.

Отрицательный оракул: Пропуск обязательного события обнаруживается; секреты и закрытый текст не попадают в логи.

## Представления и решения

[VIEW-02](../views/VIEW-02.md) · [VIEW-03](../views/VIEW-03.md) · [VIEW-04](../views/VIEW-04.md) · [VIEW-05](../views/VIEW-05.md) · [VIEW-06](../views/VIEW-06.md) · [VIEW-07](../views/VIEW-07.md) · [VIEW-08](../views/VIEW-08.md) · [VIEW-09](../views/VIEW-09.md) · [VIEW-11](../views/VIEW-11.md) · [VIEW-12](../views/VIEW-12.md).

ADR прямого FR: [ADR-SUB-04-07](../../04-decisions/adr/ADR-SUB-04-07.md) · [ADR-SUB-04-09](../../04-decisions/adr/ADR-SUB-04-09.md) · [ADR-SUB-04-10](../../04-decisions/adr/ADR-SUB-04-10.md) · [ADR-SUB-04-11](../../04-decisions/adr/ADR-SUB-04-11.md).

## Привязка к исходным артефактам

[ART-0018](../../../sources/demo/docs/defense/M1_BASELINE_20261213-164109-021531/source_snapshot/cmp17_live_test.py) · [ART-0034](../../../sources/demo/docs/defense/M1_BASELINE_20261213-164109-021531/source_snapshot/demo_telemetry.py)

Историческое свидетельство/пробел: Исторический ограниченный CMP17 15/15; не квалификация M1. Ссылки на код — кандидаты трассировки для следующей ревизии, а не доказательство семантики каждого API или квалификации. Исходная таблица: [ART-0091](../../../sources/audit/ARCHITECTURE_IMPLEMENTATION_REVIEW.md). Точный алгоритм, схемы обмена и методы кода сверяются на этапе 06.


## Детализация R06

[Алгоритм, порт, оракул и статический code trace](../../06-algorithms/components/CMP-17_LLD.md).

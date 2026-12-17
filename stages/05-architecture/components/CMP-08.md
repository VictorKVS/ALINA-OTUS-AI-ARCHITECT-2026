# CMP-08 — Retrieval Planner

[Альбом](../ARCHITECTURE_ALBUM.md) · [Компоненты](../COMPONENT_NAVIGATION.md) · [ТЗ](../../04-decisions/TECHNICAL_SPECIFICATION.md) · [RTM](../ARCHITECTURE_TRACE.csv) · [Главная](../../../README.md).

| Поле | Значение |
|---|---|
| Группа | Retrieval & agent |
| Исторический scope проектирования | MVP |
| Исторический статус M1 по R03 | PARTIAL |
| Цель квалификации требования | M2 |
| Логическое размещение-кандидат | Control/planner |
| Требование / ТЗ | SR-FR-08 / TZ-CAND-FR-08 |
| Приёмочный кейс | TC-FR-08 (NOT_RUN) |

## Назначение, интерфейс и граница ИБ

Историческая проектная строка: **Query+principal+KBVersion → RetrievalPlan**.

Граница: policy checked before and after retrieval, budgets.

Требование R03: Выбирать ограниченную стратегию поиска в соответствии с запросом и бюджетом.

Отрицательный оракул: Превышение лимита либо отсутствие подходящей стратегии приводит к контролируемому завершению.

## Представления и решения

[VIEW-02](../views/VIEW-02.md) · [VIEW-03](../views/VIEW-03.md) · [VIEW-04](../views/VIEW-04.md) · [VIEW-06](../views/VIEW-06.md) · [VIEW-11](../views/VIEW-11.md) · [VIEW-12](../views/VIEW-12.md).

ADR прямого FR: [ADR-SUB-04-01](../../04-decisions/adr/ADR-SUB-04-01.md) · [ADR-SUB-04-04](../../04-decisions/adr/ADR-SUB-04-04.md) · [ADR-SUB-04-06](../../04-decisions/adr/ADR-SUB-04-06.md).

## Привязка к исходным артефактам

[ART-0026](../../../sources/demo/docs/defense/M1_BASELINE_20261213-164109-021531/source_snapshot/demo_intent_resolver.py) · [ART-0023](../../../sources/demo/docs/defense/M1_BASELINE_20261213-164109-021531/source_snapshot/demo_graphrag.py) · [ART-0035](../../../sources/demo/docs/defense/M1_BASELINE_20261213-164109-021531/source_snapshot/demo_workflow.py)

Историческое свидетельство/пробел: M1-10–13; CMP13 workflow. Ссылки на код — кандидаты трассировки для следующей ревизии, а не доказательство семантики каждого API или квалификации. Исходная таблица: [ART-0091](../../../sources/audit/ARCHITECTURE_IMPLEMENTATION_REVIEW.md). Точный алгоритм, схемы обмена и методы кода сверяются на этапе 06.


## Детализация R06

[Алгоритм, порт, оракул и статический code trace](../../06-algorithms/components/CMP-08_LLD.md).

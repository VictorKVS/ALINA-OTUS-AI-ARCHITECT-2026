# CMP-13 — Quality/Evidence Validator

[Альбом](../ARCHITECTURE_ALBUM.md) · [Компоненты](../COMPONENT_NAVIGATION.md) · [ТЗ](../../04-decisions/TECHNICAL_SPECIFICATION.md) · [RTM](../ARCHITECTURE_TRACE.csv) · [Главная](../../../README.md).

| Поле | Значение |
|---|---|
| Группа | Design, review & release |
| Исторический scope проектирования | MVP |
| Исторический статус M1 по R03 | M1_TESTED_SUBSET |
| Цель квалификации требования | M1 |
| Логическое размещение-кандидат | Control/review/output PEP |
| Требование / ТЗ | SR-FR-13 / TZ-CAND-FR-13 |
| Приёмочный кейс | TC-FR-13 (NOT_RUN) |

## Назначение, интерфейс и граница ИБ

Историческая проектная строка: **Draft+citations+policy → ReviewCandidate+Defects**.

Граница: source verification and refusal, no unsupported claims.

Требование R03: Проверять доказательность, версии и политику до выдачи; возвращать черновик или отказ.

Отрицательный оракул: Поддельная ссылка, конфликт прав или отсутствие достаточных доказательств приводит к отказу/эскалации.

## Представления и решения

[VIEW-01](../views/VIEW-01.md) · [VIEW-02](../views/VIEW-02.md) · [VIEW-03](../views/VIEW-03.md) · [VIEW-04](../views/VIEW-04.md) · [VIEW-05](../views/VIEW-05.md) · [VIEW-06](../views/VIEW-06.md) · [VIEW-07](../views/VIEW-07.md) · [VIEW-08](../views/VIEW-08.md) · [VIEW-09](../views/VIEW-09.md) · [VIEW-10](../views/VIEW-10.md) · [VIEW-11](../views/VIEW-11.md) · [VIEW-12](../views/VIEW-12.md).

ADR прямого FR: [ADR-SUB-04-05](../../04-decisions/adr/ADR-SUB-04-05.md) · [ADR-SUB-04-07](../../04-decisions/adr/ADR-SUB-04-07.md) · [ADR-SUB-04-08](../../04-decisions/adr/ADR-SUB-04-08.md) · [ADR-SUB-04-11](../../04-decisions/adr/ADR-SUB-04-11.md).

## Привязка к исходным артефактам

[ART-0024](../../../sources/demo/docs/defense/M1_BASELINE_20261213-164109-021531/source_snapshot/demo_grounded_answer.py) · [ART-0025](../../../sources/demo/docs/defense/M1_BASELINE_20261213-164109-021531/source_snapshot/demo_grounding.py) · [ART-0082](../../../sources/demo/docs/engineering/cmp13/ADR-DEMO-CMP13-001.md)

Историческое свидетельство/пробел: M1-05,10,12,13; исторический CMP13 65/65. Ссылки на код — кандидаты трассировки для следующей ревизии, а не доказательство семантики каждого API или квалификации. Исходная таблица: [ART-0091](../../../sources/audit/ARCHITECTURE_IMPLEMENTATION_REVIEW.md). Точный алгоритм, схемы обмена и методы кода сверяются на этапе 06.


## Детализация R06

[Алгоритм, порт, оракул и статический code trace](../../06-algorithms/components/CMP-13_LLD.md).

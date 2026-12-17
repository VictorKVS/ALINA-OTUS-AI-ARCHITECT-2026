# CMP-07 — Embedding / Indexer

[Альбом](../ARCHITECTURE_ALBUM.md) · [Компоненты](../COMPONENT_NAVIGATION.md) · [ТЗ](../../04-decisions/TECHNICAL_SPECIFICATION.md) · [RTM](../ARCHITECTURE_TRACE.csv) · [Главная](../../../README.md).

| Поле | Значение |
|---|---|
| Группа | Ingestion & knowledge |
| Исторический scope проектирования | MVP |
| Исторический статус M1 по R03 | M1_TESTED_SUBSET |
| Цель квалификации требования | M2 |
| Логическое размещение-кандидат | Data/vector projection |
| Требование / ТЗ | SR-FR-07 / TZ-CAND-FR-07 |
| Приёмочный кейс | TC-FR-07 (NOT_RUN) |

## Назначение, интерфейс и граница ИБ

Историческая проектная строка: **Authorized fragment snapshot → IndexManifest**.

Граница: original ACL lineage, revocation, batch isolation.

Требование R03: Строить производный поисковый индекс и связывать запись с разрешённым документом и версией.

Отрицательный оракул: После отзыва источник исключается из разрешённой выдачи; сбой индекса не открывает доступ.

## Представления и решения

[VIEW-02](../views/VIEW-02.md) · [VIEW-03](../views/VIEW-03.md) · [VIEW-04](../views/VIEW-04.md) · [VIEW-05](../views/VIEW-05.md) · [VIEW-07](../views/VIEW-07.md) · [VIEW-08](../views/VIEW-08.md) · [VIEW-09](../views/VIEW-09.md) · [VIEW-10](../views/VIEW-10.md) · [VIEW-11](../views/VIEW-11.md) · [VIEW-12](../views/VIEW-12.md).

ADR прямого FR: [ADR-SUB-04-03](../../04-decisions/adr/ADR-SUB-04-03.md) · [ADR-SUB-04-04](../../04-decisions/adr/ADR-SUB-04-04.md) · [ADR-SUB-04-05](../../04-decisions/adr/ADR-SUB-04-05.md) · [ADR-SUB-04-07](../../04-decisions/adr/ADR-SUB-04-07.md) · [ADR-SUB-04-10](../../04-decisions/adr/ADR-SUB-04-10.md).

## Привязка к исходным артефактам

[ART-0033](../../../sources/demo/docs/defense/M1_BASELINE_20261213-164109-021531/source_snapshot/demo_storage.py) · [ART-0023](../../../sources/demo/docs/defense/M1_BASELINE_20261213-164109-021531/source_snapshot/demo_graphrag.py)

Историческое свидетельство/пробел: M1-08. Ссылки на код — кандидаты трассировки для следующей ревизии, а не доказательство семантики каждого API или квалификации. Исходная таблица: [ART-0091](../../../sources/audit/ARCHITECTURE_IMPLEMENTATION_REVIEW.md). Точный алгоритм, схемы обмена и методы кода сверяются на этапе 06.


## Детализация R06

[Алгоритм, порт, оракул и статический code trace](../../06-algorithms/components/CMP-07_LLD.md).

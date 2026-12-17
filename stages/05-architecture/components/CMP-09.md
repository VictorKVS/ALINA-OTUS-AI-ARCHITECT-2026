# CMP-09 — Graph/Vector Retriever

[Альбом](../ARCHITECTURE_ALBUM.md) · [Компоненты](../COMPONENT_NAVIGATION.md) · [ТЗ](../../04-decisions/TECHNICAL_SPECIFICATION.md) · [RTM](../ARCHITECTURE_TRACE.csv) · [Главная](../../../README.md).

| Поле | Значение |
|---|---|
| Группа | Retrieval & agent |
| Исторический scope проектирования | MVP |
| Исторический статус M1 по R03 | M1_TESTED_SUBSET |
| Цель квалификации требования | M1 |
| Логическое размещение-кандидат | Data/retrieval PEP |
| Требование / ТЗ | SR-FR-09 / TZ-CAND-FR-09 |
| Приёмочный кейс | TC-FR-09 (NOT_RUN) |

## Назначение, интерфейс и граница ИБ

Историческая проектная строка: **Plan → EvidenceContext+GraphPathProof**.

Граница: forbid inaccessible neighbor/summary/cache.

Требование R03: Возвращать только разрешённые кандидаты, валидные версии и локаторы; сохранять связь с источником.

Отрицательный оракул: Недоступные узлы, ребра, фрагменты и метаданные не попадают в ответ, даже при совпадении запроса.

## Представления и решения

[VIEW-02](../views/VIEW-02.md) · [VIEW-03](../views/VIEW-03.md) · [VIEW-04](../views/VIEW-04.md) · [VIEW-05](../views/VIEW-05.md) · [VIEW-06](../views/VIEW-06.md) · [VIEW-08](../views/VIEW-08.md) · [VIEW-10](../views/VIEW-10.md) · [VIEW-11](../views/VIEW-11.md) · [VIEW-12](../views/VIEW-12.md).

ADR прямого FR: [ADR-SUB-04-04](../../04-decisions/adr/ADR-SUB-04-04.md) · [ADR-SUB-04-07](../../04-decisions/adr/ADR-SUB-04-07.md) · [ADR-SUB-04-11](../../04-decisions/adr/ADR-SUB-04-11.md).

## Привязка к исходным артефактам

[ART-0023](../../../sources/demo/docs/defense/M1_BASELINE_20261213-164109-021531/source_snapshot/demo_graphrag.py) · [ART-0041](../../../sources/demo/docs/defense/M1_BASELINE_20261213-164109-021531/source_snapshot/e2e_secure_retrieval.py)

Историческое свидетельство/пробел: M1-07,11–13. Ссылки на код — кандидаты трассировки для следующей ревизии, а не доказательство семантики каждого API или квалификации. Исходная таблица: [ART-0091](../../../sources/audit/ARCHITECTURE_IMPLEMENTATION_REVIEW.md). Точный алгоритм, схемы обмена и методы кода сверяются на этапе 06.


## Детализация R06

[Алгоритм, порт, оракул и статический code trace](../../06-algorithms/components/CMP-09_LLD.md).

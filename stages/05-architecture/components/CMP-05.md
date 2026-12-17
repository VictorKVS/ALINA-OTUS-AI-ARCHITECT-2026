# CMP-05 — Evidence Extractor

[Альбом](../ARCHITECTURE_ALBUM.md) · [Компоненты](../COMPONENT_NAVIGATION.md) · [ТЗ](../../04-decisions/TECHNICAL_SPECIFICATION.md) · [RTM](../ARCHITECTURE_TRACE.csv) · [Главная](../../../README.md).

| Поле | Значение |
|---|---|
| Группа | Ingestion & knowledge |
| Исторический scope проектирования | MVP |
| Исторический статус M1 по R03 | M1_TESTED_SUBSET |
| Цель квалификации требования | M1 |
| Логическое размещение-кандидат | Data/evidence + local model |
| Требование / ТЗ | SR-FR-05 / TZ-CAND-FR-05 |
| Приёмочный кейс | TC-FR-05 (NOT_RUN) |

## Назначение, интерфейс и граница ИБ

Историческая проектная строка: **ContentBlocks+DomainProfile → ClaimCandidate+EvidenceLink**.

Граница: untrusted evidence never VERIFIED automatically.

Требование R03: Формировать атом доказательства с источником, локатором и различением наблюдения и интерпретации.

Отрицательный оракул: Неподтверждённое утверждение не получает статус подтверждённого.

## Представления и решения

[VIEW-02](../views/VIEW-02.md) · [VIEW-03](../views/VIEW-03.md) · [VIEW-04](../views/VIEW-04.md) · [VIEW-05](../views/VIEW-05.md) · [VIEW-07](../views/VIEW-07.md) · [VIEW-09](../views/VIEW-09.md) · [VIEW-10](../views/VIEW-10.md) · [VIEW-11](../views/VIEW-11.md) · [VIEW-12](../views/VIEW-12.md).

ADR прямого FR: [ADR-SUB-04-02](../../04-decisions/adr/ADR-SUB-04-02.md) · [ADR-SUB-04-03](../../04-decisions/adr/ADR-SUB-04-03.md) · [ADR-SUB-04-05](../../04-decisions/adr/ADR-SUB-04-05.md) · [ADR-SUB-04-08](../../04-decisions/adr/ADR-SUB-04-08.md).

## Привязка к исходным артефактам

[ART-0025](../../../sources/demo/docs/defense/M1_BASELINE_20261213-164109-021531/source_snapshot/demo_grounding.py) · [ART-0027](../../../sources/demo/docs/defense/M1_BASELINE_20261213-164109-021531/source_snapshot/demo_knowledge.py)

Историческое свидетельство/пробел: M1-04,05; PARSE-15. Ссылки на код — кандидаты трассировки для следующей ревизии, а не доказательство семантики каждого API или квалификации. Исходная таблица: [ART-0091](../../../sources/audit/ARCHITECTURE_IMPLEMENTATION_REVIEW.md). Точный алгоритм, схемы обмена и методы кода сверяются на этапе 06.


## Детализация R06

[Алгоритм, порт, оракул и статический code trace](../../06-algorithms/components/CMP-05_LLD.md).

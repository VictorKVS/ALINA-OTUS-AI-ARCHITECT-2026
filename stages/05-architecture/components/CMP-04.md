# CMP-04 — Multimodal Parser

[Альбом](../ARCHITECTURE_ALBUM.md) · [Компоненты](../COMPONENT_NAVIGATION.md) · [ТЗ](../../04-decisions/TECHNICAL_SPECIFICATION.md) · [RTM](../ARCHITECTURE_TRACE.csv) · [Главная](../../../README.md).

| Поле | Значение |
|---|---|
| Группа | Ingestion & knowledge |
| Исторический scope проектирования | MVP |
| Исторический статус M1 по R03 | M1_TESTED_SUBSET |
| Цель квалификации требования | M2 |
| Логическое размещение-кандидат | Data/parser worker |
| Требование / ТЗ | SR-FR-04 / TZ-CAND-FR-04 |
| Приёмочный кейс | TC-FR-04 (NOT_RUN) |

## Назначение, интерфейс и граница ИБ

Историческая проектная строка: **SourcePassport → ContentBlock+Locator+Defects**.

Граница: sandbox parser, no document execution, coverage.

Требование R03: Извлекать текст PDF/TXT/MD и поддерживаемого скана с проверяемым локатором и версией.

Отрицательный оракул: Повреждённый или неподдерживаемый вход помещается в карантин/отклоняется, без фиктивного текста.

## Представления и решения

[VIEW-02](../views/VIEW-02.md) · [VIEW-03](../views/VIEW-03.md) · [VIEW-04](../views/VIEW-04.md) · [VIEW-05](../views/VIEW-05.md) · [VIEW-07](../views/VIEW-07.md) · [VIEW-09](../views/VIEW-09.md) · [VIEW-10](../views/VIEW-10.md) · [VIEW-11](../views/VIEW-11.md) · [VIEW-12](../views/VIEW-12.md).

ADR прямого FR: [ADR-SUB-04-02](../../04-decisions/adr/ADR-SUB-04-02.md) · [ADR-SUB-04-11](../../04-decisions/adr/ADR-SUB-04-11.md).

## Привязка к исходным артефактам

[ART-0020](../../../sources/demo/docs/defense/M1_BASELINE_20261213-164109-021531/source_snapshot/demo_cmp04_m1_en.py) · [ART-0021](../../../sources/demo/docs/defense/M1_BASELINE_20261213-164109-021531/source_snapshot/demo_cmp04_ocr_en/ocr.ps1) · [ART-0022](../../../sources/demo/docs/defense/M1_BASELINE_20261213-164109-021531/source_snapshot/demo_cmp04_ocr_en/ocr.py)

Историческое свидетельство/пробел: M1-02,03; PARSE-01–15 (ограниченный набор, en-US OCR). Ссылки на код — кандидаты трассировки для следующей ревизии, а не доказательство семантики каждого API или квалификации. Исходная таблица: [ART-0091](../../../sources/audit/ARCHITECTURE_IMPLEMENTATION_REVIEW.md). Точный алгоритм, схемы обмена и методы кода сверяются на этапе 06.


## Детализация R06

[Алгоритм, порт, оракул и статический code trace](../../06-algorithms/components/CMP-04_LLD.md).

# CMP-11 — Prompt Designer

[Альбом](../ARCHITECTURE_ALBUM.md) · [Компоненты](../COMPONENT_NAVIGATION.md) · [ТЗ](../../04-decisions/TECHNICAL_SPECIFICATION.md) · [RTM](../ARCHITECTURE_TRACE.csv) · [Главная](../../../README.md).

| Поле | Значение |
|---|---|
| Группа | Design, review & release |
| Исторический scope проектирования | MVP minimal |
| Исторический статус M1 по R03 | DESIGN_ONLY |
| Цель квалификации требования | M3 |
| Логическое размещение-кандидат | Control/design M3 |
| Требование / ТЗ | SR-FR-11 / TZ-CAND-FR-11 |
| Приёмочный кейс | TC-FR-11 (NOT_RUN) |

## Назначение, интерфейс и граница ИБ

Историческая проектная строка: **AgentRequirement+KBVersion → PromptCandidate**.

Граница: system-level rule authoring requires approval.

Требование R03: Хранить версионированный prompt с назначением, профилем, ограничениями и критериями оценки.

Отрицательный оракул: Неутверждённая или несовместимая версия не выпускается.

## Представления и решения

[VIEW-03](../views/VIEW-03.md) · [VIEW-04](../views/VIEW-04.md) · [VIEW-11](../views/VIEW-11.md) · [VIEW-12](../views/VIEW-12.md).

ADR прямого FR: [ADR-SUB-04-06](../../04-decisions/adr/ADR-SUB-04-06.md) · [ADR-SUB-04-08](../../04-decisions/adr/ADR-SUB-04-08.md).

## Привязка к исходным артефактам

Отдельная реализация в замороженном M1 не подтверждена.

Историческое свидетельство/пробел: Не подтверждено исполнением M1. Ссылки на код — кандидаты трассировки для следующей ревизии, а не доказательство семантики каждого API или квалификации. Исходная таблица: [ART-0091](../../../sources/audit/ARCHITECTURE_IMPLEMENTATION_REVIEW.md). Точный алгоритм, схемы обмена и методы кода сверяются на этапе 06.


## Детализация R06

[Алгоритм, порт, оракул и статический code trace](../../06-algorithms/components/CMP-11_LLD.md).

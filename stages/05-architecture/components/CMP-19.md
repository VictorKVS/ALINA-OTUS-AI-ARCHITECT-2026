# CMP-19 — Professional Profile Factory

[Альбом](../ARCHITECTURE_ALBUM.md) · [Компоненты](../COMPONENT_NAVIGATION.md) · [ТЗ](../../04-decisions/TECHNICAL_SPECIFICATION.md) · [RTM](../ARCHITECTURE_TRACE.csv) · [Главная](../../../README.md).

| Поле | Значение |
|---|---|
| Группа | FULL professional functions |
| Исторический scope проектирования | FULL |
| Исторический статус M1 по R03 | FULL_DESIGN |
| Цель квалификации требования | M5 |
| Логическое размещение-кандидат | FULL/profile registry |
| Требование / ТЗ | SR-FR-19 / TZ-CAND-FR-19 |
| Приёмочный кейс | TC-FR-19 (NOT_RUN) |

## Назначение, интерфейс и граница ИБ

Историческая проектная строка: **Role/competency/studies → DomainProfile/MethodPackage**.

Граница: reviewer mandate and licensing.

Требование R03: Формировать профиль роли с компетенциями, методами и пробелами по согласованному шаблону.

Отрицательный оракул: Неподтверждённая компетенция отмечается как пробел, а не утверждённый факт.

## Представления и решения

[VIEW-01](../views/VIEW-01.md) · [VIEW-03](../views/VIEW-03.md) · [VIEW-04](../views/VIEW-04.md) · [VIEW-12](../views/VIEW-12.md).

ADR прямого FR: [ADR-SUB-04-12](../../04-decisions/adr/ADR-SUB-04-12.md).

## Привязка к исходным артефактам

Отдельная реализация в замороженном M1 не подтверждена.

Историческое свидетельство/пробел: FULL проект; исполнение не подтверждено. Ссылки на код — кандидаты трассировки для следующей ревизии, а не доказательство семантики каждого API или квалификации. Исходная таблица: [ART-0091](../../../sources/audit/ARCHITECTURE_IMPLEMENTATION_REVIEW.md). Точный алгоритм, схемы обмена и методы кода сверяются на этапе 06.


## Детализация R06

[Алгоритм, порт, оракул и статический code trace](../../06-algorithms/components/CMP-19_LLD.md).

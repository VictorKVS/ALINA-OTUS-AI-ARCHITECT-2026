# CMP-01 — User/API Gateway

[Альбом](../ARCHITECTURE_ALBUM.md) · [Компоненты](../COMPONENT_NAVIGATION.md) · [ТЗ](../../04-decisions/TECHNICAL_SPECIFICATION.md) · [RTM](../ARCHITECTURE_TRACE.csv) · [Главная](../../../README.md).

| Поле | Значение |
|---|---|
| Группа | Admission & control |
| Исторический scope проектирования | MVP |
| Исторический статус M1 по R03 | M1_TESTED_SUBSET |
| Цель квалификации требования | M1 |
| Логическое размещение-кандидат | Control/API |
| Требование / ТЗ | SR-FR-01 / TZ-CAND-FR-01 |
| Приёмочный кейс | TC-FR-01 (NOT_RUN) |

## Назначение, интерфейс и граница ИБ

Историческая проектная строка: **UserRequest/Upload → JobReceipt, Report**.

Граница: identity, rate, tenant, payload admission.

Требование R03: Принимать валидный аутентифицированный запрос и возвращать ответ установленного контракта с идентификатором корреляции.

Отрицательный оракул: Неверный метод, схема или идентификатор отклоняются; внутренние сведения не выдаются.

## Представления и решения

[VIEW-01](../views/VIEW-01.md) · [VIEW-02](../views/VIEW-02.md) · [VIEW-03](../views/VIEW-03.md) · [VIEW-04](../views/VIEW-04.md) · [VIEW-05](../views/VIEW-05.md) · [VIEW-06](../views/VIEW-06.md) · [VIEW-07](../views/VIEW-07.md) · [VIEW-11](../views/VIEW-11.md) · [VIEW-12](../views/VIEW-12.md).

ADR прямого FR: [ADR-SUB-04-01](../../04-decisions/adr/ADR-SUB-04-01.md) · [ADR-SUB-04-07](../../04-decisions/adr/ADR-SUB-04-07.md) · [ADR-SUB-04-10](../../04-decisions/adr/ADR-SUB-04-10.md).

## Привязка к исходным артефактам

[ART-0030](../../../sources/demo/docs/defense/M1_BASELINE_20261213-164109-021531/source_snapshot/demo_secure_http.py) · [ART-0032](../../../sources/demo/docs/defense/M1_BASELINE_20261213-164109-021531/source_snapshot/demo_secure_web.py)

Историческое свидетельство/пробел: M1-09,10,12,13; HTTP CMP13. Ссылки на код — кандидаты трассировки для следующей ревизии, а не доказательство семантики каждого API или квалификации. Исходная таблица: [ART-0091](../../../sources/audit/ARCHITECTURE_IMPLEMENTATION_REVIEW.md). Точный алгоритм, схемы обмена и методы кода сверяются на этапе 06.


## Детализация R06

[Алгоритм, порт, оракул и статический code trace](../../06-algorithms/components/CMP-01_LLD.md).

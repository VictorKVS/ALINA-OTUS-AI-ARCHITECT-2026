# CMP-02 — Identity / Policy Engine

[Альбом](../ARCHITECTURE_ALBUM.md) · [Компоненты](../COMPONENT_NAVIGATION.md) · [ТЗ](../../04-decisions/TECHNICAL_SPECIFICATION.md) · [RTM](../ARCHITECTURE_TRACE.csv) · [Главная](../../../README.md).

| Поле | Значение |
|---|---|
| Группа | Admission & control |
| Исторический scope проектирования | MVP |
| Исторический статус M1 по R03 | M1_TESTED_SUBSET |
| Цель квалификации требования | M1 |
| Логическое размещение-кандидат | Control/IAM |
| Требование / ТЗ | SR-FR-02 / TZ-CAND-FR-02 |
| Приёмочный кейс | TC-FR-02 (NOT_RUN) |

## Назначение, интерфейс и граница ИБ

Историческая проектная строка: **Principal+Resource+Action+Context → PolicyDecision**.

Граница: deny by default, versioned ACL, auth independent from LLM.

Требование R03: Проверять principal, action, scope и ACL перед чтением или передачей доказательства.

Отрицательный оракул: Чужой, отозванный либо отсутствующий scope: deny; ни содержимое, ни закрытые метаданные не возвращаются.

## Представления и решения

[VIEW-01](../views/VIEW-01.md) · [VIEW-02](../views/VIEW-02.md) · [VIEW-03](../views/VIEW-03.md) · [VIEW-04](../views/VIEW-04.md) · [VIEW-05](../views/VIEW-05.md) · [VIEW-06](../views/VIEW-06.md) · [VIEW-07](../views/VIEW-07.md) · [VIEW-08](../views/VIEW-08.md) · [VIEW-09](../views/VIEW-09.md) · [VIEW-11](../views/VIEW-11.md) · [VIEW-12](../views/VIEW-12.md).

ADR прямого FR: [ADR-SUB-04-07](../../04-decisions/adr/ADR-SUB-04-07.md).

## Привязка к исходным артефактам

[ART-0019](../../../sources/demo/docs/defense/M1_BASELINE_20261213-164109-021531/source_snapshot/demo_auth.py) · [ART-0029](../../../sources/demo/docs/defense/M1_BASELINE_20261213-164109-021531/source_snapshot/demo_policy.py) · [ART-0040](../../../sources/demo/docs/defense/M1_BASELINE_20261213-164109-021531/source_snapshot/e2e_acl_registry.py)

Историческое свидетельство/пробел: M1-06,09–13. Ссылки на код — кандидаты трассировки для следующей ревизии, а не доказательство семантики каждого API или квалификации. Исходная таблица: [ART-0091](../../../sources/audit/ARCHITECTURE_IMPLEMENTATION_REVIEW.md). Точный алгоритм, схемы обмена и методы кода сверяются на этапе 06.


## Детализация R06

[Алгоритм, порт, оракул и статический code trace](../../06-algorithms/components/CMP-02_LLD.md).

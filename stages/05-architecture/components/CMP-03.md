# CMP-03 — Source Registry

[Альбом](../ARCHITECTURE_ALBUM.md) · [Компоненты](../COMPONENT_NAVIGATION.md) · [ТЗ](../../04-decisions/TECHNICAL_SPECIFICATION.md) · [RTM](../ARCHITECTURE_TRACE.csv) · [Главная](../../../README.md).

| Поле | Значение |
|---|---|
| Группа | Ingestion & knowledge |
| Исторический scope проектирования | MVP |
| Исторический статус M1 по R03 | PARTIAL |
| Цель квалификации требования | M2 |
| Логическое размещение-кандидат | Data/ingestion + metadata |
| Требование / ТЗ | SR-FR-03 / TZ-CAND-FR-03 |
| Приёмочный кейс | TC-FR-03 (NOT_RUN) |

## Назначение, интерфейс и граница ИБ

Историческая проектная строка: **SourceArtifact+labels → SourcePassport/SourceVersion**.

Граница: source rights, editions, SHA-256, immutable raw.

Требование R03: Регистрировать документ с хешем, редакцией, видимостью и событием загрузки; различать версии.

Отрицательный оракул: Повторная загрузка идентичного файла не создаёт независимых доказательств; неверная версия отклоняется.

## Представления и решения

[VIEW-01](../views/VIEW-01.md) · [VIEW-02](../views/VIEW-02.md) · [VIEW-03](../views/VIEW-03.md) · [VIEW-04](../views/VIEW-04.md) · [VIEW-05](../views/VIEW-05.md) · [VIEW-07](../views/VIEW-07.md) · [VIEW-08](../views/VIEW-08.md) · [VIEW-09](../views/VIEW-09.md) · [VIEW-10](../views/VIEW-10.md) · [VIEW-11](../views/VIEW-11.md) · [VIEW-12](../views/VIEW-12.md).

ADR прямого FR: [ADR-SUB-04-01](../../04-decisions/adr/ADR-SUB-04-01.md) · [ADR-SUB-04-02](../../04-decisions/adr/ADR-SUB-04-02.md) · [ADR-SUB-04-03](../../04-decisions/adr/ADR-SUB-04-03.md) · [ADR-SUB-04-07](../../04-decisions/adr/ADR-SUB-04-07.md) · [ADR-SUB-04-10](../../04-decisions/adr/ADR-SUB-04-10.md).

## Привязка к исходным артефактам

[ART-0027](../../../sources/demo/docs/defense/M1_BASELINE_20261213-164109-021531/source_snapshot/demo_knowledge.py) · [ART-0033](../../../sources/demo/docs/defense/M1_BASELINE_20261213-164109-021531/source_snapshot/demo_storage.py) · [ART-0040](../../../sources/demo/docs/defense/M1_BASELINE_20261213-164109-021531/source_snapshot/e2e_acl_registry.py)

Историческое свидетельство/пробел: M1-02,05. Ссылки на код — кандидаты трассировки для следующей ревизии, а не доказательство семантики каждого API или квалификации. Исходная таблица: [ART-0091](../../../sources/audit/ARCHITECTURE_IMPLEMENTATION_REVIEW.md). Точный алгоритм, схемы обмена и методы кода сверяются на этапе 06.


## Детализация R06

[Алгоритм, порт, оракул и статический code trace](../../06-algorithms/components/CMP-03_LLD.md).

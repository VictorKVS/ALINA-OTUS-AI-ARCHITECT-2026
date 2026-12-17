# CMP-18 — Source/Model/Build Provenance

[Альбом](../ARCHITECTURE_ALBUM.md) · [Компоненты](../COMPONENT_NAVIGATION.md) · [ТЗ](../../04-decisions/TECHNICAL_SPECIFICATION.md) · [RTM](../ARCHITECTURE_TRACE.csv) · [Главная](../../../README.md).

| Поле | Значение |
|---|---|
| Группа | Audit & provenance |
| Исторический scope проектирования | MVP |
| Исторический статус M1 по R03 | PARTIAL |
| Цель квалификации требования | M4 |
| Логическое размещение-кандидат | Audit + provenance metadata |
| Требование / ТЗ | SR-FR-18 / TZ-CAND-FR-18 |
| Приёмочный кейс | TC-FR-18 (NOT_RUN) |

## Назначение, интерфейс и граница ИБ

Историческая проектная строка: **hash+dependency+release → SBOM/ProvenanceManifest**.

Граница: integrity, ownership, approved tools.

Требование R03: Фиксировать версию источника, модели, конфигурации и сборки для повторяемости результата.

Отрицательный оракул: Изменение хеша/версии выявляется; непроверенная сборка не утверждается.

## Представления и решения

[VIEW-02](../views/VIEW-02.md) · [VIEW-03](../views/VIEW-03.md) · [VIEW-04](../views/VIEW-04.md) · [VIEW-05](../views/VIEW-05.md) · [VIEW-07](../views/VIEW-07.md) · [VIEW-08](../views/VIEW-08.md) · [VIEW-09](../views/VIEW-09.md) · [VIEW-10](../views/VIEW-10.md) · [VIEW-11](../views/VIEW-11.md) · [VIEW-12](../views/VIEW-12.md).

ADR прямого FR: [ADR-SUB-04-03](../../04-decisions/adr/ADR-SUB-04-03.md) · [ADR-SUB-04-05](../../04-decisions/adr/ADR-SUB-04-05.md) · [ADR-SUB-04-08](../../04-decisions/adr/ADR-SUB-04-08.md) · [ADR-SUB-04-09](../../04-decisions/adr/ADR-SUB-04-09.md) · [ADR-SUB-04-10](../../04-decisions/adr/ADR-SUB-04-10.md) · [ADR-SUB-04-11](../../04-decisions/adr/ADR-SUB-04-11.md).

## Привязка к исходным артефактам

[ART-0017](../../../sources/demo/docs/defense/M1_BASELINE_20261213-164109-021531/source_snapshot/ALINA_M1_FINAL_RETEST_2.py) · [ART-0033](../../../sources/demo/docs/defense/M1_BASELINE_20261213-164109-021531/source_snapshot/demo_storage.py)

Историческое свидетельство/пробел: M1-01,05; PARSE-03. Ссылки на код — кандидаты трассировки для следующей ревизии, а не доказательство семантики каждого API или квалификации. Исходная таблица: [ART-0091](../../../sources/audit/ARCHITECTURE_IMPLEMENTATION_REVIEW.md). Точный алгоритм, схемы обмена и методы кода сверяются на этапе 06.


## Детализация R06

[Алгоритм, порт, оракул и статический code trace](../../06-algorithms/components/CMP-18_LLD.md).

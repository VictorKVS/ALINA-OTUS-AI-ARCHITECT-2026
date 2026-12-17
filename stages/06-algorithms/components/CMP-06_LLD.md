# CMP-06 — Graph Builder: детальное проектирование

[LLD](../DETAILED_DESIGN.md) · [Карточка R05](../../05-architecture/components/CMP-06.md) · [ТЗ](../../04-decisions/TECHNICAL_SPECIFICATION.md) · [Контракты](../API_CONTRACTS.md) · [Главная](../../../README.md).

**Статус:** проектный LLD-кандидат; исторический scope M1 M1_TESTED_SUBSET; цель M2.

- SR-FR-06 / TZ-CAND-FR-06; тест TC-FR-06 (NOT_RUN).
- ALG-CAND-06; логический порт PORT-CAND-06.
- ADR: [ADR-SUB-04-03](../../04-decisions/adr/ADR-SUB-04-03.md) · [ADR-SUB-04-04](../../04-decisions/adr/ADR-SUB-04-04.md) · [ADR-SUB-04-07](../../04-decisions/adr/ADR-SUB-04-07.md).

## 1. Исторический интерфейс и алгоритм

**apply(delta, revision, ctx) → GraphRevision**. Источник: [ART-0091](../../../sources/audit/ARCHITECTURE_IMPLEMENTATION_REVIEW.md); HISTORICAL_LLD_CANDIDATE.

Алгоритм: normalize within tenant; stable keys from evidence+type; reconcile duplicates; store conflicts as typed edges; derive ACL from all grounds; atomic version publish separate

Исторический оракул: TZ-T03/T07: cross-scope merge forbidden. Не заменять исторические TZ-T/FULL-T новым TC-FR.

## 2. Альтернативы и сложность

SQL adjacency или property graph; отдельный граф только по измеренной ценности связей.

**Аналитическая сложность, не benchmark:** O(V+E) проход delta при индексированных ключах; entity resolution отдельно.

## 3. Контракт и отказ

- Поля входа-кандидата: graph_delta,expected_revision.
- Поля результата-кандидата: graph_revision,conflicts,provenance_digest.
- Trusted context формируется сервером, а не клиентом.
- Требование: Связывать сущности и отношения с версией, provenance и видимостью..
- Отрицательный оракул: Ребро без допустимого источника либо с отозванной видимостью не используется..
- Версии, типы, размерность, обязательность и фактические payload уточнить по оригинальным схемам.

## 4. Исходный код и доказательства

- [ART-0033](../../../sources/demo/docs/defense/M1_BASELINE_20261213-164109-021531/source_snapshot/demo_storage.py): FILE_LINK_ONLY_OR_NO_DECLARATIONS; 0 AST declarations. Нет доказанной привязки метода.
- [ART-0023](../../../sources/demo/docs/defense/M1_BASELINE_20261213-164109-021531/source_snapshot/demo_graphrag.py): STATIC_DECLARATIONS_FOUND; 2 AST declarations. Примеры: ollama, ask.

Полный [инвентарь файлов](../CODE_FILE_INVENTORY.csv) и [деклараций AST](../CODE_SYMBOL_INVENTORY.csv). Ссылки на файл и обнаружение декларации не доказывают реализацию исторического метода или его семантику.

## 5. Испытания и ограничения

Cross-scope merge, duplicate, conflict, source version, invalidation.

Историческое evidence/пробел: M1-07. Новые тесты, benchmark и квалификация не выполнены.

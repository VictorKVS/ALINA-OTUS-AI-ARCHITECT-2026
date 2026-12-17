# CMP-03 — Source Registry: детальное проектирование

[LLD](../DETAILED_DESIGN.md) · [Карточка R05](../../05-architecture/components/CMP-03.md) · [ТЗ](../../04-decisions/TECHNICAL_SPECIFICATION.md) · [Контракты](../API_CONTRACTS.md) · [Главная](../../../README.md).

**Статус:** проектный LLD-кандидат; исторический scope M1 PARTIAL; цель M2.

- SR-FR-03 / TZ-CAND-FR-03; тест TC-FR-03 (NOT_RUN).
- ALG-CAND-03; логический порт PORT-CAND-03.
- ADR: [ADR-SUB-04-01](../../04-decisions/adr/ADR-SUB-04-01.md) · [ADR-SUB-04-02](../../04-decisions/adr/ADR-SUB-04-02.md) · [ADR-SUB-04-03](../../04-decisions/adr/ADR-SUB-04-03.md) · [ADR-SUB-04-07](../../04-decisions/adr/ADR-SUB-04-07.md) · [ADR-SUB-04-10](../../04-decisions/adr/ADR-SUB-04-10.md).

## 1. Исторический интерфейс и алгоритм

**register(handle, ctx) → SourceVersionRef**. Источник: [ART-0091](../../../sources/audit/ARCHITECTURE_IMPLEMENTATION_REVIEW.md); HISTORICAL_LLD_CANDIDATE.

Алгоритм: admit; immutable bounded copy; SHA256 stream; compare bytes in tenant on digest collision; commit object+intake/outbox

Исторический оракул: TZ-T01: changed bytes cannot reuse identity. Не заменять исторические TZ-T/FULL-T новым TC-FR.

## 2. Альтернативы и сложность

Имя файла против content hash и version; второй сохраняет identity.

**Аналитическая сложность, не benchmark:** O(B) потоковое хеширование и хранение файла; byte equality при коллизии.

## 3. Контракт и отказ

- Поля входа-кандидата: artifact_handle,classification,source_id,edition.
- Поля результата-кандидата: source_version_id,sha256,locator_base,receipt_id.
- Trusted context формируется сервером, а не клиентом.
- Требование: Регистрировать документ с хешем, редакцией, видимостью и событием загрузки; различать версии..
- Отрицательный оракул: Повторная загрузка идентичного файла не создаёт независимых доказательств; неверная версия отклоняется..
- Версии, типы, размерность, обязательность и фактические payload уточнить по оригинальным схемам.

## 4. Исходный код и доказательства

- [ART-0027](../../../sources/demo/docs/defense/M1_BASELINE_20261213-164109-021531/source_snapshot/demo_knowledge.py): STATIC_DECLARATIONS_FOUND; 3 AST declarations. Примеры: extract, validate, main.
- [ART-0033](../../../sources/demo/docs/defense/M1_BASELINE_20261213-164109-021531/source_snapshot/demo_storage.py): FILE_LINK_ONLY_OR_NO_DECLARATIONS; 0 AST declarations. Нет доказанной привязки метода.
- [ART-0040](../../../sources/demo/docs/defense/M1_BASELINE_20261213-164109-021531/source_snapshot/e2e_acl_registry.py): STATIC_DECLARATIONS_FOUND; 3 AST declarations. Примеры: connect, initialize, allowed_ids.

Полный [инвентарь файлов](../CODE_FILE_INVENTORY.csv) и [деклараций AST](../CODE_SYMBOL_INVENTORY.csv). Ссылки на файл и обнаружение декларации не доказывают реализацию исторического метода или его семантику.

## 5. Испытания и ограничения

Дубли, подмена редакции, quarantine, crash между blob и metadata.

Историческое evidence/пробел: M1-02,05. Новые тесты, benchmark и квалификация не выполнены.

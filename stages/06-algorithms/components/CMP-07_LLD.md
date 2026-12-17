# CMP-07 — Embedding / Indexer: детальное проектирование

[LLD](../DETAILED_DESIGN.md) · [Карточка R05](../../05-architecture/components/CMP-07.md) · [ТЗ](../../04-decisions/TECHNICAL_SPECIFICATION.md) · [Контракты](../API_CONTRACTS.md) · [Главная](../../../README.md).

**Статус:** проектный LLD-кандидат; исторический scope M1 M1_TESTED_SUBSET; цель M2.

- SR-FR-07 / TZ-CAND-FR-07; тест TC-FR-07 (NOT_RUN).
- ALG-CAND-07; логический порт PORT-CAND-07.
- ADR: [ADR-SUB-04-03](../../04-decisions/adr/ADR-SUB-04-03.md) · [ADR-SUB-04-04](../../04-decisions/adr/ADR-SUB-04-04.md) · [ADR-SUB-04-05](../../04-decisions/adr/ADR-SUB-04-05.md) · [ADR-SUB-04-07](../../04-decisions/adr/ADR-SUB-04-07.md) · [ADR-SUB-04-10](../../04-decisions/adr/ADR-SUB-04-10.md).

## 1. Исторический интерфейс и алгоритм

**build_index(block_ids, revision, ctx) → IndexManifest**. Источник: [ART-0091](../../../sources/audit/ARCHITECTURE_IMPLEMENTATION_REVIEW.md); HISTORICAL_LLD_CANDIDATE.

Алгоритм: authorize each block; batch with bounded token limit; embed pinned model; deterministic index keys incl revision; verify count+digest; commit ready projection

Исторический оракул: TZ-T04: mismatch count blocks READY. Не заменять исторические TZ-T/FULL-T новым TC-FR.

## 2. Альтернативы и сложность

SQL/vector library или Qdrant; отдельный store по workload и сложности ACL.

**Аналитическая сложность, не benchmark:** O(ND) базовое хранение N векторов D измерений; embedding и ANN зависят от реализации.

## 3. Контракт и отказ

- Поля входа-кандидата: block_ids,source_revision,embedding_model_ref.
- Поля результата-кандидата: index_manifest,vector_count,projection_revision,digest.
- Trusted context формируется сервером, а не клиентом.
- Требование: Строить производный поисковый индекс и связывать запись с разрешённым документом и версией..
- Отрицательный оракул: После отзыва источник исключается из разрешённой выдачи; сбой индекса не открывает доступ..
- Версии, типы, размерность, обязательность и фактические payload уточнить по оригинальным схемам.

## 4. Исходный код и доказательства

- [ART-0033](../../../sources/demo/docs/defense/M1_BASELINE_20261213-164109-021531/source_snapshot/demo_storage.py): FILE_LINK_ONLY_OR_NO_DECLARATIONS; 0 AST declarations. Нет доказанной привязки метода.
- [ART-0023](../../../sources/demo/docs/defense/M1_BASELINE_20261213-164109-021531/source_snapshot/demo_graphrag.py): STATIC_DECLARATIONS_FOUND; 2 AST declarations. Примеры: ollama, ask.

Полный [инвентарь файлов](../CODE_FILE_INVENTORY.csv) и [деклараций AST](../CODE_SYMBOL_INVENTORY.csv). Ссылки на файл и обнаружение декларации не доказывают реализацию исторического метода или его семантику.

## 5. Испытания и ограничения

Dimension/version, count/hash, неполное обновление, OOM, reindex и revoke.

Историческое evidence/пробел: M1-08. Новые тесты, benchmark и квалификация не выполнены.

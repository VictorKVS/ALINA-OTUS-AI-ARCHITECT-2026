# CMP-14 — KB Lifecycle Manager: детальное проектирование

[LLD](../DETAILED_DESIGN.md) · [Карточка R05](../../05-architecture/components/CMP-14.md) · [ТЗ](../../04-decisions/TECHNICAL_SPECIFICATION.md) · [Контракты](../API_CONTRACTS.md) · [Главная](../../../README.md).

**Статус:** проектный LLD-кандидат; исторический scope M1 PARTIAL; цель M3.

- SR-FR-14 / TZ-CAND-FR-14; тест TC-FR-14 (NOT_RUN).
- ALG-CAND-14; логический порт PORT-CAND-14.
- ADR: [ADR-SUB-04-03](../../04-decisions/adr/ADR-SUB-04-03.md) · [ADR-SUB-04-07](../../04-decisions/adr/ADR-SUB-04-07.md) · [ADR-SUB-04-08](../../04-decisions/adr/ADR-SUB-04-08.md).

## 1. Исторический интерфейс и алгоритм

**publish(candidate, review, ctx) → KBVersion**. Источник: [ART-0091](../../../sources/audit/ARCHITECTURE_IMPLEMENTATION_REVIEW.md); HISTORICAL_LLD_CANDIDATE.

Алгоритм: check all digests and independent approval, current epoch; CAS active pointer + outbox in SQL; revoke transactionally

Исторический оракул: TZ-T05/T12: lost receipt, stale index fail closed. Не заменять исторические TZ-T/FULL-T новым TC-FR.

## 2. Альтернативы и сложность

Mutable overwrite против immutable version+CAS/outbox; второй сохраняет след изменений.

**Аналитическая сложность, не benchmark:** O(M) проверки M членов пакета; transaction lock/IO и rebuild отдельно.

## 3. Контракт и отказ

- Поля входа-кандидата: kb_candidate_ref,review_receipt,expected_active_version.
- Поля результата-кандидата: kb_version_ref,release_receipt,revocation_status.
- Trusted context формируется сервером, а не клиентом.
- Требование: Поддерживать статусы черновика, проверки, утверждения и отзыва с явным reviewer..
- Отрицательный оракул: Публикация без reviewer запрещена; отзыв исключает производные знания из новой выдачи..
- Версии, типы, размерность, обязательность и фактические payload уточнить по оригинальным схемам.

## 4. Исходный код и доказательства

- [ART-0027](../../../sources/demo/docs/defense/M1_BASELINE_20261213-164109-021531/source_snapshot/demo_knowledge.py): STATIC_DECLARATIONS_FOUND; 3 AST declarations. Примеры: extract, validate, main.
- [ART-0033](../../../sources/demo/docs/defense/M1_BASELINE_20261213-164109-021531/source_snapshot/demo_storage.py): FILE_LINK_ONLY_OR_NO_DECLARATIONS; 0 AST declarations. Нет доказанной привязки метода.

Полный [инвентарь файлов](../CODE_FILE_INVENTORY.csv) и [деклараций AST](../CODE_SYMBOL_INVENTORY.csv). Ссылки на файл и обнаружение декларации не доказывают реализацию исторического метода или его семантику.

## 5. Испытания и ограничения

Crash, stale receipt, concurrent revoke-before-output; M1 approved knowledge=0.

Историческое evidence/пробел: M1-04,05,14; утверждено 0 знаний. Новые тесты, benchmark и квалификация не выполнены.

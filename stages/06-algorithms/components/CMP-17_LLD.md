# CMP-17 — Observability / Audit: детальное проектирование

[LLD](../DETAILED_DESIGN.md) · [Карточка R05](../../05-architecture/components/CMP-17.md) · [ТЗ](../../04-decisions/TECHNICAL_SPECIFICATION.md) · [Контракты](../API_CONTRACTS.md) · [Главная](../../../README.md).

**Статус:** проектный LLD-кандидат; исторический scope M1 PARTIAL; цель M4.

- SR-FR-17 / TZ-CAND-FR-17; тест TC-FR-17 (NOT_RUN).
- ALG-CAND-17; логический порт PORT-CAND-17.
- ADR: [ADR-SUB-04-07](../../04-decisions/adr/ADR-SUB-04-07.md) · [ADR-SUB-04-09](../../04-decisions/adr/ADR-SUB-04-09.md) · [ADR-SUB-04-10](../../04-decisions/adr/ADR-SUB-04-10.md) · [ADR-SUB-04-11](../../04-decisions/adr/ADR-SUB-04-11.md).

## 1. Исторический интерфейс и алгоритм

**record(event,ctx) → AuditReceipt**. Источник: [ART-0091](../../../sources/audit/ARCHITECTURE_IMPLEMENTATION_REVIEW.md); HISTORICAL_LLD_CANDIDATE.

Алгоритм: allowlisted event metadata, redaction before sink; durable append/dedup; correlation by trace; authoritative receipt failure blocks protected output

Исторический оракул: TZ-T13: secret sentinel absent. Не заменять исторические TZ-T/FULL-T новым TC-FR.

## 2. Альтернативы и сложность

Plain logs против structured OTel и restricted audit; обязательные events не sampling.

**Аналитическая сложность, не benchmark:** O(L) фильтрации события L байтов плюс durable IO.

## 3. Контракт и отказ

- Поля входа-кандидата: event_type,trace_id,allowlisted_metadata.
- Поля результата-кандидата: audit_receipt,event_digest,record_status.
- Trusted context формируется сервером, а не клиентом.
- Требование: Коррелировать действия запроса, политики, retrieval, генерации и оценки с обезличенным аудитом..
- Отрицательный оракул: Пропуск обязательного события обнаруживается; секреты и закрытый текст не попадают в логи..
- Версии, типы, размерность, обязательность и фактические payload уточнить по оригинальным схемам.

## 4. Исходный код и доказательства

- [ART-0018](../../../sources/demo/docs/defense/M1_BASELINE_20261213-164109-021531/source_snapshot/cmp17_live_test.py): STATIC_DECLARATIONS_FOUND; 5 AST declarations. Примеры: check, get, prometheus, execute, ask.
- [ART-0034](../../../sources/demo/docs/defense/M1_BASELINE_20261213-164109-021531/source_snapshot/demo_telemetry.py): STATIC_DECLARATIONS_FOUND; 10 AST declarations. Примеры: measure, sample_resources, instrument, instrument.decorate, instrument.decorate.wrapped.

Полный [инвентарь файлов](../CODE_FILE_INVENTORY.csv) и [деклараций AST](../CODE_SYMBOL_INVENTORY.csv). Ссылки на файл и обнаружение декларации не доказывают реализацию исторического метода или его семантику.

## 5. Испытания и ограничения

Sentinel секрет, потеря receipt, correlation, overhead; historical 15/15 не M1 qualification.

Историческое evidence/пробел: Исторический ограниченный CMP17 15/15; не квалификация M1. Новые тесты, benchmark и квалификация не выполнены.

# CMP-01 — User/API Gateway: детальное проектирование

[LLD](../DETAILED_DESIGN.md) · [Карточка R05](../../05-architecture/components/CMP-01.md) · [ТЗ](../../04-decisions/TECHNICAL_SPECIFICATION.md) · [Контракты](../API_CONTRACTS.md) · [Главная](../../../README.md).

**Статус:** проектный LLD-кандидат; исторический scope M1 M1_TESTED_SUBSET; цель M1.

- SR-FR-01 / TZ-CAND-FR-01; тест TC-FR-01 (NOT_RUN).
- ALG-CAND-01; логический порт PORT-CAND-01.
- ADR: [ADR-SUB-04-01](../../04-decisions/adr/ADR-SUB-04-01.md) · [ADR-SUB-04-07](../../04-decisions/adr/ADR-SUB-04-07.md) · [ADR-SUB-04-10](../../04-decisions/adr/ADR-SUB-04-10.md).

## 1. Исторический интерфейс и алгоритм

**admit(request, ctx) → JobReceipt**. Источник: [ART-0091](../../../sources/audit/ARCHITECTURE_IMPLEMENTATION_REVIEW.md); HISTORICAL_LLD_CANDIDATE.

Алгоритм: validate schema/limit; authorize action+target; bind idempotency key to request hash and tenant; enqueue once. mismatch CONFLICT

Исторический оракул: TZ-T01/T08: дубликат не создаёт job. Не заменять исторические TZ-T/FULL-T новым TC-FR.

## 2. Альтернативы и сложность

Синхронный handler или очередь; модульный handler для M1, очередь по нагрузке.

**Аналитическая сложность, не benchmark:** O(B) чтение и хеш B байтов плюс PDP и storage.

## 3. Контракт и отказ

- Поля входа-кандидата: request,idempotency_key.
- Поля результата-кандидата: job_id,request_digest,trace_id,admission_status.
- Trusted context формируется сервером, а не клиентом.
- Требование: Принимать валидный аутентифицированный запрос и возвращать ответ установленного контракта с идентификатором корреляции..
- Отрицательный оракул: Неверный метод, схема или идентификатор отклоняются; внутренние сведения не выдаются..
- Версии, типы, размерность, обязательность и фактические payload уточнить по оригинальным схемам.

## 4. Исходный код и доказательства

- [ART-0030](../../../sources/demo/docs/defense/M1_BASELINE_20261213-164109-021531/source_snapshot/demo_secure_http.py): STATIC_DECLARATIONS_FOUND; 10 AST declarations. Примеры: execute, build_server, build_server.Handler, build_server.Handler.log_message, build_server.Handler.reply.
- [ART-0032](../../../sources/demo/docs/defense/M1_BASELINE_20261213-164109-021531/source_snapshot/demo_secure_web.py): STATIC_DECLARATIONS_FOUND; 9 AST declarations. Примеры: execute, website, website.WebHandler, website.WebHandler.do_GET, self_test.

Полный [инвентарь файлов](../CODE_FILE_INVENTORY.csv) и [деклараций AST](../CODE_SYMBOL_INVENTORY.csv). Ссылки на файл и обнаружение декларации не доказывают реализацию исторического метода или его семантику.

## 5. Испытания и ограничения

Дубликат, conflict, схема, auth и конкурентное создание job.

Историческое evidence/пробел: M1-09,10,12,13; HTTP CMP13. Новые тесты, benchmark и квалификация не выполнены.

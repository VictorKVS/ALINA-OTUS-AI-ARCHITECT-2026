# CMP-16 — Agent Knowledge API: детальное проектирование

[LLD](../DETAILED_DESIGN.md) · [Карточка R05](../../05-architecture/components/CMP-16.md) · [ТЗ](../../04-decisions/TECHNICAL_SPECIFICATION.md) · [Контракты](../API_CONTRACTS.md) · [Главная](../../../README.md).

**Статус:** проектный LLD-кандидат; исторический scope M1 DESIGN_ONLY; цель M3.

- SR-FR-16 / TZ-CAND-FR-16; тест TC-FR-16 (NOT_RUN).
- ALG-CAND-16; логический порт PORT-CAND-16.
- ADR: [ADR-SUB-04-01](../../04-decisions/adr/ADR-SUB-04-01.md) · [ADR-SUB-04-06](../../04-decisions/adr/ADR-SUB-04-06.md) · [ADR-SUB-04-07](../../04-decisions/adr/ADR-SUB-04-07.md) · [ADR-SUB-04-08](../../04-decisions/adr/ADR-SUB-04-08.md).

## 1. Исторический интерфейс и алгоритм

**query_agent(binding, query, ctx) → ScopedRetrievalResponse**. Источник: [ART-0091](../../../sources/audit/ARCHITECTURE_IMPLEMENTATION_REVIEW.md); HISTORICAL_LLD_CANDIDATE.

Алгоритм: derive identity from auth; check binding tenant/principal/expiry/current revocation; call CMP08/09; finalize no forbidden fields

Исторический оракул: TZ-T06/T12: cross-agent deny. Не заменять исторические TZ-T/FULL-T новым TC-FR.

## 2. Альтернативы и сложность

Прямой доступ в GraphDB против scoped API; API исключает raw store access агентов.

**Аналитическая сложность, не benchmark:** Стоимость CMP08/09 + O(E) финальных проверок E результатов.

## 3. Контракт и отказ

- Поля входа-кандидата: agent_binding_ref,query.
- Поля результата-кандидата: scoped_evidence,version_ref,receipt_id.
- Trusted context формируется сервером, а не клиентом.
- Требование: Предоставлять scoped API выдачи знаний с проверкой полномочий агента и версии..
- Отрицательный оракул: Вызов вне scope, подмена версии или прямой обход PDP отклоняются..
- Версии, типы, размерность, обязательность и фактические payload уточнить по оригинальным схемам.

## 4. Исходный код и доказательства

- Нет подтверждённого кандидата кода в замороженном M1; контракт проектный.

Полный [инвентарь файлов](../CODE_FILE_INVENTORY.csv) и [деклараций AST](../CODE_SYMBOL_INVENTORY.csv). Ссылки на файл и обнаружение декларации не доказывают реализацию исторического метода или его семантику.

## 5. Испытания и ограничения

Cross-agent, tenant, expired binding, version revoke, forbidden fields.

Историческое evidence/пробел: Не подтверждено исполнением M1. Новые тесты, benchmark и квалификация не выполнены.

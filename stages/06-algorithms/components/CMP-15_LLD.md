# CMP-15 — Agent Config Registry: детальное проектирование

[LLD](../DETAILED_DESIGN.md) · [Карточка R05](../../05-architecture/components/CMP-15.md) · [ТЗ](../../04-decisions/TECHNICAL_SPECIFICATION.md) · [Контракты](../API_CONTRACTS.md) · [Главная](../../../README.md).

**Статус:** проектный LLD-кандидат; исторический scope M1 DESIGN_ONLY; цель M3.

- SR-FR-15 / TZ-CAND-FR-15; тест TC-FR-15 (NOT_RUN).
- ALG-CAND-15; логический порт PORT-CAND-15.
- ADR: [ADR-SUB-04-06](../../04-decisions/adr/ADR-SUB-04-06.md) · [ADR-SUB-04-08](../../04-decisions/adr/ADR-SUB-04-08.md).

## 1. Исторический интерфейс и алгоритм

**bind_config(kb,prompt,rag,model,policy,receipt,ctx) → AgentDesignManifest**. Источник: [ART-0091](../../../sources/audit/ARCHITECTURE_IMPLEMENTATION_REVIEW.md); HISTORICAL_LLD_CANDIDATE.

Алгоритм: compatibility check tuple and hashes; no implicit latest; independent receipt; persist immutable version; rollback requires current authorisation

Исторический оракул: TZ-T09: one altered field invalidates receipt. Не заменять исторические TZ-T/FULL-T новым TC-FR.

## 2. Альтернативы и сложность

Implicit latest против pinned tuple; pin предотвращает скрытый drift.

**Аналитическая сложность, не benchmark:** O(M) проверки M manifest members; compatibility tests отдельно.

## 3. Контракт и отказ

- Поля входа-кандидата: kb_version_ref,prompt_version_ref,rag_profile_ref,model_ref,policy_ref,review_receipt.
- Поля результата-кандидата: agent_manifest_ref,version_tuple,manifest_digest,compatibility_result.
- Trusted context формируется сервером, а не клиентом.
- Требование: Версионировать конфигурацию агента, зависимости, профиль и историю решений..
- Отрицательный оракул: Запуск на неутверждённой или отозванной конфигурации запрещён..
- Версии, типы, размерность, обязательность и фактические payload уточнить по оригинальным схемам.

## 4. Исходный код и доказательства

- Нет подтверждённого кандидата кода в замороженном M1; контракт проектный.

Полный [инвентарь файлов](../CODE_FILE_INVENTORY.csv) и [деклараций AST](../CODE_SYMBOL_INVENTORY.csv). Ссылки на файл и обнаружение декларации не доказывают реализацию исторического метода или его семантику.

## 5. Испытания и ограничения

Подмена версии, rollback, revoke и отсутствие approval.

Историческое evidence/пробел: Не подтверждено исполнением M1. Новые тесты, benchmark и квалификация не выполнены.

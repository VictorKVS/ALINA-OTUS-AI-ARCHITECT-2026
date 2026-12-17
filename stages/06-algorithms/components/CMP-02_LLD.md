# CMP-02 — Identity / Policy Engine: детальное проектирование

[LLD](../DETAILED_DESIGN.md) · [Карточка R05](../../05-architecture/components/CMP-02.md) · [ТЗ](../../04-decisions/TECHNICAL_SPECIFICATION.md) · [Контракты](../API_CONTRACTS.md) · [Главная](../../../README.md).

**Статус:** проектный LLD-кандидат; исторический scope M1 M1_TESTED_SUBSET; цель M1.

- SR-FR-02 / TZ-CAND-FR-02; тест TC-FR-02 (NOT_RUN).
- ALG-CAND-02; логический порт PORT-CAND-02.
- ADR: [ADR-SUB-04-07](../../04-decisions/adr/ADR-SUB-04-07.md).

## 1. Исторический интерфейс и алгоритм

**decide(ctx, resource, action) → PolicyDecision**. Источник: [ART-0091](../../../sources/audit/ARCHITECTURE_IMPLEMENTATION_REVIEW.md); HISTORICAL_LLD_CANDIDATE.

Алгоритм: check principal validity, tenant, purpose, scope, denies, all dependency labels, epoch; absent → deny; persist decision receipt

Исторический оракул: TZ-T06/12: deny before read, revoked deny. Не заменять исторические TZ-T/FULL-T новым TC-FR.

## 2. Альтернативы и сложность

RBAC только при входе или RBAC+ресурсные атрибуты на каждой границе; второй закрывает производную выдачу.

**Аналитическая сложность, не benchmark:** O(d) проверок d зависимостей без кэша плюс authoritative IO.

## 3. Контракт и отказ

- Поля входа-кандидата: resource_ref,action,dependency_refs.
- Поля результата-кандидата: decision,policy_revision,epoch,receipt_id.
- Trusted context формируется сервером, а не клиентом.
- Требование: Проверять principal, action, scope и ACL перед чтением или передачей доказательства..
- Отрицательный оракул: Чужой, отозванный либо отсутствующий scope: deny; ни содержимое, ни закрытые метаданные не возвращаются..
- Версии, типы, размерность, обязательность и фактические payload уточнить по оригинальным схемам.

## 4. Исходный код и доказательства

- [ART-0019](../../../sources/demo/docs/defense/M1_BASELINE_20261213-164109-021531/source_snapshot/demo_auth.py): STATIC_DECLARATIONS_FOUND; 7 AST declarations. Примеры: SessionRegistry, SessionRegistry.__init__, SessionRegistry.issue, SessionRegistry.authenticate, SessionRegistry.revoke.
- [ART-0029](../../../sources/demo/docs/defense/M1_BASELINE_20261213-164109-021531/source_snapshot/demo_policy.py): STATIC_DECLARATIONS_FOUND; 3 AST declarations. Примеры: Principal, authorize, self_test.
- [ART-0040](../../../sources/demo/docs/defense/M1_BASELINE_20261213-164109-021531/source_snapshot/e2e_acl_registry.py): STATIC_DECLARATIONS_FOUND; 3 AST declarations. Примеры: connect, initialize, allowed_ids.

Полный [инвентарь файлов](../CODE_FILE_INVENTORY.csv) и [деклараций AST](../CODE_SYMBOL_INVENTORY.csv). Ссылки на файл и обнаружение декларации не доказывают реализацию исторического метода или его семантику.

## 5. Испытания и ограничения

Матрица A/B, deny, concurrent revoke, отказ PDP, forbidden metadata.

Историческое evidence/пробел: M1-06,09–13. Новые тесты, benchmark и квалификация не выполнены.

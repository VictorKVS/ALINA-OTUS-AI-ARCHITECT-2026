# CMP-22 — Knowledge Package Export: детальное проектирование

[LLD](../DETAILED_DESIGN.md) · [Карточка R05](../../05-architecture/components/CMP-22.md) · [ТЗ](../../04-decisions/TECHNICAL_SPECIFICATION.md) · [Контракты](../API_CONTRACTS.md) · [Главная](../../../README.md).

**Статус:** проектный LLD-кандидат; исторический scope M1 FULL_DESIGN; цель M5.

- SR-FR-22 / TZ-CAND-FR-22; тест TC-FR-22 (NOT_RUN).
- ALG-CAND-22; логический порт PORT-CAND-22.
- ADR: [ADR-SUB-04-07](../../04-decisions/adr/ADR-SUB-04-07.md) · [ADR-SUB-04-12](../../04-decisions/adr/ADR-SUB-04-12.md).

## 1. Исторический интерфейс и алгоритм

**export(approved_manifest,scope) → signed package**. Источник: [ART-0091](../../../sources/audit/ARCHITECTURE_IMPLEMENTATION_REVIEW.md); FULL_DERIVED_DETAIL_CANDIDATE.

Алгоритм: Проверить явное разрешение, каждого участника пакета, версии и лицензии; canonical manifest, подпись и output gate.

Исторический оракул: FULL-T22: allowed export members. Не заменять исторические TZ-T/FULL-T новым TC-FR.

## 2. Альтернативы и сложность

Raw dump против approved scoped package; второй сохраняет ACL и версии.

**Аналитическая сложность, не benchmark:** O(B+M) для B байтов и M членов при индексированных правах плюс signing.

## 3. Контракт и отказ

- Поля входа-кандидата: approved_manifest_ref,export_scope.
- Поля результата-кандидата: package_ref,signed_manifest,delivery_receipt.
- Trusted context формируется сервером, а не клиентом.
- Требование: Экспортировать только утверждённый и разрешённый пакет с manifest, версиями и происхождением..
- Отрицательный оракул: Запрещённый элемент или отсутствующее разрешение блокирует экспорт..
- Версии, типы, размерность, обязательность и фактические payload уточнить по оригинальным схемам.

## 4. Исходный код и доказательства

- Нет подтверждённого кандидата кода в замороженном M1; контракт проектный.

Полный [инвентарь файлов](../CODE_FILE_INVENTORY.csv) и [деклараций AST](../CODE_SYMBOL_INVENTORY.csv). Ссылки на файл и обнаружение декларации не доказывают реализацию исторического метода или его семантику.

## 5. Испытания и ограничения

FULL-T22: forbidden member, разрешение, подпись, лицензия и receipt.

Историческое evidence/пробел: FULL проект; исполнение не подтверждено. Новые тесты, benchmark и квалификация не выполнены.

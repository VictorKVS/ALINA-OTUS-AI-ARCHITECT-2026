# CMP-20 — Expert Commissions and Research Lab: детальное проектирование

[LLD](../DETAILED_DESIGN.md) · [Карточка R05](../../05-architecture/components/CMP-20.md) · [ТЗ](../../04-decisions/TECHNICAL_SPECIFICATION.md) · [Контракты](../API_CONTRACTS.md) · [Главная](../../../README.md).

**Статус:** проектный LLD-кандидат; исторический scope M1 FULL_DESIGN; цель M5.

- SR-FR-20 / TZ-CAND-FR-20; тест TC-FR-20 (NOT_RUN).
- ALG-CAND-20; логический порт PORT-CAND-20.
- ADR: [ADR-SUB-04-12](../../04-decisions/adr/ADR-SUB-04-12.md).

## 1. Исторический интерфейс и алгоритм

**evaluate_hypotheses(mandates,evidence) → separate opinions**. Источник: [ART-0091](../../../sources/audit/ARCHITECTURE_IMPLEMENTATION_REVIEW.md); FULL_DERIVED_DETAIL_CANDIDATE.

Алгоритм: Фиксировать мандаты, отдельные мнения, evidence, разногласия и conflicts, передать ответственному reviewer.

Исторический оракул: FULL-T20: independence. Не заменять исторические TZ-T/FULL-T новым TC-FR.

## 2. Альтернативы и сложность

Один LLM-судья против независимых мнений; конфликт должен сохраняться.

**Аналитическая сложность, не benchmark:** O(E×H) оценок при E участниках/H гипотезах, экспертиза отдельно.

## 3. Контракт и отказ

- Поля входа-кандидата: expert_mandates,evidence_refs.
- Поля результата-кандидата: separate_opinions,conflict_records,review_receipt.
- Trusted context формируется сервером, а не клиентом.
- Требование: Хранить независимые мнения, доказательства, разногласия и решение ответственного лица..
- Отрицательный оракул: Мнения без независимой проверки не считаются консенсусом..
- Версии, типы, размерность, обязательность и фактические payload уточнить по оригинальным схемам.

## 4. Исходный код и доказательства

- Нет подтверждённого кандидата кода в замороженном M1; контракт проектный.

Полный [инвентарь файлов](../CODE_FILE_INVENTORY.csv) и [деклараций AST](../CODE_SYMBOL_INVENTORY.csv). Ссылки на файл и обнаружение декларации не доказывают реализацию исторического метода или его семантику.

## 5. Испытания и ограничения

FULL-T20: независимость, conflict, отсутствие вымышленного consensus.

Историческое evidence/пробел: FULL проект; исполнение не подтверждено. Новые тесты, benchmark и квалификация не выполнены.

# CMP-05 — Evidence Extractor: детальное проектирование

[LLD](../DETAILED_DESIGN.md) · [Карточка R05](../../05-architecture/components/CMP-05.md) · [ТЗ](../../04-decisions/TECHNICAL_SPECIFICATION.md) · [Контракты](../API_CONTRACTS.md) · [Главная](../../../README.md).

**Статус:** проектный LLD-кандидат; исторический scope M1 M1_TESTED_SUBSET; цель M1.

- SR-FR-05 / TZ-CAND-FR-05; тест TC-FR-05 (NOT_RUN).
- ALG-CAND-05; логический порт PORT-CAND-05.
- ADR: [ADR-SUB-04-02](../../04-decisions/adr/ADR-SUB-04-02.md) · [ADR-SUB-04-03](../../04-decisions/adr/ADR-SUB-04-03.md) · [ADR-SUB-04-05](../../04-decisions/adr/ADR-SUB-04-05.md) · [ADR-SUB-04-08](../../04-decisions/adr/ADR-SUB-04-08.md).

## 1. Исторический интерфейс и алгоритм

**extract(blocks, profile, ctx) → ClaimCandidate[]**. Источник: [ART-0091](../../../sources/audit/ARCHITECTURE_IMPLEMENTATION_REVIEW.md); HISTORICAL_LLD_CANDIDATE.

Алгоритм: constrain output schema; classify observation/interpretation; match original substring or mark unresolved; add locator and hash; no automatic verification

Исторический оракул: TZ-T03: unsupported candidate excluded from verified. Не заменять исторические TZ-T/FULL-T новым TC-FR.

## 2. Альтернативы и сложность

Правила/NER, LLM или гибрид; структурированные кандидаты и независимая проверка locator.

**Аналитическая сложность, не benchmark:** O(T) чтение T токенов плюс inference и substring validation.

## 3. Контракт и отказ

- Поля входа-кандидата: content_blocks,domain_profile.
- Поля результата-кандидата: claim_candidates,evidence_links,unresolved.
- Trusted context формируется сервером, а не клиентом.
- Требование: Формировать атом доказательства с источником, локатором и различением наблюдения и интерпретации..
- Отрицательный оракул: Неподтверждённое утверждение не получает статус подтверждённого..
- Версии, типы, размерность, обязательность и фактические payload уточнить по оригинальным схемам.

## 4. Исходный код и доказательства

- [ART-0025](../../../sources/demo/docs/defense/M1_BASELINE_20261213-164109-021531/source_snapshot/demo_grounding.py): STATIC_DECLARATIONS_FOUND; 2 AST declarations. Примеры: normalize, assess_fact.
- [ART-0027](../../../sources/demo/docs/defense/M1_BASELINE_20261213-164109-021531/source_snapshot/demo_knowledge.py): STATIC_DECLARATIONS_FOUND; 3 AST declarations. Примеры: extract, validate, main.

Полный [инвентарь файлов](../CODE_FILE_INVENTORY.csv) и [деклараций AST](../CODE_SYMBOL_INVENTORY.csv). Ссылки на файл и обнаружение декларации не доказывают реализацию исторического метода или его семантику.

## 5. Испытания и ограничения

Gold labels, точность цитаты, unresolved, ложные assertions.

Историческое evidence/пробел: M1-04,05; PARSE-15. Новые тесты, benchmark и квалификация не выполнены.

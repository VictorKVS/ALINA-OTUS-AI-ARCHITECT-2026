# CMP-13 — Quality/Evidence Validator: детальное проектирование

[LLD](../DETAILED_DESIGN.md) · [Карточка R05](../../05-architecture/components/CMP-13.md) · [ТЗ](../../04-decisions/TECHNICAL_SPECIFICATION.md) · [Контракты](../API_CONTRACTS.md) · [Главная](../../../README.md).

**Статус:** проектный LLD-кандидат; исторический scope M1 M1_TESTED_SUBSET; цель M1.

- SR-FR-13 / TZ-CAND-FR-13; тест TC-FR-13 (NOT_RUN).
- ALG-CAND-13; логический порт PORT-CAND-13.
- ADR: [ADR-SUB-04-05](../../04-decisions/adr/ADR-SUB-04-05.md) · [ADR-SUB-04-07](../../04-decisions/adr/ADR-SUB-04-07.md) · [ADR-SUB-04-08](../../04-decisions/adr/ADR-SUB-04-08.md) · [ADR-SUB-04-11](../../04-decisions/adr/ADR-SUB-04-11.md).

## 1. Исторический интерфейс и алгоритм

**evaluate(candidate, sealed_test, ctx) → ReviewDecision**. Источник: [ART-0091](../../../sources/audit/ARCHITECTURE_IMPLEMENTATION_REVIEW.md); HISTORICAL_LLD_CANDIDATE.

Алгоритм: check citations against authorized source version; verify independent actor; evaluate thresholds and critical defects; bind receipt to exact candidate digest

Исторический оракул: TZ-T05/T10/T11: critical defect blocks release. Не заменять исторические TZ-T/FULL-T новым TC-FR.

## 2. Альтернативы и сложность

Самооценка LLM против правил и независимого эксперта/evaluator; LLM не утверждает сама себя.

**Аналитическая сложность, не benchmark:** O(C+E) для C цитат/E доказательств при индексированных ссылках; review cost отдельно.

## 3. Контракт и отказ

- Поля входа-кандидата: candidate_ref,sealed_test_ref,candidate_digest.
- Поля результата-кандидата: review_decision,defects,evidence_metrics,receipt_digest.
- Trusted context формируется сервером, а не клиентом.
- Требование: Проверять доказательность, версии и политику до выдачи; возвращать черновик или отказ..
- Отрицательный оракул: Поддельная ссылка, конфликт прав или отсутствие достаточных доказательств приводит к отказу/эскалации..
- Версии, типы, размерность, обязательность и фактические payload уточнить по оригинальным схемам.

## 4. Исходный код и доказательства

- [ART-0024](../../../sources/demo/docs/defense/M1_BASELINE_20261213-164109-021531/source_snapshot/demo_grounded_answer.py): STATIC_DECLARATIONS_FOUND; 3 AST declarations. Примеры: abstain, adapt_evidence, grounded_answer.
- [ART-0025](../../../sources/demo/docs/defense/M1_BASELINE_20261213-164109-021531/source_snapshot/demo_grounding.py): STATIC_DECLARATIONS_FOUND; 2 AST declarations. Примеры: normalize, assess_fact.
- [ART-0082](../../../sources/demo/docs/engineering/cmp13/ADR-DEMO-CMP13-001.md): FILE_LINK_ONLY_OR_NO_DECLARATIONS; 0 AST declarations. Нет доказанной привязки метода.

Полный [инвентарь файлов](../CODE_FILE_INVENTORY.csv) и [деклараций AST](../CODE_SYMBOL_INVENTORY.csv). Ссылки на файл и обнаружение декларации не доказывают реализацию исторического метода или его семантику.

## 5. Испытания и ограничения

Fake citations, conflict, critical facts, reviewer identity, final authorization.

Историческое evidence/пробел: M1-05,10,12,13; исторический CMP13 65/65. Новые тесты, benchmark и квалификация не выполнены.

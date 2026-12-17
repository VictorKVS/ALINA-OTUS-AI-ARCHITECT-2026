# CMP-12 — RAG Profile Designer: детальное проектирование

[LLD](../DETAILED_DESIGN.md) · [Карточка R05](../../05-architecture/components/CMP-12.md) · [ТЗ](../../04-decisions/TECHNICAL_SPECIFICATION.md) · [Контракты](../API_CONTRACTS.md) · [Главная](../../../README.md).

**Статус:** проектный LLD-кандидат; исторический scope M1 DESIGN_ONLY; цель M3.

- SR-FR-12 / TZ-CAND-FR-12; тест TC-FR-12 (NOT_RUN).
- ALG-CAND-12; логический порт PORT-CAND-12.
- ADR: [ADR-SUB-04-06](../../04-decisions/adr/ADR-SUB-04-06.md) · [ADR-SUB-04-08](../../04-decisions/adr/ADR-SUB-04-08.md).

## 1. Исторический интерфейс и алгоритм

**propose_rag(requirement, dev, ctx) → RAGProfileVersion**. Источник: [ART-0091](../../../sources/audit/ARCHITECTURE_IMPLEMENTATION_REVIEW.md); HISTORICAL_LLD_CANDIDATE.

Алгоритм: compare lexical/dense/hybrid/graph on DEV; freeze criteria and candidate; submit to CMP13 for TEST; never read TEST labels

Исторический оракул: TZ-T10/T15: optimizer denied TEST. Не заменять исторические TZ-T/FULL-T новым TC-FR.

## 2. Альтернативы и сложность

Ручной подбор, grid search, optimizer; сравнить при одинаковом budget и sealed TEST.

**Аналитическая сложность, не benchmark:** O(K×Q×cost_retrieval) для K конфигураций и Q запросов, generation отдельно.

## 3. Контракт и отказ

- Поля входа-кандидата: agent_requirement,dev_dataset_ref,candidate_modes,evaluation_criteria.
- Поля результата-кандидата: rag_profile_version,dev_metrics,frozen_digest,eval_plan.
- Trusted context формируется сервером, а не клиентом.
- Требование: Хранить стратегию retrieval, настройки и результаты сравнения на DEV и независимом наборе..
- Отрицательный оракул: Конфигурация без независимого критерия оценивания не проходит release gate..
- Версии, типы, размерность, обязательность и фактические payload уточнить по оригинальным схемам.

## 4. Исходный код и доказательства

- Нет подтверждённого кандидата кода в замороженном M1; контракт проектный.

Полный [инвентарь файлов](../CODE_FILE_INVENTORY.csv) и [деклараций AST](../CODE_SYMBOL_INVENTORY.csv). Ссылки на файл и обнаружение декларации не доказывают реализацию исторического метода или его семантику.

## 5. Испытания и ограничения

DEV/TEST separation, frozen candidate, baseline, KPI и cost.

Историческое evidence/пробел: Не подтверждено исполнением M1. Новые тесты, benchmark и квалификация не выполнены.

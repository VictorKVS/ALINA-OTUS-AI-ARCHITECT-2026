# CMP-09 — Graph/Vector Retriever: детальное проектирование

[LLD](../DETAILED_DESIGN.md) · [Карточка R05](../../05-architecture/components/CMP-09.md) · [ТЗ](../../04-decisions/TECHNICAL_SPECIFICATION.md) · [Контракты](../API_CONTRACTS.md) · [Главная](../../../README.md).

**Статус:** проектный LLD-кандидат; исторический scope M1 M1_TESTED_SUBSET; цель M1.

- SR-FR-09 / TZ-CAND-FR-09; тест TC-FR-09 (NOT_RUN).
- ALG-CAND-09; логический порт PORT-CAND-09.
- ADR: [ADR-SUB-04-04](../../04-decisions/adr/ADR-SUB-04-04.md) · [ADR-SUB-04-07](../../04-decisions/adr/ADR-SUB-04-07.md) · [ADR-SUB-04-11](../../04-decisions/adr/ADR-SUB-04-11.md).

## 1. Исторический интерфейс и алгоритм

**retrieve(plan, ctx) → EvidenceContext**. Источник: [ART-0091](../../../sources/audit/ARCHITECTURE_IMPLEMENTATION_REVIEW.md); HISTORICAL_LLD_CANDIDATE.

Алгоритм: apply policy filter before candidate search; validate graph paths node+edge+ground; score/reorder stable ties; limit tokens; post-check all output metadata and epoch

Исторический оракул: TZ-T07/T12: no restricted intermediate path. Не заменять исторические TZ-T/FULL-T новым TC-FR.

## 2. Альтернативы и сложность

BM25/dense/hybrid/graph; единый корпус и права, graph только при приросте.

**Аналитическая сложность, не benchmark:** Exact dense O(ND); bounded graph expansion условно O(суммы b^i до h), ANN/rerank зависят от реализации.

## 3. Контракт и отказ

- Поля входа-кандидата: retrieval_plan.
- Поля результата-кандидата: evidence_context,graph_path_proof,source_revisions,policy_epoch.
- Trusted context формируется сервером, а не клиентом.
- Требование: Возвращать только разрешённые кандидаты, валидные версии и локаторы; сохранять связь с источником..
- Отрицательный оракул: Недоступные узлы, ребра, фрагменты и метаданные не попадают в ответ, даже при совпадении запроса..
- Версии, типы, размерность, обязательность и фактические payload уточнить по оригинальным схемам.

## 4. Исходный код и доказательства

- [ART-0023](../../../sources/demo/docs/defense/M1_BASELINE_20261213-164109-021531/source_snapshot/demo_graphrag.py): STATIC_DECLARATIONS_FOUND; 2 AST declarations. Примеры: ollama, ask.
- [ART-0041](../../../sources/demo/docs/defense/M1_BASELINE_20261213-164109-021531/source_snapshot/e2e_secure_retrieval.py): STATIC_DECLARATIONS_FOUND; 1 AST declarations. Примеры: retrieve.

Полный [инвентарь файлов](../CODE_FILE_INVENTORY.csv) и [деклараций AST](../CODE_SYMBOL_INVENTORY.csv). Ссылки на файл и обнаружение декларации не доказывают реализацию исторического метода или его семантику.

## 5. Испытания и ограничения

Recall@k, KPI03/04/05, p95, hidden path, cache, final epoch.

Историческое evidence/пробел: M1-07,11–13. Новые тесты, benchmark и квалификация не выполнены.

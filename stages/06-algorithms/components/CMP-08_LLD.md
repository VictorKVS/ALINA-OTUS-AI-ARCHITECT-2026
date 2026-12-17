# CMP-08 — Retrieval Planner: детальное проектирование

[LLD](../DETAILED_DESIGN.md) · [Карточка R05](../../05-architecture/components/CMP-08.md) · [ТЗ](../../04-decisions/TECHNICAL_SPECIFICATION.md) · [Контракты](../API_CONTRACTS.md) · [Главная](../../../README.md).

**Статус:** проектный LLD-кандидат; исторический scope M1 PARTIAL; цель M2.

- SR-FR-08 / TZ-CAND-FR-08; тест TC-FR-08 (NOT_RUN).
- ALG-CAND-08; логический порт PORT-CAND-08.
- ADR: [ADR-SUB-04-01](../../04-decisions/adr/ADR-SUB-04-01.md) · [ADR-SUB-04-04](../../04-decisions/adr/ADR-SUB-04-04.md) · [ADR-SUB-04-06](../../04-decisions/adr/ADR-SUB-04-06.md).

## 1. Исторический интерфейс и алгоритм

**plan(query, kb, ctx, budget) → RetrievalPlan**. Источник: [ART-0091](../../../sources/audit/ARCHITECTURE_IMPLEMENTATION_REVIEW.md); HISTORICAL_LLD_CANDIDATE.

Алгоритм: classify exact/semantic/relational; resolve published binding; select authorized mode, k=10, hops≤2 (candidate), deadline; no hidden failover

Исторический оракул: TZ-T07/T15: unsupported mode denied. Не заменять исторические TZ-T/FULL-T новым TC-FR.

## 2. Альтернативы и сложность

Rule router либо intent classifier с LLM; жёсткие разрешения и бюджет вне LLM.

**Аналитическая сложность, не benchmark:** O(Q) обработка запроса плюс классификатор; поисковая стоимость в CMP09.

## 3. Контракт и отказ

- Поля входа-кандидата: query,kb_version_ref,budget.
- Поля результата-кандидата: retrieval_plan,mode,top_k,max_hops,deadline.
- Trusted context формируется сервером, а не клиентом.
- Требование: Выбирать ограниченную стратегию поиска в соответствии с запросом и бюджетом..
- Отрицательный оракул: Превышение лимита либо отсутствие подходящей стратегии приводит к контролируемому завершению..
- Версии, типы, размерность, обязательность и фактические payload уточнить по оригинальным схемам.

## 4. Исходный код и доказательства

- [ART-0026](../../../sources/demo/docs/defense/M1_BASELINE_20261213-164109-021531/source_snapshot/demo_intent_resolver.py): STATIC_DECLARATIONS_FOUND; 3 AST declarations. Примеры: norm, resolve_intent, self_test.
- [ART-0023](../../../sources/demo/docs/defense/M1_BASELINE_20261213-164109-021531/source_snapshot/demo_graphrag.py): STATIC_DECLARATIONS_FOUND; 2 AST declarations. Примеры: ollama, ask.
- [ART-0035](../../../sources/demo/docs/defense/M1_BASELINE_20261213-164109-021531/source_snapshot/demo_workflow.py): STATIC_DECLARATIONS_FOUND; 12 AST declarations. Примеры: State, is_abstention, build_workflow, build_workflow.plan, build_workflow.retrieve.

Полный [инвентарь файлов](../CODE_FILE_INVENTORY.csv) и [деклараций AST](../CODE_SYMBOL_INVENTORY.csv). Ссылки на файл и обнаружение декларации не доказывают реализацию исторического метода или его семантику.

## 5. Испытания и ограничения

Неизвестный mode, доступ, deadline; k=10/hops≤2 только исторические предложения.

Историческое evidence/пробел: M1-10–13; CMP13 workflow. Новые тесты, benchmark и квалификация не выполнены.

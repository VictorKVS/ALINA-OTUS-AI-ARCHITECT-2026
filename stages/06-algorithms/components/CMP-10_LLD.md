# CMP-10 — Agent Workflow / Planner: детальное проектирование

[LLD](../DETAILED_DESIGN.md) · [Карточка R05](../../05-architecture/components/CMP-10.md) · [ТЗ](../../04-decisions/TECHNICAL_SPECIFICATION.md) · [Контракты](../API_CONTRACTS.md) · [Главная](../../../README.md).

**Статус:** проектный LLD-кандидат; исторический scope M1 M1_TESTED_SUBSET; цель M1.

- SR-FR-10 / TZ-CAND-FR-10; тест TC-FR-10 (NOT_RUN).
- ALG-CAND-10; логический порт PORT-CAND-10.
- ADR: [ADR-SUB-04-01](../../04-decisions/adr/ADR-SUB-04-01.md) · [ADR-SUB-04-05](../../04-decisions/adr/ADR-SUB-04-05.md) · [ADR-SUB-04-06](../../04-decisions/adr/ADR-SUB-04-06.md) · [ADR-SUB-04-07](../../04-decisions/adr/ADR-SUB-04-07.md) · [ADR-SUB-04-11](../../04-decisions/adr/ADR-SUB-04-11.md).

## 1. Исторический интерфейс и алгоритм

**execute(task, config, ctx) → DraftReport**. Источник: [ART-0091](../../../sources/audit/ARCHITECTURE_IMPLEMENTATION_REVIEW.md); HISTORICAL_LLD_CANDIDATE.

Алгоритм: state machine; pin tuple; use allowed tools only; checkpoint receipt after each side effect; context bounded; local LLM; validate schema; stop on limit or revoke

Исторический оракул: TZ-T08/T11/T16: timeout not DONE. Не заменять исторические TZ-T/FULL-T новым TC-FR.

## 2. Альтернативы и сложность

Pipeline против bounded LangGraph; второй нужен для ветвлений и состояния, не автономии без лимита.

**Аналитическая сложность, не benchmark:** O(S) шагов при ограниченном S плюс retrieval/inference/tool costs.

## 3. Контракт и отказ

- Поля входа-кандидата: task,agent_config_ref,budget.
- Поля результата-кандидата: agent_run_id,draft_report,step_receipts,run_status.
- Trusted context формируется сервером, а не клиентом.
- Требование: Выполнять ограниченную цепочку планирования, поиска, проверки и формирования черновика..
- Отрицательный оракул: Нет доказательств/превышен бюджет/запрещён tool: контролируемый отказ, никакого автоодобрения..
- Версии, типы, размерность, обязательность и фактические payload уточнить по оригинальным схемам.

## 4. Исходный код и доказательства

- [ART-0035](../../../sources/demo/docs/defense/M1_BASELINE_20261213-164109-021531/source_snapshot/demo_workflow.py): STATIC_DECLARATIONS_FOUND; 12 AST declarations. Примеры: State, is_abstention, build_workflow, build_workflow.plan, build_workflow.retrieve.
- [ART-0042](../../../sources/demo/docs/defense/M1_BASELINE_20261213-164109-021531/source_snapshot/e2e_secure_workflow.py): STATIC_DECLARATIONS_FOUND; 2 AST declarations. Примеры: secure_ask, secure_ask.protected_retriever.

Полный [инвентарь файлов](../CODE_FILE_INVENTORY.csv) и [деклараций AST](../CODE_SYMBOL_INVENTORY.csv). Ссылки на файл и обнаружение декларации не доказывают реализацию исторического метода или его семантику.

## 5. Испытания и ограничения

Cancel, timeout, replay, idempotency, tool deny и no partial sensitive stream.

Историческое evidence/пробел: M1-10–13; WF-01–05. Новые тесты, benchmark и квалификация не выполнены.

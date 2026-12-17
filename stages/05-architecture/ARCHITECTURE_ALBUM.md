# 05 — Архитектурный альбом ALINA

**R05 — восстановленная историческая база + проектные представления.** 2026-12-16T16:17:29.166150+03:00. Не утверждённый проект промышленной системы.

[Главная](../../README.md) · [ТЗ и ADR](../04-decisions/TECHNICAL_SPECIFICATION.md) · [SRS](../03-requirements/SYSTEM_REQUIREMENTS.md) · [Компоненты и алгоритмы](../06-algorithms/README.md) · [Безопасность](../08-security/README.md) · [MVP](../09-mvp/README.md) · [Production](../11-production/README.md) · [Дневники архитектора](../../ARCHITECT_DIARY.md) и [разработчика](../../DEVELOPMENT_DIARY.md).

## Как преподавателю читать архитектуру

| Уровень | Вопрос | Представление |
|---|---|---|
| Контекст | Кто использует систему и зачем? | [VIEW-01](views/VIEW-01.md) |
| Реализованный демонстрационный срез | Что исторически демонстрировал M1? | [VIEW-02](views/VIEW-02.md) |
| Целевая система | Какие логические границы нужны FULL? | [VIEW-03](views/VIEW-03.md) |
| Компоненты | Какие функции и взаимосвязи? | [VIEW-04](views/VIEW-04.md) · [22 паспорта](COMPONENT_NAVIGATION.md) |
| ИБ | Где границы доверия и проверки? | [VIEW-05](views/VIEW-05.md) |
| Поведение | Как работает запрос, выпуск, отзыв? | [VIEW-06](views/VIEW-06.md) · [VIEW-07](views/VIEW-07.md) · [VIEW-08](views/VIEW-08.md) |
| Данные | Как версии, права и знания связаны? | [VIEW-09](views/VIEW-09.md) · [VIEW-10](views/VIEW-10.md) |
| Размещение | Локальный стенд, пилот, Production? | [VIEW-11](views/VIEW-11.md) · [VIEW-12](views/VIEW-12.md) |

## MVP, FULL и независимый релиз Studio

M1 — исторически подтверждённый ограниченный E2E: синтетический TXT, локальные модель/embeddings, временные PostgreSQL/Neo4j/Qdrant, разрешённый поиск, workflow, проверяемый черновик/отказ. 14/14 E2E и отдельные CMP04 15/15 не объединяются в универсальную квалификацию; 0 утверждённых знаний; один публичный запрос около 0,8 с не SLA. [ART-0002](../../sources/demo/docs/defense/M1_BASELINE_20261213-164109-021531/M1_DEFENSE.md) · [ART-0003](../../sources/demo/docs/defense/M1_BASELINE_20261213-164109-021531/M1_TRACEABILITY.md) · [ART-0013](../../sources/demo/docs/defense/M1_BASELINE_20261213-164109-021531/evidence/m1_final_report.json).

Studio V04 — самостоятельный UI-релиз, его freeze/README не доказывают интеграцию со всем M1: [ART-0046](../../sources/demo/releases/ALINA_STUDIO_V04_20261213-214327-395211/README.md) · [ART-0050](../../sources/demo/releases/ALINA_STUDIO_V04_20261213-214327-395211/freeze_report.json). FULL — целевой функционал всех 22 CMP с промышленным выпуском после независимой проверки; M2–M5 отдельно: [ART-0005](../../sources/demo/docs/defense/M1_BASELINE_20261213-164109-021531/M1_M5_ROADMAP.md).

## Прослеживаемость

- [Компоненты](COMPONENT_REGISTER.csv) — 22 канонические строки из исторического проектного документа, отдельно scope M1.
- [VIEW registry](VIEW_REGISTER.csv) — 12 представлений, каждое имеет оригинальные источники, Markdown и .mmd.
- [ТЗ → SR → CMP → View → ADR → test](ARCHITECTURE_TRACE.csv) — 80 связей SR/CMP; ADR унаследованы по SR (не утверждение независимой квалификации каждого сочетания). Все 34 SR связаны.
- [Инвентаризация JSON-контракта](CONTRACT_INVENTORY.json) — разобран JSON, без валидации payload или кода.
- [Открытые вопросы архитектуры](ARCHITECTURE_GAPS.md).

## Историческая база и границы реконструкции

[ART-0036](../../sources/demo/docs/defense/M1_BASELINE_20261213-164109-021531/source_snapshot/docs/architecture/ALINA_C4_L1_L2_FULL_MVP_v0.1.md) — C4 L1/L2; [ART-0037](../../sources/demo/docs/defense/M1_BASELINE_20261213-164109-021531/source_snapshot/docs/architecture/ALINA_PROGRAM_BLOCKS_AND_BUILD_PLAN_v0.1.md) — блоки и интерфейсы; [ART-0039](../../sources/demo/docs/defense/M1_BASELINE_20261213-164109-021531/source_snapshot/docs/architecture/FATHER_ALINA_L3_SEQUENCE_DFD_ER_DEPLOYMENT_v0.1.md) — L3/Sequence/DFD/ER/Deployment; [ART-0038](../../sources/demo/docs/defense/M1_BASELINE_20261213-164109-021531/source_snapshot/docs/architecture/contracts/alina-core-draft.schema.json) — схема обменного формата; [ART-0091](../../sources/audit/ARCHITECTURE_IMPLEMENTATION_REVIEW.md) — исторический review. 12 Mermaid-представлений — новый компактный альбом, а не замена оригинальному DSL, исходным моделям и детальным контрактам. Все исходные артефакты остаются неизменными.

## Gate архитектурного проекта

Сверить интерфейсы с имеющимися схемами, фактическим кодом и реализацией прав; согласовать ADR и ограничения. Отдельно выполнить parser/visual review Mermaid, негативные тесты, воспроизводимый deployment и benchmark. Структурная проверка ссылок и хешей не доказывает соответствие ГОСТ, заданию OTUS или Production readiness.

# 07. Архитектура данных и знаний

[Главная](../../README.md) · [Дневник архитектора](../../ARCHITECT_DIARY.md) · [Дневник разработчика](../../DEVELOPMENT_DIARY.md)

**Действие:** SUB-20261216-151934-028363-07  
**Статус:** MATERIALS_FOUND / REVIEW_REQUIRED

## Цель
Источники, происхождение, граф и векторные индексы.

## Артефакты
| ID | Материал | Состояние |
|---|---|---|
| ART-0008 | [demo/docs/defense/M1_BASELINE_20261213-164109-021531/evidence/ADR-DEMO-M1-BRIDGE.md](../../sources/demo/docs/defense/M1_BASELINE_20261213-164109-021531/evidence/ADR-DEMO-M1-BRIDGE.md) | Копия, содержание не проверено |
| ART-0009 | [demo/docs/defense/M1_BASELINE_20261213-164109-021531/evidence/analyst_b_public.json](../../sources/demo/docs/defense/M1_BASELINE_20261213-164109-021531/evidence/analyst_b_public.json) | Копия, содержание не проверено |
| ART-0010 | [demo/docs/defense/M1_BASELINE_20261213-164109-021531/evidence/cmp04_m1_report.json](../../sources/demo/docs/defense/M1_BASELINE_20261213-164109-021531/evidence/cmp04_m1_report.json) | Копия, содержание не проверено |
| ART-0011 | [demo/docs/defense/M1_BASELINE_20261213-164109-021531/evidence/cmp05_public_model.json](../../sources/demo/docs/defense/M1_BASELINE_20261213-164109-021531/evidence/cmp05_public_model.json) | Копия, содержание не проверено |
| ART-0012 | [demo/docs/defense/M1_BASELINE_20261213-164109-021531/evidence/cmp13_http_retest_report.json](../../sources/demo/docs/defense/M1_BASELINE_20261213-164109-021531/evidence/cmp13_http_retest_report.json) | Копия, содержание не проверено |
| ART-0013 | [demo/docs/defense/M1_BASELINE_20261213-164109-021531/evidence/m1_final_report.json](../../sources/demo/docs/defense/M1_BASELINE_20261213-164109-021531/evidence/m1_final_report.json) | Копия, содержание не проверено |
| ART-0014 | [demo/docs/defense/M1_BASELINE_20261213-164109-021531/evidence/public.txt](../../sources/demo/docs/defense/M1_BASELINE_20261213-164109-021531/evidence/public.txt) | Копия, содержание не проверено |
| ART-0015 | [demo/docs/defense/M1_BASELINE_20261213-164109-021531/evidence/PUBLIC_STEP_BY_STEP.md](../../sources/demo/docs/defense/M1_BASELINE_20261213-164109-021531/evidence/PUBLIC_STEP_BY_STEP.md) | Копия, содержание не проверено |
| ART-0093 | [audit/CMP04_CMP09_REVIEW.md](../../sources/audit/CMP04_CMP09_REVIEW.md) | Копия, содержание не проверено |

## Пробелы
- По данному списку отсутствующие файлы не выявлены; полнота содержания не подтверждена.

## Критерий приёмки
Согласовать онтологию, версии, ACL и сравнение RAG.

## Трассировка
- Архитектор: SUB-20261216-151934-028363-07 — обоснование, альтернативы, риски, ADR и критерий.
- Разработчик: SUB-20261216-151934-028363-07 — реализация, проверка, результат, evidence и следующий шаг.



## Связь с ТЗ и ADR R04

[ТЗ](../04-decisions/TECHNICAL_SPECIFICATION.md) · [Архитектурные решения](../04-decisions/ADR_NAVIGATION.md) · [RTM решений](../04-decisions/REQUIREMENT_ADR_TRACE.csv) · [Драйверы стоимости](../04-decisions/COST_DRIVERS.csv). Решения предложены, не приняты; историческое M1 evidence сохраняет исходный scope.


## Связь с архитектурным альбомом R05

[Альбом](../05-architecture/ARCHITECTURE_ALBUM.md) · [Компоненты](../05-architecture/COMPONENT_NAVIGATION.md) · [RTM](../05-architecture/ARCHITECTURE_TRACE.csv) · [Пробелы](../05-architecture/ARCHITECTURE_GAPS.md). Отличать реконструкцию исторического M1 от проектных представлений FULL.


## Связь с детальным проектированием R06

[LLD](../06-algorithms/DETAILED_DESIGN.md) · [Алгоритмы](../06-algorithms/ALGORITHM_REGISTER.csv) · [Контракты](../06-algorithms/API_CONTRACTS.md) · [CMP → код](../06-algorithms/CODE_COMPONENT_TRACE.csv). Проектные интерфейсы и статические декларации не являются доказательством реализации.


## R07 — информационное обеспечение

[Информационная архитектура](INFORMATION_ARCHITECTURE.md) · [RAG математика](RAG_MATHEMATICS.md) · [Управление корпусом](DATASET_GOVERNANCE.md) · [Оценивание](KNOWLEDGE_EVALUATION.md) · [Правила качества](DATA_QUALITY_RULES.csv) · [Заключение](../../reviews/EXP-07/REVIEW.md). 15/15 изолированных reference checks, не ALINA runtime.


## Связь с моделью угроз R08

[Модель угроз](../08-security/THREAT_MODEL.md) · [RTM ИБ](../08-security/SECURITY_TRACE.csv) · [Негативные тесты](../08-security/SECURITY_TEST_PLAN.csv) · [DevSecOps gates](../08-security/DEVSECOPS_GATES.md). Остаточные риски не приняты, новые runtime тесты не выполнены.


## Связь с демонстрационным MVP R09

[Обзор MVP](../09-mvp/MVP_IMPLEMENTATION.md) · [Quickstart](../09-mvp/QUICKSTART.md) · [Сценарий защиты](../09-mvp/DEMO_SCENARIO.md) · [Studio offline report](../09-mvp/STUDIO_OFFLINE_REPORT.json). Архивный M1 E2E и отдельная лаборатория Studio не смешиваются.


## Связь с испытаниями R10

[Результаты](../10-evaluation/TEST_RESULTS.md) · [Матрица квалификации](../10-evaluation/QUALIFICATION_MATRIX.csv) · [Открытые gates](../10-evaluation/QUALIFICATION_GAPS.csv). Архивный M1, Studio и новые HTTP smoke не заменяют полную приёмку.


## Связь с целевым Production R11

[Архитектура](../11-production/PRODUCTION_ARCHITECTURE.md) · [Дорожная карта](../11-production/MATURITY_ROADMAP.md) · [Трассировка](../11-production/MATURITY_TRACE.csv) · [WBS для расчёта](../11-production/WORK_PACKAGE_REGISTER.csv). Целевой проект; внедрение и промышленная приёмка не выполнены.


## Связь с экономикой R12

[Модель TCO](../12-economics/TCO_MODEL.md) · [Экономичная траектория](../12-economics/ECONOMY_PATH.md) · [Финансовая трасса](../12-economics/ECONOMIC_TRACE.csv). Плановые затраты и условная ценность, не утверждённая смета или измеренная окупаемость.


## Связь с учебной проверкой R13

[Карта 31 темы](../13-otus/OTUS_COVERAGE_MATRIX.csv) · [Вопросы преподавателя](../13-otus/TEACHER_DEFENSE_QUESTIONS.md) · [Заключение](../13-otus/TEACHER_REVIEW.md). Трассировка проекта, не официальная оценка.


## R15 — итоговый маршрут

[Маршрут всех этапов](../15-retrospective/PROJECT_ROUTE.md) · [Итоговое заключение](../15-retrospective/FINAL_CONCLUSION.md) · [Гейты сдачи](../15-retrospective/READINESS_GATES.md) · [Уроки](../15-retrospective/LESSONS_AND_REUSE.md) · [Дневники архитектора](../../ARCHITECT_DIARY.md) и [разработчика](../../DEVELOPMENT_DIARY.md).

18 сущностей, 13 правил качества; reference не runtime.

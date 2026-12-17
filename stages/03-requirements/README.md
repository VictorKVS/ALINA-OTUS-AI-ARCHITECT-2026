# 03. Системный анализ

[Главная](../../README.md) · [Дневник архитектора](../../ARCHITECT_DIARY.md) · [Дневник разработчика](../../DEVELOPMENT_DIARY.md)

**Действие:** SUB-20261216-151934-028363-03  
**Статус:** MATERIALS_FOUND / REVIEW_REQUIRED

## Цель
SRS, UC-SEC-001, требования и RTM.

## Артефакты
| ID | Материал | Состояние |
|---|---|---|
| ART-0003 | [demo/docs/defense/M1_BASELINE_20261213-164109-021531/M1_TRACEABILITY.md](../../sources/demo/docs/defense/M1_BASELINE_20261213-164109-021531/M1_TRACEABILITY.md) | Копия, содержание не проверено |
| ART-0004 | [demo/docs/defense/M1_BASELINE_20261213-164109-021531/M1_TRACEABILITY.csv](../../sources/demo/docs/defense/M1_BASELINE_20261213-164109-021531/M1_TRACEABILITY.csv) | Копия, содержание не проверено |
| ART-0088 | [mvp/docs/lld/AUTH_EVIDENCE_DESIGN_RTM_v0.1.csv](../../sources/mvp/docs/lld/AUTH_EVIDENCE_DESIGN_RTM_v0.1.csv) | Копия, содержание не проверено |

## Пробелы
- early/docs/requirements/PROJECT_CONCEPT.md — NOT_FOUND
- early/docs/requirements/SYSTEM_SCOPE.md — NOT_FOUND
- early/docs/requirements/RTM.md — NOT_FOUND

## Критерий приёмки
Связать требования с ADR, компонентами, тестами.

## Трассировка
- Архитектор: SUB-20261216-151934-028363-03 — обоснование, альтернативы, риски, ADR и критерий.
- Разработчик: SUB-20261216-151934-028363-03 — реализация, проверка, результат, evidence и следующий шаг.



## Вход системного анализа

[Кандидаты BA-CAND-01…07](../02-business/BUSINESS_REQUIREMENTS.csv) · [KPI и программа измерений](../02-business/KPI_AND_EXPERIMENT.md). Согласовать отображение на существующие BR/REQ/NFR, ADR, CMP, TEST и evidence; новые BA-ID не заменяют исторические требования.



## Ревизия R03 — системные требования

[SRS](SYSTEM_REQUIREMENTS.md) · [RTM](REQUIREMENTS_TRACEABILITY.csv) · [Критерии приёмки](ACCEPTANCE_CASES.csv) · [Бизнес → система](BUSINESS_TO_SYSTEM.csv) · [M1/FULL](SCOPE_MATRIX.md).

[Заключение](../../reviews/EXP-03/REVIEW.md).


## Связь с ТЗ и ADR R04

[ТЗ](../04-decisions/TECHNICAL_SPECIFICATION.md) · [Архитектурные решения](../04-decisions/ADR_NAVIGATION.md) · [RTM решений](../04-decisions/REQUIREMENT_ADR_TRACE.csv) · [Драйверы стоимости](../04-decisions/COST_DRIVERS.csv). Решения предложены, не приняты; историческое M1 evidence сохраняет исходный scope.


## Связь с архитектурным альбомом R05

[Альбом](../05-architecture/ARCHITECTURE_ALBUM.md) · [Компоненты](../05-architecture/COMPONENT_NAVIGATION.md) · [RTM](../05-architecture/ARCHITECTURE_TRACE.csv) · [Пробелы](../05-architecture/ARCHITECTURE_GAPS.md). Отличать реконструкцию исторического M1 от проектных представлений FULL.


## Связь с детальным проектированием R06

[LLD](../06-algorithms/DETAILED_DESIGN.md) · [Алгоритмы](../06-algorithms/ALGORITHM_REGISTER.csv) · [Контракты](../06-algorithms/API_CONTRACTS.md) · [CMP → код](../06-algorithms/CODE_COMPONENT_TRACE.csv). Проектные интерфейсы и статические декларации не являются доказательством реализации.


## Связь с информационным обеспечением R07

[Информационная архитектура](../07-knowledge/INFORMATION_ARCHITECTURE.md) · [Data trace](../07-knowledge/DATA_LINEAGE_TRACE.csv) · [Качество/оценка](../07-knowledge/KNOWLEDGE_EVALUATION.md) · [Governance](../07-knowledge/DATASET_GOVERNANCE.md). Reference checks не заменяют runtime qualification.


## Связь с моделью угроз R08

[Модель угроз](../08-security/THREAT_MODEL.md) · [RTM ИБ](../08-security/SECURITY_TRACE.csv) · [Негативные тесты](../08-security/SECURITY_TEST_PLAN.csv) · [DevSecOps gates](../08-security/DEVSECOPS_GATES.md). Остаточные риски не приняты, новые runtime тесты не выполнены.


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

22 FR + 12 NFR, 34 проектных кейса; требования не приняты автоматически.

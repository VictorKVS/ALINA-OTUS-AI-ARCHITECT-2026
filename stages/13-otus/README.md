# 13. Соответствие программе OTUS

[Главная](../../README.md) · [Дневник архитектора](../../ARCHITECT_DIARY.md) · [Дневник разработчика](../../DEVELOPMENT_DIARY.md)

**Действие:** SUB-20261216-151934-028363-13  
**Статус:** MATERIALS_FOUND / REVIEW_REQUIRED

## Цель
31 занятие, требования курса, доказательства.

## Артефакты
| ID | Материал | Состояние |
|---|---|---|
| ART-0003 | [demo/docs/defense/M1_BASELINE_20261213-164109-021531/M1_TRACEABILITY.md](../../sources/demo/docs/defense/M1_BASELINE_20261213-164109-021531/M1_TRACEABILITY.md) | Копия, содержание не проверено |
| ART-0004 | [demo/docs/defense/M1_BASELINE_20261213-164109-021531/M1_TRACEABILITY.csv](../../sources/demo/docs/defense/M1_BASELINE_20261213-164109-021531/M1_TRACEABILITY.csv) | Копия, содержание не проверено |
| ART-0089 | [audit/OTUS_ENGINEERING_REVIEW.md](../../sources/audit/OTUS_ENGINEERING_REVIEW.md) | Копия, содержание не проверено |
| ART-0090 | [audit/GOST_LITERATURE_REVIEW.md](../../sources/audit/GOST_LITERATURE_REVIEW.md) | Копия, содержание не проверено |

## Пробелы
- early/docs/requirements/RTM.md — NOT_FOUND

## Критерий приёмки
Сверить с первичными материалами и заданием.

## Трассировка
- Архитектор: SUB-20261216-151934-028363-13 — обоснование, альтернативы, риски, ADR и критерий.
- Разработчик: SUB-20261216-151934-028363-13 — реализация, проверка, результат, evidence и следующий шаг.

[Матрица 31 занятия](OTUS_31.md)



## Связь с системным анализом R03

[Системные требования](../03-requirements/SYSTEM_REQUIREMENTS.md) · [RTM](../03-requirements/REQUIREMENTS_TRACEABILITY.csv) · [Критерии приёмки](../03-requirements/ACCEPTANCE_CASES.csv) · [M1/FULL](../03-requirements/SCOPE_MATRIX.md). Статус: проектные критерии, не новые результаты испытаний.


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


## Связь с демонстрационным MVP R09

[Обзор MVP](../09-mvp/MVP_IMPLEMENTATION.md) · [Quickstart](../09-mvp/QUICKSTART.md) · [Сценарий защиты](../09-mvp/DEMO_SCENARIO.md) · [Studio offline report](../09-mvp/STUDIO_OFFLINE_REPORT.json). Архивный M1 E2E и отдельная лаборатория Studio не смешиваются.


## Связь с испытаниями R10

[Результаты](../10-evaluation/TEST_RESULTS.md) · [Матрица квалификации](../10-evaluation/QUALIFICATION_MATRIX.csv) · [Открытые gates](../10-evaluation/QUALIFICATION_GAPS.csv). Архивный M1, Studio и новые HTTP smoke не заменяют полную приёмку.


## Связь с целевым Production R11

[Архитектура](../11-production/PRODUCTION_ARCHITECTURE.md) · [Дорожная карта](../11-production/MATURITY_ROADMAP.md) · [Трассировка](../11-production/MATURITY_TRACE.csv) · [WBS для расчёта](../11-production/WORK_PACKAGE_REGISTER.csv). Целевой проект; внедрение и промышленная приёмка не выполнены.


## Связь с экономикой R12

[Модель TCO](../12-economics/TCO_MODEL.md) · [Экономичная траектория](../12-economics/ECONOMY_PATH.md) · [Финансовая трасса](../12-economics/ECONOMIC_TRACE.csv). Плановые затраты и условная ценность, не утверждённая смета или измеренная окупаемость.


## R13 — соответствие учебной программе

[Проверка преподавателя](TEACHER_REVIEW.md) · [31 тема](OTUS_COVERAGE_MATRIX.csv) · [31 вопрос для защиты](TEACHER_DEFENSE_QUESTIONS.md) · [Источники](COURSE_SOURCE_REGISTER.csv) · [Остаток первоисточников](COURSE_PRIMARY_SOURCE_REQUESTS.csv) · [Model Card](MODEL_CARD.md) · [FinOps U30](FINOPS_OVERRUN_EXERCISE.md) · [U20](PRACTICE_U20.md) · [Заключение](../../reviews/EXP-13/REVIEW.md).

31 тема сопоставлена с проектом; не утверждение полного прохождения или Production readiness.


## EXP-14 — пакет защиты

2026-12-16T23:03:02.739050+03:00

[Старт защиты](../../stages/14-defense/START_HERE.md) · [Презентация](../../stages/14-defense/presentation/ALINA_DEFENSE_R14.pptx) · [Доклад](../../stages/14-defense/DEFENSE_GUIDE.md) · [Запуск](../../stages/14-defense/DEMO_RUNBOOK.md) · [Трассировка](../../stages/14-defense/SLIDE_TRACE.csv)

Кандидат защиты: 14 слайдов, 10 минут, отдельные offline/site/Studio режимы; проверка презентации структурная, новый runtime не запускался. Связь с обоими дневниками и матрицей курса. Следующий этап R15.


## R15 — итоговый маршрут

[Маршрут всех этапов](../15-retrospective/PROJECT_ROUTE.md) · [Итоговое заключение](../15-retrospective/FINAL_CONCLUSION.md) · [Гейты сдачи](../15-retrospective/READINESS_GATES.md) · [Уроки](../15-retrospective/LESSONS_AND_REUSE.md) · [Дневники архитектора](../../ARCHITECT_DIARY.md) и [разработчика](../../DEVELOPMENT_DIARY.md).

31 тема в производной карте; первичные уроки и рубрика не сверены полностью.

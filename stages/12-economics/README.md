# 12. Экономика и стоимость зрелости

[Главная](../../README.md) · [Дневник архитектора](../../ARCHITECT_DIARY.md) · [Дневник разработчика](../../DEVELOPMENT_DIARY.md)

**Действие:** SUB-20261216-151934-028363-12  
**Статус:** ECONOMIC_DOCUMENTATION_COMPLETE / SCENARIO_MODEL_PASS / MARKET_PARTIAL / REVIEW_REQUIRED

**Начать с [итогового экономического обоснования](ECONOMICS_DEFENSE.md).**

## Цель
TCO, FinOps, трудозатраты, инфраструктура.

## Артефакты
| ID | Материал | Состояние |
|---|---|---|
| ART-0005 | [demo/docs/defense/M1_BASELINE_20261213-164109-021531/M1_M5_ROADMAP.md](../../sources/demo/docs/defense/M1_BASELINE_20261213-164109-021531/M1_M5_ROADMAP.md) | Копия, содержание не проверено |
| ART-0086 | [mvp/docs/architecture/ALINA_POSTGRESQL_PERFORMANCE_v0.1.md](../../sources/mvp/docs/architecture/ALINA_POSTGRESQL_PERFORMANCE_v0.1.md) | Копия, содержание не проверено |

## Пробелы
- early/docs/economics/TCO_MODEL.md — NOT_FOUND

## Критерий приёмки
Заполнить расчёт параметрами и подтверждёнными ставками.

## Трассировка
- Архитектор: SUB-20261216-151934-028363-12 — обоснование, альтернативы, риски, ADR и критерий.
- Разработчик: SUB-20261216-151934-028363-12 — реализация, проверка, результат, evidence и следующий шаг.

[Расчёт стоимости зрелости](COST_MODEL.md)



## Вход экономического расчёта EXP-01-02

[Программа измерений KPI-01/08 и формула ценности](../02-business/KPI_AND_EXPERIMENT.md). Пример расчёта является только сценарием; фактические объёмы, ставки, затраты и стоимость M2–M5 требуют согласования.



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


## R12 — стоимость перехода от M1 к Production/FULL

[Модель TCO](TCO_MODEL.md) · [Экономичный вариант](ECONOMY_PATH.md) · [Бизнес-ценность и FinOps](BUSINESS_VALUE_AND_FINOPS.md) · [Параметры](model/ASSUMPTIONS.json) · [Все расчёты](model/results/MATURITY_COSTS.csv) · [Заключение](../../reviews/EXP-12/REVIEW.md). Сценарные оценки, не фактическая смета.


## Связь с учебной проверкой R13

[Карта 31 темы](../13-otus/OTUS_COVERAGE_MATRIX.csv) · [Вопросы преподавателя](../13-otus/TEACHER_DEFENSE_QUESTIONS.md) · [Заключение](../13-otus/TEACHER_REVIEW.md). Трассировка проекта, не официальная оценка.


## R15 — итоговый маршрут

[Маршрут всех этапов](../15-retrospective/PROJECT_ROUTE.md) · [Итоговое заключение](../15-retrospective/FINAL_CONCLUSION.md) · [Гейты сдачи](../15-retrospective/READINESS_GATES.md) · [Уроки](../15-retrospective/LESSONS_AND_REUSE.md) · [Дневники архитектора](../../ARCHITECT_DIARY.md) и [разработчика](../../DEVELOPMENT_DIARY.md).

3 сценария; 65/65 арифметических проверок, не утверждённая смета.

## R18.3 — коммерческое обоснование

[Бизнес-кейс и критерии проверки](BUSINESS_CASE_R18.md) · [Калькулятор](business_case/business_case.py) · [Unit economics 36 сценариев](business_case/results/UNIT_ECONOMICS_36.csv) · [Стресс-сценарии](business_case/results/M4_STRESS_CASES.csv). Все исходные предположения R12 сохранены; R18 добавляет удельные затраты, масштабирование ценности и отрицательные сценарии, а не новый утверждённый бюджет.


### R18.3 — рыночный срез 22.12.2026 и паспорта формул
[Рыночный срез](MARKET_RESEARCH_R18.md) · [Реестр формул](FORMULA_REGISTER_R18.md) · [Параметры](market_20261222/PRICE_INPUTS.json).


## Связь с Product Management

[Дашборд продуктовой экономики](../02-business/product_management/PRODUCT_DASHBOARD.html) использует R12 MATURITY_COSTS и ASSUMPTIONS; разделяет клиентский TCO, экономический эффект, прайсы конкурентов и независимые гипотезы выручки поставщика. [Методика](../02-business/product_management/PRODUCT_MANAGEMENT.md). 36/36 сверка расчётов по четырём метрикам; рыночная квалификация не завершена.


### Экономика поставщика PM.1

[Методика CVP/TDABC и параметры](../02-business/product_management/VENDOR_ECONOMICS_METHOD.md): отдельный субъект по отношению к TCO заказчика. Ставки R12 остаются плановыми. 18 примитивных входов, источник, статус и единица; тестовые данные маркированы. Не суммировать общие и индивидуальные трудозатраты дважды.

## Итог экономического блока

[Краткое экономическое обоснование для защиты](ECONOMICS_DEFENSE.md) — основной вход к материалам R12/R18 и Product Management. Модель и документация завершены в учебном scope; фактическая окупаемость, полная рыночная квалификация и согласование преподавателя не подтверждены.

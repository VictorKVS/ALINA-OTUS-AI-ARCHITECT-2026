# 11. Целевая промышленная архитектура

[Главная](../../README.md) · [Дневник архитектора](../../ARCHITECT_DIARY.md) · [Дневник разработчика](../../DEVELOPMENT_DIARY.md)

**Действие:** SUB-20261216-151934-028363-11  
**Статус:** MATERIALS_FOUND / REVIEW_REQUIRED

## Цель
FULL, M2–M5, HA/DR, эксплуатация, LLMOps.

## Артефакты
| ID | Материал | Состояние |
|---|---|---|
| ART-0005 | [demo/docs/defense/M1_BASELINE_20261213-164109-021531/M1_M5_ROADMAP.md](../../sources/demo/docs/defense/M1_BASELINE_20261213-164109-021531/M1_M5_ROADMAP.md) | Копия, содержание не проверено |
| ART-0052 | [demo/releases/ALINA_STUDIO_V04_20261213-214327-395211/training_preflight_inventory.json](../../sources/demo/releases/ALINA_STUDIO_V04_20261213-214327-395211/training_preflight_inventory.json) | Копия, содержание не проверено |
| ART-0084 | [mvp/docs/architecture/ALINA_BUILD_ARCHITECTURE_v0.1.md](../../sources/mvp/docs/architecture/ALINA_BUILD_ARCHITECTURE_v0.1.md) | Копия, содержание не проверено |
| ART-0086 | [mvp/docs/architecture/ALINA_POSTGRESQL_PERFORMANCE_v0.1.md](../../sources/mvp/docs/architecture/ALINA_POSTGRESQL_PERFORMANCE_v0.1.md) | Копия, содержание не проверено |

## Пробелы
- early/docs/requirements/SYSTEM_SCOPE.md — NOT_FOUND
- early/docs/architecture/ARCHITECTURE.md — NOT_FOUND
- design/docs/architecture/ALINA_C4_L1_L2_FULL_MVP_v0.1.md — NOT_FOUND
- design/docs/architecture/ALINA_PROGRAM_BLOCKS_AND_BUILD_PLAN_v0.1.md — NOT_FOUND
- design/docs/architecture/FATHER_ALINA_L3_SEQUENCE_DFD_ER_DEPLOYMENT_v0.1.md — NOT_FOUND

## Критерий приёмки
Сверить roadmap, определить переходы и критерии зрелости.

## Трассировка
- Архитектор: SUB-20261216-151934-028363-11 — обоснование, альтернативы, риски, ADR и критерий.
- Разработчик: SUB-20261216-151934-028363-11 — реализация, проверка, результат, evidence и следующий шаг.

[Сравнение MVP и FULL](MVP_FULL.md)



## Уточнённые источники EXP-00-02

Найдены замороженные версии архитектурных документов с совпадающими историческими контрольными суммами:
- [ART-0036](../../sources/demo/docs/defense/M1_BASELINE_20261213-164109-021531/source_snapshot/docs/architecture/ALINA_C4_L1_L2_FULL_MVP_v0.1.md): FULL/MVP C4.
- [ART-0037](../../sources/demo/docs/defense/M1_BASELINE_20261213-164109-021531/source_snapshot/docs/architecture/ALINA_PROGRAM_BLOCKS_AND_BUILD_PLAN_v0.1.md): программные блоки, план сборки.
- [ART-0039](../../sources/demo/docs/defense/M1_BASELINE_20261213-164109-021531/source_snapshot/docs/architecture/FATHER_ALINA_L3_SEQUENCE_DFD_ER_DEPLOYMENT_v0.1.md): L3, DFD, Sequence, ER, Deployment.
- [ART-0005](../../sources/demo/docs/defense/M1_BASELINE_20261213-164109-021531/M1_M5_ROADMAP.md): существующая дорожная карта M1–M5. Именно она задаёт названия и содержание уровней; рабочие шаблоны подлежат согласованию с ней.

[Паспорт и границы](../00-passport/PROJECT_PASSPORT.md). Полная экспертиза схем ещё не выполнена.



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


## R11 — проект промышленной эксплуатации

[Production architecture](PRODUCTION_ARCHITECTURE.md) · [Maturity/WBS](MATURITY_ROADMAP.md) · [Work packages](WORK_PACKAGE_REGISTER.csv) · [Sizing](CAPACITY_PLAN.md) · [MLOps/LLMOps](LLMOPS_AND_GOVERNANCE.md) · [CI/CD и IaC](DELIVERY_AND_OPERATIONS.md) · [SRE/HA/DR](SRE_HA_DR.md) · [Технологический радар](TECHNOLOGY_ALTERNATIVES.md) · [Заключение](../../reviews/EXP-11/REVIEW.md).


## Связь с экономикой R12

[Модель TCO](../12-economics/TCO_MODEL.md) · [Экономичная траектория](../12-economics/ECONOMY_PATH.md) · [Финансовая трасса](../12-economics/ECONOMIC_TRACE.csv). Плановые затраты и условная ценность, не утверждённая смета или измеренная окупаемость.


## Связь с учебной проверкой R13

[Карта 31 темы](../13-otus/OTUS_COVERAGE_MATRIX.csv) · [Вопросы преподавателя](../13-otus/TEACHER_DEFENSE_QUESTIONS.md) · [Заключение](../13-otus/TEACHER_REVIEW.md). Трассировка проекта, не официальная оценка.


## R15 — итоговый маршрут

[Маршрут всех этапов](../15-retrospective/PROJECT_ROUTE.md) · [Итоговое заключение](../15-retrospective/FINAL_CONCLUSION.md) · [Гейты сдачи](../15-retrospective/READINESS_GATES.md) · [Уроки](../15-retrospective/LESSONS_AND_REUSE.md) · [Дневники архитектора](../../ARCHITECT_DIARY.md) и [разработчика](../../DEVELOPMENT_DIARY.md).

18 продуктовых WP и 8 открытых эксплуатационных gates.

## 23.12.2026 — развитие после сдачи MVP
[ALINA Agent Lab — концепция проектирования и испытаний эффективных агентов](AGENT_LAB_CONCEPT.md). Владелец согласовал направление, но приоритет — сдача текущего MVP. Стенд и автоматизированное совершенствование конфигураций DESIGN_ONLY / POST_DEFENSE; переиспользуют CMP10–20 и связанные контуры, не новые обязательные модули текущей сдачи. 

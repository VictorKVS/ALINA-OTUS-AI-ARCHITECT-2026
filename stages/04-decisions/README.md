# 04. Архитектурные решения

[Главная](../../README.md) · [Дневник архитектора](../../ARCHITECT_DIARY.md) · [Дневник разработчика](../../DEVELOPMENT_DIARY.md)

**Действие:** SUB-20261216-151934-028363-04  
**Статус:** MATERIALS_FOUND / REVIEW_REQUIRED

## Цель
ADR, сравнение альтернатив, критерии выбора.

## Артефакты
| ID | Материал | Состояние |
|---|---|---|
| ART-0082 | [demo/docs/engineering/cmp13/ADR-DEMO-CMP13-001.md](../../sources/demo/docs/engineering/cmp13/ADR-DEMO-CMP13-001.md) | Копия, содержание не проверено |

## Пробелы
- early/docs/architecture/adr/ADR_REGISTER.md — NOT_FOUND
- early/docs/audit/DEFECT_REGISTER_001.csv — NOT_FOUND

## Критерий приёмки
Устранить расхождения ADR и зафиксировать принятые решения.

## Трассировка
- Архитектор: SUB-20261216-151934-028363-04 — обоснование, альтернативы, риски, ADR и критерий.
- Разработчик: SUB-20261216-151934-028363-04 — реализация, проверка, результат, evidence и следующий шаг.



## Связь с системным анализом R03

[Системные требования](../03-requirements/SYSTEM_REQUIREMENTS.md) · [RTM](../03-requirements/REQUIREMENTS_TRACEABILITY.csv) · [Критерии приёмки](../03-requirements/ACCEPTANCE_CASES.csv) · [M1/FULL](../03-requirements/SCOPE_MATRIX.md). Статус: проектные критерии, не новые результаты испытаний.


## R04 — ТЗ и решения

[ТЗ](TECHNICAL_SPECIFICATION.md) · [Реестр требований ТЗ](TZ_REQUIREMENTS.csv) · [Альтернативы и решения](ADR_NAVIGATION.md) · [RTM решений](REQUIREMENT_ADR_TRACE.csv) · [Драйверы стоимости](COST_DRIVERS.csv) · [Заключение](../../reviews/EXP-04/REVIEW.md).

12 ADR-кандидатов; все 34 SR связаны. Принятых новых ADR и проведённых испытаний нет.


## Связь с архитектурным альбомом R05

[Альбом](../05-architecture/ARCHITECTURE_ALBUM.md) · [Компоненты](../05-architecture/COMPONENT_NAVIGATION.md) · [RTM](../05-architecture/ARCHITECTURE_TRACE.csv) · [Пробелы](../05-architecture/ARCHITECTURE_GAPS.md). Отличать реконструкцию исторического M1 от проектных представлений FULL.


## Связь с детальным проектированием R06

[LLD](../06-algorithms/DETAILED_DESIGN.md) · [Алгоритмы](../06-algorithms/ALGORITHM_REGISTER.csv) · [Контракты](../06-algorithms/API_CONTRACTS.md) · [CMP → код](../06-algorithms/CODE_COMPONENT_TRACE.csv). Проектные интерфейсы и статические декларации не являются доказательством реализации.


## Связь с информационным обеспечением R07

[Информационная архитектура](../07-knowledge/INFORMATION_ARCHITECTURE.md) · [Data trace](../07-knowledge/DATA_LINEAGE_TRACE.csv) · [Качество/оценка](../07-knowledge/KNOWLEDGE_EVALUATION.md) · [Governance](../07-knowledge/DATASET_GOVERNANCE.md). Reference checks не заменяют runtime qualification.


## Связь с моделью угроз R08

[Модель угроз](../08-security/THREAT_MODEL.md) · [RTM ИБ](../08-security/SECURITY_TRACE.csv) · [Негативные тесты](../08-security/SECURITY_TEST_PLAN.csv) · [DevSecOps gates](../08-security/DEVSECOPS_GATES.md). Остаточные риски не приняты, новые runtime тесты не выполнены.


## Связь с целевым Production R11

[Архитектура](../11-production/PRODUCTION_ARCHITECTURE.md) · [Дорожная карта](../11-production/MATURITY_ROADMAP.md) · [Трассировка](../11-production/MATURITY_TRACE.csv) · [WBS для расчёта](../11-production/WORK_PACKAGE_REGISTER.csv). Целевой проект; внедрение и промышленная приёмка не выполнены.


## Связь с экономикой R12

[Модель TCO](../12-economics/TCO_MODEL.md) · [Экономичная траектория](../12-economics/ECONOMY_PATH.md) · [Финансовая трасса](../12-economics/ECONOMIC_TRACE.csv). Плановые затраты и условная ценность, не утверждённая смета или измеренная окупаемость.


## Связь с учебной проверкой R13

[Карта 31 темы](../13-otus/OTUS_COVERAGE_MATRIX.csv) · [Вопросы преподавателя](../13-otus/TEACHER_DEFENSE_QUESTIONS.md) · [Заключение](../13-otus/TEACHER_REVIEW.md). Трассировка проекта, не официальная оценка.


## R15 — итоговый маршрут

[Маршрут всех этапов](../15-retrospective/PROJECT_ROUTE.md) · [Итоговое заключение](../15-retrospective/FINAL_CONCLUSION.md) · [Гейты сдачи](../15-retrospective/READINESS_GATES.md) · [Уроки](../15-retrospective/LESSONS_AND_REUSE.md) · [Дневники архитектора](../../ARCHITECT_DIARY.md) и [разработчика](../../DEVELOPMENT_DIARY.md).

12 решений-кандидатов с альтернативами, критериями и cost drivers.

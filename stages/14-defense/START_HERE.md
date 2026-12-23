# ALINA — маршрут преподавателя

[Главная проекта](../../README.md) · [Архитектор](../../ARCHITECT_DIARY.md) · [Разработчик](../../DEVELOPMENT_DIARY.md)

**Начните с [единого пакета исправлений и доказательств](TEACHER_PACKET.md).** [Краткий актуальный доклад](DEFENSE_CURRENT_TALK.md).

**Актуальная сдача R18–R21:** [сценарий демонстрации](DEMO_CURRENT_MVP.md) · [проверенная архитектура и доказательства](../../reviews/EXP-21/MVP_ARCHITECTURE_AUDIT.md) · [реестр замечаний](../../reviews/EXP-18/TEACHER_FINDINGS.csv). Ниже — исторические материалы R14 и последующие дополнения.

Для исторического обзора используйте [презентацию R14 (14 слайдов)](presentation/ALINA_DEFENSE_R14.pptx) и [исходный 10-минутный доклад R14](DEFENSE_GUIDE.md). [Исторический запуск Studio](DEMO_RUNBOOK.md) · [Чек-лист](DEFENSE_CHECKLIST.md) · [Источники слайдов](SLIDE_TRACE.csv).

| Что проверить | Раздел |
|---|---|
| Постановка задачи и ценность | [Паспорт](../00-passport/PROJECT_PASSPORT.md), [бизнес-анализ](../02-business/BUSINESS_ANALYSIS.md) |
| Реализация требований | [Системные требования](../03-requirements/SYSTEM_REQUIREMENTS.md), [ADR](../04-decisions/ADR_REGISTER.csv), [схемы](../05-architecture/ARCHITECTURE_ALBUM.md), [LLD](../06-algorithms/DETAILED_DESIGN.md) |
| Безопасность | [Threat model](../08-security/THREAT_MODEL.md), [trace](../08-security/SECURITY_TRACE.csv) |
| Что реально проверено | [MVP](../09-mvp/MVP_IMPLEMENTATION.md), [испытания](../10-evaluation/TEST_RESULTS.md), [evidence](../10-evaluation/EVIDENCE_REGISTER.csv) |
| От MVP до Production | [Архитектура](../11-production/PRODUCTION_ARCHITECTURE.md), [дорожная карта](../11-production/MATURITY_ROADMAP.md), [TCO](../12-economics/TCO_MODEL.md) |
| Соответствие курсу | [Матрица](../13-otus/OTUS_COVERAGE_MATRIX.csv), [экспертиза](../13-otus/TEACHER_REVIEW.md), [вопросы](../13-otus/TEACHER_DEFENSE_QUESTIONS.md) |
| Итоги | [Ретроспектива — черновик до R15](../15-retrospective/RETROSPECTIVE.md) |

Статус: кандидат для локального review. Статические ссылки и хеши не заменяют ревью содержания, квалификацию или разрешение публикации.


## Итоговая ревизия R15

[Заключение](../15-retrospective/FINAL_CONCLUSION.md) · [Маршрут](../15-retrospective/PROJECT_ROUTE.md) · [Гейты](../15-retrospective/READINESS_GATES.md). Слайд 14 фиксирует R14; R15 дополняет его без изменения замороженной презентации и исходной трассы.

## R18 — маршрут проверки замечаний

[Живой MVP (новый кандидат)](../../mvp/graphrag/README.md) · [план изменений](../../reviews/EXP-18/CHANGE_PLAN.md). [R18 live 5/5](../../reviews/EXP-18/R18_02_LIVE_ACCEPTANCE.md) уже получен; не заявлять повтор исторического M1. [R19 live](../../reviews/EXP-19/BENCHMARK_ANALYSIS.md), [R20](../../reviews/EXP-20/PROMPT_RESULT.md), [R21 controlled 76/76](../../reviews/EXP-21/REGRESSION_RESULT.md) — отдельные наборы.

## R18.3 — коммерческий бизнес-кейс для защиты

[Открыть расчёт предприятия и чувствительность](../12-economics/BUSINESS_CASE_R18.md). Показать условный BASE M4 кейс и отдельно отрицательный сценарий низкого использования. Различать OPEX/запрос, OPEX/принятую справку, TCO/справку и ценность труда. Не выдавать сценарный ROI за наблюдение; лабораторные R18.2 security tests не подтверждают корпоративную нагрузку.


### R18.3 — рыночный срез 22.12.2026 и паспорта формул
[Текущие цены и этапы](../12-economics/MARKET_RESEARCH_R18.md) · [Реестр формул](../12-economics/FORMULA_REGISTER_R18.md). Показывать открытые цены отдельно от допущений и не выдавать экономическую ценность за денежный ROI.


## Product Management — демонстрация рыночного и коммерческого контекста

[Продуктовый дашборд](../02-business/product_management/PRODUCT_DASHBOARD.html) — открыть локально после pull. [Методика](../02-business/product_management/PRODUCT_MANAGEMENT.md). Сравнить разные классы продуктов, выбрать M4/BASE/Enterprise и изменить использование. Не считать цену подписки аналогом защищённой системы, не утверждать неподтверждённое превосходство.

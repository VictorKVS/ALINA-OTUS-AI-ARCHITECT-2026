# ALINA — итоговое инженерное заключение R15

[Главная](../../README.md) · [Маршрут](PROJECT_ROUTE.md) · [Доказательства](RESULTS_EVIDENCE.csv) · [Открытые условия](READINESS_GATES.md) · [Перенос опыта](LESSONS_AND_REUSE.md) · [Защита](../14-defense/START_HERE.md)

**Статус:** FINAL_LOCAL_SUBMISSION_CANDIDATE_REVIEW_REQUIRED. Дата сборки: 2026-12-16T23:07:54.691639+03:00.

## 1. Задача и принятое ограничение
ALINA предназначена для подготовки черновиков аналитических ответов на основе разрешённых корпоративных источников, с происхождением доказательств, политикой доступа и контролем эксперта. Ценность — сокращение трудоёмкости поиска и проверки; она остаётся гипотезой. Выбрана ограниченная учебная демонстрация M1 вместо заявления о готовности корпоративного Production. Отдельно Studio V04: интерфейс и лабораторные функции, не эквивалент M1 E2E.

Источники: [паспорт](../00-passport/PROJECT_PASSPORT.md), [бизнес-анализ](../02-business/BUSINESS_ANALYSIS.md), [MVP](../09-mvp/QUICKSTART.md).

## 2. Что спроектировано
22 компонента, 34 системных требований, 12 ADR-кандидатов, архитектурные представления и детальные контракты. Дорожная карта 18 продуктовых рабочих пакетов M2–M5, sizing, эксплуатация, MLOps/LLMOps, DevSecOps и экономика. Это проектные артефакты, а не доказанная реализация всех компонентов. ADR и требования требуют согласования; сравнение технологий — задача экспериментов.

[Архитектура](../05-architecture/ARCHITECTURE_ALBUM.md) · [ADR](../04-decisions/ADR_REGISTER.csv) · [Production](../11-production/MATURITY_ROADMAP.md).

## 3. Что доказано испытаниями

| Набор | Результат | Граница доказательства |
|---|---:|---|
| [M1_HISTORICAL](../../sources/demo/docs/defense/M1_BASELINE_20261213-164109-021531/evidence/m1_final_report.json) | 14/14; PASS | Archived synthetic sequential E2E, real local models/HTTP; not rerun in R10; CASE_COUNTS_MATCH |
| [CMP04_HISTORICAL](../../sources/demo/docs/defense/M1_BASELINE_20261213-164109-021531/evidence/cmp04_m1_report.json) | 15/15; PASS | Archived document processing, OCR and candidate extraction; separate suite; CASE_COUNTS_MATCH |
| [CMP13_HISTORICAL](../../sources/demo/docs/defense/M1_BASELINE_20261213-164109-021531/evidence/cmp13_http_retest_report.json) | 65/65; PASS (summary only) | Archived HTTP retest; distinct scope; SUMMARY_ONLY_OR_PARTIAL_LIST |
| [STUDIO_HISTORICAL](../../sources/demo/releases/ALINA_STUDIO_V04_20261213-214327-395211/evidence/studio_v04_acceptance_report.json) | 25/25; PASS | Frozen Studio acceptance report; actual archive status, not current browser test; CASE_COUNTS_MATCH |
| [STUDIO_R09](../../stages/09-mvp/STUDIO_OFFLINE_REPORT.json) | 26/26; PASS | R09 deterministic frozen Studio functions, no inference; CASE_COUNTS_MATCH |
| [DATA_REFERENCE_R07](../../stages/07-knowledge/reference/REFERENCE_CHECK_REPORT.json) | 15/15; NOT_STATED | Synthetic independent reference only; SUMMARY_ONLY_OR_PARTIAL_LIST |
| [SECURITY_REFERENCE_R08](../../stages/08-security/reference/SECURITY_REFERENCE_REPORT.json) | 13/13; NOT_STATED | Synthetic independent reference only; SUMMARY_ONLY_OR_PARTIAL_LIST |
| [HTTP R10](../10-evaluation/HTTP_SMOKE_REPORT.json) | 38/38 PASS | фактический loopback smoke, без браузера |
| [Studio R10 repeat](../10-evaluation/HTTP_SMOKE_REPORT.json) | 26/26 PASS | повтор deterministic функций, без inference |

Наборы пересекаются и различаются по смыслу: числа не суммировать, проценты покрытия не выводить. Архивный M1 14/14 не является новым полным retest. Архив CMP13 65/65 — отчёт-сводка, не 65 поимённо повторённых тестов. Референсные проверки данных и ИБ не являются испытаниями ALINA runtime.

## 4. Чего не доказано
34 полных системных кейса, 17 runtime security кейсов, 9 квалификационных gaps, 7 учебных gaps и 8 операционных gates остаются открыты. Эти реестры перекрываются; не суммировать их как независимые дефекты. Не подтверждены текущий полноценный M1 E2E, браузерная приёмка, live inference Studio, обучение, benchmark, superiority GraphRAG, CI/CD, HA/DR, независимая квалификация, фактическое внедрение и экономический эффект. Отдельно 31 производная тема OTUS; 30 оригинальных уроков не верифицированы и официальная рубрика не получена.

## 5. Стоимость развития: базовый сценарий, ₽

| Зрелость | Дополнительные затраты этапа | Накопленные инвестиции от M1 |
|---|---:|---:|
| M2 — пилот | 8 047 700 | 8 047 700 |
| M3 — управление знаниями/агентами | 5 840 160 | 13 887 860 |
| M4 — Production Core | 15 229 680 | 29 117 540 |
| M5 — FULL | 10 444 300 | 39 561 840 |

| Цель | OPEX/месяц | TCO после достижения цели, 36 месяцев |
|---|---:|---:|
| M4 | 1 066 661 | 67 517 336 |
| M5 | 1 505 726 | 93 767 976 |

[Модель TCO](../12-economics/TCO_MODEL.md): 65/65 арифметических проверок. Исторический труд M1 не оценён, бюджет не утверждён, цены и ресурсы сценарные; фактическая стоимость и ROI неизвестны. FinOps U30 — гипотеза, не измеренная экономия.

## 6. Итог разработки и внедрения
Разработка доказала возможность ограниченной демонстрации на исследовательском стенде (архивные отчёты и отдельно повторяемые узкие проверки). Полный контур описан и имеет план развития, но пилот у заказчика и промышленное внедрение не подтверждены. Поэтому заключение о бизнес-эффекте, эксплуатационной экономии, применимости для КИИ/ГИС и промышленной безопасности не выдаётся. Для M2 нужны одобренные границы, интервью, полноценный retest, качество на gold corpus и security tests; для M3 — governance/revoke и контракты управляемого агента; для M4 — signed build, SLO/DR/стоимость; для M5 — независимая квалификация.

## 7. Итог для следующих проектов FATHER / ALINA / OSINT
Переносим прежде всего доказательный процесс: паспорт → требования → альтернативы → схемы → контракты → код → тест → evidence → стоимость → решение. Переиспользование исполняемых модулей допускается только после проверки лицензии, исходников, зависимостей, интерфейсов, политики доступа, данных и актуальных испытаний в новом контексте. [Реестр рекомендаций](REUSE_REGISTER.csv).

## 8. Решение этапа
Кандидат к локальной проверке и защите, **не разрешение публикации, не оценка преподавателя, не Production**. Сценарий защиты и презентация сохранены, но реальный показ и визуальная проверка локального PowerPoint не зафиксированы. Первоочередная задача: [гейты сдачи](READINESS_GATES.md). Исходный R14 черновик итогов [сохранён неизменным](RETROSPECTIVE.md) для проверки хешей 14-го слайда; настоящий документ его дополняет.

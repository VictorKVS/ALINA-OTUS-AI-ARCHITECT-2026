# Защита ALINA — 10 минут

[Навигация](README.md) · [Презентация](presentation/ALINA_DEFENSE_R14.pptx) · [Демонстрация](DEMO_RUNBOOK.md) · [Вопросы преподавателя](../13-otus/TEACHER_DEFENSE_QUESTIONS.md)

По каждому слайду есть проверяемые пути исходных документов. См. [SLIDE_TRACE](SLIDE_TRACE.csv). Не складывать результаты разных suite, не называть расчёт бюджетом.

## 1. ALINA — 0:00–0:25
Представить цель: защищённая система корпоративных знаний, MVP и целевой проект.

Источники: [PROJECT_PASSPORT.md](../../stages/00-passport/PROJECT_PASSPORT.md)

## 2. Задача: ответ с проверяемыми источниками — 0:25–0:55
Объяснить проблему, пользователя, ценность как гипотезу и эксперта как владельца решения.

Источники: [BUSINESS_ANALYSIS.md](../../stages/02-business/BUSINESS_ANALYSIS.md) · [SYSTEM_REQUIREMENTS.md](../../stages/03-requirements/SYSTEM_REQUIREMENTS.md)

## 3. Три контура с разной зрелостью — 0:55–1:30
M1 — архивный узкий E2E; Studio — отдельный интерфейс; FULL — цель, а не работающий Production.

Источники: [MVP_IMPLEMENTATION.md](../../stages/09-mvp/MVP_IMPLEMENTATION.md) · [ARCHITECTURE_ALBUM.md](../../stages/05-architecture/ARCHITECTURE_ALBUM.md)

## 4. M1: сквозной путь от документа до ответа — 1:30–2:10
Показать путь документа к черновику или отказу; не выдавать реконструкцию за свежий тест.

Источники: [MVP_IMPLEMENTATION.md](../../stages/09-mvp/MVP_IMPLEMENTATION.md) · [TEST_RESULTS.md](../../stages/10-evaluation/TEST_RESULTS.md)

## 5. Целевая архитектура FULL — 2:10–2:55
Показать логические границы, хранилища и контроль; физическое развёртывание не проверено.

Источники: [ARCHITECTURE_ALBUM.md](../../stages/05-architecture/ARCHITECTURE_ALBUM.md) · [PRODUCTION_ARCHITECTURE.md](../../stages/11-production/PRODUCTION_ARCHITECTURE.md)

## 6. Почему выбраны эти технологии — 2:55–3:35
Пояснить альтернативы и эксперименты; ADR-кандидаты не утверждены.

Источники: [ADR_REGISTER.csv](../../stages/04-decisions/ADR_REGISTER.csv) · [DETAILED_DESIGN.md](../../stages/06-algorithms/DETAILED_DESIGN.md)

## 7. Безопасность встроена в путь запроса — 3:35–4:15
Разграничение до retrieval и при выводе; 17 runtime security cases открыты.

Источники: [THREAT_MODEL.md](../../stages/08-security/THREAT_MODEL.md) · [SECURITY_TRACE.csv](../../stages/08-security/SECURITY_TRACE.csv) · [SECURITY_QUALIFICATION_GAPS.csv](../../stages/10-evaluation/SECURITY_QUALIFICATION_GAPS.csv)

## 8. Какие испытания действительно подтверждены — 4:15–5:00
Не суммировать разные тестовые наборы; различать архив и повтор. Полная приёмка не проводилась.

Источники: [TEST_RESULTS.md](../../stages/10-evaluation/TEST_RESULTS.md) · [EVIDENCE_REGISTER.csv](../../stages/10-evaluation/EVIDENCE_REGISTER.csv)

## 9. Демонстрация преподавателю — 5:00–6:30
Показать заранее запущенный локальный preview и результаты offline. При сбое — статический сайт и evidence.

Источники: [QUICKSTART.md](../../stages/09-mvp/QUICKSTART.md) · [DEMO_SCENARIO.md](../../stages/09-mvp/DEMO_SCENARIO.md) · [M1_RETEST_RUNBOOK.md](../../stages/10-evaluation/M1_RETEST_RUNBOOK.md)

## 10. Путь от M1 к промышленному выпуску — 6:30–7:10
У каждого этапа отдельные критерии качества, ИБ, восстановления и эксплуатационной готовности.

Источники: [MATURITY_ROADMAP.md](../../stages/11-production/MATURITY_ROADMAP.md) · [OPERATION_GATES.csv](../../stages/11-production/OPERATION_GATES.csv)

## 11. 29,12 млн ₽ до M4 и 39,56 млн ₽ до FULL — 7:10–8:00
Сценарные затраты от существующего M1, без оценённого исторического труда; не бюджет и не измеренный ROI.

Источники: [TCO_MODEL.md](../../stages/12-economics/TCO_MODEL.md) · [CALCULATION_REPORT.json](../../stages/12-economics/model/results/CALCULATION_REPORT.json)

## 12. FinOps: сценарий снижения расходов — 8:00–8:40
Показать учебный overrun, эффект только расчётный; качество проверяется до применения мер.

Источники: [FINOPS_OVERRUN_EXERCISE.md](../../stages/13-otus/FINOPS_OVERRUN_EXERCISE.md) · [FINOPS_OVERRUN_SCENARIO.csv](../../stages/13-otus/FINOPS_OVERRUN_SCENARIO.csv)

## 13. 31 тема курса связана с проектом — 8:40–9:20
Самооценка производной карты; 30 оригинальных занятий, визуальная сверка и рубрика не подтверждены.

Источники: [OTUS_COVERAGE_MATRIX.csv](../../stages/13-otus/OTUS_COVERAGE_MATRIX.csv) · [TEACHER_REVIEW.md](../../stages/13-otus/TEACHER_REVIEW.md) · [TEACHER_REVIEW_GAPS.csv](../../stages/13-otus/TEACHER_REVIEW_GAPS.csv)

## 14. Итог и уроки следующего проекта — 9:20–10:00
Защищать реально достигнутый результат, обосновать ограничения и перенос инженерной практики.

Источники: [RETROSPECTIVE.md](../../stages/15-retrospective/RETROSPECTIVE.md) · [TEACHER_REVIEW.md](../../stages/13-otus/TEACHER_REVIEW.md)

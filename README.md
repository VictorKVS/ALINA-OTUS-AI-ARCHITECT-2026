<!-- ALINA-DEFENSE-VIDEO -->
# ALINA | OTUS AI Architect 2026

**Защищённая интеллектуальная платформа корпоративных знаний**

Автор: Виктор Куличенко

## Для преподавателя — исправленный MVP (R18–R21, 23.12.2026)

**[Открыть единый пакет исправлений и доказательств](stages/14-defense/TEACHER_PACKET.md)**

| Требуемый материал | Прямая ссылка |
|---|---|
| Рабочие исходники | [mvp/graphrag/src](mvp/graphrag/src) |
| Docker Compose / зависимости | [docker-compose.yml](mvp/graphrag/docker-compose.yml) · [requirements.txt](mvp/graphrag/requirements.txt) |
| Запуск и демонстрация GraphRAG | [README MVP](mvp/graphrag/README.md) · [актуальная инструкция](stages/14-defense/DEMO_CURRENT_MVP.md) |
| Коммерческое обоснование | [Экономика, unit economics и чувствительность](stages/12-economics/ECONOMICS_DEFENSE.md) |
| Результаты | [R18 live 5/5](reviews/EXP-18/R18_02_LIVE_ACCEPTANCE.md) · [R19 live 54/54](reviews/EXP-19/BENCHMARK_ANALYSIS.md) · [R20 36/36](reviews/EXP-20/PROMPT_RESULT.md) · [R21 controlled 76/76](reviews/EXP-21/REGRESSION_RESULT.md) |
| Доклад и архитектура | [Актуальный доклад](stages/14-defense/DEFENSE_CURRENT_TALK.md) · [Фактические контракты и схемы](reviews/EXP-21/MVP_ARCHITECTURE_AUDIT.md) |

Локальный MVP подтверждён в ограниченных синтетических сценариях. Промышленная квалификация, коммерческий пилот и повторное решение преподавателя ожидаются. Приведённые ниже видео, слайды и скриншоты относятся к более ранним версиям и не отражают автоматически новые испытания.

---

![Architecture](https://img.shields.io/badge/Architecture-22_components-blue)
![Views](https://img.shields.io/badge/Architecture-12_views-blue)
![Video](https://img.shields.io/badge/Video-4K-red)
![M1](https://img.shields.io/badge/M1-14%2F14_PASS-green)

## Историческая видеопрезентация проекта (v1.0.0-otus)

[![Смотреть видеопрезентацию](media/ALINA_VIDEO_COVER.jpg)](https://github.com/VictorKVS/ALINA-OTUS-AI-ARCHITECT-2026/releases/tag/v1.0.0-otus)

**[Скачать видеопрезентацию — 4K, 7:07](https://github.com/VictorKVS/ALINA-OTUS-AI-ARCHITECT-2026/releases/download/v1.0.0-otus/ALINA_DEFENSE_V03_CLEAN.mp4)**

**[Презентация PowerPoint](stages/14-defense/presentation/ALINA_DEFENSE_R14.pptx)**

---

## Выпускной архитектурный альбом

**[ALINA Architecture Defense — открыть маршрут защиты](https://github.com/VictorKVS/ALINA-OTUS-AI-ARCHITECT-2026/tree/docs/architecture-defense/docs/architecture-defense)**

Расширенные материалы защиты развиваются в отдельной ветке. Выпуск v1.0.0-otus сохранён.

---

<!-- ALINA-SHOWCASE-BEGIN -->

## ALINA — визуальная демонстрация системы

### Главная страница платформы

![ALINA](media/screenshots/01_site.png)

### ALINA Knowledge Studio

![Knowledge Studio](media/screenshots/02_studio.png)

### От знаний к интеллектуальным агентам

| Формирование базы знаний | Проектирование агента |
|---|---|
| ![Knowledge](media/screenshots/03_knowledge.png) | ![Agent](media/screenshots/04_agent.png) |
| **Конфигурация агента** | **Трассировка операций** |
| ![Agent Draft](media/screenshots/05_agent_draft.png) | ![Trace](media/screenshots/06_trace.png) |
| **Модели и обучение** | **Мобильный интерфейс** |
| ![Models](media/screenshots/07_models.png) | ![Mobile](media/screenshots/08_mobile.png) |

Скриншоты демонстрационной сборки R17 от 17.12.2026.
Интерфейс Studio не является подтверждением полной промышленной реализации.

<!-- ALINA-SHOWCASE-END -->

---


# ALINA — защищённый AI-аналитик корпоративных знаний

**Выпускной проект OTUS AI-Архитектор · Виктор Куличенко**

Проект изучает, как получить черновик аналитического ответа из разрешённых корпоративных источников, сохранив происхождение доказательств, разграничение доступа и контроль эксперта. Исторический M1 демонстрирует ограниченный сквозной сценарий; Studio V04 показывает самостоятельный интерфейс; FULL описывает целевой промышленный продукт.

**Состояние: локальный кандидат для проверки преподавателем.** Передача, публикация, промышленная приёмка и оценка преподавателя не подтверждены.

## Начать защиту

| Материал | Действие |
|---|---|
| [Единый пакет преподавателю](stages/14-defense/TEACHER_PACKET.md) | Актуальные замечания, код, Compose, экономика и результаты |
| [Презентация R14, 14 слайдов](stages/14-defense/presentation/ALINA_DEFENSE_R14.pptx) | Исторический обзор проекта; R18–R21 дополнены отдельным докладом |
| [Маршрут защиты](stages/14-defense/START_HERE.md) | Вход для преподавателя |
| [Актуальный доклад R18–R21](stages/14-defense/DEFENSE_CURRENT_TALK.md) | Дополнение к историческому [сценарию R14](stages/14-defense/DEFENSE_GUIDE.md) |
| [Актуальный запуск GraphRAG](stages/14-defense/DEMO_CURRENT_MVP.md) | Живой локальный демонстратор; [исторический Studio preview](stages/14-defense/DEMO_RUNBOOK.md) отдельно |
| [Итоговое инженерное заключение](stages/15-retrospective/FINAL_CONCLUSION.md) | Что достигнуто, что не подтверждено и почему |

## Архитектурная идея

```mermaid
flowchart LR
 A["Разрешённые документы"] --> B["Ingestion и локаторы источников"]
 B --> C["Хранилища и GraphRAG"]
 U["Запрос пользователя"] --> P["Проверка доступа"]
 P --> C
 C --> O["Контролируемый workflow"]
 O --> E["Проверка evidence"]
 E --> R["Черновик или обоснованный отказ"]
 R --> H["Решение эксперта"]
```

Упрощённая логическая **целевая** схема. Реализация и квалификация функций различаются между [M1, Studio и FULL](stages/09-mvp/MVP_IMPLEMENTATION.md). Подробные виды и контракты указаны в [архитектурном альбоме](stages/05-architecture/ARCHITECTURE_ALBUM.md).

## Результаты и границы доказательства

| Контур | Результат |
|---|---|
| Архив M1 E2E | 14/14 PASS в историческом узком сценарии |
| Архив CMP04 | 15/15 PASS, обработка документов |
| Архив Studio | 25/25 PASS |
| Studio R09/R10 | 26/26 deterministic checks, без inference |
| R10 HTTP smoke | 38/38 PASS, loopback без браузера |
| Проект FULL | 22 компонента, 34 требования, 12 ADR-кандидатов, не полная реализация |

[Реестр evidence](stages/10-evaluation/EVIDENCE_REGISTER.csv) · [Результаты испытаний](stages/10-evaluation/TEST_RESULTS.md) · [Сводка и ограничения](stages/15-retrospective/RESULTS_EVIDENCE.csv).

Наборы имеют разные области проверки и не складываются в общий процент. Открыты 34 полных системных кейса, 17 runtime security кейсов и независимые проверки квалификации. Реальный пилот и Production не доказаны.

## От M1 к промышленной системе

| Цель | Базовая сценарная инвестиция от существующего M1 |
|---|---:|
| M2, пилот | 8,05 млн руб. |
| M3, управляемые знания и агенты | 13,89 млн руб. |
| M4, Production Core | 29,12 млн руб. |
| M5, FULL | 39,56 млн руб. |

M4: сценарные OPEX 1,07 млн руб./мес., TCO за последующие 36 месяцев 67,52 млн руб. Это параметрическая оценка, не фактическая стоимость, не утверждённый бюджет и не измеренный ROI.

[Дорожная карта](stages/11-production/MATURITY_ROADMAP.md) · [TCO](stages/12-economics/TCO_MODEL.md) · [FinOps](stages/12-economics/BUSINESS_VALUE_AND_FINOPS.md).

## Полный маршрут разработки

| Этап | Документы | Содержание |
|---|---|---|
| 00 | [Паспорт и регламент](stages/00-passport/README.md) | Проблема, цель, границы проекта |
| 01 | [Исследование](stages/01-research/README.md) | Аналоги, источники, критерии выбора |
| 02 | [Бизнес-анализ](stages/02-business/README.md) | Задачи пользователя, KPI и гипотезы |
| 03 | [Системный анализ](stages/03-requirements/README.md) | 22 FR, 12 NFR, RTM и критерии |
| 04 | [Требования и ADR](stages/04-decisions/README.md) | Техническое задание, 12 ADR-кандидатов |
| 05 | [Архитектурный альбом](stages/05-architecture/README.md) | 22 компонента, 12 представлений |
| 06 | [Алгоритмы и контракты](stages/06-algorithms/README.md) | Проектирование, API, связь с кодом |
| 07 | [Архитектура знаний](stages/07-knowledge/README.md) | RAG, происхождение, данные и качество |
| 08 | [Информационная безопасность](stages/08-security/README.md) | Модель угроз, ACL, контроль агента |
| 09 | [MVP и запуск](stages/09-mvp/README.md) | Исторический M1, отдельный Studio V04 |
| 10 | [Испытания и квалификация](stages/10-evaluation/README.md) | Evidence, пределы доказательства, открытые проверки |
| 11 | [Целевая промышленная архитектура](stages/11-production/README.md) | M2–M5, sizing, эксплуатация, WBS |
| 12 | [Экономика](stages/12-economics/README.md) | Сценарные затраты, TCO, FinOps |
| 13 | [Соответствие курсу OTUS](stages/13-otus/README.md) | 31 производная тема, вопросы и ограничения |
| 14 | [Демонстрация и защита](stages/14-defense/README.md) | 14 слайдов, доклад и runbook |
| 15 | [Итоги и перенос опыта](stages/15-retrospective/README.md) | Заключение, открытые гейты и уроки |

[Развёрнутый маршрут](stages/15-retrospective/PROJECT_ROUTE.md) · [Матрица курса OTUS](stages/13-otus/OTUS_COVERAGE_MATRIX.csv) · [Вопросы защиты](stages/13-otus/TEACHER_DEFENSE_QUESTIONS.md).

## Воспроизводимость, доказательства и дневники

- [Дневник архитектора](ARCHITECT_DIARY.md), [дневник разработчика](DEVELOPMENT_DIARY.md), [регламент трассировки](TRACEABILITY.md).
- [Исходный реестр 94 исторических артефактов](ARTIFACT_REGISTER.csv), [исходный список 13 пробелов](GAPS.csv), [экспертиза разрешения пробелов](reviews/EXP-00-02/GAP_RESOLUTION.csv): 3 позиции восстановлены по историческим хешам; 10 оригиналов не найдены.
- [Начальный отчёт инвентаризации](BUILD_REPORT.json) — исходный снимок SUB, а не отчёт финальной сборки. [Итог R15](reviews/EXP-15/REVIEW_BUILD_REPORT.json), [структурный контроль R16](reviews/EXP-16/REVIEW_BUILD_REPORT.json).
- [Открытые условия сдачи](stages/15-retrospective/READINESS_GATES.md), [реестр открытых пунктов](stages/15-retrospective/OPEN_ITEMS_INDEX.csv), [уроки для следующих проектов](stages/15-retrospective/LESSONS_AND_REUSE.md).

Все локальные документы и исходники регистрируются в SHA256SUMS.txt. Исторические материалы сохранены неизменными. Оригинальный README R15 сохранён в [снимке](reviews/EXP-16/README_R15.snapshot.txt).

## Что требуется перед сдачей

1. Открыть локальную презентацию и проверить все слайды в PowerPoint/совместимом просмотрщике.
2. Запустить контрольный offline test и показать локальные интерфейсы по runbook. Новые результаты сохранять вне замороженного пакета.
3. Сверить первичные материалы курса и требования преподавателя, согласовать границы MVP.
4. Проверить права на передачу, секреты, персональные данные и лицензии. Решение владельца требуется отдельно.

Сборка R16 от 2026-12-16T23:14:27.407303+03:00: структурная проверка и навигация, без выполнения приложения, benchmark, независимой квалификации или публикации.


## R17 — оформление и контроль демонстрации

Единый favicon ALINA добавлен только в runtime-представление обеих страниц.
[Отчёт EXP-17](reviews/EXP-17/REVIEW_BUILD_REPORT.json) ·
[Дневник архитектора](ARCHITECT_DIARY.md) · [Дневник разработчика](DEVELOPMENT_DIARY.md) ·
[Инструкция запуска](stages/09-mvp/QUICKSTART.md).

Архив M1 и frozen Studio неизменны; статус полной квалификации и гейтов сдачи не изменён.



## R18 — устранение замечаний преподавателя

[Живой GraphRAG MVP: запуск и испытания](mvp/graphrag/README.md) · [Compose](mvp/graphrag/docker-compose.yml) · [Исходники](mvp/graphrag/src) · [План исправлений](reviews/EXP-18/CHANGE_PLAN.md).

R18.1: рабочий кандидат, 13/13 локальных unit/HTTP тестов с тестовыми хранилищами; живой Compose/GraphRAG и окончательная приёмка пока NOT_RUN. Исторический M1 и Studio остаются отдельными контурами.

## R18 — свежий результат живого GraphRAG (22.12.2026)

[Запуск одной командой](mvp/graphrag/README.md) · [Проверенный протокол](reviews/EXP-18/R18_02_LIVE_ACCEPTANCE.md) · [Оригинальный JSON](reviews/EXP-18/evidence/20261222T191039646825Z/R18_LIVE_REPORT.json).

На стенде владельца выполнены 5/5 живых синтетических тестов, A graph_expansion=1 и цитируемый факт, B и отозванный A получают отказ. SHA отчёта и 12 хешей Windows исходников сверены. Предыдущий NOT_RUN относится к состоянию до этого запуска. TR-01/02 локально отработаны в узком сценарии, независимый повтор и проверка преподавателем ожидаются. TR-03 открыт, TR-04 backlog. Не production квалификация.

## R18.3 — коммерческий бизнес-кейс

[Бизнес-кейс ALINA для предприятия](stages/12-economics/BUSINESS_CASE_R18.md) · [Калькулятор](stages/12-economics/business_case/business_case.py) · [36 сценариев](stages/12-economics/business_case/results/UNIT_ECONOMICS_36.csv) · [Стресс-тесты](stages/12-economics/business_case/results/M4_STRESS_CASES.csv).

BASE M4 при гипотезе 40 000 запросов и 6 400 принятых справок/мес: OPEX 26,67 ₽/запрос, 166,67 ₽/справка; полная 36-месячная platform cost 293,04 ₽/справка; условная экономическая окупаемость 3,94 мес **после выхода на M4**, не измеренный ROI. Низкое использование даёт отрицательную ценность. 36/36 R12-сценариев сверены, 11/11 arithmetic tests PASS. TR-03 SCENARIO_MODEL_PASS_MARKET_PARTIAL_REVIEW_PENDING.


### R18.3 — рыночный срез 22.12.2026 и паспорта формул
[Рыночные цены и варианты M1–M5](stages/12-economics/MARKET_RESEARCH_R18.md) · [Научно-методический реестр 16 формул](stages/12-economics/FORMULA_REGISTER_R18.md). 5/5 тестов сценарного калькулятора, реальные открытые тарифы GPU, публичные зарплатные ориентиры, частичная рыночная привязка. Не подтверждённая смета, не завершённый TR-03.


## Product Management — рынок и конкурентная экономика (22.12.2026)

[Продуктовая стратегия](stages/02-business/product_management/PRODUCT_MANAGEMENT.md) · [Дашборд (открыть локально)](stages/02-business/product_management/PRODUCT_DASHBOARD.html) · [Реестр альтернатив и тарифов](stages/02-business/product_management/COMPETITOR_REGISTER.json). 12 альтернатив ALINA, 14 открытых тарифных позиций. Источники поставщиков, не подтверждённая сравнительная экспертиза. Дашборд разделяет TCO заказчика, экономическую ценность и гипотезу финансов поставщика. TR-03 остаётся на проверке.


### R18.3-PM.1 — источники параметров экономики поставщика

[18 первичных переменных и методы](stages/02-business/product_management/VENDOR_ECONOMICS_METHOD.md) · [дашборд](stages/02-business/product_management/PRODUCT_DASHBOARD.html). N/P/V/F выводятся из спроса, трудозатрат, прямых/общих затрат и плановой маржи либо цены КП. Пример — гипотеза, не реальные клиенты/цена. 10 проверок Node.js/mock DOM PASS; browser visual NOT_RUN.

## Итоговое экономическое обоснование для защиты

[Краткий итог: рыночные факты, затраты, ценность и ограничения](stages/12-economics/ECONOMICS_DEFENSE.md). Документация и проверка сценарной модели завершены; коммерческий пилот, реальная цена и согласование TR-03 ещё не подтверждены.

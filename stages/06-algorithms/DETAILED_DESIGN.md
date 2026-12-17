# 06 — Детальное проектирование и алгоритмы ALINA

**R06 — проектный LLD, не аттестация реализации.** 2026-12-16T16:26:21.508335+03:00.

[Главная](../../README.md) · [SRS](../03-requirements/SYSTEM_REQUIREMENTS.md) · [ТЗ](../04-decisions/TECHNICAL_SPECIFICATION.md) · [Альбом](../05-architecture/ARCHITECTURE_ALBUM.md) · [API](API_CONTRACTS.md) · [ИБ](../08-security/README.md) · [Дневники архитектора](../../ARCHITECT_DIARY.md) и [разработчика](../../DEVELOPMENT_DIARY.md).

Исторический метод/оракул → ALG/PORT ID → исходный SR/TZ → ADR/view → кандидат файла и статические символы → тест → доказательство. Новые ID не заменяют исторические ALG/TZ-T/FULL-T.

## Компоненты и алгоритмы

| Компонент | Алгоритм | Логический порт | Цель |
|---|---|---|---|
| [CMP-01 — User/API Gateway](components/CMP-01_LLD.md) | ALG-CAND-01 | PORT-CAND-01 | M1 |
| [CMP-02 — Identity / Policy Engine](components/CMP-02_LLD.md) | ALG-CAND-02 | PORT-CAND-02 | M1 |
| [CMP-03 — Source Registry](components/CMP-03_LLD.md) | ALG-CAND-03 | PORT-CAND-03 | M2 |
| [CMP-04 — Multimodal Parser](components/CMP-04_LLD.md) | ALG-CAND-04 | PORT-CAND-04 | M2 |
| [CMP-05 — Evidence Extractor](components/CMP-05_LLD.md) | ALG-CAND-05 | PORT-CAND-05 | M1 |
| [CMP-06 — Graph Builder](components/CMP-06_LLD.md) | ALG-CAND-06 | PORT-CAND-06 | M2 |
| [CMP-07 — Embedding / Indexer](components/CMP-07_LLD.md) | ALG-CAND-07 | PORT-CAND-07 | M2 |
| [CMP-08 — Retrieval Planner](components/CMP-08_LLD.md) | ALG-CAND-08 | PORT-CAND-08 | M2 |
| [CMP-09 — Graph/Vector Retriever](components/CMP-09_LLD.md) | ALG-CAND-09 | PORT-CAND-09 | M1 |
| [CMP-10 — Agent Workflow / Planner](components/CMP-10_LLD.md) | ALG-CAND-10 | PORT-CAND-10 | M1 |
| [CMP-11 — Prompt Designer](components/CMP-11_LLD.md) | ALG-CAND-11 | PORT-CAND-11 | M3 |
| [CMP-12 — RAG Profile Designer](components/CMP-12_LLD.md) | ALG-CAND-12 | PORT-CAND-12 | M3 |
| [CMP-13 — Quality/Evidence Validator](components/CMP-13_LLD.md) | ALG-CAND-13 | PORT-CAND-13 | M1 |
| [CMP-14 — KB Lifecycle Manager](components/CMP-14_LLD.md) | ALG-CAND-14 | PORT-CAND-14 | M3 |
| [CMP-15 — Agent Config Registry](components/CMP-15_LLD.md) | ALG-CAND-15 | PORT-CAND-15 | M3 |
| [CMP-16 — Agent Knowledge API](components/CMP-16_LLD.md) | ALG-CAND-16 | PORT-CAND-16 | M3 |
| [CMP-17 — Observability / Audit](components/CMP-17_LLD.md) | ALG-CAND-17 | PORT-CAND-17 | M4 |
| [CMP-18 — Source/Model/Build Provenance](components/CMP-18_LLD.md) | ALG-CAND-18 | PORT-CAND-18 | M4 |
| [CMP-19 — Professional Profile Factory](components/CMP-19_LLD.md) | ALG-CAND-19 | PORT-CAND-19 | M5 |
| [CMP-20 — Expert Commissions and Research Lab](components/CMP-20_LLD.md) | ALG-CAND-20 | PORT-CAND-20 | M5 |
| [CMP-21 — Forecast/Backtesting](components/CMP-21_LLD.md) | ALG-CAND-21 | PORT-CAND-21 | M5 |
| [CMP-22 — Knowledge Package Export](components/CMP-22_LLD.md) | ALG-CAND-22 | PORT-CAND-22 | M5 |

## Доказательная база кода

[Инвентарь Python](CODE_FILE_INVENTORY.csv) · [AST declarations](CODE_SYMBOL_INVENTORY.csv) · [CMP → код](CODE_COMPONENT_TRACE.csv) · [HTTP literals](HTTP_SURFACE_REVIEW.csv).

Обнаружено 23 frozen Python-файлов, 120 деклараций классов/функций/методов, 3 path literals в сравнениях. AST-парсинг не импортирует, не исполняет и не анализирует динамический runtime. Символ не доказывает соответствие методу LLD. Файлы с ошибками парсинга обозначены в отчёте.

[Реестр алгоритмов](ALGORITHM_REGISTER.csv): альтернативы, аналитическая асимптотика при обозначенных допущениях, отрицательные оракулы. Не утверждать фактическую latency, ANN complexity или точность модели без измерения. Полные типы payload, OpenAPI, checkpoints, транзакции и concurrent revoke уточнить при реализации и квалификации.

Источники: [ART-0091](../../sources/audit/ARCHITECTURE_IMPLEMENTATION_REVIEW.md) · [ART-0083](../../sources/mvp/docs/architecture/ALINA_ALGORITHM_TECHNOLOGY_MATRIX_v0.1.csv) · [ART-0093](../../sources/audit/CMP04_CMP09_REVIEW.md) · [ART-0094](../../sources/audit/CMP04_CODE_REVIEW.md). Дополнительно [R02 источники](../01-research/SOURCE_REGISTER.csv) и [ADR](../04-decisions/ADR_NAVIGATION.md).

Далее этап 07 — информационное обеспечение: provenance, онтология, версионирование, ACL lineage, качество корпуса и раздельные DEV/TEST данные.

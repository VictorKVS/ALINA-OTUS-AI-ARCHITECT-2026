# Матрица прослеживаемости ALINA M1 v0.1

Основание: ALINA_PROGRAM_BLOCKS_AND_BUILD_PLAN_v0.1.md, C4, L3; статусы — рабочий срез, а не полная реализация всех внутренних ALG. Позиции CMP11–16, частичные CMP03/08/14/18 — разрыв между проектным MVP и M1. Детальная RTM на уровне каждого ALG остаётся предметом ревью.

| CMP | Наименование по проекту | Статус M1 | Код/механизм | Испытание | Рабочий срез | Ограничение / развитие |
| --- | --- | --- | --- | --- | --- | --- |
| CMP-01 | User/API Gateway | M1_TESTED_SUBSET | demo_secure_http.py | M1-09,10,12,13; CMP13 HTTP | HTTP, аутентификация, отказ без токена | Полный gateway, rate, tenant, upload |
| CMP-02 | Identity / Policy Engine | M1_TESTED_SUBSET | demo_auth.py; e2e_acl_registry.py; demo_policy.py | M1-06,09–13 | ACL и пересечение разрешений; A/B | Конкурентный отзыв, epoch, production identity |
| CMP-03 | Source Registry | M1_PARTIAL | demo_cmp04_m1_en.py: fixture_source | M1-02,05; CMP04 PARSE-03,09 | Паспорт синтетического источника, SHA-256 | Реестр редакций, права и неизменяемое долговременное хранилище |
| CMP-04 | Multimodal Parser | M1_TESTED_SUBSET | demo_cmp04_m1_en.py; demo_cmp04_ocr_en | CMP04 PARSE-01–15; M1-02,03 | PDF, TXT, MD, en-US OCR; сквозной TXT | Sandbox, layout, многоязычный OCR, epoch |
| CMP-05 | Evidence Extractor | M1_TESTED_SUBSET | demo_knowledge.py; ALINA_M1_FINAL_RETEST_2.py: candidate | M1-04,05; CMP04 PARSE-15 | Qwen3:8b, структурированные отношения, цитата; кандидаты | Общая точность, профиль предметной области, экспертное утверждение |
| CMP-06 | Graph Builder | M1_TESTED_SUBSET | ALINA_M1_FINAL_RETEST_2.py: isolated Neo4j; demo_storage.py (pattern) | M1-07 | Граф двух отношений, смежность; временные данные | Постоянные snapshots, конфликты, масштабирование |
| CMP-07 | Embedding / Indexer | M1_TESTED_SUBSET | ALINA_M1_FINAL_RETEST_2.py: BGE-M3/Qdrant; demo_storage.py (pattern) | M1-08 | 2 вектора по 1024, scoped id | Версионность индекса, отзыв, batch isolation |
| CMP-08 | Retrieval Planner | M1_PARTIAL | demo_workflow.py; e2e_secure_retrieval.py | M1-10–13; CMP13 WF | Фиксированная стратегия, ограниченный workflow | Самостоятельный RetrievalPlan и выбор стратегии |
| CMP-09 | Graph/Vector Retriever | M1_TESTED_SUBSET | e2e_secure_retrieval.py; isolated_retrieval.py | M1-07,11–13 | Qdrant, Neo4j, фильтрация ACL; публичное расширение 0 | Полные GraphPathProof, cache/summary policy |
| CMP-10 | Agent Workflow / Planner | M1_TESTED_SUBSET | demo_workflow.py; e2e_secure_workflow.py | M1-10–13; CMP13 WF-01–05 | LangGraph PLAN→GRAPHRAG→VALIDATE→EXPERT_REVIEW | Долговременные checkpoints, инструменты, управление агентами |
| CMP-11 | Prompt Designer | DESIGN_ONLY_FOR_M1 | Не подтверждено | NOT_PERFORMED | Не включён в сценарий | Конструирование и утверждение PromptCandidate |
| CMP-12 | RAG Profile Designer | DESIGN_ONLY_FOR_M1 | Не подтверждено | NOT_PERFORMED | Используется фиксированный профиль | Сравнение профилей RAG на DEV/TEST |
| CMP-13 | Quality/Evidence Validator | M1_TESTED_SUBSET | demo_grounding.py; demo_grounded_answer.py; demo_intent_resolver.py | M1-05,10,12,13; CMP13 65/65 | Строгое сопоставление источника, отказ; ограниченная онтология | Общая семантическая точность, независимая экспертиза |
| CMP-14 | KB Lifecycle Manager | M1_PARTIAL | candidate REVIEW_REQUIRED | M1-04,05,14 | Кандидат не опубликован, approved=0 | Maker-checker, версия KB, промышленный отзыв |
| CMP-15 | Agent Config Registry | DESIGN_ONLY_FOR_M1 | Не подтверждено | NOT_PERFORMED | Не включён в сценарий | AgentDesignManifest и rollback |
| CMP-16 | Agent Knowledge API | DESIGN_ONLY_FOR_M1 | Не подтверждено отдельным API | NOT_PERFORMED | Есть пользовательский HTTP, не AgentBinding | ScopedKnowledge API для агентов |
| CMP-17 | Observability / Audit | M1_PARTIAL_EARLIER | demo_telemetry.py; cmp17_live_test.py | CMP13 CMP17 15/15; отдельные испытания | OTel, Jaeger, метрики; ранее | Grafana title only в 65/65, correlation/production audit |
| CMP-18 | Source/Model/Build Provenance | M1_PARTIAL | SHA-256, отчёты, lock-файлы | M1-01,05; CMP04 PARSE-03 | Контроль источников и baseline | Подписанный релиз, SBOM и build provenance |
| CMP-19 | Professional Profile Factory | TARGET_FULL | Проект | NOT_PERFORMED | Вне M1 | Профили компетенций |
| CMP-20 | Expert Commissions and Research Lab | TARGET_FULL | Проект | NOT_PERFORMED | Вне M1 | Экспертные комиссии и независимость |
| CMP-21 | Forecast/Backtesting | TARGET_FULL | Проект | NOT_PERFORMED | Вне M1 | Прогноз и временное тестирование |
| CMP-22 | Knowledge Package Export | TARGET_FULL | Проект | NOT_PERFORMED | Вне M1 | Контролируемый экспорт |

## Контроль проектных документов

| Файл | Рассмотренный SHA256 | Текущий SHA256 | Статус |
| --- | --- | --- | --- |
| ALINA_PROGRAM_BLOCKS_AND_BUILD_PLAN_v0.1.md | 2bf231abdc59ee4b6d120f26e80d54768caf2282782e121df14c4c6e169fb78d | 2bf231abdc59ee4b6d120f26e80d54768caf2282782e121df14c4c6e169fb78d | MATCH |
| ALINA_C4_L1_L2_FULL_MVP_v0.1.md | fd11e95e15b06cae5ab0a6fee5ee981bdb659e19d0299c1176567b99dbdb2ea3 | fd11e95e15b06cae5ab0a6fee5ee981bdb659e19d0299c1176567b99dbdb2ea3 | MATCH |
| FATHER_ALINA_L3_SEQUENCE_DFD_ER_DEPLOYMENT_v0.1.md | 3974f27b290c3428afbf23f5ebfe347299d9d530221dfd18e5f99b07a1f1bc13 | 3974f27b290c3428afbf23f5ebfe347299d9d530221dfd18e5f99b07a1f1bc13 | MATCH |

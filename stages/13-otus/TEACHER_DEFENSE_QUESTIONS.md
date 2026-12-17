# 31 вопрос преподавателя и честный ответ



[Навигация](README.md) · [Матрица](OTUS_COVERAGE_MATRIX.csv). Самопроверка, не оценка OTUS.



## U01. Пресейл, контракты, требования

**Вопрос:** Чья задача решается?

**Ответ:** Эксперт готовит обоснованный черновик с источниками. Границы и 7 бизнес-целей сформированы как гипотезы.

**Что показать:** [PROJECT_PASSPORT.md](../00-passport/PROJECT_PASSPORT.md) · [BUSINESS_ANALYSIS.md](../02-business/BUSINESS_ANALYSIS.md) · [SYSTEM_REQUIREMENTS.md](../03-requirements/SYSTEM_REQUIREMENTS.md).

**Доказательства:** Пока проектный материал/расчёт, runtime по данной теме не заявлен..

**Что ещё доказать:** Согласовать заказчика, интервью, критерии ценности и границы.



## U02. Оценка, план, риски и смета

**Вопрос:** Как рассчитана цена?

**Ответ:** Уникальные WP, сценарные ставки и трудоёмкость, резерв, CAPEX, OPEX; не утверждённые цены.

**Что показать:** [THREAT_MODEL.md](../08-security/THREAT_MODEL.md) · [WORK_PACKAGE_REGISTER.csv](../11-production/WORK_PACKAGE_REGISTER.csv) · [TCO_MODEL.md](../12-economics/TCO_MODEL.md).

**Доказательства:** Пока проектный материал/расчёт, runtime по данной теме не заявлен..

**Что ещё доказать:** Котировки, реальные ставки, benchmark и согласование бюджета.



## U03. От PoC к Production

**Вопрос:** Почему не полный Production?

**Ответ:** M1 демонстрирует ограниченный сквозной сценарий; M2–M5 закрывают отдельные инженерные выходы.

**Что показать:** [MVP_IMPLEMENTATION.md](../09-mvp/MVP_IMPLEMENTATION.md) · [MATURITY_ROADMAP.md](../11-production/MATURITY_ROADMAP.md) · [OPERATION_GATES.csv](../11-production/OPERATION_GATES.csv).

**Доказательства:** M1_HISTORICAL: 14/14 (Archived synthetic sequential E2E, real local models/HTTP; not rerun in R10); STUDIO_R09: 26/26 (R09 deterministic frozen Studio functions, no inference).

**Что ещё доказать:** Повтор M1 и прохождение всех gates до каждого выпуска.



## U04. HLD и C4

**Вопрос:** Где граница системы?

**Ответ:** Контекст, контейнеры, компоненты и зоны доверия разделены; целевое размещение отделено от демо.

**Что показать:** [ARCHITECTURE_ALBUM.md](../05-architecture/ARCHITECTURE_ALBUM.md) · [VIEW_REGISTER.csv](../05-architecture/VIEW_REGISTER.csv) · [PRODUCTION_ARCHITECTURE.md](../11-production/PRODUCTION_ARCHITECTURE.md).

**Доказательства:** Пока проектный материал/расчёт, runtime по данной теме не заявлен..

**Что ещё доказать:** Рендеринг, ревью схем и проверка соответствия развёртыванию.



## U05. LLD: компоненты и взаимодействия

**Вопрос:** Как правило становится кодом?

**Ответ:** Контракты и алгоритмы сопоставлены с компонентами и статическими символами, не с полным runtime.

**Что показать:** [DETAILED_DESIGN.md](../06-algorithms/DETAILED_DESIGN.md) · [API_CONTRACTS.md](../06-algorithms/API_CONTRACTS.md) · [CODE_COMPONENT_TRACE.csv](../06-algorithms/CODE_COMPONENT_TRACE.csv).

**Доказательства:** Пока проектный материал/расчёт, runtime по данной теме не заявлен..

**Что ещё доказать:** Контрактные и негативные интеграционные тесты.



## U06. RAG и продвинутые варианты

**Вопрос:** Почему GraphRAG, а не только векторный поиск?

**Ответ:** Граф связывает доказательства и контекст; преимущество перед baseline ещё не измерено.

**Что показать:** [RAG_MATHEMATICS.md](../07-knowledge/RAG_MATHEMATICS.md) · [KNOWLEDGE_EVALUATION.md](../07-knowledge/KNOWLEDGE_EVALUATION.md) · [ADR_REGISTER.csv](../04-decisions/ADR_REGISTER.csv).

**Доказательства:** M1_HISTORICAL: 14/14 (Archived synthetic sequential E2E, real local models/HTTP; not rerun in R10); DATA_REFERENCE_R07: 15/15 (Synthetic independent reference only).

**Что ещё доказать:** Один размеченный корпус, одинаковые условия и сравнение retrieval/evidence/latency.



## U07. AI Agents и Multi-Agent Systems

**Вопрос:** Зачем ограничивать агента?

**Ответ:** Workflow, бюджет шага, policy и человек предотвращают самовольный доступ; полноценный MAS не испытан.

**Что показать:** [ARCHITECTURE_ALBUM.md](../05-architecture/ARCHITECTURE_ALBUM.md) · [DETAILED_DESIGN.md](../06-algorithms/DETAILED_DESIGN.md) · [MVP_IMPLEMENTATION.md](../09-mvp/MVP_IMPLEMENTATION.md).

**Доказательства:** M1_HISTORICAL: 14/14 (Archived synthetic sequential E2E, real local models/HTTP; not rerun in R10); STUDIO_R09: 26/26 (R09 deterministic frozen Studio functions, no inference).

**Что ещё доказать:** Тест остановки, инструментов, отказов, handoff и FULL комиссии.



## U08. Architecture Decision Records

**Вопрос:** Почему выбран стек?

**Ответ:** Есть варианты, критерии, риски и cost driver; решения-кандидаты не выданы за утверждённые.

**Что показать:** [ADR_REGISTER.csv](../04-decisions/ADR_REGISTER.csv) · [REQUIREMENT_ADR_TRACE.csv](../04-decisions/REQUIREMENT_ADR_TRACE.csv) · [ECONOMIC_TRACE.csv](../12-economics/ECONOMIC_TRACE.csv).

**Доказательства:** Пока проектный материал/расчёт, runtime по данной теме не заявлен..

**Что ещё доказать:** Получить результаты экспериментов и явное решение собственника ADR.



## U09. Верификация / CTO Challenge

**Вопрос:** Что доказано, что нет?

**Ответ:** Семь архивно-референсных наборов и отдельный HTTP smoke не заменяют полную приёмку.

**Что показать:** [ARCHITECTURE_GAPS.md](../05-architecture/ARCHITECTURE_GAPS.md) · [QUALIFICATION_MATRIX.csv](../10-evaluation/QUALIFICATION_MATRIX.csv) · [QUALIFICATION_GAPS.csv](../10-evaluation/QUALIFICATION_GAPS.csv).

**Доказательства:** M1_HISTORICAL: 14/14 (Archived synthetic sequential E2E, real local models/HTTP; not rerun in R10); STUDIO_R09: 26/26 (R09 deterministic frozen Studio functions, no inference); HTTP_R10: 38/38 (R10 loopback HTTP smoke, not load or browser).

**Что ещё доказать:** Независимая экспертиза и закрытие qualification gaps.



## U10. Техдолг и надзор

**Вопрос:** Как управлять долгом?

**Ответ:** Каждый gap ведёт к work package и выходному evidence; риски не принимаются автоматически.

**Что показать:** [QUALIFICATION_GAPS.csv](../10-evaluation/QUALIFICATION_GAPS.csv) · [MATURITY_TRACE.csv](../11-production/MATURITY_TRACE.csv) · [WORK_PACKAGE_REGISTER.csv](../11-production/WORK_PACKAGE_REGISTER.csv).

**Доказательства:** Пока проектный материал/расчёт, runtime по данной теме не заявлен..

**Что ещё доказать:** Приоритет, владелец, срок и подписанное решение по долгу.



## U11. Интеграции и AI-стандарты

**Вопрос:** Как исключить обход шлюза?

**Ответ:** Планируются единые policy и контракты; smoke не заменяет тест внешних адаптеров.

**Что показать:** [API_CONTRACTS.md](../06-algorithms/API_CONTRACTS.md) · [SECURITY_ARCHITECTURE.md](../08-security/SECURITY_ARCHITECTURE.md) · [DELIVERY_AND_OPERATIONS.md](../11-production/DELIVERY_AND_OPERATIONS.md).

**Доказательства:** HTTP_R10: 38/38 (R10 loopback HTTP smoke, not load or browser).

**Что ещё доказать:** Интеграционные тесты, идентификация клиента и проверка применимых стандартов.



## U12. Архитектура данных

**Вопрос:** Где авторитетный источник?

**Ответ:** Оригиналы и lineage, версии и ACL; граф и векторные индексы производны.

**Что показать:** [INFORMATION_ARCHITECTURE.md](../07-knowledge/INFORMATION_ARCHITECTURE.md) · [DATA_LINEAGE_TRACE.csv](../07-knowledge/DATA_LINEAGE_TRACE.csv) · [DATASET_GOVERNANCE.md](../07-knowledge/DATASET_GOVERNANCE.md).

**Доказательства:** CMP04_HISTORICAL: 15/15 (Archived document processing, OCR and candidate extraction; separate suite); DATA_REFERENCE_R07: 15/15 (Synthetic independent reference only).

**Что ещё доказать:** Проверить реальную миграцию, отзыв, каскад версий и изоляцию.



## U13. Качество GenAI

**Вопрос:** Где точность и ошибки?

**Ответ:** Есть узкие evidence-наборы и план метрик; репрезентативные метрики не получены.

**Что показать:** [KNOWLEDGE_EVALUATION.md](../07-knowledge/KNOWLEDGE_EVALUATION.md) · [BENCHMARK_PROTOCOL.md](../10-evaluation/BENCHMARK_PROTOCOL.md) · [TEST_RESULTS.md](../10-evaluation/TEST_RESULTS.md).

**Доказательства:** CMP13_HISTORICAL: 65/65 (Archived HTTP retest; distinct scope); M1_HISTORICAL: 14/14 (Archived synthetic sequential E2E, real local models/HTTP; not rerun in R10).

**Что ещё доказать:** Golden set, baseline, слепая разметка, доверительные интервалы и пороги.



## U14. Security by Design

**Вопрос:** Как защищается производный контент?

**Ответ:** PDP/PEP, принцип deny, ACL/chunk/node/edge; синтетические и demo тесты узкие.

**Что показать:** [THREAT_MODEL.md](../08-security/THREAT_MODEL.md) · [SECURITY_TRACE.csv](../08-security/SECURITY_TRACE.csv) · [SECURITY_QUALIFICATION_GAPS.csv](../10-evaluation/SECURITY_QUALIFICATION_GAPS.csv).

**Доказательства:** M1_HISTORICAL: 14/14 (Archived synthetic sequential E2E, real local models/HTTP; not rerun in R10); SECURITY_REFERENCE_R08: 13/13 (Synthetic independent reference only); HTTP_R10: 38/38 (R10 loopback HTTP smoke, not load or browser).

**Что ещё доказать:** 17 runtime security cases, сканирование и независимое испытание.



## U15. Observability

**Вопрос:** Как восстановить путь ответа?

**Ответ:** Trace, provenance и ID запроса; нет промышленного мониторинга и SLO.

**Что показать:** [ARCHITECTURE_ALBUM.md](../05-architecture/ARCHITECTURE_ALBUM.md) · [SRE_HA_DR.md](../11-production/SRE_HA_DR.md) · [TEST_RESULTS.md](../10-evaluation/TEST_RESULTS.md).

**Доказательства:** STUDIO_R09: 26/26 (R09 deterministic frozen Studio functions, no inference); HTTP_R10: 38/38 (R10 loopback HTTP smoke, not load or browser).

**Что ещё доказать:** OpenTelemetry end-to-end, полнота сигналов, алерты, нагрузка и аудит.



## U16. Sizing приложений и данных

**Вопрос:** Сколько ресурсов требуется?

**Ответ:** Три сценария спроса и арифметическая оценка CPU/RAM/storage/QPS; калибровки нет.

**Что показать:** [CAPACITY_PLAN.md](../11-production/CAPACITY_PLAN.md) · [SIZING_SCENARIOS.csv](../11-production/SIZING_SCENARIOS.csv) · [TCO_MODEL.md](../12-economics/TCO_MODEL.md).

**Доказательства:** Пока проектный материал/расчёт, runtime по данной теме не заявлен..

**Что ещё доказать:** Профилирование и фактический capacity test.



## U17. Sizing и инференс LLM

**Вопрос:** Почему локальный inference?

**Ответ:** Ограничение приватности; VRAM, контекст, конкурентность, latency и стоимость сравниваются как гипотезы.

**Что показать:** [CAPACITY_PLAN.md](../11-production/CAPACITY_PLAN.md) · [BENCHMARK_PROTOCOL.md](../10-evaluation/BENCHMARK_PROTOCOL.md) · [ADR_REGISTER.csv](../04-decisions/ADR_REGISTER.csv).

**Доказательства:** Пока проектный материал/расчёт, runtime по данной теме не заявлен..

**Что ещё доказать:** Digest модели, GPU peak, TTFT, tokens/s, p95, нагрузка.



## U18. IaC и CI/CD

**Вопрос:** Как воспроизводится выпуск?

**Ответ:** Требуются pinned dependency, SBOM, подпись, scan, rollout и rollback; production CI не запускался.

**Что показать:** [DEVSECOPS_GATES.md](../08-security/DEVSECOPS_GATES.md) · [DELIVERY_AND_OPERATIONS.md](../11-production/DELIVERY_AND_OPERATIONS.md) · [OPERATION_GATES.csv](../11-production/OPERATION_GATES.csv).

**Доказательства:** Пока проектный материал/расчёт, runtime по данной теме не заявлен..

**Что ещё доказать:** Чистый runner и полный pipeline с attestations.



## U19. MLOps

**Вопрос:** Что версионируется кроме модели?

**Ответ:** Dataset, индекс, prompt, policy, конфигурация и evidence; собственного обучения нет.

**Что показать:** [DATASET_GOVERNANCE.md](../07-knowledge/DATASET_GOVERNANCE.md) · [LLMOPS_AND_GOVERNANCE.md](../11-production/LLMOPS_AND_GOVERNANCE.md) · [RELEASE_MANIFEST_TEMPLATE.json](../11-production/RELEASE_MANIFEST_TEMPLATE.json).

**Доказательства:** Пока проектный материал/расчёт, runtime по данной теме не заявлен..

**Что ещё доказать:** Реестр выпусков, регрессия, shadow/canary и rollback.



## U20. Production deployment

**Вопрос:** Может ли система работать на 10k RPS?

**Ответ:** Это отдельный учебный сценарий, не измерение ALINA; API latency и генерация разделены.

**Что показать:** [PRODUCTION_ARCHITECTURE.md](../11-production/PRODUCTION_ARCHITECTURE.md) · [DELIVERY_AND_OPERATIONS.md](../11-production/DELIVERY_AND_OPERATIONS.md) · [BENCHMARK_PROTOCOL.md](../10-evaluation/BENCHMARK_PROTOCOL.md) · [PRACTICE_U20.md](PRACTICE_U20.md).

**Доказательства:** Пока проектный материал/расчёт, runtime по данной теме не заявлен..

**Что ещё доказать:** Согласовать workload, измерить p95/TTFT/throughput и деградацию.



## U21. HA и DR

**Вопрос:** Что происходит при отказе узла?

**Ответ:** Проектированы резервирование, backup/restore и кандидаты RTO/RPO; восстановления не было.

**Что показать:** [SRE_HA_DR.md](../11-production/SRE_HA_DR.md) · [OPERATION_GATES.csv](../11-production/OPERATION_GATES.csv).

**Доказательства:** Пока проектный материал/расчёт, runtime по данной теме не заявлен..

**Что ещё доказать:** Chaos/restore drill и измеренные RTO/RPO.



## U22. Serverless vs Kubernetes

**Вопрос:** Зачем Compose вместо Kubernetes для M1?

**Ответ:** Меньше операционной сложности на стенде; K8s и serverless рассматриваются при доказанном спросе и допустимом контуре.

**Что показать:** [TECHNOLOGY_ALTERNATIVES.md](../11-production/TECHNOLOGY_ALTERNATIVES.md) · [PRODUCTION_ARCHITECTURE.md](../11-production/PRODUCTION_ARCHITECTURE.md).

**Доказательства:** Пока проектный материал/расчёт, runtime по данной теме не заявлен..

**Что ещё доказать:** Измерение нагрузки, оценка GPU placement и эксплуатации.



## U23. EDA для AI

**Вопрос:** Какие операции асинхронны?

**Ответ:** Кандидаты: ingestion и индексирование; идемпотентность, retry и dead-letter требования дизайна.

**Что показать:** [API_CONTRACTS.md](../06-algorithms/API_CONTRACTS.md) · [TECHNOLOGY_ALTERNATIVES.md](../11-production/TECHNOLOGY_ALTERNATIVES.md) · [DELIVERY_AND_OPERATIONS.md](../11-production/DELIVERY_AND_OPERATIONS.md).

**Доказательства:** Пока проектный материал/расчёт, runtime по данной теме не заявлен..

**Что ещё доказать:** Контракт события, replay, dedupe и отказ брокера.



## U24. High-load / Low-latency

**Вопрос:** Почему 38 HTTP проверок не load test?

**Ответ:** Это проверки контракта, а не распределения latency или параллельной пропускной способности.

**Что показать:** [CAPACITY_PLAN.md](../11-production/CAPACITY_PLAN.md) · [BENCHMARK_PROTOCOL.md](../10-evaluation/BENCHMARK_PROTOCOL.md) · [PRACTICE_U20.md](PRACTICE_U20.md).

**Доказательства:** Пока проектный материал/расчёт, runtime по данной теме не заявлен..

**Что ещё доказать:** Профиль arrival, warm/cold, saturation, p95/TTFT/ошибки.



## U25. Hybrid / Multi-cloud

**Вопрос:** Почему не облако по умолчанию?

**Ответ:** Local-first отвечает ограничению движения данных; гибрид — вариант при изменении границ и политик.

**Что показать:** [TECHNOLOGY_ALTERNATIVES.md](../11-production/TECHNOLOGY_ALTERNATIVES.md) · [SECURITY_ARCHITECTURE.md](../08-security/SECURITY_ARCHITECTURE.md).

**Доказательства:** Пока проектный материал/расчёт, runtime по данной теме не заявлен..

**Что ещё доказать:** Отдельный ADR, approved egress, модели угроз и TCO.



## U26. Multi-tenancy AI SaaS

**Вопрос:** Изоляция пользователей равна tenant isolation?

**Ответ:** Нет. Права пользователей демонстрационного контура не доказывают межтенантную изоляцию.

**Что показать:** [SECURITY_ARCHITECTURE.md](../08-security/SECURITY_ARCHITECTURE.md) · [INFORMATION_ARCHITECTURE.md](../07-knowledge/INFORMATION_ARCHITECTURE.md) · [TECHNOLOGY_ALTERNATIVES.md](../11-production/TECHNOLOGY_ALTERNATIVES.md).

**Доказательства:** Пока проектный материал/расчёт, runtime по данной теме не заявлен..

**Что ещё доказать:** Тест отдельных tenant keys, cache/index namespace и quota.



## U27. Federated Learning / Privacy

**Вопрос:** Нужен ли federated learning?

**Ответ:** Для текущего RAG MVP обучение не нужно; FL — альтернатива при распределённом разрешённом обучении, не реализована.

**Что показать:** [DATASET_GOVERNANCE.md](../07-knowledge/DATASET_GOVERNANCE.md) · [SECURITY_ARCHITECTURE.md](../08-security/SECURITY_ARCHITECTURE.md) · [LLMOPS_AND_GOVERNANCE.md](../11-production/LLMOPS_AND_GOVERNANCE.md).

**Доказательства:** Пока проектный материал/расчёт, runtime по данной теме не заявлен..

**Что ещё доказать:** Сначала доказать бизнес-требование, модель угроз и полезность.



## U28. FinOps архитектура

**Вопрос:** Что делать при перерасходе?

**Ответ:** Раздельные cost drivers, лимит, unit economics и эксперимент +50%; фактического счёта нет.

**Что показать:** [TCO_MODEL.md](../12-economics/TCO_MODEL.md) · [BUSINESS_VALUE_AND_FINOPS.md](../12-economics/BUSINESS_VALUE_AND_FINOPS.md) · [FINOPS_OVERRUN_EXERCISE.md](FINOPS_OVERRUN_EXERCISE.md).

**Доказательства:** Пока проектный материал/расчёт, runtime по данной теме не заявлен..

**Что ещё доказать:** Фактические метки потребления, бюджет и тест влияния оптимизаций на качество.



## U29. Технологический радар

**Вопрос:** Какие технологии пока не нужны?

**Ответ:** Принятие зависит от workload, модели угроз, benchmark и операционной цены; без автоматического выбора.

**Что показать:** [TECHNOLOGY_ALTERNATIVES.md](../11-production/TECHNOLOGY_ALTERNATIVES.md) · [ADR_REGISTER.csv](../04-decisions/ADR_REGISTER.csv) · [ECONOMIC_TRACE.csv](../12-economics/ECONOMIC_TRACE.csv).

**Доказательства:** Пока проектный материал/расчёт, runtime по данной теме не заявлен..

**Что ещё доказать:** Испытания альтернатив и согласованная периодичность пересмотра.



## U30. Ethical AI и Governance

**Вопрос:** Кто отвечает за решение ИИ?

**Ответ:** Модель даёт черновик, человек решает; карточка системы и перерасход оформлены; fairness и аудит не доказаны.

**Что показать:** [DATASET_GOVERNANCE.md](../07-knowledge/DATASET_GOVERNANCE.md) · [LLMOPS_AND_GOVERNANCE.md](../11-production/LLMOPS_AND_GOVERNANCE.md) · [MODEL_CARD.md](MODEL_CARD.md) · [FINOPS_OVERRUN_EXERCISE.md](FINOPS_OVERRUN_EXERCISE.md).

**Доказательства:** Пока проектный материал/расчёт, runtime по данной теме не заявлен..

**Что ещё доказать:** Подпись owner, источник модели, slice evaluation, appeal и контроль FinOps.



## U31. API как продукт

**Вопрос:** Как потребитель использует API?

**Ответ:** Контракты и запуск демо есть, версионирование/квоты/SLA и внешняя приёмка — цели.

**Что показать:** [API_CONTRACTS.md](../06-algorithms/API_CONTRACTS.md) · [SYSTEM_REQUIREMENTS.md](../03-requirements/SYSTEM_REQUIREMENTS.md) · [QUICKSTART.md](../09-mvp/QUICKSTART.md).

**Доказательства:** HTTP_R10: 38/38 (R10 loopback HTTP smoke, not load or browser).

**Что ещё доказать:** Contract conformance, product onboarding, SLA и deprecation.


# 11 — Целевая промышленная архитектура ALINA

**R11: проект целевого состояния, не развёрнутая система.** 2026-12-16T17:15:06.304706+03:00.

[Главная](../../README.md) · [Паспорт](../00-passport/PROJECT_PASSPORT.md) · [Альбом R05](../05-architecture/ARCHITECTURE_ALBUM.md) · [Безопасность](../08-security/README.md) · [Испытания](../10-evaluation/TEST_RESULTS.md) · [Дневники архитектора](../../ARCHITECT_DIARY.md) и [разработчика](../../DEVELOPMENT_DIARY.md).

## 1. Почему отдельны M1, M4, M5

Исторический M1: 14/14; R10 HTTP: 38/38; Studio deterministic repeat: 26/26. Это локальный ограниченный evidence, не Production. M1 сохраняется как учебный вертикальный срез. Архивная карта M1–M5: [ART-0005](../../sources/demo/docs/defense/M1_BASELINE_20261213-164109-021531/M1_M5_ROADMAP.md); build/reproducibility: [ART-0084](../../sources/mvp/docs/architecture/ALINA_BUILD_ARCHITECTURE_v0.1.md) · [ART-0085](../../sources/mvp/docs/architecture/ALINA_BUILD_REPRODUCIBILITY_v0.1.md); исходный анализ архитектуры/испытаний: [ART-0091](../../sources/audit/ARCHITECTURE_IMPLEMENTATION_REVIEW.md) · [ART-0092](../../sources/audit/SECURE_E2E_REVIEW.md).

| Профиль | Назначение | Условие перехода |
|---|---|---|
| M1 | Синтетическая демонстрация, один локальный стенд, минимальная вертикаль | Исторические результаты; отдельно teacher reproducibility и разрешение на сдачу |
| M2 | Рабочий прототип пилота, постоянное локальное хранение, точная политика, ingestion/OCR, сравнение RAG | Согласованные критерии R03, negative suite, gold corpus, business experiment, full isolated retest |
| M3 | Управляемые знания и агентные конфигурации, reviewer, revoke | Versioned release, validated API/tools, race/revoke, независимая оценка |
| M4 | Эксплуатационно зрелая система ограниченного согласованного функционала | Нагрузочные, security, restore, supply chain, SLO, runbooks, sign-off; лишь кандидат готовности после evidence |
| M5 | FULL функциональность CMP19–22 плюс M4 эксплуатация | Отдельная предметная квалификация, export approval и остаточные риски |

Не требуется строить все 22 CMP как 22 микросервиса. Компонент — логическая ответственность; разносить только при доказанном выигрыше изоляции, независимого масштабирования или команды. M2 сохраняет modular monolith + workers и отдельные хранилища; разделение M4 следует измерениям.

## 2. Схемы и границы

- [OPS-01 целевое развёртывание](views/OPS-01.md): внутренний ingress, control/data plane, асинхронный ingestion, локальный GPU, аудит, резервирование.
- [OPS-02 поставка](views/OPS-02.md): от требования и ADR до signed release, gates, rollback.
- [OPS-03 восстановление](views/OPS-03.md): сначала authority/policy, затем производные индексы.
- [OPS-04 LLMOps](views/OPS-04.md): независимый approval tuple модели, prompt, RAG, KB.

Схемы описывают логические связи, а не физическую HA топологию. [Реестр схем](PRODUCTION_VIEW_REGISTER.csv); пары исходников проверены, Mermaid parser/render не запускались.

### Логические контуры и физическая композиция

| Слой | Кандидат M2 | M4 после измерений | Причина |
|---|---|---|---|
| Gateway / IAM | Один локальный authenticated API + policy boundary | Redundant ingress/API, внутренний IdP, policy service с fail-closed semantics | Не переносить решение в LLM; независимая проверка scope |
| Ingestion | Отдельный parser worker, durable job + quarantine | Ограниченный pool workers, retry/dead-letter, backpressure | Тяжёлый OCR не блокирует запросы; parser не исполняет документ |
| Workflow | Ограниченный state machine, LangGraph candidate | Stateless gateway + checkpoints, bounded admission | Предсказуемая арность шагов; recovery по request id |
| Хранение | PostgreSQL authority, originals, Neo4j/Qdrant как сравниваемые projections | Согласованные replicas/backup; альтернативный storage после теста | Нет двух источников права; rebuilt projections не имеют права выдавать stale |
| Модель | Локальный Ollama исторически, закреплённый модельный артефакт | Сравнить Ollama/llama.cpp с vLLM/SGLang по поддержке модели, latency/throughput/VRAM и лицензии | Не заявлять, что текущий GPU выдержит SLA; egress запрещён |
| Evidence / review | Exact citation + human review | Maker-checker, protected receipt, revocation gate | Ответ модели не становится автоматически утверждённым знанием |
| Operations | Compose candidate для пилота | Compose/VM или Kubernetes после workload & TCO | Kubernetes имеет операционную стоимость; не нужен ради самого Kubernetes |

Контрольные связи: [R04 ADR](../04-decisions/ADR_REGISTER.csv), [R06 контракты](../06-algorithms/DETAILED_DESIGN.md), [R07 data lineage](../07-knowledge/DATA_LINEAGE_TRACE.csv), [R08 policy](../08-security/SECURITY_CONTROL_REGISTER.csv).

### Политика взаимодействия
Только утверждённый principal/tenant/scope → PEP до retrieval, на graph path и output; авторитетный ACL/epoch в транзакционном контуре. Служебные identity и закрытые сети, TLS/secret lifecycle проектируются отдельно; никакого direct public доступа к БД, модельному endpoint или parser. Для чувствительной выдачи сначала сверить epoch и обязательный audit gate; не стримить непроверенные токены. Отсутствие политики/невозможность проверки — controlled deny. Распределённая согласованность review/revoke требует race/crash приемки: нельзя утверждать атомарность по рисунку.

Для EDA: transactional outbox metadata+event, event_id/version/tenant, at-least-once delivery с idempotent consumer, DLQ без raw sensitive payload, consumer checkpoint и replay. Повторный event не создаёт дубликат знания. Приоритеты и лимиты ingestion отдельно от интерактивного queue. При заблокированной очереди reject с retry hint или park job; никаких неуправляемых retries и external fallback.

## 3. Операционные материалы

[Переходы и WBS](MATURITY_ROADMAP.md) · [Sizing](CAPACITY_PLAN.md) · [MLOps/LLMOps](LLMOPS_AND_GOVERNANCE.md) · [CI/CD и IaC](DELIVERY_AND_OPERATIONS.md) · [HA/DR и SRE](SRE_HA_DR.md) · [Решения по альтернативам](TECHNOLOGY_ALTERNATIVES.md).

Все указанные будущие топологии, лимиты и функции: design candidates. Никаких новых контейнеров, network tests, service probes, training, production sign-off в R11.

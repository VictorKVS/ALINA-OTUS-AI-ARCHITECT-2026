# 07 — Информационное обеспечение ALINA

**R07 — информационная архитектура-кандидат; изолированные учебные проверки, не ALINA E2E.** 2026-12-16T16:43:53.291103+03:00.

[Главная](../../README.md) · [ТЗ](../04-decisions/TECHNICAL_SPECIFICATION.md) · [Альбом](../05-architecture/ARCHITECTURE_ALBUM.md) · [LLD](../06-algorithms/DETAILED_DESIGN.md) · [ИБ](../08-security/README.md) · [Испытания](../10-evaluation/README.md) · [Дневники архитектора](../../ARCHITECT_DIARY.md) и [разработчика](../../DEVELOPMENT_DIARY.md).

## Задача

Из разрешённых документов извлекать проверяемые фрагменты, утверждения и связи, сохраняя компетентность, происхождение, версии и права. На следующей вехе превращать подтверждённые знания в управляемые KB, prompt/RAG и профиль агента. Не считать каждый извлечённый фрагмент утверждённым знанием, и не приравнивать корпус retrieval к обучающему датасету.

## Информационный поток

```mermaid
flowchart LR
 SRC[SourceVersion] --> BL[ContentBlock and locator]
 BL --> CL[Claim candidate]
 CL --> EL[EvidenceLink]
 EL --> G[GraphNode / GraphEdge]
 BL --> V[VectorRef]
 ACL[Authoritative ACL and epoch] --> G
 ACL --> V
 G --> RET[Scoped retrieval]
 V --> RET
 RET --> D[Draft + citations]
 D --> RV[Independent reviewer]
 RV --> KB[Approved KBVersion M3]
 KB --> P[Prompt / RAG profile M3]
 P --> AM[AgentManifest M3]
 AM --> RUN[Authorized AgentRun]
 ACL --> RUN
 RUN --> D
 KB -.-> EX[FULL MethodPackage M5]
```

[18 сущностей](DATA_ENTITY_REGISTER.csv) · [13 правил качества и доступа](DATA_QUALITY_RULES.csv) · [Трассировка данных → CMP → SR → PORT → test](DATA_LINEAGE_TRACE.csv). Поля новых DATA-CAND производны от исторической предметной модели и R05/R06; это не физический DDL или новая утверждённая API схема.

Историческая основа: [ART-0089](../../sources/audit/OTUS_ENGINEERING_REVIEW.md) (Source, Fragment, Claim, EvidenceLink, GraphNode/Edge, AgentRun, AnalyticReport) · [ART-0039](../../sources/demo/docs/defense/M1_BASELINE_20261213-164109-021531/source_snapshot/docs/architecture/FATHER_ALINA_L3_SEQUENCE_DFD_ER_DEPLOYMENT_v0.1.md) (ER) · [ART-0038](../../sources/demo/docs/defense/M1_BASELINE_20261213-164109-021531/source_snapshot/docs/architecture/contracts/alina-core-draft.schema.json) (JSON schema) · [ART-0093](../../sources/audit/CMP04_CMP09_REVIEW.md) (исторический код storage/retrieval).

## Authoritative vs. производные данные

- SQL/metadata — авторитетный источник policy, source edition, review и version lifecycle; неизменяемые исходники хранятся отдельно. Graph/vector stores — восстанавливаемые проекции, не источник полномочий.
- Locator связывает версию исходника, страницу/регион, текстовый offset и проверенный checksum, а не только имя файла.
- Claim type: source assertion, extracted, inferred, hypothesis. Evidence relation: supports, refutes, quotes, derived_from. Не сворачивать противоречия в вымышленное согласие.
- Node/edge/entity resolution — внутри разрешённого контекста; политика производного результата учитывает все обязательные основания. Удаление/отзыв прекращает выдачу до очистки проекций.
- Публиковать только immutable KBVersion с fingerprint и независимым receipt; prompt/RAG/model/index/policy версии закрепляются в AgentManifest. Отзыв проверяется и на последней границе выдачи.

## От M1 к FULL

Исторический M1: синтетические данные, локальная модель, временные хранилища и ограниченный scoped retrieval. По архиву BGE-M3, 1024 измерения, cosine vector index — исторические параметры конкретного стенда, не обязательный production выбор ([ART-0011](../../sources/demo/docs/defense/M1_BASELINE_20261213-164109-021531/evidence/cmp05_public_model.json) · [ART-0093](../../sources/audit/CMP04_CMP09_REVIEW.md)). 0 утверждённых знаний. Новые schema/type/ACL проверки не подтверждаются только M1.

- M2: воспроизводимый ingestion, качество OCR, выдача с источником, версии и сравнение vector/hybrid/graph.
- M3: независимая оценка, KB lifecycle, конфигурации агентов, отзыв, разделение DEV/TEST.
- M4: governance, наблюдаемость, стабильность, управление ресурсами, backup/rebuild.
- M5: профессиональный пакет, экспертиза, temporal evaluation и разрешённый экспорт.

## Математика и эксперимент

[Математика RAG/GraphRAG и метрики](RAG_MATHEMATICS.md). [Управление корпусом и обучением](DATASET_GOVERNANCE.md). [План оценки](KNOWLEDGE_EVALUATION.md). [Учебная математическая проверка](reference/REFERENCE_CHECK_REPORT.json): 15/15 PASS на собственных абстрактных данных. Проверяются cosine, ограниченный доступ, версия, span, метрики, разбиение и temporal cutoff. Это не запуск Qdrant/Neo4j/LLM, не тест реального сервиса и не доказательство безопасности.

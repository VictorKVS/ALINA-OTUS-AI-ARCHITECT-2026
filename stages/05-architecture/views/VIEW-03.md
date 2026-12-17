# VIEW-03 — C4 L2 — целевая логическая система FULL

[Альбом](../ARCHITECTURE_ALBUM.md) · [Реестр компонентов](../COMPONENT_REGISTER.csv) · [Трассировка](../ARCHITECTURE_TRACE.csv) · [Исходник Mermaid](../mermaid/VIEW-03.mmd) · [ТЗ](../../04-decisions/TECHNICAL_SPECIFICATION.md) · [Главная](../../../README.md).

**Статус:** FULL_LOGICAL_DESIGN. Представление подготовлено 2026-12-16T16:17:29.166150+03:00. Не является доказательством выполнения новых испытаний.

Сохраняются исходные logical containers. Границы control/data не определяют число микросервисов; M2/M3/M4 и FULL требуют отдельной реализации/испытаний. Обращения к внутренним данным и инструментам выполняются по политике, а не напрямую клиентами.

```mermaid
flowchart TB
  U[Аналитик / эксперт] --> WEB[Web UI]
  WEB --> API[API Gateway CMP-01]
  AG[Внешний агент] --> KAPI[Agent Knowledge API CMP-16]
  subgraph CONTROL[Control plane]
    API
    IAM[Identity and Policy CMP-02]
    ORCH[Stateful Orchestrator CMP-08/10]
    DES[Prompt / RAG Design CMP-11/12]
    REVIEW[Review and KB release CMP-13/14]
    CONF[Agent Config Registry CMP-15]
    KAPI
    AUD[Audit and Provenance CMP-17/18]
  end
  subgraph DATA[Restricted data plane]
    ING[Ingestion CMP-03/04]
    EV[Evidence and Index CMP-05/06/07]
    RET[Authorized Retrieval CMP-09]
    SERVE[Local LLM Serving]
    META[(Metadata / ACL / versions)]
    RAW[(Source object store)]
    KG[(Graph projection)]
    VEC[(Vector projection)]
  end
  subgraph FULL[FULL functionality M5]
    P[Profile Factory CMP-19]
    C[Expert Commission CMP-20]
    E[Research / Backtesting CMP-21]
    X[Package Publisher CMP-22]
  end
  API --> IAM
  API --> ING
  API --> ORCH
  ING --> RAW
  ING --> EV
  EV --> META
  EV --> KG
  EV --> VEC
  EV --> SERVE
  ORCH --> RET
  RET --> IAM
  RET --> META
  RET --> KG
  RET --> VEC
  RET -->|Authorized only| ORCH
  ORCH --> SERVE
  ORCH --> REVIEW
  REVIEW --> IAM
  REVIEW --> META
  DES --> CONF
  REVIEW --> CONF
  KAPI --> IAM
  KAPI --> CONF
  KAPI --> RET
  API --> AUD
  IAM --> AUD
  REVIEW --> AUD
  P --> DES
  C --> REVIEW
  E --> REVIEW
  CONF --> X
  REVIEW --> X
  X --> IAM
```

**Компоненты представления:** CMP-01, CMP-02, CMP-03, CMP-04, CMP-05, CMP-06, CMP-07, CMP-08, CMP-09, CMP-10, CMP-11, CMP-12, CMP-13, CMP-14, CMP-15, CMP-16, CMP-17, CMP-18, CMP-19, CMP-20, CMP-21, CMP-22.

**Источники:** [ART-0036](../../../sources/demo/docs/defense/M1_BASELINE_20261213-164109-021531/source_snapshot/docs/architecture/ALINA_C4_L1_L2_FULL_MVP_v0.1.md) · [ART-0037](../../../sources/demo/docs/defense/M1_BASELINE_20261213-164109-021531/source_snapshot/docs/architecture/ALINA_PROGRAM_BLOCKS_AND_BUILD_PLAN_v0.1.md) · [ART-0039](../../../sources/demo/docs/defense/M1_BASELINE_20261213-164109-021531/source_snapshot/docs/architecture/FATHER_ALINA_L3_SEQUENCE_DFD_ER_DEPLOYMENT_v0.1.md). Оригиналы неизменны. Связанные требования/ADR/кейсы: [матрица](../ARCHITECTURE_TRACE.csv). Проверка синтаксиса и визуальный review Mermaid остаются отдельным gate, если рендерер не использован.

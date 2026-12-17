# VIEW-12 — Deployment — целевой DEP-2/3

[Альбом](../ARCHITECTURE_ALBUM.md) · [Реестр компонентов](../COMPONENT_REGISTER.csv) · [Трассировка](../ARCHITECTURE_TRACE.csv) · [Исходник Mermaid](../mermaid/VIEW-12.mmd) · [ТЗ](../../04-decisions/TECHNICAL_SPECIFICATION.md) · [Главная](../../../README.md).

**Статус:** TARGET_M4_M5_DEPLOYMENT. Представление подготовлено 2026-12-16T16:17:29.166150+03:00. Не является доказательством выполнения новых испытаний.

Проектное масштабирование после измерения workload. Kubernetes/оркестрация, HA, GPU pool и DR — кандидаты, не факт реализации. SLO, replicas, CPU/RAM/GPU, RPO/RTO и денежный бюджет TBD. DEP-4 регулируемый контур — отдельный overlay после установления требований системы.

```mermaid
flowchart TB
  U[Authorized clients] --> I[Ingress / WAF / quotas]
  subgraph CONTROL[Controlled services zone]
    I --> API[API replicas]
    API --> PDP[Policy replicas fail closed]
    API --> Q[Bounded task queue]
    Q --> W[Parser / Index / Agent workers]
    W --> PDP
    W --> V[Review / output gate]
    V --> PDP
  end
  subgraph GPU[Isolated GPU zone]
    S[Inference scheduler and GPU pool]
  end
  subgraph DATA[Restricted data zone]
    DB[(HA SQL and ACL)]
    KG[(Graph / vector projections)]
    OBJ[(Source / version objects)]
  end
  subgraph AUDIT[Audit and recovery zone]
    AU[(Restricted audit)]
    B[(Backup and DR)]
  end
  subgraph FULL[M5 modules]
    F[Profiles / Commission / Backtesting / Export]
  end
  W --> S
  PDP --> DB
  W --> KG
  W --> OBJ
  V --> DB
  V --> AU
  DB --> B
  OBJ --> B
  F --> PDP
  F --> V
```

**Компоненты представления:** CMP-01, CMP-02, CMP-03, CMP-04, CMP-05, CMP-06, CMP-07, CMP-08, CMP-09, CMP-10, CMP-11, CMP-12, CMP-13, CMP-14, CMP-15, CMP-16, CMP-17, CMP-18, CMP-19, CMP-20, CMP-21, CMP-22.

**Источники:** [ART-0039](../../../sources/demo/docs/defense/M1_BASELINE_20261213-164109-021531/source_snapshot/docs/architecture/FATHER_ALINA_L3_SEQUENCE_DFD_ER_DEPLOYMENT_v0.1.md) · [ART-0084](../../../sources/mvp/docs/architecture/ALINA_BUILD_ARCHITECTURE_v0.1.md) · [ART-0085](../../../sources/mvp/docs/architecture/ALINA_BUILD_REPRODUCIBILITY_v0.1.md) · [ART-0005](../../../sources/demo/docs/defense/M1_BASELINE_20261213-164109-021531/M1_M5_ROADMAP.md). Оригиналы неизменны. Связанные требования/ADR/кейсы: [матрица](../ARCHITECTURE_TRACE.csv). Проверка синтаксиса и визуальный review Mermaid остаются отдельным gate, если рендерер не использован.

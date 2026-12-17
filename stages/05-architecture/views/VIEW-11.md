# VIEW-11 — Deployment — локальный DEP-0 и пилот DEP-1

[Альбом](../ARCHITECTURE_ALBUM.md) · [Реестр компонентов](../COMPONENT_REGISTER.csv) · [Трассировка](../ARCHITECTURE_TRACE.csv) · [Исходник Mermaid](../mermaid/VIEW-11.mmd) · [ТЗ](../../04-decisions/TECHNICAL_SPECIFICATION.md) · [Главная](../../../README.md).

**Статус:** TARGET_DEP0_DEP1. Представление подготовлено 2026-12-16T16:17:29.166150+03:00. Не является доказательством выполнения новых испытаний.

DEP-0 — предлагаемое локальное размещение для повторяемого MVP, не заявление, что весь архив M1 запущен через Compose. DEP-1 — пилот с отдельным GPU и persistent data. Реальные порты, образ, версии, запуск и performance сверяются на этапе 09; не публиковать внутренние БД.

```mermaid
flowchart TB
  subgraph LOCAL[DEP-0 Single controlled host]
    UI[Local UI / API entry]
    APP[Modular API IAM Knowledge Agent Review]
    OCR[Isolated Parser Worker]
    GPU[Local GPU inference]
    STORE[(Metadata / Graph / Vector / files)]
    LOG[(Reduced audit)]
    UI --> APP
    APP --> OCR
    APP --> GPU
    APP --> STORE
    APP --> LOG
  end
  subgraph PILOT[DEP-1 On-prem pilot candidate]
    GW[Restricted Gateway and policy]
    WK[Ingestion Retrieval Review Workers]
    G1[Dedicated inference host]
    DB[(Persistent restricted stores)]
    BK[(Verified backup)]
    GW --> WK
    WK --> G1
    WK --> DB
    DB --> BK
  end
  LOCAL -.->|Qualify M2 then pilot| PILOT
```

**Компоненты представления:** CMP-01, CMP-02, CMP-03, CMP-04, CMP-05, CMP-06, CMP-07, CMP-08, CMP-09, CMP-10, CMP-11, CMP-12, CMP-13, CMP-14, CMP-15, CMP-16, CMP-17, CMP-18.

**Источники:** [ART-0039](../../../sources/demo/docs/defense/M1_BASELINE_20261213-164109-021531/source_snapshot/docs/architecture/FATHER_ALINA_L3_SEQUENCE_DFD_ER_DEPLOYMENT_v0.1.md) · [ART-0084](../../../sources/mvp/docs/architecture/ALINA_BUILD_ARCHITECTURE_v0.1.md) · [ART-0085](../../../sources/mvp/docs/architecture/ALINA_BUILD_REPRODUCIBILITY_v0.1.md). Оригиналы неизменны. Связанные требования/ADR/кейсы: [матрица](../ARCHITECTURE_TRACE.csv). Проверка синтаксиса и визуальный review Mermaid остаются отдельным gate, если рендерер не использован.

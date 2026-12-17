# OPS-01 — Целевое развёртывание M4 — логическое, не кластер

[Назад к Production](../PRODUCTION_ARCHITECTURE.md) · [Исходник](../mermaid/OPS-01.mmd) · [Альбом R05](../../05-architecture/ARCHITECTURE_ALBUM.md)

Статус: PROPOSED / NOT DEPLOYED. Связи: VIEW-03,VIEW-05,VIEW-09,VIEW-12; SR-FR-01,02,03,04,06,07,09,10,13,17,18; SR-NFR-02,05,08,09,11.

```mermaid
flowchart TB
  U[Employee or reviewer] --> RP[Internal ingress]
  ERP[Approved read-only adapter] --> ING
  subgraph Control
    RP --> API[Gateway PEP]
    API --> PDP[Identity and PDP]
    API --> WF[Bounded workflow]
    WF --> OUT[Evidence and output PEP]
    PDP --> OUT
  end
  subgraph Async
    ING[Quarantine and parse] --> JOB[Bounded jobs]
    JOB --> IDX[Versioned index workers]
  end
  subgraph Restricted_data
    SQL[(Authoritative metadata and ACL)]
    DOC[(Versioned originals)]
    KG[(Graph projection)]
    VEC[(Vector projection)]
    BK[(Isolated backups)]
  end
  WF --> RET[Scoped retrieval PEP]
  RET --> PDP
  RET --> SQL
  RET --> DOC
  RET --> KG
  RET --> VEC
  IDX --> SQL
  IDX --> DOC
  IDX --> KG
  IDX --> VEC
  SQL --> BK
  DOC --> BK
  WF --> GPU[Local model serving]
  OUT --> RP
  API --> OBS[Safe telemetry and audit]
  WF --> OBS
  PDP --> OBS
  OBS --> AUD[(Protected audit store)]
```

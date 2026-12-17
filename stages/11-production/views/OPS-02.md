# OPS-02 — Поставка и модельный выпуск — Gate G0–G7

[Назад к Production](../PRODUCTION_ARCHITECTURE.md) · [Исходник](../mermaid/OPS-02.mmd) · [Альбом R05](../../05-architecture/ARCHITECTURE_ALBUM.md)

Статус: PROPOSED / NOT DEPLOYED. Связи: ADR-SUB-04-08,09,10,11; SR-FR-14,15,17,18; SR-NFR-07,08,10,11.

```mermaid
flowchart LR
  A[Requirement and ADR] --> B[Reviewed changes]
  B --> C[Tests and scans]
  C --> D[Locked build and SBOM]
  D --> E[Sign and verify]
  E --> F[Isolated integration]
  F --> G[Quality and policy gates]
  G --> H{Independent approval}
  H -->|deny| X[Hold and remediate]
  H -->|allow| I[Staged deploy]
  I --> J[Observe and validate]
  J --> K{SLO and security OK}
  K -->|yes| L[Promote exact digest]
  K -->|no| M[Stop and safe rollback]
  M --> X
```

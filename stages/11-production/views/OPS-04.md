# OPS-04 — Модель и знания — разные версии и права выпуска

[Назад к Production](../PRODUCTION_ARCHITECTURE.md) · [Исходник](../mermaid/OPS-04.mmd) · [Альбом R05](../../05-architecture/ARCHITECTURE_ALBUM.md)

Статус: PROPOSED / NOT DEPLOYED. Связи: ADR-SUB-04-05,06,08,11; SR-FR-11,12,14,15,16,18; SR-NFR-01,02,07,10.

```mermaid
flowchart LR
  D[Authorized dataset manifest] --> Q[Split and data eligibility gates]
  Q --> E[Offline independent evaluation]
  M[Model digest and license] --> E
  P[Prompt and RAG config digest] --> E
  K[KB and index revision] --> E
  E --> R{Reviewer approves exact tuple}
  R -->|deny| H[Hold]
  R -->|allow| A[Approved release manifest]
  A --> S[Shadow then staged local serving]
  S --> V[Metrics and drift]
  V --> E
  Z[Revoke current policy epoch] --> S
```

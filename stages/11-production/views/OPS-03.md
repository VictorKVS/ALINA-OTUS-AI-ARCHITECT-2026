# OPS-03 — Восстановление — политика и версия опережают индекс

[Назад к Production](../PRODUCTION_ARCHITECTURE.md) · [Исходник](../mermaid/OPS-03.mmd) · [Альбом R05](../../05-architecture/ARCHITECTURE_ALBUM.md)

Статус: PROPOSED / NOT DEPLOYED. Связи: ADR-SUB-04-03,07,10; SR-NFR-02,07,08,11; SEC-CTRL-04,13,15,16.

```mermaid
flowchart TB
  A[Incident and stop admission] --> B[Isolate failing service]
  B --> C[Select signed compatible backup]
  C --> D[Restore authoritative originals and metadata]
  D --> E[Restore or replay policy and revocation journal]
  E --> F[Verify integrity and current policy epoch]
  F --> G[Rebuild derived graph and vector indexes]
  G --> H[Verify source version and ACL tests]
  H --> I{Recovery gates pass}
  I -->|no| J[Remain closed and escalate]
  I -->|yes| K[Resume scoped traffic gradually]
  K --> L[Record achieved RPO and RTO]
```

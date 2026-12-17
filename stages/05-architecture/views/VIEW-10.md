# VIEW-10 — GraphRAG — происхождение и видимость знания

[Альбом](../ARCHITECTURE_ALBUM.md) · [Реестр компонентов](../COMPONENT_REGISTER.csv) · [Трассировка](../ARCHITECTURE_TRACE.csv) · [Исходник Mermaid](../mermaid/VIEW-10.mmd) · [ТЗ](../../04-decisions/TECHNICAL_SPECIFICATION.md) · [Главная](../../../README.md).

**Статус:** TARGET_GRAPH_LINEAGE. Представление подготовлено 2026-12-16T16:17:29.166150+03:00. Не является доказательством выполнения новых испытаний.

Иллюстративная онтология. Каждый кандидат claim/ребро должен ссылаться на валидное разрешённое доказательство и редакцию. Видимость производного объекта не шире разрешений исходных доказательств согласно проверяемой политике. Фактический M1 не доказывает полезность graph expansion для всех вопросов.

```mermaid
flowchart LR
  S[SourceVersion and ACL] -->|CONTAINS| B[ContentBlock and Locator]
  B -->|SUPPORTS| E[EvidenceLink]
  E -->|SUPPORTS| C[Claim candidate]
  C -->|SUBJECT| X[Entity A]
  C -->|OBJECT| Y[Entity B]
  X -->|Relation with claim provenance| Y
  B -->|DERIVED| V[Vector reference]
  E -->|MEMBER OF| K[KBVersion candidate]
  K -->|Review decision| AP[Approved version]
  S -.->|Revocation invalidates derived access| K
  S -.->|Version and ACL lineage| V
```

**Компоненты представления:** CMP-03, CMP-04, CMP-05, CMP-06, CMP-07, CMP-09, CMP-13, CMP-14, CMP-18.

**Источники:** [ART-0037](../../../sources/demo/docs/defense/M1_BASELINE_20261213-164109-021531/source_snapshot/docs/architecture/ALINA_PROGRAM_BLOCKS_AND_BUILD_PLAN_v0.1.md) · [ART-0039](../../../sources/demo/docs/defense/M1_BASELINE_20261213-164109-021531/source_snapshot/docs/architecture/FATHER_ALINA_L3_SEQUENCE_DFD_ER_DEPLOYMENT_v0.1.md) · [ART-0093](../../../sources/audit/CMP04_CMP09_REVIEW.md). Оригиналы неизменны. Связанные требования/ADR/кейсы: [матрица](../ARCHITECTURE_TRACE.csv). Проверка синтаксиса и визуальный review Mermaid остаются отдельным gate, если рендерер не использован.

# VIEW-09 — ER — метаданные и жизненный цикл

[Альбом](../ARCHITECTURE_ALBUM.md) · [Реестр компонентов](../COMPONENT_REGISTER.csv) · [Трассировка](../ARCHITECTURE_TRACE.csv) · [Исходник Mermaid](../mermaid/VIEW-09.mmd) · [ТЗ](../../04-decisions/TECHNICAL_SPECIFICATION.md) · [Главная](../../../README.md).

**Статус:** TARGET_LOGICAL_ER. Представление подготовлено 2026-12-16T16:17:29.166150+03:00. Не является доказательством выполнения новых испытаний.

Логическое отображение предметной области, не DDL. PK/FK, tenant keys, cardinalities, миграции, транзакции и physical indexes подлежат сопоставлению с контрактами. ACL source/member и reviewer event обязательны; конкретный ER не доказывает derivation security.

```mermaid
erDiagram
  PRINCIPAL ||--o{ ROLE_BINDING : has
  ROLE ||--o{ ROLE_BINDING : assigned
  ROLE ||--o{ ACL_GRANT : grants
  SOURCE ||--o{ SOURCE_VERSION : versioned
  SOURCE_VERSION ||--o{ ACL_GRANT : protected
  SOURCE_VERSION ||--o{ CONTENT_BLOCK : contains
  CONTENT_BLOCK ||--o{ EVIDENCE_LINK : locates
  CLAIM ||--o{ EVIDENCE_LINK : supported_by
  CONTENT_BLOCK ||--o{ VECTOR_REF : projected
  CLAIM ||--o{ GRAPH_RELATION : participates
  KNOWLEDGE_BASE ||--o{ KB_VERSION : versioned
  KB_VERSION ||--o{ KB_SOURCE_MEMBER : includes
  SOURCE_VERSION ||--o{ KB_SOURCE_MEMBER : referenced
  KB_VERSION ||--o{ REVIEW_DECISION : reviewed
  PRINCIPAL ||--o{ REVIEW_DECISION : decides
  KB_VERSION ||--o{ REVOCATION_RECORD : revoked
  KB_VERSION ||--o{ AGENT_MANIFEST : bound
  PROMPT_VERSION ||--o{ AGENT_MANIFEST : configured
  RAG_PROFILE_VERSION ||--o{ AGENT_MANIFEST : configured
  PRINCIPAL ||--o{ AGENT_RUN : initiates
  AGENT_MANIFEST ||--o{ AGENT_RUN : executes
  AGENT_RUN ||--o{ AUDIT_EVENT : emits
```

**Компоненты представления:** CMP-02, CMP-03, CMP-04, CMP-05, CMP-06, CMP-07, CMP-13, CMP-14, CMP-15, CMP-16, CMP-17, CMP-18.

**Источники:** [ART-0039](../../../sources/demo/docs/defense/M1_BASELINE_20261213-164109-021531/source_snapshot/docs/architecture/FATHER_ALINA_L3_SEQUENCE_DFD_ER_DEPLOYMENT_v0.1.md) · [ART-0038](../../../sources/demo/docs/defense/M1_BASELINE_20261213-164109-021531/source_snapshot/docs/architecture/contracts/alina-core-draft.schema.json) · [ART-0088](../../../sources/mvp/docs/lld/AUTH_EVIDENCE_DESIGN_RTM_v0.1.csv). Оригиналы неизменны. Связанные требования/ADR/кейсы: [матрица](../ARCHITECTURE_TRACE.csv). Проверка синтаксиса и визуальный review Mermaid остаются отдельным gate, если рендерер не использован.

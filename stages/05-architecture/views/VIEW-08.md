# VIEW-08 — Sequence — отзыв, гонки и производные данные

[Альбом](../ARCHITECTURE_ALBUM.md) · [Реестр компонентов](../COMPONENT_REGISTER.csv) · [Трассировка](../ARCHITECTURE_TRACE.csv) · [Исходник Mermaid](../mermaid/VIEW-08.mmd) · [ТЗ](../../04-decisions/TECHNICAL_SPECIFICATION.md) · [Главная](../../../README.md).

**Статус:** TARGET_REVOCATION_DESIGN. Представление подготовлено 2026-12-16T16:17:29.166150+03:00. Не является доказательством выполнения новых испытаний.

Отзыв изменяет авторитетное право, до очистки проекций. Конкурентный output/revoke требуют согласованного gate и отдельного теста. Уже переданные байты не могут быть отозваны; будущая выдача должна блокироваться. Точный atomicity/locking protocol, RPO/RTO и срыв доставки — открыты.

```mermaid
sequenceDiagram
  actor O as Data Owner
  participant P as Policy and authoritative metadata
  participant K as CMP-14 Lifecycle
  participant R as CMP-09/16 Retrieval
  participant V as CMP-13 Output PEP
  participant I as CMP-06/07 Projections
  participant A as CMP-17/18 Audit
  O->>P: Authorize revoke
  P->>K: Commit revoked version or ACL change
  K->>A: Revoke receipt
  par Stop future access
    R->>P: Authoritative permission/version check
    P-->>R: Deny revoked resource
  and In-flight result before delivery
    V->>P: Final serialized release/revoke gate
    P-->>V: Deny stale permission
    V->>A: Refusal receipt
  and Rebuild projections
    K->>I: Invalidate and rebuild affected indexes
    I-->>A: Rebuild status
  end
```

**Компоненты представления:** CMP-02, CMP-03, CMP-06, CMP-07, CMP-09, CMP-10, CMP-13, CMP-14, CMP-16, CMP-17, CMP-18.

**Источники:** [ART-0039](../../../sources/demo/docs/defense/M1_BASELINE_20261213-164109-021531/source_snapshot/docs/architecture/FATHER_ALINA_L3_SEQUENCE_DFD_ER_DEPLOYMENT_v0.1.md) · [ART-0087](../../../sources/mvp/docs/lld/ALINA_AUTHORIZATION_FSM_v0.2_RU.md) · [ART-0092](../../../sources/audit/SECURE_E2E_REVIEW.md). Оригиналы неизменны. Связанные требования/ADR/кейсы: [матрица](../ARCHITECTURE_TRACE.csv). Проверка синтаксиса и визуальный review Mermaid остаются отдельным gate, если рендерер не использован.

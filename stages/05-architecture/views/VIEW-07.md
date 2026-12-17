# VIEW-07 — Sequence — загрузка, проверка и выпуск KB

[Альбом](../ARCHITECTURE_ALBUM.md) · [Реестр компонентов](../COMPONENT_REGISTER.csv) · [Трассировка](../ARCHITECTURE_TRACE.csv) · [Исходник Mermaid](../mermaid/VIEW-07.mmd) · [ТЗ](../../04-decisions/TECHNICAL_SPECIFICATION.md) · [Главная](../../../README.md).

**Статус:** TARGET_M3_RELEASE. Представление подготовлено 2026-12-16T16:17:29.166150+03:00. Не является доказательством выполнения новых испытаний.

Поступивший документ и производные данные остаются кандидатами до решения уполномоченного reviewer. Release — новая immutable версия, а не перезапись источника. M1 не подтверждает данную полную цепочку, утверждённых знаний в историческом результате 0.

```mermaid
sequenceDiagram
  actor U as Contributor
  participant P as CMP-02 Policy
  participant I as CMP-03/04 Ingestion
  participant E as CMP-05/06/07 Knowledge
  participant V as CMP-13 Validator
  actor H as Reviewer
  participant K as CMP-14 KB Lifecycle
  participant C as CMP-15 Config
  participant A as CMP-17/18 Audit
  U->>P: Upload permission
  alt Forbidden
    P-->>U: Denied
  else Allowed
    P-->>I: Admit source
    I->>I: Quarantine, hash, version, parse
    alt Invalid input
      I-->>U: Quarantine or refusal
    else Valid source
      I->>E: ContentBlock and locator
      E->>V: Candidate claims and provenance
      V->>H: Review evidence and defects
      H->>P: Reviewer authorization
      H->>K: Decision with reviewer identity
      K->>P: Release-time recheck
      alt Approved and authorized
        K->>K: Publish new immutable KBVersion
        K->>C: Version and release receipt
        K->>A: Audit and provenance
      else Rejected or unauthorized
        K->>A: Rejection receipt
        K-->>U: No release
      end
    end
  end
```

**Компоненты представления:** CMP-01, CMP-02, CMP-03, CMP-04, CMP-05, CMP-06, CMP-07, CMP-13, CMP-14, CMP-15, CMP-17, CMP-18.

**Источники:** [ART-0037](../../../sources/demo/docs/defense/M1_BASELINE_20261213-164109-021531/source_snapshot/docs/architecture/ALINA_PROGRAM_BLOCKS_AND_BUILD_PLAN_v0.1.md) · [ART-0039](../../../sources/demo/docs/defense/M1_BASELINE_20261213-164109-021531/source_snapshot/docs/architecture/FATHER_ALINA_L3_SEQUENCE_DFD_ER_DEPLOYMENT_v0.1.md) · [ART-0091](../../../sources/audit/ARCHITECTURE_IMPLEMENTATION_REVIEW.md). Оригиналы неизменны. Связанные требования/ADR/кейсы: [матрица](../ARCHITECTURE_TRACE.csv). Проверка синтаксиса и визуальный review Mermaid остаются отдельным gate, если рендерер не использован.

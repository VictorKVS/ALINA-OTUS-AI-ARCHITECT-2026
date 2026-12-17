# VIEW-06 — Sequence — запрос, retrieval и черновик

[Альбом](../ARCHITECTURE_ALBUM.md) · [Реестр компонентов](../COMPONENT_REGISTER.csv) · [Трассировка](../ARCHITECTURE_TRACE.csv) · [Исходник Mermaid](../mermaid/VIEW-06.mmd) · [ТЗ](../../04-decisions/TECHNICAL_SPECIFICATION.md) · [Главная](../../../README.md).

**Статус:** TARGET_QUERY_DESIGN. Представление подготовлено 2026-12-16T16:17:29.166150+03:00. Не является доказательством выполнения новых испытаний.

Проектный сценарий с обязательными проверками до retrieval, при построении контекста и перед выдачей. Результат — не утверждённый отчёт. Отказ при недоступности PDP/недостатке доказательств; запрет частичной чувствительной streaming-выдачи до проверки. Исторический M1 подтвердил ограниченную часть цепочки, но не все эти переходы.

```mermaid
sequenceDiagram
  actor U as Analyst
  participant G as CMP-01 Gateway
  participant P as CMP-02 Policy
  participant R as CMP-08/09 Retrieval
  participant W as CMP-10 Workflow
  participant L as Local LLM
  participant V as CMP-13 Validator
  participant A as CMP-17 Audit
  U->>G: Request and credentials
  G->>P: Authenticate and authorize
  alt Deny or unavailable
    P-->>G: Deny
    G-->>U: Safe refusal
  else Permit
    G->>R: Scoped query and version
    R->>P: Pre and per-resource checks
    R->>R: Authorized search only
    R->>P: Recheck candidate rights
    alt No allowed evidence or denied
      R-->>G: No usable evidence
      G-->>U: Safe refusal
    else Valid scoped evidence
      R-->>W: Evidence context and locators
      W->>L: Bounded prompt with allowed context
      L-->>W: Draft candidate
      W->>V: Draft and evidence
      V->>P: Final policy check
      V->>A: Reduced decision event
      alt Evidence and policy valid
        V-->>G: Verified draft
        G-->>U: Draft and permitted citations
      else Defect or revoked
        V-->>G: Refusal or review required
        G-->>U: Safe response
      end
    end
  end
```

**Компоненты представления:** CMP-01, CMP-02, CMP-08, CMP-09, CMP-10, CMP-13, CMP-17.

**Источники:** [ART-0039](../../../sources/demo/docs/defense/M1_BASELINE_20261213-164109-021531/source_snapshot/docs/architecture/FATHER_ALINA_L3_SEQUENCE_DFD_ER_DEPLOYMENT_v0.1.md) · [ART-0092](../../../sources/audit/SECURE_E2E_REVIEW.md) · [ART-0013](../../../sources/demo/docs/defense/M1_BASELINE_20261213-164109-021531/evidence/m1_final_report.json). Оригиналы неизменны. Связанные требования/ADR/кейсы: [матрица](../ARCHITECTURE_TRACE.csv). Проверка синтаксиса и визуальный review Mermaid остаются отдельным gate, если рендерер не использован.

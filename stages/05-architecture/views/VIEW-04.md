# VIEW-04 — C4 L3 — карта логических компонентов CMP-01…22

[Альбом](../ARCHITECTURE_ALBUM.md) · [Реестр компонентов](../COMPONENT_REGISTER.csv) · [Трассировка](../ARCHITECTURE_TRACE.csv) · [Исходник Mermaid](../mermaid/VIEW-04.mmd) · [ТЗ](../../04-decisions/TECHNICAL_SPECIFICATION.md) · [Главная](../../../README.md).

**Статус:** FULL_COMPONENT_DESIGN. Представление подготовлено 2026-12-16T16:17:29.166150+03:00. Не является доказательством выполнения новых испытаний.

Шесть групп представления; это не 22 физических сервиса. Карта идентификаторов полностью сверяется с замороженной таблицей CMP. Стрелки показывают основные зависимости, а не все API или сетевые ACL.

```mermaid
flowchart TB
  subgraph A[Admission and access]
    C01[CMP-01 Gateway] --> C02[CMP-02 Policy]
  end
  subgraph B[Ingestion and knowledge]
    C03[CMP-03 Source Registry] --> C04[CMP-04 Parser]
    C04 --> C05[CMP-05 Evidence]
    C05 --> C06[CMP-06 Graph]
    C05 --> C07[CMP-07 Index]
  end
  subgraph C[Retrieval and agent]
    C08[CMP-08 Retrieval Plan] --> C09[CMP-09 Retriever]
    C09 --> C10[CMP-10 Workflow]
  end
  subgraph D[Design and release M3]
    C11[CMP-11 Prompt Design]
    C12[CMP-12 RAG Design]
    C13[CMP-13 Validator] --> C14[CMP-14 KB Lifecycle]
    C14 --> C15[CMP-15 Agent Config]
    C11 --> C15
    C12 --> C15
    C15 --> C16[CMP-16 Knowledge API]
  end
  subgraph E[Cross-cutting]
    C17[CMP-17 Audit]
    C18[CMP-18 Provenance]
  end
  subgraph F[FULL M5]
    C19[CMP-19 Profile Factory]
    C20[CMP-20 Expert Commission]
    C21[CMP-21 Backtesting]
    C22[CMP-22 Export]
  end
  C01 --> C03
  C01 --> C08
  C06 --> C09
  C07 --> C09
  C09 --> C02
  C10 --> C13
  C13 --> C02
  C16 --> C02
  C16 --> C09
  C19 --> C11
  C20 --> C13
  C21 --> C13
  C15 --> C22
  C22 --> C02
  C02 --> C17
  C14 --> C18
```

**Компоненты представления:** CMP-01, CMP-02, CMP-03, CMP-04, CMP-05, CMP-06, CMP-07, CMP-08, CMP-09, CMP-10, CMP-11, CMP-12, CMP-13, CMP-14, CMP-15, CMP-16, CMP-17, CMP-18, CMP-19, CMP-20, CMP-21, CMP-22.

**Источники:** [ART-0037](../../../sources/demo/docs/defense/M1_BASELINE_20261213-164109-021531/source_snapshot/docs/architecture/ALINA_PROGRAM_BLOCKS_AND_BUILD_PLAN_v0.1.md) · [ART-0091](../../../sources/audit/ARCHITECTURE_IMPLEMENTATION_REVIEW.md). Оригиналы неизменны. Связанные требования/ADR/кейсы: [матрица](../ARCHITECTURE_TRACE.csv). Проверка синтаксиса и визуальный review Mermaid остаются отдельным gate, если рендерер не использован.

# VIEW-01 — C4 L1 — контекст

[Альбом](../ARCHITECTURE_ALBUM.md) · [Реестр компонентов](../COMPONENT_REGISTER.csv) · [Трассировка](../ARCHITECTURE_TRACE.csv) · [Исходник Mermaid](../mermaid/VIEW-01.mmd) · [ТЗ](../../04-decisions/TECHNICAL_SPECIFICATION.md) · [Главная](../../../README.md).

**Статус:** TARGET_CONTEXT. Представление подготовлено 2026-12-16T16:17:29.166150+03:00. Не является доказательством выполнения новых испытаний.

Внешние роли и граница ALINA. ERP/CRM и внешние агенты — варианты будущих интеграций через утверждённые read-only/scoped контракты. Реальные интеграции не доказаны.

```mermaid
flowchart LR
  ANALYST[Аналитик / сотрудник] -->|Вопрос и документы| ALINA[ALINA]
  EXPERT[Эксперт / владелец знаний] -->|Проверка и решение| ALINA
  ADMIN[Администратор / ИБ] -->|Политики и аудит| ALINA
  SRC[Разрешённые документы] --> ALINA
  ERP[ERP / CRM / ECM] -.->|Read-only: проект| ALINA
  AG[Корпоративный агент] -.->|Scoped API: M3| ALINA
  ALINA -->|Черновик с источниками или отказ| ANALYST
  ALINA -.->|Утверждённый пакет: M5| AG
```

**Компоненты представления:** CMP-01, CMP-02, CMP-03, CMP-10, CMP-13, CMP-14, CMP-16, CMP-19, CMP-20, CMP-21, CMP-22.

**Источники:** [ART-0036](../../../sources/demo/docs/defense/M1_BASELINE_20261213-164109-021531/source_snapshot/docs/architecture/ALINA_C4_L1_L2_FULL_MVP_v0.1.md) · [ART-0039](../../../sources/demo/docs/defense/M1_BASELINE_20261213-164109-021531/source_snapshot/docs/architecture/FATHER_ALINA_L3_SEQUENCE_DFD_ER_DEPLOYMENT_v0.1.md). Оригиналы неизменны. Связанные требования/ADR/кейсы: [матрица](../ARCHITECTURE_TRACE.csv). Проверка синтаксиса и визуальный review Mermaid остаются отдельным gate, если рендерер не использован.

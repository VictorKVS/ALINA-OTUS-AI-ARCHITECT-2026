# VIEW-02 — C4 L2 — исторический срез M1

[Альбом](../ARCHITECTURE_ALBUM.md) · [Реестр компонентов](../COMPONENT_REGISTER.csv) · [Трассировка](../ARCHITECTURE_TRACE.csv) · [Исходник Mermaid](../mermaid/VIEW-02.mmd) · [ТЗ](../../04-decisions/TECHNICAL_SPECIFICATION.md) · [Главная](../../../README.md).

**Статус:** HISTORICAL_M1_RECONSTRUCTION. Представление подготовлено 2026-12-16T16:17:29.166150+03:00. Не является доказательством выполнения новых испытаний.

Реконструкция минимального испытанного сценария по архиву, не точная карта процессов. Текстовый E2E M1 и отдельный набор CMP04 (PDF/TXT/MD/en-US OCR) различаются. PostgreSQL/Neo4j/Qdrant и локальная Qwen3:8b/BGE-M3 относятся к историческому стенду; временное хранение и отдельные тестовые скрипты не доказывают долговременный сервис. Studio V04 не подставляется вместо M1.

```mermaid
flowchart TB
  U[Синтетический запрос A/B] --> GW[Демо HTTP / policy CMP-01/02]
  SRC[Синтетический TXT] --> ING[Регистрация и разбор CMP-03/04]
  ING --> EV[Кандидаты доказательств CMP-05]
  EV --> PROJ[Проекции CMP-06/07]
  PROJ --> SQL[(PostgreSQL)]
  PROJ --> KG[(Neo4j)]
  PROJ --> VS[(Qdrant)]
  GW --> RET[Ограниченный поиск CMP-08/09]
  RET --> SQL
  RET --> KG
  RET --> VS
  RET --> WF[Ограниченный workflow CMP-10]
  WF --> LLM[Локальные модель и embeddings]
  WF --> VAL[Проверка CMP-13]
  VAL --> OUT[Черновик с источником / отказ]
  VAL -.->|Кандидат, не выпуск| KB[Частичный lifecycle CMP-14]
  WF -.-> TR[Частичные trace / provenance CMP-17/18]
```

**Компоненты представления:** CMP-01, CMP-02, CMP-03, CMP-04, CMP-05, CMP-06, CMP-07, CMP-08, CMP-09, CMP-10, CMP-13, CMP-14, CMP-17, CMP-18.

**Источники:** [ART-0002](../../../sources/demo/docs/defense/M1_BASELINE_20261213-164109-021531/M1_DEFENSE.md) · [ART-0003](../../../sources/demo/docs/defense/M1_BASELINE_20261213-164109-021531/M1_TRACEABILITY.md) · [ART-0013](../../../sources/demo/docs/defense/M1_BASELINE_20261213-164109-021531/evidence/m1_final_report.json) · [ART-0036](../../../sources/demo/docs/defense/M1_BASELINE_20261213-164109-021531/source_snapshot/docs/architecture/ALINA_C4_L1_L2_FULL_MVP_v0.1.md). Оригиналы неизменны. Связанные требования/ADR/кейсы: [матрица](../ARCHITECTURE_TRACE.csv). Проверка синтаксиса и визуальный review Mermaid остаются отдельным gate, если рендерер не использован.

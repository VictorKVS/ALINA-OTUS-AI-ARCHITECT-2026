# VIEW-05 — DFD — данные и границы доверия

[Альбом](../ARCHITECTURE_ALBUM.md) · [Реестр компонентов](../COMPONENT_REGISTER.csv) · [Трассировка](../ARCHITECTURE_TRACE.csv) · [Исходник Mermaid](../mermaid/VIEW-05.mmd) · [ТЗ](../../04-decisions/TECHNICAL_SPECIFICATION.md) · [Главная](../../../README.md).

**Статус:** TARGET_SECURITY_DESIGN. Представление подготовлено 2026-12-16T16:17:29.166150+03:00. Не является доказательством выполнения новых испытаний.

Проектируемые trust boundaries: недоверенный ввод; сервисный контур; ограниченные хранилища и inference; аудит. Никаких прямых клиентских запросов в БД. PEP проверяется при входе, retrieval/graph traversal и выдаче; хранилище ACL авторитетно. Линии audit не должны передавать секреты или защищённые фрагменты. Физические сети и политика egress предстоит испытать.

```mermaid
flowchart LR
  subgraph Z0[TB-01 Untrusted clients and documents]
    U[Пользователь / агент]
    DOC[Документ]
  end
  subgraph Z1[TB-02 Controlled services]
    G[Gateway PEP]
    P[Policy PDP]
    Q[Quarantine and Parser]
    I[Knowledge indexer]
    R[Retrieval PEP]
    W[Workflow]
    V[Validator and output PEP]
  end
  subgraph Z2[TB-03 Restricted data and inference]
    ACL[(ACL / version metadata)]
    RAW[(Raw sources)]
    GRAPH[(Graph / vector projections)]
    LLM[Isolated local inference]
  end
  subgraph Z3[TB-04 Restricted audit]
    A[(Reduced audit events and receipts)]
  end
  U -->|F01 identity and request| G
  DOC -->|F02 upload via Gateway| G
  G -->|F03 policy context| P
  P -->|F04 authoritative access check| ACL
  G -->|F05 admitted upload| Q
  Q -->|F06 validated source| RAW
  Q -->|F07 blocks and provenance| I
  I -->|F08 derived versioned projections| GRAPH
  I -->|F09 source lineage| ACL
  G -->|F10 scoped query| R
  R -->|F11 pre and post checks| P
  R -->|F12 scoped search| GRAPH
  R -->|F13 authorized evidence| W
  W -->|F14 allowed context| LLM
  LLM -->|F15 draft candidate| W
  W --> V
  V -->|F16 final gate| P
  V -->|F17 allowed draft or safe refusal| U
  G -->|F18 reduced events| A
  P -->|F19 decision receipts| A
  V -->|F20 outcome and correlation| A
```

**Компоненты представления:** CMP-01, CMP-02, CMP-03, CMP-04, CMP-05, CMP-06, CMP-07, CMP-09, CMP-10, CMP-13, CMP-14, CMP-16, CMP-17, CMP-18, CMP-22.

**Источники:** [ART-0039](../../../sources/demo/docs/defense/M1_BASELINE_20261213-164109-021531/source_snapshot/docs/architecture/FATHER_ALINA_L3_SEQUENCE_DFD_ER_DEPLOYMENT_v0.1.md) · [ART-0092](../../../sources/audit/SECURE_E2E_REVIEW.md) · [ART-0087](../../../sources/mvp/docs/lld/ALINA_AUTHORIZATION_FSM_v0.2_RU.md). Оригиналы неизменны. Связанные требования/ADR/кейсы: [матрица](../ARCHITECTURE_TRACE.csv). Проверка синтаксиса и визуальный review Mermaid остаются отдельным gate, если рендерер не использован.

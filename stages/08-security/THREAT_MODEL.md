# 08 — Модель угроз ALINA и Security by Design

**R08 — проектная оценка рисков, не аттестация или результат пентеста.** 2026-12-16T16:50:42.219802+03:00.

[Главная](../../README.md) · [ТЗ](../04-decisions/TECHNICAL_SPECIFICATION.md) · [Архитектурный альбом](../05-architecture/ARCHITECTURE_ALBUM.md) · [DFD trust boundaries](../05-architecture/views/VIEW-05.md) · [Информационное обеспечение](../07-knowledge/INFORMATION_ARCHITECTURE.md) · [LLD](../06-algorithms/DETAILED_DESIGN.md) · [Дневники архитектора](../../ARCHITECT_DIARY.md) и [разработчика](../../DEVELOPMENT_DIARY.md).

## Объекты и нарушители

Активы: исходные документы/классификация; учетные данные и права; evidence, graph/vector/cache и metadata; prompt/model/agent configuration; отчёты, инструменты и журнал; модели/зависимости/сборки; доступность и резервное восстановление. Потоки и границы TB-01…04 — VIEW-05.

Модель нарушителя-кандидат: неаутентифицированный клиент, пользователь с ограниченным доступом, недоверенный документ/поставщик, компрометированный агент/tool, оператор с избыточными полномочиями, supply-chain compromise. Учитываются неумышленные ошибки и отказы. Scope: локальный демонстратор на синтетических данных и проектные варианты M2–M5, не конкретная аттестованная система заказчика.

## Механизм безопасности по умолчанию

```mermaid
flowchart TD
 U[Trusted server identity] --> G[Gateway PEP]
 G --> P[Authoritative PDP]
 P -->|Permit| R[Authorized retrieval]
 P -->|Deny or unknown| X[Safe refusal]
 R --> C[Check content path and lineage]
 C --> W[Workflow with allowed tools]
 W --> T[Per-tool policy and budget]
 T --> V[Independent evidence validator]
 V --> F[Final output PEP and receipt]
 F -->|Permit current epoch| D[Authorized draft]
 F -->|Deny or stale| X
 V -.-> H[Independent reviewer M3]
 H --> B[Versioned release gate]
 B --> F
 P --> A[Reduced audit]
 F --> A
```

LLM не является PDP. Контекст доверия derives from server-side authentication; политика действует до чтения, при retrieval/graph traversal, перед каждым разрешённым side effect и на фактической границе вывода. Принцип fail-closed при отсутствии полномочий, policy, lineage или актуальной версии. Не доверять клиентскому role, свободному prompt или содержимому документа. Конкурентный revoke требует отдельного теста на реальном output boundary: ранее переданные байты нельзя вернуть.

## Оценка угроз

[17 угроз](THREAT_REGISTER.csv) · [17 мер](SECURITY_CONTROL_REGISTER.csv) · [17 негативных runtime сценариев](SECURITY_TEST_PLAN.csv) · [RTM ИБ](SECURITY_TRACE.csv). STRIDE применяется как группировка, отдельные GenAI/agent риски уточняются по применимости. Вероятность L=1/2/3 (низкая/средняя/высокая) и влияние I=1/2/3 — предварительные экспертные допущения для проектного приоритета. Score=L×I; 6–9 высокий, 3–4 средний, 1–2 низкий. Это не CVSS и не оценка фактической частоты/ущерба. Все residual risks OPEN_NOT_ASSESSED, владельцы UNASSIGNED до согласования и реальных проверок. Высокий риск не автоматически «закрыт» наличием проектной меры.

## Исторические подтверждения и пределы

M1 14/14 по конкретному синтетическому E2E; CMP04 отдельные 15/15; предыдущий набор CMP13/HTTP/ACL/observability 65/65 не суммируется с ними. Исторический A/B denied, source ACL и локальная сессия дают evidence ограниченной реализации. Не подтверждены concurrent revoke, полный sandbox, production IAM, multi-tenant isolation, network air-gap, независимый pentest, HA/DR и полный lifecycle. Утверждённых знаний в M1 — 0.

Источники: [ART-0002](../../sources/demo/docs/defense/M1_BASELINE_20261213-164109-021531/M1_DEFENSE.md) · [ART-0003](../../sources/demo/docs/defense/M1_BASELINE_20261213-164109-021531/M1_TRACEABILITY.md) · [ART-0013](../../sources/demo/docs/defense/M1_BASELINE_20261213-164109-021531/evidence/m1_final_report.json) · [ART-0092](../../sources/audit/SECURE_E2E_REVIEW.md) · [ART-0087](../../sources/mvp/docs/lld/ALINA_AUTHORIZATION_FSM_v0.2_RU.md) · [ART-0088](../../sources/mvp/docs/lld/AUTH_EVIDENCE_DESIGN_RTM_v0.1.csv). 

## Методическая база

[Реестр источников](SECURITY_SOURCE_REGISTER.csv): именованные документы OWASP (LLM 2025, Agentic Apps 2026), AI RMF GenAI и SSDF/SSDF-A NIST. Проверены публичные страницы/метаданные источников 16.12.2026; не заявляем соответствие всем пунктам или применимость правовых норм. Новая редакция OWASP LLM 2026 объявлена отдельно, полный crosswalk ещё требуется. [ART-0090](../../sources/audit/GOST_LITERATURE_REVIEW.md) — исторический обзор литературы и ГОСТ, не автоматическая квалификация. Для ГИС/КИИ/ПДн надо отдельно установить реальные данные, юрисдикцию, статус объекта, модель нарушителя, правовые требования и применимые меры. Не считать ALINA аттестованной/сертифицированной.

[План DevSecOps и публикации](DEVSECOPS_GATES.md) · [Механизмы защиты](SECURITY_ARCHITECTURE.md) · [Проверки reference](reference/SECURITY_REFERENCE_REPORT.json). 

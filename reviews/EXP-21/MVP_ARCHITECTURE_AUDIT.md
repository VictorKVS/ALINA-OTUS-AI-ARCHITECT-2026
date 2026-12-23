# EXP-21.03 — архитектура фактического MVP ALINA

23.12.2026. **STATIC_SCOPE_RECONCILED / BOUNDED_EVIDENCE / NOT_QUALIFIED.** Проверенный снимок `a89477b4f3e37c1f223d359763ce785473e3a1d7`. Это инженерная сверка существующего MVP для повторной проверки преподавателем, а не новая функциональность, формальная экспертиза или промышленная приёмка.

[34 требования](MVP_REQUIREMENT_EVIDENCE.csv) · [17 угроз](MVP_SECURITY_EVIDENCE.csv) · [Актуальная демонстрация](../../stages/14-defense/DEMO_CURRENT_MVP.md) · [Замечания преподавателя](../EXP-18/TEACHER_FINDINGS.csv).

## 1. Что реализовано и зачем
Задача демонстратора: на одинаковом синтетическом вопросе показать, что GraphRAG находит доказательство, которого нет в векторном baseline, и не выдаёт его при отсутствии/отзыве права. ALINA помогает аналитикам готовить проверяемый черновик, не утверждает знания без человека. Это узкий эксперимент над архитектурой, а не универсальный агент обработки всех документов.

Исходный [M1](../../stages/05-architecture/views/VIEW-02.md) — исторический текстовый сквозной сценарий; Studio — отдельный интерфейс/preview. Ни тот ни другой не приписывается текущему R18/R19 как новое живое испытание. Профили prompt/RAG, Agent Lab, промышленный выпуск и обработка произвольных источников остаются будущими стадиями.

## 2. Схема фактического развёртывания (DEP-0, R18/R19)
```mermaid
flowchart TB
 subgraph HOST[Windows — локальный учебный стенд]
  CLIENT[Python тестовый HTTP клиент]
  API[Python HTTPServer loopback — CMP01/02]
  REG[SessionRegistry — локальные роли A/B]
  CORE[R18 core — LangGraph и защищённый retrieval]
  VAL[CMP13 — resolver, проверка факта]
  SSE[R19 — post-check и gate]
  MODEL[Ollama localhost:11434]
  CLIENT --> API
  API --> REG
  API --> CORE
  CORE --> VAL
  CORE --> MODEL
  VAL -->|только вопрос для intent| MODEL
  VAL --> SSE
  SSE --> CLIENT
  subgraph DOCKER[Compose alina-r18, отдельные хранилища]
   SQL[(PostgreSQL ACL, evidence :25432)]
   V[(Qdrant seed index :26333)]
   G[(Neo4j edges :27687)]
  end
  CORE --> SQL
  CORE --> V
  CORE --> G
  SSE -->|повтор ACL| SQL
  SSE -->|повтор session| REG
  CORE -->|legacy JSON| CLIENT
 end
```

Порты хоста из [Compose](../../mvp/graphrag/docker-compose.yml); backend работает в процессе host Python, не контейнер API. Отдельные Postgres/Neo4j/Qdrant с закреплёнными image digest; Ollama host. Bridge internal:false, входные порты loopback. Никаких утверждений о блокировке egress, TLS или air-gap. Studio не соединён с этим harness. Mermaid — новое статическое представление, структурная сверка по коду, визуальный рендер не выполнен.

## 3. Поток запроса, данные и trust boundaries
```mermaid
sequenceDiagram
 participant U as Локальный тестовый клиент
 participant G as HTTP Gateway
 participant W as LangGraph
 participant P as PostgreSQL policy/evidence
 participant Q as Qdrant
 participant N as Neo4j
 participant L as Ollama
 participant V as Resolver и CMP13
 participant S as SSE gate
 U->>G: POST question, Bearer
 G->>G: Host Origin session size schema
 alt Вариант progress
 G-->>U: PROCESSING, постоянный статус
 end
 G->>W: question, server principal
 W->>P: разрешённые IDs
 W->>L: embedding(question)
 W->>Q: seed candidates с allowlist
 opt GraphRAG
 W->>N: разрешённые соседние edges
 end
 W->>P: проверка ACL и evidence
 W->>L: intent из question, без evidence
 L-->>V: structured subject/predicate
 W->>V: разрешённые facts и hashes
 V->>V: finite resolver, exact match, one value
 V-->>W: черновик с источником либо отказ
 W->>P: повтор ACL и проверка output IDs
 W-->>G: bounded result
 alt SSE / progress
 G->>S: prepare, trusted context trace
 loop Каждый фрейм
 S->>S: session + all-context ACL check
 S-->>U: проверенный фрейм или прекращение
 end
 else legacy
 G-->>U: JSON result
 end
```
Схема упрощает ветвления: если нет источников, intent-модель не вызывается; ошибки входа отклоняются до исполнения; при ошибке в workflow допустим максимум 2 retrieval attempts, reject/abstain — терминальные исходы. R19 требует полного доверенного trace от R18. Проверка перед write не атомарна. JSON A не имеет нового per-frame gate.

### Код и данные, проверенные статически
| Компонент | Реальный символ/контракт | Граница |
|---|---|---|
| CMP01/02 | [demo_secure_http.build_server](../../mvp/graphrag/src/demo_secure_http.py), [SessionRegistry](../../mvp/graphrag/src/demo_auth.py), [r19_http.build_stream_server](../../mvp/graphrag/src/r19_http.py) | локальная сессия, не внешний IdP |
| CMP03/05/06/07 | [r18_core.fixture](../../mvp/graphrag/src/r18_core.py), [Store.seed](../../mvp/graphrag/src/r18_live.py) | два авторских синтетических факта; SQL temporary candidates/ACL, Neo4j R18Entity/R18_CANDIDATE с run ID, Qdrant unique collection только seed; не ingest/OCR |
| CMP08/09 | [retrieve](../../mvp/graphrag/src/r18_core.py), Store.allowed/vector/expand/evidence | authorized IDs, limit=1 vector, до 7 graph IDs; выбор mode в harness, не адаптивный агент |
| CMP10 | [demo_workflow.build_workflow/run](../../mvp/graphrag/src/demo_workflow.py) | plan→retrieve→validate→accept/abstain/retry/reject, максимум две попытки; EXPERT_REVIEW лишь trace label |
| CMP13 | [grounded_answer](../../mvp/graphrag/src/demo_grounded_answer.py), [resolve_intent](../../mvp/graphrag/src/demo_intent_resolver.py), [assess_fact](../../mvp/graphrag/src/demo_grounding.py) | LLM structured intent, finite grammar, один value, fragment digest, source locator и формат source hash; не общая семантическая проверка смысла каждого предложения или внешнего источника |
| CMP02/13 output | [prepare/transmit](../../mvp/graphrag/src/r19_stream.py), [build_gate](../../mvp/graphrag/src/r19_security_gate.py) | полная подготовка перед выдачей, проекция, обязательная проверка all-context; остаточная race |
| CMP11/12/15 | [prompt experiment](../../mvp/graphrag/src/r20_prompt_benchmark.py), [judge calibration](../../mvp/graphrag/src/r20_judge.py) | отдельный experiment, production path P0 сохранён; JG06 pending |
| CMP17/18 | [workflow trace](../../mvp/graphrag/src/demo_workflow.py), [telemetry](../../mvp/graphrag/src/demo_telemetry.py), [run_live.py](../../mvp/graphrag/run_live.py) | telemetry adapter намеренно no-op, тестовые traces/reports, не полная audit system |

### Отличие от целевых схем и ADR
[VIEW-02](../../stages/05-architecture/views/VIEW-02.md) — historical; [VIEW-06](../../stages/05-architecture/views/VIEW-06.md) — TARGET_QUERY_DESIGN с LLM allowed context, а не текущий код; [VIEW-11](../../stages/05-architecture/views/VIEW-11.md) — target deployment с parser worker. В R18 именно intent-only model; evidence проверяет детерминированный renderer, а не LLM-генератор. Никакой корреляции request_id в публичном JSON, durable audit, полноценного ingestion и production release в текущем API. Проектные интерфейсы ALG-CAND/PORT-CAND 01–22 не объявляем реализованными. [ADR register](../../stages/04-decisions/ADR_REGISTER.csv): ADR-SUB-04-01/03/04/05/06/07/08/09/10/11/12 — candidate scope; ограниченный MVP соответствует локальному выделенному data plane и контролю retrieval/output, но не закрывает все target acceptance. [Streaming ADR](../EXP-19/ADR-EXP-19-001.md) — рекомендация C и ограничения, [Prompt result](../EXP-20/PROMPT_RESULT.md) — сохранить P0, judge не gate. Новый ADR на изменение реализации не требуется: код не изменён, схемы FULL не отменены.

## 4. Актуальный HTTP контракт
Только loopback POST; Host=127.0.0.1:порт и Origin=http://127.0.0.1:порт; Bearer token создаётся сервером, request JSON ровно поле question (строка 1–2000 chars после strip), Content-Length 1–16384 bytes, Transfer-Encoding не допускается, timeout чтения 10 с. Не публичный API. 
| Маршрут | Успех | Ошибки |
|---|---|---|
| /api/ask | HTTP 200 JSON (REVIEW_REQUIRED/INSUFFICIENT_EVIDENCE; внутреннее bounded workflow допускает NO_VALID_ANSWER); selected sources с evidence/metadata, поля workflow и counts | 403 Host/Origin/permission, 401 auth, 413 size, 400 contract, 503 executor; неподдерживаемый POST path 404 |
| /api/ask/stream | HTTP 200 text/event-stream: answer_delta {text}, sources [ref,locator,source_sha256], done {status}; только REVIEW_REQUIRED/SUPPORTED или INSUFFICIENT_EVIDENCE | до SSE 403/401/413/400/503; после начала generic error UNAVAILABLE либо транспортный разрыв, не считать незавершённое done |
| /api/ask/progress | тот же post-check stream с единственным ранним progress {status:PROCESSING} после входных проверок | ошибки входа HTTP; после progress execution failure — generic SSE error, не выдача модели |

JSON и SSE не идентичны по схеме: равноценность ограничена статусом, текстом и публичной проекцией в benchmark. JSON содержит более широкие метаданные разрешённых источников и счётчики; не выставлять его во внешнюю сеть. Live Store удаляет readers из payload; не утверждать полную минимизацию legacy. SSE chunks по 128 символов, сериализованный предел 256 KiB, JSON encoding via frame; перед каждым data frame проверяется session и все context IDs. Generic error не содержит evidence. Уже переданные байты не отзываются. Нет браузерного client contract или TLS qualification.

## 5. Сверка требований / угроз / доказательств
[34 строки](MVP_REQUIREMENT_EVIDENCE.csv) сопоставлены с исходными SRS, ADR map, architecture views, ALG-CAND и фактическими символами/артефактами; исходные проектные statuses не перезаписываются. 20 bounded partial, 2 historical-only, 2 experiment-only, 8 deferred design, 2 not measured. Это классификация уровня доказательности, не процент готовности. Все 34 full SR cases остаются NOT_RUN_AS_FULL_SR_ACCEPTANCE. [17 угроз](MVP_SECURITY_EVIDENCE.csv) сопоставлены с SEC-CTRL и конкретным наблюдением/остатком; full security qualification не проведена. В таблицах Python modules без префикса находятся в mvp/graphrag/src, run_live/DEPLOY/requirements/compose/runner — в mvp/graphrag. Ссылка R21 — [единая регрессия](REGRESSION_RESULT.md); R18/R19/R20 — документы соответствующих EXP. "Historical" не является повторным запуском.
 
Сопоставление Git changes: между c69600e (76/76) и a89477b только документация/evidence; между испытанным R19 c524523 и текущим снимком в mvp/graphrag изменялся README и добавлялись R20/R21 эксперименты/тесты, исходные R19 product path не изменялись. Между R18 d90ba50 и текущим снимком исходные R18 runtime файлы не изменялись, добавлены R19–21. Это проверка Git compare, не аттестация текущего ПК.

| Источник | Наблюдавшийся результат (не суммировать) |
|---|---|
| [R18 live](../EXP-18/R18_02_LIVE_ACCEPTANCE.md) | 5/5, A vector-only expansion=0 отказ, A graph expansion=1 черновик S2, B и после отзыва отказ |
| [R19 live](../EXP-19/BENCHMARK_ANALYSIS.md) | 54/54 запросов, 18/18 блоков A/B/C, 18 denied без canary; C медиана TTFE 0,97 мс, TTFVA 438,39 мс (n=15 после прогрева), не SLA |
| [R20](../EXP-20/PROMPT_RESULT.md) | 36/36 deterministic, P0 сохранён, JG06 не пройден |
| [R21](REGRESSION_RESULT.md) | 76/76 controlled, реальные loopback маршруты + synthetic data/model, не live models/DB |

## 6. Остатки и приоритет защиты
| ID | Наблюдение | Действие |
|---|---|---|
| A21-D01 | Старые схемы target/historical, не текущие пути | Исправлено документацией выше, сохраняем исторические снимки |
| A21-D02 | Старый R14 запуск Studio не запускает GraphRAG | [Новая инструкция](../../stages/14-defense/DEMO_CURRENT_MVP.md); физическая проверка у владельца предстоит |
| A21-D03 | Нет полного independent clean-machine/no-egress, SBOM, строгого cross-platform lock | Открытый TR-01 scope: показать локальный runbook/pins, известные границы; не заявлять промышленную готовность |
| A21-D04 | Legacy JSON metadata, no-op telemetry, race check/write, sequential HTTPServer, недостаточное покрытие injection/side channels | Использовать только локальный синтетический стенд; P2/FULL квалификация отдельно, не считать доказанным отсутствие всех утечек |
| A21-D05 | Полный ingestion/agent profiles/approval/универсальные metric targets не реализованы | Отдельный прошлый M1 и FULL проект; не расширять до защиты |
| A21-D06 | 31 тема есть в производной карте; 30 первичных занятий и полная рубрика не проверены, U30 текст просмотрен ранее, визуальные пробелы | Дать карту курса и честное ограничение, запросить исходники если преподавателю нужна формальная сверка |
| A21-D07 | R14 PPTX и slide trace исторические, новые результаты после R14; видео/финальный экспорт не проверены сейчас | Использовать новый маршрут и сверить презентацию/видео перед передачей |

В рассмотренных ограниченных путях не выявлено противоречия подтверждённым целевым сценариям A/B; это не гарантия отсутствия скрытых багов. Не добавлять функции и эксперименты без конкретного требования. P0 TR-01–03: предъявляемые результаты и ограничения; TR-04A/B P2 после защиты, согласно рабочему реестру, не закрывать автоматически. Точные исходные замечания из [рецензии](../EXP-18/REVIEW.md). [Экономика](../../stages/12-economics/ECONOMICS_DEFENSE.md) сохранена без изменений. Условия передачи — репетиция/проверка материалов владельцем и решение преподавателя.

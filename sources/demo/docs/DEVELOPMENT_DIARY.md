# Инженерный дневник разработчика ALINA / FATHER
Продолжение [дневника бизнес- и системного анализа](https://github.com/VictorKVS/alina-knowledge-worker/blob/docs/alina-architecture-album-v0.1/docs/architecture/album/DEVELOPMENT_DIARY.md). Исходная история сохранена. Новый namespace ARCH-DIARY не конфликтует с DIARY-001–049.

## ARCH-DIARY-001 — 08.12.2026 — Переход к единому инженерному регламенту и ревизии комплектности
**Проблема.** Материалы распределены по двум веткам, наличие схем не доказывает готовность реализации. Необходимо сделать проект понятным преподавателю, разработчику и заказчику.

**Ход инженерной мысли.** Вместо повторного создания документов выбран единый реестр канонических материалов, 15 логических томов и 25 позиций на компонент. ADR предшествует реализации, предварительные схемы помогают выбрать решение. Независимые oracle формируются до кода. Процент определяется принятыми позициями, а не количеством файлов.

**Работы и доказательства.** [План](00_DEVELOPMENT_PLAN.md): e5939845, 4462123c, a16fcc09. [Ведомость](00_01_COMPLETENESS_REGISTER.md): 6e6d994a, cca3bf71; 92 пути PR8, 78 PR10 на момент снимка, 169 уникальных. [Матрица](00_02_COMPONENT_COMPLETENESS_MATRIX.md): a306f8b2; 22×25=550 позиций, 110 предварительных отметок, 440 непроверенных. Это не готовность. Исправлен счётчик CMP03: 27 сценариев вместо 25, 6fd9601d; oracle не менялись.

**Ревизия CMP01.** [Отчёт](lld/CMP01_API_GATEWAY_REVIEW_v0.1.md), 75a22d25: семь POST-маршрутов, восемь направлений доработки. Выбрано сохранение существующих контрактов до согласования ADR/SRS, разграничение шлюза и CMP02, ранняя валидация до объектной авторизации. Keycloak остаётся кандидатом. Расчёт L=λW иллюстративный, точный внешний локатор открыт.

**Оформление.** По решению владельца §12 плана требует доступного объяснения, цветных схем и проверенных цитат по месту (8c62676b); §13 требует полного человеческого описания коммитов (d1bdd028). История не переписывается.

**Проверки и ограничения.** Списки PR получены, исходные реестры и API прочитаны, строки CMP03 подсчитаны. Полное дерево, внешние первоисточники, визуальная отрисовка и независимая приёмка не подтверждены. Код не изменён, испытания NOT_RUN. Официальный процент тома 00 не повышен.

**Следующий шаг.** CMP02 IAM/Keycloak: сверка существующего решения, альтернативы, источники, схема, матрица субъект–ресурс–действие, независимые тесты. Затем обновить матрицу с точными evidence.

```mermaid
flowchart LR
 A[Инвентаризация] --> B[Обнаружение пробелов] --> C[Обоснование решения] --> D[Документ и схема] --> E[Проверка] --> F[Коммит и дневник]
 classDef design fill:#ede9fe,stroke:#7c3aed,color:#2e1065
 classDef qa fill:#fef3c7,stroke:#b45309,color:#451a03
 classDef done fill:#dcfce7,stroke:#15803d,color:#052e16
 class A,B,C,D design
 class E qa
 class F done
```

## ARCH-DIARY-002 — 08.12.2026 — Приоритет работающего агента
Владелец потребовал перейти к работающему MVP и подготовить пакет профессиональным архитекторам. Прочитаны README, начало alina.py, requirements.txt, config.example.json, CI и CMP02 ADR. Существующий ingestion/FTS5 код переиспользуем; альтернативу переписывания отклоняем до baseline. Архитектурный CI не доказывает запуск. [План восстановления](00_03_RUNTIME_RECOVERY_AND_REVIEW.md), 3630e6ac23c9b6fdfdcee60c2243b4df73283460. R01–R07 NOT_RUN; локальный ПК недоступен, полный runtime не проверен. Не подключать закрытые данные. Далее воспроизводимый запуск, тесты, P0 и вертикальный срез. Проценты не повышены.

## ARCH-DIARY-003 — 08.12.2026 — Исполняемый baseline ядра
Изучен полный alina.py: init/scan/process_one, FTS5, HTTP GET/POST. Выявлен риск: GET поиска и статуса не требуют токена, Host и loopback не заменяют IAM; стенд только синтетический. Добавлен [Windows runtime CI](../.github/workflows/alina-runtime-baseline.yml), fc7e9e92: существующие unittest, временный TXT, независимый SHA256, FTS5 и локатор. Выбрана проверка существующего ядра до изменения алгоритмов. Результат исполнения пока не подтверждён; зависимости диапазонные, HTTP/LLM/ACL не проверяются. Следующий шаг — журналы CI и исправление воспроизводимых дефектов.

## ARCH-DIARY-004 — 08.12.2026 — Ревизия тома 01
Прочитаны INVESTMENT_CONCEPT, INVESTMENT_HUMAN_LIFECYCLE, PRODUCT_MANAGEMENT_PORTFOLIO в PR8. Выбрано отделение инженерного MVP от инвестиционных гипотез. [Ревизия](01_CONCEPT_REVIEW.md), 027472ea8c9d8563c25fecf5056aad3a524905e3: 10 кандидатных позиций, 7 DRAFT/3 OPEN, 80% не подтверждены. Обследование, аналоги, независимое согласование открыты; внешние локаторы и рендер не проверены. Код неизменён. Далее C04/C05 и том 02; runtime CI отдельный трек.

## ARCH-DIARY-005 — 08.12.2026 — AS-IS и первый воспроизводимый дефект CI
CI 48137161796: 27 тестов, 26 OK, 1 ERROR reportlab отсутствует, smoke пропущен. Изучен test_alina.py:18. Выбрана отдельная тестовая зависимость reportlab==4.4.4, не изменение oracle; коммит 2a1a03a0. [Концепция C04](01_CONCEPT_REVIEW.md), d72ea56aaf36b55a88d80a07ac2c112a226ea6e9. Повторный результат не подтверждён. Техническое обследование частичное, интервью и аналоги открыты. Далее C05 и проверка повторного CI. Процент приёмки не повышен.

## ARCH-DIARY-006 — 08.12.2026 — Аналоги и успешный runtime baseline
Прочитан ALB-03A и официальные документы Microsoft GraphRAG/Haystack. [C05](01_05_ALTERNATIVES_AND_BUILD_BUY.md), b81e98877bcdaf90297a658b65a4aca122c14dd0: предложено собственное доменное ядро с адаптерами; сравнение не доказывает превосходство, лицензии и эксперимент OPEN. CI 48140688940 job 147741166951: 27/27 за 12.864 s, TXT ingestion/SHA256/FTS5/locator PASS; исправление reportlab подтверждено. LLM/IAM/GraphRAG не квалифицированы. Код неизменён. Далее расширить обзор, сверить BA и критерии приёмки. Проценты не повышены.

## ARCH-DIARY-007 — 08.12.2026 — Разграничение приёмки тома 00
Выявлена методологическая зависимость: матрица 550 позиций включает результаты реализации и квалификации. Предложено отделить утверждение регламента от выполнения всех работ. [План §14](00_DEVELOPMENT_PLAN.md), d7e037b6f1280010984e74a2382f909da00b0bad. Раздельные статусы документации, согласования, ревью, реализации и квалификации; смысловые gates без переписывания истории. Полное дерево, знаменатель и согласование открыты. Код неизменён, рендер NOT_RUN. Далее сверить ведомость и критерии томов 01–08.

## ARCH-DIARY-008 — 08.12.2026 — Ведомость томов 00–08
Обновлены списки PR8/PR10: 92/85, уникальных 176. [Ведомость](00_01_COMPLETENESS_REGISTER.md), 4906c2c653ee7f68ff45b26f91957e07cfa5a238. Выбраны кандидатные точки входа и конкретные пробелы; не дублируем документы. Полное дерево и содержательная приёмка открыты. Код неизменён, тесты NOT_RUN. Далее концепция, BRD/SRS и ТЗ. Проценты не повышены.


## ARCH-DIARY-009 — 08.12.2026 — Содержательная редакция восьми инженерных томов
По поручению владельца не создавались новые планы. Дополнены существующие концепция/аналоги, BRD/SRS, ADR, HLD, LLD, информационная модель; создано единое ТЗ. Причина — устранить пробел между существующими 389 VC, бизнес-сценарием и архитектурой. Выбран ограниченный локальный security.regulation MVP: синтетический корпус и один профессиональный агент; 16 сквозных обязательств и 9 кандидатных NFR, параметры не являются согласованным SLA. 
Сохранены два рабочих branch/PR; BRD/SRS на PR8, остальные на PR10. Проверка 9 файлов чтением после записи: 16 строк ТЗ/SRS совпадают, 389 исторических VC неизменны, охват 18/18 CMP, 18 уникальных LLD методов, 8 бизнес-операций. Уточнён oracle TZ-T14 (no egress). Дополнительные данные по аналогам: LlamaIndex, Dify, Qdrant, Docling; источники по месту, опытных замеров нет. Архитектура: ADR009–011, bounded release/revoke, scoped session memory, logical ERD/ключи. Runtime и машиночитаемые схемы не изменены; новые визуальные/продуктовые проверки NOT_RUN. [Ведомость](00_01_COMPLETENESS_REGISTER.md) и [ТЗ](04_TECHNICAL_SPECIFICATION.md) — вход для экспертизы; не заявлено 100% принятия.


## ARCH-DIARY-010 — 08.12.2026 — Согласование основы, машинные контракты и LLD 22 CMP
Владелец подтвердил проектную редакцию («да согласовано Дальше»). Сохраняем отдельные gates для подписания ТЗ, review и qualification. Не создавали новый план. Прочитаны канонические контракты, LLD, информационная модель, BRD, CI. Выбрано add-only расширение схем и отдельный машиночитаемый реестр внутренних портов, без новых публичных REST endpoints. 14 исходных типов сохранены, 76 defs, 18 request/result пар. Уточнена адресация TXT/MD (без искусственного page) и PDF; добавлены ICOM, декомпозиция, states и BR-группы всех 22 CMP.
Доказательства: схема ce6eaa60091e3e8902062120b6d1b1f02937a51c, oracle 7c66ccfd7ceba23fa875f886fe2b1132be4442f3, тест c10321513093621f14b17e71ca7c3bf42a762615. SHA256 схемы 964afc1d3bc71a55b961684e4cc1cc6868be0535ed99976c3fe79035f0c08294; port manifest 8a99c70e856644806178dc41f9850376cba73150272be257f97e9c6380d4068e. Локально 17/17; [CI run 48151872483](https://github.com/VictorKVS/alina-knowledge-worker/actions/runs/48151872483) python-contracts 65 passed (0.56s), OpenAPI PASS, structurizr-dsl PASS 10 views. CI run связан с конкретным c10321513093621f14b17e71ca7c3bf42a762615. Runtime ALINA и реальная ИБ не изменены и не аттестованы. 368/550 предварительные P; 182 непроверенные; 0 A. Обнаруженная неоднозначность page исправлена контрактом TextContentBlock с полуоткрытыми байтовыми диапазонами; сверка оригинальных байтов при реальном парсинге остаётся обязательной. 


## 08.12.2026 — ARCH-DIARY-011: полный верхнеуровневый проектный охват
Поручение владельца завершить раздел до 100%; устранены 138 непроверенных проектных позиций в 550-матрице (DFD/Class/Sequence/ER/источники + FULL). 22 карточки/73 Mermaid diagrams, 99 schema defs без изменения прежних 76, 4 отдельные FULL contracts, 6 новых test methods, pure oracles: profile gaps, independence, temporal split/MAE, export scope/path/license. [CI 48155111128](https://github.com/VictorKVS/alina-knowledge-worker/actions/runs/48155111128) 71 passed, 99 schemas, 10 C4 views, commit 9b42a587ab04d51c99314fb49652f6f7db613837. Локальный поднабор 23 PASS. Проектные позиции 506/506, общий denominator 550, остаются 44 runtime and qualification, 0 A. Новые схемы не визуально верифицированы, независимое review и фактическая ИБ не выполнены. BRD/SRS обновлены отдельно на PR8; автоматического merge нет. Вывод: комплект проектной редакции для ревью заполнен на верхнем уровне, переход к коду/самостоятельной qualification не маскируется процентом.

## DEMO-07 - 2026-12-12 00:55

- Functional smoke test: PASS.
- DEF-DEMO-003: CORRECTION_TESTED.
- Vector retrieval: 5.
- Graph expansion: 5.
- Citations: 10.
- Response time: 16.7 seconds.
- Evidence: data/knowledge-demo/graphrag_report.json
- SHA256: D561C19BF0AA9FA8CA15FD6959C17A84E8720BB2FF7366E63AF59ED6A02C70B5
- Status: REVIEW_REQUIRED.
- Qualification: NOT_PERFORMED.
- Next: DEMO-08 Web UI.

## DEMO-08.2.2 - 2026-12-12 12:03:35

- Components: CMP08, CMP09, CMP10, CMP13.
- LangGraph: 1.3.3.
- DEF-DEMO-004: CORRECTION_TESTED.
- WF-01 ACCEPT: PASS.
- WF-02 RETRY: PASS.
- WF-03 REJECT: PASS.
- Live GraphRAG integration: PASS.
- Attempts: 1.
- Duration: 19.03 seconds.
- Trace: PLAN -> GRAPHRAG -> VALIDATE_PASS -> EXPERT_REVIEW.
- Status: REVIEW_REQUIRED.
- Evidence: data/knowledge-demo/workflow_report.json.
- SHA256: 188E1EC868BF65298EFF2AC18BB5C395EED19527A6E78C9819CE2A3DF83CB090.
- Limitations: identical retry query, structural citation validation.
- ACL and semantic validation: pending.
- Qualification: NOT_PERFORMED.
- Next: DEMO-08.3 RBAC and ACL.


## DEMO-08.3.1 - 2026-12-12 12:05:57

- Component: CMP-02.
- RBAC/ACL policy kernel: implemented.
- Functional tests: 14/14 PASS.
- Default deny and source lineage checks: PASS.
- Revocation and role restrictions: PASS.
- Code: demo_policy.py.
- Code SHA256: 3F5834758356588B44212713AA398B4B0D1CAB65E97D8D66B1802BB4C31A19D8.
- Evidence: data/knowledge-demo/policy_test_report.txt.
- Evidence SHA256: 8F77E4FE8F0726D9E96124FC5106A1A19997F5CCD806EDB544D2D1F5336AABC2.
- Authentication and storage integration: pending.
- Qualification: NOT_PERFORMED.
- Next: DEMO-08.3.2 protected retrieval.


## DEMO-08.3.2 - 2026-12-12 12:16:55

- PostgreSQL ACL: 6/6 PASS.
- Protected retrieval: 7/7 PASS.
- Total security tests: 27 PASS.
- Analyst A: vector=5, graph=5, context=10.
- Analyst B: vector=1, graph=0, context=1.
- Default deny and revocation: PASS.
- Registry evidence SHA256:
  0F5B552BE930764DD29EE14250D9D4C814526502D2A1FFE9F9C17373FBC66F6C
- Retrieval evidence SHA256:
  2BE7178871570D98B6A6EDEF042A3B2A97F990E2248DBF4B267BD1B986F62EC2
- DEF-DEMO-005: PARTIALLY_CORRECTED.
- Qualification: NOT_PERFORMED.
- Next: protected LangGraph and LLM integration.


## DEMO-08.3.3 - 2026-12-12 12:25:17

- Initial test: FAILED, Ollama HTTP 500.
- DEF-DEMO-006: RECOVERY_TESTED.
- Root cause: NOT_CONFIRMED.
- Recovery: unload models and repeat tests.
- Protected LangGraph: 6/6 PASS.
- Total security checks: 33 PASS.
- Analyst A: 10 sources, 17 seconds.
- Analyst B: 1 source, 5.64 seconds.
- Evidence SHA256:
  16AC44B72DD5C989A1AF1ECA23611CC0005CAA1EE6098D4AFC81724D29F5EE2F
- Qualification: NOT_PERFORMED.
- Next: authentication and protected web adapter.


## DEMO-08.3.4 - 2026-12-12 12:30:13

- Authentication: 11/11 PASS.
- Total security checks: 44 PASS.
- Server-side identity, token expiry and revocation tested.
- Evidence SHA256:
  53115D9CE1C048314ACAE058D44C584AF050A03F2B8FAD788A7025F548FC4C7B
- Qualification: NOT_PERFORMED.
- Next: protected HTTP adapter.


## DEMO-08.3.4 - 2026-12-12 12:33:36

- Authentication: 11/11 PASS.
- Total security checks: 44 PASS.
- Server-side identity, token expiry and revocation tested.
- Evidence SHA256:
  53115D9CE1C048314ACAE058D44C584AF050A03F2B8FAD788A7025F548FC4C7B
- Qualification: NOT_PERFORMED.
- Next: protected HTTP adapter.


## DEMO-08.3.5 - 2026-12-12 12:35:25

- HTTP adapter: 12/12 PASS.
- Total security checks: 56 PASS.
- Scope: HTTP_ADAPTER_WITH_TEST_DOUBLE.
- Evidence SHA256: 1548C13C782AF1AEEA2B8FF08BA4C097360853BFBF80D780FAB416E18FE7288E
- DEF-DEMO-005: PARTIALLY_CORRECTED.
- Qualification: NOT_PERFORMED.
- Next: isolated synthetic secret experiment.


## DEMO-08.3.6.2 - 2026-12-12 12:41:43

- Isolation tests: 12/12 PASS.
- Total security checks: 68 PASS.
- Separate PostgreSQL, Neo4j and Qdrant namespaces.
- Synthetic sources: 2.
- Legacy corpus exclusion: PASS.
- Evidence SHA256: 67B4868D62F789E552DAD58C647EFF6AC1F03D1D800A424C697195FF9CCC754E
- Qualification: NOT_PERFORMED.
- Next: real HTTP and LLM leakage experiment.


## DEMO-08.3.6.3 - 2026-12-12 12:43:51

- Real HTTP / GraphRAG / LangGraph / LLM: 15/15 PASS.
- Total security checks: 83 PASS.
- Analyst A: 2 sources, 13.30 seconds.
- Analyst B: 1 source, 5.31 seconds.
- Canary leakage into B context and response: not observed.
- Forbidden adjacent graph relation: excluded.
- Source and session revocation: PASS.
- Test policy restored: TRUE.
- DEF-DEMO-005: E2E_CORRECTION_TESTED.
- Evidence SHA256: B454CD00451D5B66C4EE592CC4391DFA94D10236538131060DD8F5071B4AAE88
- Qualification: NOT_PERFORMED.
- Next: protected website integration.


## DEMO-08.3.7 - 2026-12-12 13:02:21

- Web integration: 9/9 PASS.
- Total security checks: 92 PASS.
- Scope: WEB_INTEGRATION_TEST_DOUBLE.
- Live server cutover verification pending.
- Evidence SHA256: 791147998A13E518D8FCDEF139EF1BC13F3E091B421E64EC82F98E99152772FE
- Qualification: NOT_PERFORMED.
- Next: CMP17 observability.


## DEMO-08.4.2-3 - 2026-12-12 13:28:29

- DEF-DEMO-007: CORRECTION_TESTED.
- Cause: unavailable Windows system HTTPS proxy.
- Original proxy settings restored.
- Prometheus, Grafana, Jaeger deployed.
- Infrastructure readiness: PASS.
- Successful checks: 3/3.
- Evidence SHA256: 7D4E2A6F5FA6F665484CE583190DACE3093C81B027F7FC75811670AA1CB203F0
- Qualification: NOT_PERFORMED.
- Next: CMP17 telemetry instrumentation.


## DEMO-08.4.4 - 2026-12-12 13:32:22

- Component: CMP17 Observability.
- Implementation: demo_telemetry.py.
- Tests: 12/12 PASS.
- Jaeger: real OTLP export confirmed.
- Prometheus: real scrape confirmed.
- RAM and GPU measurements: PASS.
- Fixed telemetry operation allowlist: PASS.
- Evidence: telemetry_module_report.json.
- SHA256: 23FCDF58EDA8506DA05D7B27C2C3510CB97C53ACFB65A7CC62BD8F4195C21F91
- Scope: module self-test.
- Qualification: NOT_PERFORMED.
- Next: integration with secure GraphRAG.


## DEMO-08.4.5.2 - 2026-12-12 13:41:42

- CMP17 integrated into seven existing modules.
- Source baseline verification: 7/7 PASS.
- Syntax and persistence: 2/2 PASS.
- Backup: F:\ALINA_DEMO\backup\cmp17-20261212-133814-913905
- Evidence SHA256: 82EB0CDB670E0F4D26CD1007A445293CEA40602AF25086E5257A25F566CA4A78
- Runtime regression: pending.
- Qualification: NOT_PERFORMED.


## DEMO-08.4.5.3 - 2026-12-12 13:48:41

- CMP17 regression: 6/6 suites PASS.
- AUTH, HTTP, LANGGRAPH, WEB, TELEMETRY, SECURE_E2E.
- Total execution: 45.20 seconds.
- All exit codes: 0.
- Evidence SHA256: 0D5415FDF39606F5CBE7A905642CF12BF0B58D054C3A095C592CCC57C452CB81
- Qualification: NOT_PERFORMED.
- Next: real trace and telemetry confidentiality tests.


## DEMO-08.4.6 - 2026-12-12 13:56:20

- Real secure GraphRAG telemetry: 15/15 PASS.
- Two complete traces, 30 spans, 11 operation types.
- Analyst A: 11.62 seconds.
- Analyst B: 4.16 seconds.
- Synthetic secret, question marker and tokens:
  not detected in tested telemetry.
- Prometheus real metrics: PASS.
- Evidence SHA256: FA0E577F56DBD74235CD21E58A5CA40550DB591A6EA4B2732CD7996755A331DD
- Qualification: NOT_PERFORMED.
- Next: persistent monitoring and Grafana.


## DEMO-08.4.8.2 - 2026-12-12T23:08:33

- Automated browser acceptance: PASS
- Checks passed: 18/18
- Evidence: F:\ALINA_DEMO\data\acceptance\20261212-230801-509183\acceptance_report.json
- SHA256: 6492248975061C7575C89F4D6723C008F88BC17EE8717006574B3D2860828B7B
- Qualification: NOT_PERFORMED.



## DEMO-08.4.8.5 — Экспертная проверка

Дата: 2026-12-12

Автоматические испытания: PASS 18/18.
Контроль SHA-256: PASS 4/4.
Экспертная приёмка: PARTIAL.

DEF-DEMO-008 — CORRECTION_TESTED.
Устранено зависание чтения HTTP-ответа Playwright.

DEF-DEMO-009 — OPEN.
Семантически неподтверждённое заключение LLM.
Аналитик B не получил закрытый источник,
но ошибочно интерпретировал открытые сведения.

DEF-DEMO-010 — OPEN.
Grafana API доступен, однако скриншот панели пуст.
Проверка UI-18 недостаточна.

Время анализа A: 11.77 сек.
Время анализа B: 4.41 сек.

Разграничение доступа: PASS в рамках тестового сценария.
Семантическая достоверность: FAIL.
Визуальная приёмка Grafana: NOT_CONFIRMED.
Корреляция браузерных запросов с Grafana: NOT_TESTED.

Qualification: NOT_PERFORMED.

Следующий этап:
1. Исправление визуальной проверки Grafana.
2. Семантическая проверка заключений CMP-13.
3. Мультимодальная обработка CMP-04.

## DEMO-08.4.11 - 2026-12-13T00:27:56

- Live monitoring acceptance: PASS
- Checks passed: 10/10
- Scope: HTTP denial counter correlation.
- Evidence: F:\ALINA_DEMO\data\monitoring-acceptance\20261213-002748-079629\monitoring_report.json
- SHA256: 4F734C8C1CFEB892AA56018BFC29EAA3A0E0A1F9B9B3358B6FC39E8A75C3E63A
- Qualification: NOT_PERFORMED.

## DEMO-08.5.3

Проектные контракты CMP13 рассмотрены.
Предложен ограниченный валидатор DEMO.
ADR-DEMO-CMP13-001: PROPOSED.
Определены 14 критериев испытаний.
DEF-DEMO-009: OPEN.
Реализация: NOT_STARTED.
Qualification: NOT_PERFORMED.
ADR SHA256: 27F34138DF4BA30014554AC5742B5250B5C10781ED528AC93176AD2A412441AF

## DEMO-08.5.5

CMP13 / DEMO-GROUND-01.
Component tests: 12/12.
Status: PASS.
Report: F:\ALINA_DEMO\data\grounding-tests\20261213-004602-173191\grounding_report.json
SHA256: 99756933FA80E6CBBF3F93AEF66D5FBF99DB150C8C9CC732285B6A1DEBA526B8
Integration: NOT_STARTED.
DEF-DEMO-009: OPEN.
Qualification: NOT_PERFORMED.

## DEMO-08.5.8

CMP13 integration with GraphRAG and LangGraph.
Status: FAILED.
Tests: 2/3.
Live E2E: NOT_RUN.
DEF-DEMO-009: OPEN.
Qualification: NOT_PERFORMED.
Evidence: F:\ALINA_DEMO\data\grounding-integration\20261213-010050-529821\integration_report.json
SHA256: 3EEE1FE336885F975FA93C1455C846AA8613A642AC1613FC994C741BA0C48C11

## DEMO-08.5.8.1

Исправлена опечатка ожидаемого SHA256.
Контроль целостности сохранен.
Повторное испытание: PASS.
Проверки: 11/11.
DEF-DEMO-009: OPEN.
Qualification: NOT_PERFORMED.
Evidence: F:\ALINA_DEMO\data\grounding-integration\20261213-010232-081024\integration_report.json
SHA256: 74AB835A268D0B26F28D245FB6302F3CFEE737019FFD47EF17A13858AA6AA793

## DEMO-08.5.9

CMP13 live grounding.
Status: FAILED.
Tests: 0/9.
DEF-DEMO-009: OPEN.
Qualification: NOT_PERFORMED.
Evidence: F:\ALINA_DEMO\data\grounding-live\20261213-010525-910945\grounding_live_report.json
SHA256: 2E4489948F070D1FD2A03F377EFCBF4165F8F46438E8ACF5F4326E0F1CE8704D

## DEMO-08.5.9.2

CMP09-CMP13 evidence contract adapter.
Mapping: chunk_sha256 -> fragment_sha256.
Stored digest preserved.
Database unchanged.
Adapter tests: PASS 5/5.
Live tests: 6/9.
Status: FAILED.
DEF-DEMO-009: OPEN.
Qualification: NOT_PERFORMED.
Evidence: F:\ALINA_DEMO\data\grounding-live\20261213-010937-039828\grounding_live_report.json
SHA256: A2A357D0EBD02505A94B361F5342510B4EE486A0C76F806F291071DA6474F245

## DEMO-08.5.9.3

Previous live tests: FAILED 6/9.
Evidence contract mismatch resolved.
Positive fact retrieval remains defective.
Intent diagnostic executed.
Exit code: 0.
Runtime modules unchanged.
DEF-DEMO-009: OPEN.
Qualification: NOT_PERFORMED.
Evidence: F:\ALINA_DEMO\data\intent-diagnostic\20261213-011543-097657\intent_report.json
SHA256: 9D5F46F181A0CB11B6C6578CF99D6D29AB159E5A3C4BE916154260BC33F79424

## DEMO-08.5.9.4

Ontology-aware intent resolution.
Deterministic grammar and canonical predicates.
Scope: synthetic project ontology.
DEF-DEMO-009: OPEN.
Qualification: NOT_PERFORMED.
Exit code: 1.
Evidence: F:\ALINA_DEMO\data\cmp13-review-20261213-012149

ontology_report.json: FAILED, 9/10
SHA256: 8C1CA891FAF84D53A1D94611DB825369A57F00028F3CE3DCCDE6C563FDF282A9

## DEMO-08.5.9.5

Corrected multiline integration anchor.
Ontology resolver integration.
Positive and negative regression tests.
DEF-DEMO-009: OPEN.
Qualification: NOT_PERFORMED.
Exit code: 0.
Evidence: F:\ALINA_DEMO\data\cmp13-final-review-20261213-012511

grounding_live_report.json: PASS, 9/9
SHA256: 12A01FE5B968D8FFD3972D7C82F752E509DB77306AEBD1DA37C280B2CAA99723
ontology_fix_report.json: PASS, 9/9
SHA256: 5A747096D098C21DB56506E5AB0D28BC672CF475217EF785BD6958B06D529321


## DEMO-08.5.10 — 2026-12-13T14:05:08
- CMP13 HTTP/browser and CMP17 regression: FAILED
- Tests: 5/55
- DEF-DEMO-009: OPEN
- Scope: synthetic corpus; production qualification not performed.
- Grafana: existing live exporter, title check only; isolated scrape not retested.
- Evidence: F:\ALINA_DEMO\data\cmp13-http\20261213-140452-544815\cmp13_http_retest_report.json
- SHA256: efda74f2df38639163ea9224063ce75e83d6bd00af4071136c54a17fd79a7852


## DEMO-08.5.10 — 2026-12-13T14:12:15
- CMP13 HTTP/browser and CMP17 regression: FAILED
- Tests: 5/55
- DEF-DEMO-009: OPEN
- Scope: synthetic corpus; production qualification not performed.
- Grafana: existing live exporter, title check only; isolated scrape not retested.
- Evidence: F:\ALINA_DEMO\data\cmp13-http\20261213-141207-811919\cmp13_http_retest_report.json
- SHA256: 818739fd9df731215e2268e7db04e2589a778b62ca0da9ff183c32731f6eb396


## DEMO-08.5.10 — 2026-12-13T14:39:30
- CMP13 HTTP/browser and CMP17 regression: FAILED
- Tests: 26/55
- DEF-DEMO-009: OPEN
- Scope: synthetic corpus; production qualification not performed.
- Grafana: existing live exporter, title check only; isolated scrape not retested.
- Evidence: F:\ALINA_DEMO\data\cmp13-http\20261213-143812-877954\cmp13_http_retest_report.json
- SHA256: 80847728348126698b50915f9c49fb0e2bc1f09c964b7fd99a5374b7f5f82fd5


## DEMO-08.5.10.5 — 2026-12-13T14:46:12
- CMP13 HTTP/browser and CMP17 regression: PASS
- Tests: 65/65
- DEF-DEMO-009: CORRECTION_TESTED_BOUNDED_SCENARIO
- Scope: synthetic corpus; production qualification not performed.
- Grafana: existing live exporter, title check only; isolated scrape not retested.
- Evidence: F:\ALINA_DEMO\data\cmp13-http\20261213-144521-119506\cmp13_http_retest_report.json
- SHA256: 1e8de1dec3b37f4589210d89a934c4b81980d0298d1951cf794b1580857189f4


## DEMO-09.3 — 2026-12-13T15:07:19
- CMP04 M1 synthetic parser: FAILED; 0/15.
- OCR review only; CMP02, production sandbox, graph store integration NOT_PERFORMED.
- Evidence: F:\ALINA_DEMO\data\cmp04-m1\20261213-150719-146591\cmp04_m1_report.json
- SHA256: 20f3c0391f6ebd9221fe073e7618f6f31fc5645bbf929017ed77fb22a360657d


## DEMO-09.3 — 2026-12-13T15:11:06
- CMP04 M1 synthetic parser: FAILED; 14/15.
- OCR review only; CMP02, production sandbox, graph store integration NOT_PERFORMED.
- Evidence: F:\ALINA_DEMO\data\cmp04-m1\20261213-151056-487604\cmp04_m1_report.json
- SHA256: c9a20d9e6f8d8e38813bbe838152175aeb19ee63744f0451cfc33f1a78da8f82


## DEMO-09.3.3 — 2026-12-13T15:18:46
- CMP04 M1 OCR language retest: PASS; 15/15.
- Explicit en-US profile; OCR defect: CORRECTION_TESTED.
- OCR review only; CMP02, production sandbox, graph store integration NOT_PERFORMED.
- Evidence: F:\ALINA_DEMO\data\cmp04-m1\20261213-151839-114605\cmp04_m1_report.json
- SHA256: aeb75cdf912eb03716cc0b1a9eeb0eab831f72b817877bae7035d668efebeb00


## DEMO-09.4 — 2026-12-13T15:39:45
- Сквозной синтетический цикл: FAILED, 3/14.
- CMP04→CMP05→candidate storage→ACL→GraphRAG→HTTP. Временный контур, квалификация NOT_PERFORMED.
- Evidence: F:\ALINA_DEMO\data\final-m1\20261213-153936-324929-b41f185ea7524c60\m1_final_report.json
- SHA256: afaa88a4b3d989580c0e2fe00bfa2041c49ce980d08bc4f81f29c739f5a5c5f5


## DEMO-09.4.2 — 2026-12-13T15:43:22
- Сквозной синтетический цикл: FAILED, 3/14.
- CMP04→CMP05→candidate storage→ACL→GraphRAG→HTTP. Временный контур, квалификация NOT_PERFORMED.
- Evidence: F:\ALINA_DEMO\data\final-m1\20261213-154318-536183-95046be9e47b4cda\m1_final_report.json
- SHA256: 75bfc3212f1af220c19a8ae26ffee5987e37b568bed3280cd3d112aec2df2d43


## DEMO-09.4.3 — 2026-12-13T15:45:58
- Сквозной синтетический цикл: PASS, 14/14.
- CMP04→CMP05→candidate storage→ACL→GraphRAG→HTTP. Временный контур, квалификация NOT_PERFORMED.
- Evidence: F:\ALINA_DEMO\data\final-m1\20261213-154539-572127-30a05857c5924b11\m1_final_report.json
- SHA256: 7f122b8e725a93bd2a95071e54bb3003283cf7dd6a45387e574471409feb3a8c


## DEMO-09.4.3 — 2026-12-13T16:28:27
- Сквозной синтетический цикл: PASS, 14/14.
- CMP04→CMP05→candidate storage→ACL→GraphRAG→HTTP. Временный контур, квалификация NOT_PERFORMED.
- Evidence: F:\ALINA_DEMO\data\final-m1\20261213-162753-781031-e2e2ef2c070549d9\m1_final_report.json
- SHA256: 003d7875079bd106fd246d8a90ade663ed83650bc13392a90b7dcfd3eb52cbe8


## DEMO-10.1 — 2026-12-13T16:41:09
- M1 functional baseline: FROZEN_FUNCTIONAL_BASELINE; matrix 22/22 project components.
- Tests not rerun; code unchanged; qualification NOT_PERFORMED.
- Evidence: F:\ALINA_DEMO\docs\defense\M1_BASELINE_20261213-164109-021531\freeze_report.json
- SHA256: 2bbfbe319075644838730ab91d74e340a09aff4e67df67f983e4445fdd51a643


## DEMO-10.2 — 2026-12-13T16:53:44
- Отдельный презентационный сайт M1: сохранённое испытание, 22 компонента, дорожная карта, документы.
- Рабочие модули не изменены; offline evidence display; живой runtime не перепроверен. Проверка интерфейса: PASS.
- Evidence: F:\ALINA_DEMO\docs\defense\ALINA_SITE_M1_20261213-165340-338390\site_build_report.json
- SHA256: d3d98560e69836f16eeadca1026b43b182261e334c593c3f75a3882ac8db49ad

## STUDIO-01 — 2026-12-13 17:06:14

- Отдельная лаборатория CMP05/06/13; M1 не изменён.
- Детерминированные тесты: 8/8.
- Реальное локальное извлечение: PARTIAL.
- Только учебный искусственный текст; утверждённых знаний: 0.
- Визуальная и промышленная квалификация: NOT_PERFORMED.
- Evidence: F:\ALINA_DEMO\data\knowledge-studio\20261213-170600-111153\studio_startup_report.json
- SHA256: 7e63af818b585e494e4a6b4c61be14215bd2540af3e74160a8eece3afe53888b

## STUDIO-01 — 2026-12-13 21:05:53

- Отдельная лаборатория CMP05/06/13; M1 не изменён.
- Детерминированные тесты: 8/8.
- Реальное локальное извлечение: PARTIAL.
- Только учебный искусственный текст; утверждённых знаний: 0.
- Визуальная и промышленная квалификация: NOT_PERFORMED.
- Evidence: F:\ALINA_DEMO\data\knowledge-studio\20261213-210505-838572\studio_startup_report.json
- SHA256: 7e63af818b585e494e4a6b4c61be14215bd2540af3e74160a8eece3afe53888b

## STUDIO-02 — 2026-12-13 21:12:19

- Отдельная лаборатория CMP05/06/13; M1 не изменён. Конструктор пакета агента; RAG и испытания агента остаются проектными. Нумерованные алгоритмы извлекаются из явного текста без изменения решения LLM-валидатора.
- Детерминированные тесты: 12/12.
- Реальное локальное извлечение: PASS.
- Только учебный искусственный текст; утверждённых знаний: 0.
- Визуальная и промышленная квалификация: NOT_PERFORMED.
- Evidence: F:\ALINA_DEMO\data\knowledge-studio\20261213-211205-036797\studio_startup_report.json
- SHA256: 0369d96f9a2137a18e9f11c14a0ef666ab4dd5f794df0f66d54559843c538606

## STUDIO-03 — 2026-12-13 21:18:08

- Отдельная лаборатория CMP05/06/13; M1 не изменён. Конструктор пакета агента; RAG и испытания агента остаются проектными. Нумерованные алгоритмы извлекаются из явного текста без изменения решения LLM-валидатора.
- Детерминированные тесты: 18/18.
- Реальное локальное извлечение: PASS.
- Только учебный искусственный текст; утверждённых знаний: 0.
- Визуальная и промышленная квалификация: NOT_PERFORMED.
- Локальная трассировка: F:\ALINA_DEMO\data\knowledge-studio\20261213-211752-918214\trace_events.jsonl; без содержания документов.
- Evidence: F:\ALINA_DEMO\data\knowledge-studio\20261213-211752-918214\studio_startup_report.json
- SHA256: efa29c0201ca17911474107effc29b2f6a12b03dbccda5f512799fdf1e9ff8ee

## STUDIO-04 — 2026-12-13 21:26:38

- Отдельная лаборатория CMP05/06/13; M1 не изменён. Конструктор пакета агента; RAG и испытания агента остаются проектными. Нумерованные алгоритмы извлекаются из явного текста без изменения решения LLM-валидатора.
- Детерминированные тесты: 26/26.
- Реальное локальное извлечение: PASS.
- Только учебный искусственный текст; утверждённых знаний: 0.
- Визуальная и промышленная квалификация: NOT_PERFORMED.
- Локальная трассировка: F:\ALINA_DEMO\data\knowledge-studio\20261213-212624-163699\trace_events.jsonl; без содержания документов.
- Выбор LLM, проверяемый набор SFT; LoRA runtime NOT_TESTED.
- Evidence: F:\ALINA_DEMO\data\knowledge-studio\20261213-212624-163699\studio_startup_report.json
- SHA256: 83f8d6a5c691a00a97f4234245c713ee472efd75c423721b49ef336bc2e6f615

## STUDIO-04-ACCEPTANCE — 2026-12-13 21:33:41
- Scope: LIVE_OLLAMA_BROWSER; synthetic only.
- Status: FAILED; 18/25 PASS; 1 FAIL; 6 SKIP.
- Qualification: NOT_PERFORMED; training NOT_RUN.
- Evidence: F:\ALINA_DEMO\data\studio-acceptance\20261213-213325-211220\studio_v04_acceptance_report.json
- SHA256: 0395e59575ade93f72ec5a421b6c7eb8e5d7098107a8fc18fda84e47298037b2

## STUDIO-04-ACCEPTANCE-R2 — 2026-12-13 21:43:58
- Scope: LIVE_OLLAMA_BROWSER; synthetic only.
- Status: PASS; 25/25 PASS; 0 FAIL; 0 SKIP.
- Qualification: NOT_PERFORMED; training NOT_RUN.
- Evidence: F:\ALINA_DEMO\data\studio-acceptance\20261213-214327-395211\studio_v04_acceptance_report.json
- SHA256: 4ec5d0688ccf1e95d97b4369a769a62ff9dd6a089e1d4a02952fe0c15c0e5ee8

## STUDIO-04-FREEZE — 2026-12-13 21:58:04
- Functional baseline frozen; 25/25 PASS, evidence 11/11 SHA256.
- Qualification: NOT_PERFORMED; training NOT_RUN; M1 unchanged.
- Evidence: F:\ALINA_DEMO\releases\ALINA_STUDIO_V04_20261213-214327-395211\freeze_report.json
- SHA256: 8fe26d0b769e4b8229709ae584b0dd4e92660d69e240603740ebb4aeae305781

## STUDIO-05.2 — 2026-12-13 22:12:22
- Model registry: BLOCKED; 0/3.
- Public model snapshots, offline GPU/LoRA smoke. No training, quality ranking, qualification.
- Evidence: F:\ALINA_TRAINING_LAB\model-registry\20261213-221222-591127\model_registry_report.json
- SHA256: 920e2b2003b354e1f4a967d25227e6d198b28189970552936eb86ca92e5c68f6

## STUDIO-05.3 — 2026-12-13 22:25:35
- V05 read-only lab overlay; tests 13/13; browser SYNTHETIC_FIXTURE_PASS; training/benchmark not run.
- V04 frozen source unchanged.
- Evidence: F:\ALINA_DEMO\data\studio-v05-lab\20261213-222530-255593\studio_v05_lab_report.json
- SHA256: 6ec4ceb5e5efc70fe94386a703d9401a970b5c6b6d3ac097881ea5f78c93dec7

## STUDIO-06.1 — 2026-12-13 22:57:39
- V06 help links + read-only lab overlay; tests 19/19; browser SYNTHETIC_FIXTURE_PASS; training/benchmark not run.
- V04 frozen source unchanged; 29 help stages, 22 CMP references, 29 GitHub document paths checked during authoring; browser navigation intercepted in test.
- Evidence: F:\ALINA_DEMO\data\studio-v06-help\20261213-225734-670514\studio_v06_help_report.json
- SHA256: e93fbed8fa29faaa5097c679a80ed879b25ea2a0f14587f1c28b87e1b12a5bbb

## STUDIO-05.1 — 2026-12-13 23:11:11
- Training lab: PASS, 8/8.
- Isolated environment; no optimizer steps; qualification NOT_PERFORMED.
- Evidence: F:\ALINA_TRAINING_LAB\reports\20261213-221500-270309\training_preflight_report.json
- SHA256: 0b061d211b28f65b3f11036e605a75fcbdc4d300361e8cba5f743f7c56e7c1fb

## STUDIO-05.2 — 2026-12-13 23:37:29
- Model registry: PARTIAL_OR_FAILED; 1/3.
- Public model snapshots, offline GPU/LoRA smoke. R2: fetch limit 4h/model, probe 240s. No training, quality ranking, qualification.
- Evidence: F:\ALINA_TRAINING_LAB\model-registry\20261213-231523-037464\model_registry_report.json
- SHA256: fd0bdb98dcf3596de7cdba84d23bfd989a02391b9dea6852956ad0e77161add8

## STUDIO-05.2 — 2026-12-14 07:44:19
- Model registry: PARTIAL_OR_FAILED; 1/3.
- Public model snapshots, offline GPU/LoRA smoke. R3: resume pinned snapshots, max 3 attempts in 4h/model, probe 240s; diagnostic codes retained. No training, quality ranking, qualification.
- Evidence: F:\ALINA_TRAINING_LAB\model-registry\20261213-234401-877758\model_registry_report.json
- SHA256: cc3b8aef63fd1f211d7b0c9f36b02c1d4964b7124fe8b4a624476fc60283b1be

## STUDIO-05.2 — 2026-12-14 09:50:56
- Model registry: PARTIAL_OR_FAILED; 2/3.
- Public model snapshots, offline GPU/LoRA smoke. R3: resume pinned snapshots, max 3 attempts in 12h/model, probe 240s; diagnostic codes retained. No training, quality ranking, qualification.
- Evidence: F:\ALINA_TRAINING_LAB\model-registry\20261214-080220-724143\model_registry_report.json
- SHA256: cd774a5ca66d959f5e8b582bbd887f7af701862fe457bf226901dc13336738d2

## STUDIO-05.4 — 2026-12-14 10:05:21
- Corpus: REVIEW_REQUIRED; train=8, dev=4, blind-test=8. No GPU run, no model qualification.
- Evidence: F:\ALINA_TRAINING_LAB\benchmarks\20261214-100521-766153\corpus_report.json
- SHA256: 068bb408851c9259931da30ae58c509cba98ac182ca46575ce5f6a99fc88cd39

## STUDIO-05.4 — 2026-12-14 10:08:27
- Corpus: USER_ATTESTED; train=8, dev=4, blind-test=8. No GPU run, no model qualification.
- Evidence: F:\ALINA_TRAINING_LAB\benchmarks\approved-20261214-100827-152621\corpus_review_report.json
- SHA256: d49f0f79bb89d51804e1e71cfe4f1fd915f312fbb08b4cba849573a113c0a3c4

## STUDIO-05.5 — 2026-12-14 16:54:08
- Baseline benchmark: COMPLETED_REVIEW_REQUIRED; completed models 2/2.
- 8 held-out synthetic cases, exact coverage (not semantic precision); no LoRA optimizer or qualification.
- Evidence: F:\ALINA_TRAINING_LAB\benchmark-results\20261214-164717-574559\baseline_benchmark_report.json
- SHA256: 6661a99c2fb56d659790a5045a0cbe23e485d0285f03d382ad1449ea2aab80f0

## STUDIO-05.5 — 2026-12-14 17:06:49
- Baseline benchmark: COMPLETED_REVIEW_REQUIRED; completed models 2/2.
- 8 held-out synthetic cases, exact coverage (not semantic precision); no LoRA optimizer or qualification.
- Evidence: F:\ALINA_TRAINING_LAB\benchmark-results\20261214-170007-683716\baseline_benchmark_report.json
- SHA256: 2e70b43e4bccdf2ce90ede6cebf0e6a47dca81f6a6cd1c33a95dfc421b3d0f54

## STUDIO-05.6 — 2026-12-14 17:39:21
- Fixed LoRA experiment: COMPLETED_REVIEW_REQUIRED; 2/2 completed. Baseline verified; train 8/dev 4/held-out 8. No production promotion or qualification.
- Evidence: F:\ALINA_TRAINING_LAB\training-results\20261214-173237-585824\lora_experiment_report.json
- SHA256: 76900b89e65517087540e3c0bfab7eb7dcb7a54ba0056248b4d60cec1712e256

## STUDIO-05.7 — 2026-12-14 17:49:13
- LoRA evidence: VERIFIED. No measured gain in schema or exact reference coverage in the first LoRA run. Control Qwen3 diagnostic replay: COMPLETED_REVIEW_REQUIRED. No training, promotion or qualification.
- Evidence: F:\ALINA_TRAINING_LAB\control-results\20261214-174703-279200\control_experiment_report.json
- SHA256: 4dfb17d8fd3f09a7eb6436bcbd262499a7b718e18d08115f616dfe77b5a37fb1

## STUDIO-05.8 — 2026-12-14 17:55:28
- Qwen3 R1 prompt: COMPLETED_REVIEW_REQUIRED. Dev-only; frozen evidence validator unchanged. No new blind test, promotion or qualification.
- Evidence: F:\ALINA_TRAINING_LAB\prompt-results\20261214-175456-061046\prompt_refinement_report.json
- SHA256: 1dd8c216524bafe0f629e415ca46c3b2f3b491f4d23a503acd5fdf65af6a0dc0

## STUDIO-07.2 — 2026-12-14 22:16:13
- V08 pinned comparison UI + V07 presentation and V06 help; tests 33/33; browser SYNTHETIC_FIXTURE_PASS; training/benchmark not run.
- V04 frozen source unchanged; local images reused; visual expert review NOT_PERFORMED; 29 help stages, 22 CMP references, 29 GitHub document paths checked during authoring; browser navigation intercepted in test.
- Evidence: F:\ALINA_DEMO\data\studio-v08-experiments\20261214-221601-582392\studio_v08_experiments_report.json
- SHA256: 195fb9670106bfdcb4f0e95657c559d66c159fe1adf6dac9c7c09e68d3cfd0c9

## STUDIO-08.1 — 2026-12-15 13:24:42
- Feedback overlay tests 21/21 (controlled). Live feedback NOT_TESTED; qualification NOT_PERFORMED.
- Evidence: F:\ALINA_DEMO\data\studio-v09-feedback\20261215-132442-558361\studio_v09_feedback_report.json
- SHA256: ab8107d9d7843120efd46a8532dae5a41fdc3aea997c3611cac8349e015aea72

## CODEX-PY-M1-001 — Python search experiment

- Status: FAILED
- Scores: none
- Knowledge: ALINA_DRAFT_HUMAN_SELECTED_NOT_QUALIFIED
- Retrieval: BM25_LEXICAL_TOP_K
- Qualification: NOT_PERFORMED
- Evidence: F:\FATHER_CODEX_MATH_MVP\experiments\python-search-m1\bridge\sessions\20261215-150453-468142\runs\20261215-150453-475663\codex_python_search_report.json
- SHA256: 1b4f920ab0b4359399674da3aea3db1dc76e0022eb3cbec0cb5170d0785d9909

## CODEX-PY-M1-001 — Python search experiment

- Status: COMPLETE
- Scores: A=0/10, B=0/10, C=0/10
- Knowledge: ALINA_DRAFT_HUMAN_SELECTED_NOT_QUALIFIED
- Retrieval: BM25_LEXICAL_TOP_K
- Qualification: NOT_PERFORMED
- Evidence: F:\FATHER_CODEX_MATH_MVP\experiments\python-search-m1\bridge\sessions\20261215-151103-847158\runs\20261215-151103-857176\codex_python_search_report.json
- SHA256: a458560f3d0d54b4fa2d0548d9be0d607637c54a39f365cd001cdddd8062f141

## CODEX-PY-M1-001 — Python search experiment

- Status: COMPLETE
- Scores: A=0/10, B=0/10, C=0/10
- Knowledge: ALINA_DRAFT_HUMAN_SELECTED_NOT_QUALIFIED
- Retrieval: BM25_LEXICAL_TOP_K
- Qualification: NOT_PERFORMED
- Evidence: F:\FATHER_CODEX_MATH_MVP\experiments\python-search-m1\bridge\sessions\20261215-171848-464745\runs\20261215-171848-513374\codex_python_search_report.json
- SHA256: 6db2b6ccfec6bae11f828776a2a2dbbd66fad54d10cab3dc33d1e37b95d1e539

## CODEX-PY-M1-001 / AST-R2 replay

- Status: COMPLETE
- Original report preserved: a458560f3d0d54b4fa2d0548d9be0d607637c54a39f365cd001cdddd8062f141
- Grammar: narrow two-name parallel assignment. No regeneration.
- Tests: A=8/10 executed, B=10/10 executed, C=10/10 executed
- Qualification: NOT_PERFORMED
- Evidence: F:\FATHER_CODEX_MATH_MVP\experiments\python-search-m1\ast-replay\20261215-172605-496896
- SHA256: 79fac7b8e6cce6f0b1d1d1d647e8d908eaa5eaf82131db9f18142b19e22a3fe1

## CODEX-PY-M1-001 — benchmark AST R2

- Model: qwen2.5-coder:7b-instruct-q4_K_M
- Status: COMPLETE
- Tests: A=10/10 executed, B=10/10 executed, C=10/10 executed
- Same fixed task, knowledge, pinned runner, R2 gate; no holdout.
- Qualification: NOT_PERFORMED
- Evidence: F:\FATHER_CODEX_MATH_MVP\experiments\python-search-m1\benchmark-r2\sessions\20261215-173009-592809\runs\20261215-173009-601257\benchmark_r2_report.json
- SHA256: 94b024e81bb85d35f892f8d467648337d411f20b010cf026299a6f0a68c14bf8

## CODEX-PY-M1-001 — benchmark AST R2

- Model: llama3.2:1b
- Status: COMPLETE
- Tests: A=10/10 executed, B=10/10 executed, C=6/10 executed
- Same fixed task, knowledge, pinned runner, R2 gate; no holdout.
- Qualification: NOT_PERFORMED
- Evidence: F:\FATHER_CODEX_MATH_MVP\experiments\python-search-m1\benchmark-r2\sessions\20261215-173505-471764\runs\20261215-173505-479893\benchmark_r2_report.json
- SHA256: bddbb85452617ed3e283ee53532f3e6c1d6d19d52950b02b819f62f14adea1b9

## CODEX-PY-M1-001 — benchmark AST R2

- Model: qwen2.5:3b
- Status: COMPLETE
- Tests: A=10/10 executed, B=10/10 executed, C=10/10 executed
- Same fixed task, knowledge, pinned runner, R2 gate; no holdout.
- Qualification: NOT_PERFORMED
- Evidence: F:\FATHER_CODEX_MATH_MVP\experiments\python-search-m1\benchmark-r2\sessions\20261215-173531-601704\runs\20261215-173531-612233\benchmark_r2_report.json
- SHA256: 0e33eb40be3018bb0ca13223c7e323112aab6ec4f53dd48ba81389f81d365681

## CODEX-PY-M1-001 — benchmark AST R2

- Model: qwen3:8b
- Status: INCOMPLETE
- Tests: A=10/10 executed, B=0/0 executed, C=0/0 executed
- Same fixed task, knowledge, pinned runner, R2 gate; no holdout.
- Qualification: NOT_PERFORMED
- Evidence: F:\FATHER_CODEX_MATH_MVP\experiments\python-search-m1\benchmark-r2\sessions\20261215-173556-741759\runs\20261215-173556-750879\benchmark_r2_report.json
- SHA256: fe05662e1575ce8a34ed19c3c9265ce318f181ca8d6ae1f56c36f8fb2b872485

## CODEX-PY-M1-001 EXTENDED-R3

- Status: COMPLETE_WITH_REJECTIONS
- Post-hoc targeted tests; no independent holdout; no code changes.
- Qualification: NOT_PERFORMED
- Evidence: F:\FATHER_CODEX_MATH_MVP\experiments\python-search-m1\extended-r3\20261215-210135-674311\extended_r3_report.json
- SHA256: 7c994c5402d7b990d978a95ac40a3b0145cc9328c8ff329a8d1dc6bb97cffa14

## CODEX-PY-M1-001 FEEDBACK-R4

- Status: COMPLETE
- Paired diagnostic retry; post-hoc, qualification NOT_PERFORMED; no production changes.
- Evidence: F:\FATHER_CODEX_MATH_MVP\experiments\python-search-m1\feedback-r4\20261215-211226-854986\feedback_r4_report.json
- SHA256: 3633e5219db922f699702ebbb313abdaa006e6d34fc70b2aaad02e83e6d6974b

## ALINA-CODEX-AUTO-001

- Status: COMPLETE
- Qualification: NOT_PERFORMED
- Evidence: F:\FATHER_CODEX_MATH_MVP\experiments\python-search-m1\auto-lab\20261215-213237-626717\auto_lab_report.json
- SHA256: 9277b36003f0ff9a6540918a4d9ccc719399a175d3b9c6b7819fa82fc83b7143

---

## 2026-12-16 08:50 — Экспертиза ALINA перед сдачей OTUS

### Цель
Проверка соответствия проекта программе курса
«AI-Архитектор» по всем 31 занятиям.

### Выполненные работы

- EXP-01 — инвентаризация репозиториев.
- EXP-02 — экспертиза концепции, требований и экономики.
- EXP-03 — проверка HLD, LLD, C4, DFD, ER и ADR.
- EXP-04 — определение местонахождения реализации M1.

### Установленные источники

| Каталог | Назначение |
|---|---|
| F:\ALINA_DEMO | Демонстрационная система M1 |
| F:\ALINA_MVP | Алгоритмы, контракты, испытания |
| F:\ALINA_DESIGN_BASELINE | Архитектурный проект |
| F:\ALINA_DEFENSE_AUDIT | Экспертные заключения |

### Выявленные замечания

- Документация раннего репозитория отстаёт от реализации.
- RTM требует актуализации по фактическим испытаниям.
- Обнаружены несогласованности архитектуры и ADR.
- Экономическая модель требует расчётов.
- Значительная часть реализации M1 не зафиксирована в Git.
- В DESIGN_BASELINE имеются подготовленные удаления.
- Полное соответствие 31 занятию пока не подтверждено.

### Ранее полученные результаты M1

- Сквозные испытания: 14/14 PASS.
- Обработка документов CMP04: 15/15 PASS.
- Время ответа публичного сценария: 0,8 секунды.
- Подтверждённость ответа источниками: SUPPORTED.

Результаты подлежат повторной проверке перед сдачей.

### Инженерное решение

Использовать ALINA_DEMO как кандидата на основу
демонстрационного релиза. Не повторять выполненную
разработку без проверки существующих результатов.

Исходные каталоги не удалять и не перезаписывать.
Не выполнять массовое добавление файлов в Git.

### Следующие работы

- [ ] EXP-05 — проверка готового релиза M1.
- [ ] Матрица соответствия всем 31 занятиям OTUS.
- [ ] Устранение подтверждённых дефектов.
- [ ] Согласование архитектуры, алгоритмов и кода.
- [ ] Повторные приёмочные испытания.
- [ ] Подготовка README.md.
- [ ] Подготовка QUICKSTART.md.
- [ ] Добавление презентации.
- [ ] Формирование единого репозитория сдачи.

### Статус

Экспертиза продолжается.
Готовность к окончательной сдаче не подтверждена.



## 2026-12-16T15:17:53.511538+03:00 — SUB-20261216-151753-511538
- Создан локальный кандидат сдачи: F:\ALINA_OTUS_SUBMISSION\ALINA_OTUS_CANDIDATE_20261216-151753-511538
- 16 связанных разделов, два дневника, 94 копий артефактов, 13 отсутствующих позиций.
- Проверены ссылки генератора и совпадение хешей копий. Содержание, исходные freeze manifest и функциональные тесты ещё не проверены.
- Решение: замороженные релизы сохранить; далее EXP-06, актуализация RTM, расчёты и приёмка. Публикация не выполнена.

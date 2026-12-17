
# FILE: ALINA_PROGRAM_BLOCKS_AND_BUILD_PLAN_v0.1.md

SHA256: 2BF231ABDC59EE4B6D120F26E80D54768CAF2282782E121DF14C4C6E169FB78D

# FATHER-ALINA-PROGRAM-DESIGN-001 — Полное проектирование программных блоков и интерфейсов

**Редакция v0.1 / 07.12.2026 / DRAFT (not implemented).** Цель — преобразовать функциональные возможности полной ALINA в независимые **контракты модулей**, с указанием размещения, входов/выходов, алгоритмов, безопасности и испытаний. Документ — следующий инженерный слой после [C4](c4/alina.dsl), [AR-plan](ALINA_ARCHITECTURE_WORKPLAN_v0.1.md), [паспорта блока](ALINA_BLOCK_PASSPORT_CONTRACT_v0.1.md). Не путать «модуль», «C4 container» и «отдельный Docker-контейнер».

## 1. Архитектурная дисциплина FATHER

Каждый блок имеет Component-ID, requirements/ADR/source ID, назначенного владельца, контракты data/functional/security/qualification, версию API/schema, ошибки и запреты, оценку ресурсов, observability, evidence и тесты; релиз не допускается без подписанного решения. Определение технических способов, а не только схем: `BR/REQ → алгоритм → component/port → data schema → error/security → test → evidence → release`.

### Композиция, не 20 микросервисов
Первый локальный MVP разумно рассматривать как модульный FastAPI/Python контур с выделенными boundary **API/IAM**, **Ingest/Knowledge**, **Retrieval/Agent**, **Review/KB Release**, локальным **LLM engine** и внешними data stores. Выделение дополнительного процесса допускается по независимому масштабированию, fault/security boundary и измеренной стоимости. Это **кандидат ADR-FTH-001**, а не уже принятое технологическое решение. Полная C4 L2 модель содержит логические способности; количество физических процессов определяет Deployment/ADR отдельно.

## 2. Реестр программных блоков FULL и MVP

| ID | Программный блок / ответственная функция | Вход → результат (контракт-кандидат) | Важнейшая граница ИБ | MVP / FULL |
|---|---|---|---|---|
| CMP-01 | User/API Gateway | UserRequest/Upload → JobReceipt, Report | identity, rate, tenant, payload admission | MVP |
| CMP-02 | Identity / Policy Engine | Principal+Resource+Action+Context → PolicyDecision | deny by default, versioned ACL, auth independent from LLM | MVP |
| CMP-03 | Source Registry | SourceArtifact+labels → SourcePassport/SourceVersion | source rights, editions, SHA-256, immutable raw | MVP |
| CMP-04 | Multimodal Parser | SourcePassport → ContentBlock+Locator+Defects | sandbox parser, no document execution, coverage | MVP |
| CMP-05 | Evidence Extractor | ContentBlocks+DomainProfile → ClaimCandidate+EvidenceLink | untrusted evidence never VERIFIED automatically | MVP |
| CMP-06 | Graph Builder | Claims/relations → GraphDelta+Snapshot | node/edge labels, no permission widening, idempotency | MVP |
| CMP-07 | Embedding / Indexer | Authorized fragment snapshot → IndexManifest | original ACL lineage, revocation, batch isolation | MVP |
| CMP-08 | Retrieval Planner | Query+principal+KBVersion → RetrievalPlan | policy checked before and after retrieval, budgets | MVP |
| CMP-09 | Graph/Vector Retriever | Plan → EvidenceContext+GraphPathProof | forbid inaccessible neighbor/summary/cache | MVP |
| CMP-10 | Agent Workflow / Planner | UserTask+EvidenceContext → AgentRun+DraftReport | bounded steps/tools, checkpoints, prompt boundary | MVP |
| CMP-11 | Prompt Designer | AgentRequirement+KBVersion → PromptCandidate | system-level rule authoring requires approval | MVP minimal |
| CMP-12 | RAG Profile Designer | KB+benchmark+goal → RAGProfileCandidate+EvalPlan | fixed TEST set, candidate not published | MVP minimal |
| CMP-13 | Quality/Evidence Validator | Draft+citations+policy → ReviewCandidate+Defects | source verification and refusal, no unsupported claims | MVP |
| CMP-14 | KB Lifecycle Manager | KB Candidate+EvidencePassport+Review → KBVersion/Release/Revocation | maker-checker, immutable version, scoped access | MVP minimal |
| CMP-15 | Agent Config Registry | KB+Prompt+RAG+Model+Policy → AgentDesignManifest | signed approval, compatibility and rollback | MVP minimal |
| CMP-16 | Agent Knowledge API | AgentBinding+Question → ScopedEvidence | agent service auth, no raw GraphDB access | MVP minimal |
| CMP-17 | Observability / Audit | Events+Trace → AuditReceipt/Metrics | minimization, no sensitive prompts in logs | MVP |
| CMP-18 | Source/Model/Build Provenance | hash+dependency+release → SBOM/ProvenanceManifest | integrity, ownership, approved tools | MVP |
| CMP-19 | Professional Profile Factory | Role/competency/studies → DomainProfile/MethodPackage | reviewer mandate and licensing | FULL |
| CMP-20 | Expert Commissions and Research Lab | ExpertGoal+evidence → competing hypotheses/results | independence, conflict of interest | FULL |
| CMP-21 | Forecast/Backtesting | Dataset+hypotheses → Forecast+Validation | temporal leakage and reproducibility | FULL |
| CMP-22 | Knowledge Package Export | Approved agent profile/config/KB → controlled package | signed export, data segregation, license/ACL | FULL |

**Инвариант:** CMP-ID — логический компонент; может быть реализован как Python пакет внутри одного процесса. CAP/IDEF0/C4 mapping фиксировать отдельно до кода. Контракт-кандидат не означает существующий JSON Schema. Названия компонентов стабильны для дальнейшей RTM.

## 3. Модульный план реализации (разработка, не фиктивная готовность)

| Модуль / proposed path | Контракт и функции | Зависимости | Порядок / gate |
|---|---|---|---|
| `alina/core/contracts` | Pydantic types, JSON Schema, versioning, errors, common IDs | Python, validation | P0: validate schemas and negative fixtures |
| `alina/security/policy` | `authorize(principal, resource, action, ctx)->Decision` | IAM, metadata | P0: deny-first, revocation |
| `alina/intake` | `register(source, policy)->Passport` + parser worker | object/SQL, sandbox | P1: page+table+hash+defect |
| `alina/evidence` | `extract(blocks)->Claims`, `normalize()->GraphDelta` | local LLM, policy | P1: provenance exact locator |
| `alina/knowledge` | `publish(candidate,review)->KBVersion`, `revoke()` | source/index/graph/iam | P2: maker-checker and source revocation |
| `alina/retrieval` | `query(principal,kb,plan)->EvidenceContext` | graph/vector/Policy | P2: graph-path proof and ACL |
| `alina/agent` | stateful agent, tool gateway, limited memory | retrieval, local model | P3: bounded and replayable |
| `alina/agent_designer` | prompt and RAG candidates / evaluation manifest | KB, eval, policy | P3: A/B, TEST isolation |
| `alina/review` | citations, report, human release decision | provenance, policy | P3: unsupported claim refused |
| `alina/platform` | metrics/logging, CI, SBOM, backup, deployment | all runtime | P0–P4 crosscutting |
| `alina/profiles` and `alina/research` | role profiles, method registry, experiments | core services | FULL after MVP qualification |

Paths are proposed; **do not create empty code skeletons** before ADR and contract gate. DevSecOps, threat-modeling and automated tests enter P0; not deferred until production.

## 4. Обязательная последовательность каждого вызова (C4 Dynamic candidate)

~~~mermaid
sequenceDiagram
 actor User
 participant API
 participant IAM
 participant KB
 participant RET as GraphRAG
 participant AG as Stateful Agent
 participant QA as Review
 User->>API: request(principal, KBVersion, task)
 API->>IAM: authorize(query, resource, purpose)
 alt DENY or unknown
  IAM-->>API: DENY
  API-->>User: 403 + redacted audit ID
 else allowed
  API->>KB: resolve published KBVersion + AgentBinding
  KB->>IAM: check version/scope/revocation
  KB-->>API: immutable manifest and permitted scope
  API->>AG: start task / trace ID
  AG->>RET: query + policy + scope
  RET->>IAM: authorize chunks/nodes/edges
  RET-->>AG: allowed EvidenceContext + locators
  AG->>QA: Draft + citation mapping
  QA->>IAM: authorize release
  alt not grounded / not approved
    QA-->>API: REVIEW_REQUIRED or REJECTED
  else approved
    QA-->>API: Report + EvidenceReceipt
  end
  API-->>User: policy filtered response
 end
~~~

**Допущение модели:** внешний агент не получает прямого сетевого соединения с graph/vector stores. Производное знание и summary нельзя публиковать без полномочий всех релевантных первичных источников; требуемая policy algebra фиксируется ADR и тестируется.

## 5. Definition of Done блока

1. Source-local references from OTUS/book/GOST/НПА with applicability and exact locator.
2. IDEF0/C4 L3/component boundary; input+output OpenAPI/JSON Schema; state/error mapping; minimum positive and negative test; resource budget and scaling signal.
3. Traceable test evidence: versioned sample corpus, SHA, policy revision, Git commit, model/quant, benchmark/latency, CI logs.
4. Security gate (no User-B leak/no prompt privilege escalation/no stale revoked KB); change impact and rollback.
5. Human architect/security/QA decision, not just passing unit tests.

## 6. Библиография и проектные ограничения по месту

- Для C4 и разделения логического контейнера/физического процесса: Simon Brown, *The C4 Model*, O'Reilly 2026, [официальный фрагмент Chapter 2](https://www.oreilly.com/library/view/the-c4-model/9798341660113/ch02.html) (SECTION_FRAGMENT_READ). Gough/Bryant/Auburn, *Mastering API Architecture*, ранний PDF пользователя, Chapter 1 Figures 1-1–1-3.
- Provenance at every transformation: W3C PROV-DM Recommendation 2013, [§2–5](https://www.w3.org/TR/prov-dm/) — basis; ALINA's ACL and KnowledgeBaseVersion are own design.
- Retrieval variants: Lewis et al. [RAG, NeurIPS 2020](https://papers.nips.cc/paper/2020/hash/6b493230205f780e1bc26945df7481e5-Abstract.html); Edge et al. [GraphRAG](https://arxiv.org/abs/2404.16130), both ABSTRACT-level references, do not certify effectiveness.
- Security-by-design under GOST 56939-2024 and local Russian applicability: [regulatory register](ALINA_RU_GIS_KII_PDN_GOST_REQUIREMENTS_v0.1.md). Concrete clause mapping TODO.

**Следующее:** C4 L3 для CMP-02, CMP-05/06, CMP-08/09, CMP-11/12, CMP-14/15, затем OpenAPI+JSON Schema + contract-tests and official render. Для масштабирования используйте [ALINA_CAPACITY_ECONOMICS_v0.1.md](ALINA_CAPACITY_ECONOMICS_v0.1.md).


## Том 07 — LLD вертикального среза v0.2: функции, состояния и отрицательные оракулы (08.12)
[ТЗ](../04_TECHNICAL_SPECIFICATION.md); интерфейсы ниже — Python domain ports, **проектный контракт**, не новые публичные REST endpoints. Общий ctx = trusted principal/tenant/purpose/policy_revision/epoch/trace. Все защищаемые методы принимают его от server middleware. Ошибка типизирована (DENIED, BLOCKED, INVALID, CONFLICT, REVIEW_REQUIRED, NO_EVIDENCE, TIMEOUT), без раскрытия закрытого объекта. Публичный API error mapping уточняется в томе 09.
| CMP | Метод / I→O | Детерминированный алгоритм и отказ | Инвариант / oracle |
|---|---|---|---|
| 01 | admit(request, ctx) → JobReceipt | validate schema/limit; authorize action+target; bind idempotency key to request hash and tenant; enqueue once. mismatch CONFLICT | TZ-T01/T08: дубликат не создаёт job |
| 02 | decide(ctx, resource, action) → PolicyDecision | check principal validity, tenant, purpose, scope, denies, all dependency labels, epoch; absent → deny; persist decision receipt | TZ-T06/12: deny before read, revoked deny |
| 03 | register(handle, ctx) → SourceVersionRef | admit; immutable bounded copy; SHA256 stream; compare bytes in tenant on digest collision; commit object+intake/outbox | TZ-T01: changed bytes cannot reuse identity |
| 04 | parse(source, profile, ctx) → ContentBlock[], coverage | validate type by content; iterate each page/region; text-first if usable, else OCR; bounded worker; record missing/blank distinction | TZ-T02: mixed PDF no double/omitted page; no execution |
| 05 | extract(blocks, profile, ctx) → ClaimCandidate[] | constrain output schema; classify observation/interpretation; match original substring or mark unresolved; add locator and hash; no automatic verification | TZ-T03: unsupported candidate excluded from verified |
| 06 | apply(delta, revision, ctx) → GraphRevision | normalize within tenant; stable keys from evidence+type; reconcile duplicates; store conflicts as typed edges; derive ACL from all grounds; atomic version publish separate | TZ-T03/T07: cross-scope merge forbidden |
| 07 | build_index(block_ids, revision, ctx) → IndexManifest | authorize each block; batch with bounded token limit; embed pinned model; deterministic index keys incl revision; verify count+digest; commit ready projection | TZ-T04: mismatch count blocks READY |
| 08 | plan(query, kb, ctx, budget) → RetrievalPlan | classify exact/semantic/relational; resolve published binding; select authorized mode, k=10, hops≤2 (candidate), deadline; no hidden failover | TZ-T07/T15: unsupported mode denied |
| 09 | retrieve(plan, ctx) → EvidenceContext | apply policy filter before candidate search; validate graph paths node+edge+ground; score/reorder stable ties; limit tokens; post-check all output metadata and epoch | TZ-T07/T12: no restricted intermediate path |
| 10 | execute(task, config, ctx) → DraftReport | state machine; pin tuple; use allowed tools only; checkpoint receipt after each side effect; context bounded; local LLM; validate schema; stop on limit or revoke | TZ-T08/T11/T16: timeout not DONE |
| 11 | propose_prompt(requirement, kb, ctx) → PromptTemplateVersion | compose approved instructions separate from untrusted data; validate slots and allowed tools; hash canonical version; status CANDIDATE | TZ-T09/T14: input cannot alter tools |
| 12 | propose_rag(requirement, dev, ctx) → RAGProfileVersion | compare lexical/dense/hybrid/graph on DEV; freeze criteria and candidate; submit to CMP13 for TEST; never read TEST labels | TZ-T10/T15: optimizer denied TEST |
| 13 | evaluate(candidate, sealed_test, ctx) → ReviewDecision | check citations against authorized source version; verify independent actor; evaluate thresholds and critical defects; bind receipt to exact candidate digest | TZ-T05/T10/T11: critical defect blocks release |
| 14 | publish(candidate, review, ctx) → KBVersion | check all digests and independent approval, current epoch; CAS active pointer + outbox in SQL; revoke transactionally | TZ-T05/T12: lost receipt, stale index fail closed |
| 15 | bind_config(kb,prompt,rag,model,policy,receipt,ctx) → AgentDesignManifest | compatibility check tuple and hashes; no implicit latest; independent receipt; persist immutable version; rollback requires current authorisation | TZ-T09: one altered field invalidates receipt |
| 16 | query_agent(binding, query, ctx) → ScopedRetrievalResponse | derive identity from auth; check binding tenant/principal/expiry/current revocation; call CMP08/09; finalize no forbidden fields | TZ-T06/T12: cross-agent deny |
| 17 | record(event,ctx) → AuditReceipt | allowlisted event metadata, redaction before sink; durable append/dedup; correlation by trace; authoritative receipt failure blocks protected output | TZ-T13: secret sentinel absent |
| 18 | attest(artifact,build,ctx) → ProvenanceManifest | hash stable artifacts, pin dependencies/model/license, SBOM and provenance; signature verification at release; never claim a hash proves authorship | TZ-T13: modified build/artifact invalidates manifest |
FULL-only: CMP19 curate_profile(role,evidence)→reviewed MethodPackage; CMP20 evaluate_hypotheses(mandates,evidence)→separate opinions, conflict disclosed; CMP21 backtest(data,cutoff,model)→temporal split metrics, no future leakage; CMP22 export(approved_manifest,scope)→signed package only on separate explicit authorization. None part of first-slice acceptance.

### Critical path specification
```mermaid
stateDiagram-v2
 [*] --> CREATED
 CREATED --> ADMITTED: authorize
 CREATED --> BLOCKED: deny
 ADMITTED --> RUNNING
 RUNNING --> REVIEW_REQUIRED: insufficient evidence
 RUNNING --> READY_DRAFT: complete validated candidate
 RUNNING --> FAILED: fault or timeout
 RUNNING --> CANCELLED: cancel
 READY_DRAFT --> RELEASED: policy recheck and receipt
 READY_DRAFT --> BLOCKED: revoke or denial
 REVIEW_REQUIRED --> BLOCKED: reject
 REVIEW_REQUIRED --> RUNNING: new reviewed attempt
```
RELEASED means allowed draft delivery or finalized report with required human decision; distinguish result_kind. Any retry creates separate run ID and references previous run, reuses idempotent keys for action, rechecks permissions. Do not continue after cancellation. No partial sensitive token streaming. Limits: max raw file 10 MiB, max 1000 pages/corpus; query 180s incl timeout, max 10 tool calls and 2 retries (proposed), max 2048 context tokens for retrieval benchmark; inference concurrency 1. Resource exhaustion → safe receipt/blocked. 
### LLD concurrency pseudocode: publish and release 
```text
publish(candidate_id, review_id, server_ctx):
  authorize(server_ctx, candidate_id, "publish")
  check immutable graph/index/source digests and independent review
  begin SQL transaction
  lock relevant tenant policy epoch and KB registry
  recheck actor, dependencies, review fingerprint, current epoch
  compare-and-swap expected version; insert published manifest
  insert required audit/outbox receipt, commit
  return published ref only after commit
release(draft, ctx):
  begin short SQL transaction locking policy epoch
  recheck all dependencies and current binding; if deny return safe refusal
  verify exact approved config, output schema, evidence and required human review
  persist delivery receipt and grant single bounded delivery; commit
  recheck at actual output boundary; revoke before emission -> deny
```
Output boundary and revoke serialize on implementation-defined gate with no protected bytes sent before authorization; lock duration and network backpressure bounded, otherwise abort. Earlier delivered bytes cannot be recalled. Crash tests at each durable stage and parallel operations are mandatory. Full per-component formal IDEF0/Class/Sequence/ER, exact schemas, source algorithm complexity, independent executable tests still OPEN; not claim 25/25. Design choices refer ADR-FTH-009–011 and baseline documents, no code changed.


## Том 07 — ICOM и декомпозиция функций CMP-01–22 (редакция 0.3)
Проектные листы IDEF0 на уровне компонентов: I = преобразуемый вход, C = управляющие ограничения, O = выход, M = механизм. Каждый подпроцесс последовательно использует только разрешённые выходы предыдущего, не получает права из данных. Это текстовые ICOM-листы, а не утверждённые графические модели. MVP-порты и их точная типизация: [реестр](contracts/alina-domain-ports.json), [канонические схемы](contracts/alina-core-draft.schema.json). FULL не входит в испытания MVP.

| CMP | I — вход | C — управление | O — выход | M — механизм | Декомпозиция функции / внутренние подпроцессы |
|---|---|---|---|---|---|
| 01 | запрос/доставка | TZ-M01/08, admission limit, identity | JobReceipt/ошибка | API middleware, durable job queue | проверить форму → авторизовать → сопоставить ключ доставки → записать job/receipt |
| 02 | principal, resource, action | tenant, deny, ACL, purpose, epoch | PolicyDecision/receipt | policy repository, evaluator, audit sink | проверка principal → пересечение scope всех оснований → проверка отзыва → фиксация решения |
| 03 | разрешённый handle, bytes | TZ-M01, размер ≤10 MiB, SHA256, лицензия | IntakeReceipt, SourceVersionRef | bounded stream, immutable object store, SQL | принять поток → вычислить digest → сравнить существующий объект → записать версию и delivery |
| 04 | версия источника | sandbox, timeout, bounded page range | ParseResult, ContentBlock, defects | локальный text parser/OCR, page enumerator | проверить тип → выбрать parser из allowlist → извлечь по страницам → reconcile coverage |
| 05 | блоки и профиль | источник неизменяем, exact locator, no auto-verified | ClaimCandidate[] | local model/rule extractor, substring checker | выделить утверждение → классифицировать → привязать evidence → проверить локатор или пометить дефект |
| 06 | GraphDelta, base revision | ACL intersection, stable keys, conflict retention | GraphRevision | deterministic normalizer, versioned graph store | разрешить grounds → нормализовать узлы → выделить тип связей → записать новую ревизию |
| 07 | блоки, graph revision, model | pinned weights, ACL lineage, count/digest | IndexManifest | bounded batch embedder, staging projection | отфильтровать до embedding → вычислить векторы → записать staging → сверить count/digest |
| 08 | вопрос, KBVersion, budget | published KB, binding, top_k/hops/context/time | RetrievalPlan | deterministic router, policy snapshot | проверить версию → классифицировать запрос → выбрать разрешённый режим → закрепить budget/epoch |
| 09 | RetrievalPlan | pre/post ACL, all path grounds, bounded k | EvidenceContext | FTS/vector/graph adapters, context packer | prefilter → search → validate path and grounds → stable ranking → final policy recheck |
| 10 | задача, config, memory | pinned manifest, tool allowlist, no egress, step limit | DraftReport | state machine, local inference, durable receipts | pin config → retrieve → invoke allowed tool → validate draft → persist receipt |
| 11 | requirement, KBVersion | author cannot grant tools, versioned policy | PromptTemplateVersion CANDIDATE | template registry, slot validator | разделить system/data → проверить slots/tools → digest → сохранить кандидат |
| 12 | requirement, KB, DEV split hash | DEV only, frozen criteria, no TEST labels | RAGProfileVersion CANDIDATE | evaluation harness, candidate registry | выбрать параметры → сравнить DEV режимы → закрепить candidate → передать независимому evaluator |
| 13 | candidate digest, sealed TEST handle | reviewer mandate, test isolation, critical defects | EvaluationReceipt | independent evaluation runner, rubric, reviewer registry | проверить независимость → запуск frozen TEST → подсчитать метрики → связать decision с digest |
| 14 | candidate, review, expected version | current policy, maker/checker, CAS, audit | KBVersion | SQL transaction, registry, outbox | reconcile projection → verify receipt → lock epoch/CAS → commit pointer + audit |
| 15 | KB/prompt/RAG/model, review | exact hashes, compatibility, current approvals | AgentDesignManifest | config registry, verifier | проверить tuple → проверить receipt → закрепить manifest → предоставить immutable version |
| 16 | binding, query | authenticated agent, scope/purpose/expiry, no raw storage | ScopedRetrievalResponse | service auth, CMP08/09, response filter | resolve identity → validate binding → retrieve → final filter/receipt |
| 17 | allowlisted event | redaction, fail-closed mandatory audit, dedup | AuditReceipt | durable append store, trace correlator | allowlist event → redact → dedup/append → return receipt |
| 18 | artifact, digest, build | pinned dependency/model, license, hash not identity | ProvenanceManifest | manifest generator, SBOM, signer/verifier | hash artifact → resolve dependency/license → build manifest → verify signature at release |
| 19 | role, competence evidence | mandate, licenses, reviewed methods | MethodPackage | taxonomy registry, human reviewer | classify role → select competence → link evidence → review package |
| 20 | hypotheses, mandates, evidence | conflicts of interest, independent opinions | research report + dissent | research ledger, human commission | check mandate → parallel independent evaluation → compare → record divergence |
| 21 | dataset, cutoff, model | event-time split, no future features | backtest validation | temporal splitter, scoring harness | freeze timestamp → fit prior data → predict held-out periods → quantify errors/uncertainty |
| 22 | approved manifest, scope | explicit export authorization, rights/license, no silent sharing | signed knowledge package | export boundary, redaction checker, signer | resolve dependencies → authorize all → redact/serialize → sign and audit |

### Автоматы состояний артефактов (не состояния HTTP)
Начальное состояние каждой операции — NEW; неизвестное/отсутствующее состояние считается недействительным. Успех требует обязательной квитанции там, где защищённый доступ или публикация. Состояния FAILED/BLOCKED являются терминальными для попытки; повтор имеет новый attempt ID и исходный idempotency key для побочных эффектов.

| CMP | Основные переходы и охрана | Недопустимый переход → отказ |
|---|---|---|
| 01 | NEW → ADMITTED (auth + key) → RUNNING → READY_DRAFT → RELEASED (receipt) | NEW → RELEASED; изменённый digest того же key → CONFLICT |
| 02 | NEW → EVALUATED → ALLOW/DENY/INDETERMINATE; только ALLOW grant | INDETERMINATE → ALLOW без новой проверки |
| 03 | NEW → STREAMED → HASH_VERIFIED → REGISTERED (object + delivery commit) | HASH_VERIFIED → REGISTERED при конфликте bytes |
| 04 | NEW → PAGE_PROCESSING → RECONCILED → COMPLETE либо REVIEW_REQUIRED | COMPLETE при непокрытой странице |
| 05 | NEW → EXTRACTED → CANDIDATE либо REVIEW_REQUIRED | CANDIDATE → VERIFIED без независимой проверки |
| 06 | NEW → STAGED → REVISION_WRITTEN (CAS) | смена active KB при staging |
| 07 | NEW → BATCHING → STAGED → READY (count/digest) | READY при несовпадении количества |
| 08 | NEW → AUTHORIZED → VERSION_PINNED → PLAN_READY | разрешение по непубликованной/отозванной KB |
| 09 | NEW → FILTERED → SEARCHED → VERIFIED → FOUND/NO_EVIDENCE/REVIEW_REQUIRED | FOUND при stale epoch/path |
| 10 | NEW → RUNNING → READY_DRAFT/REVIEW_REQUIRED/FAILED/CANCELLED | READY_DRAFT после отмены/timeout |
| 11 | NEW → COMPOSED → CHECKED → CANDIDATE | автоматическое APPROVED |
| 12 | NEW → DEV_EVALUATED → CANDIDATE → SUBMITTED | чтение TEST, автоматическое APPROVED |
| 13 | NEW → INDEPENDENCE_CHECKED → TEST_EVALUATED → APPROVED/REJECTED/REVIEW_REQUIRED | APPROVED при critical_defects >0 |
| 14 | CANDIDATE → REVIEWED → PUBLISHED → REVOKED/DEPRECATED | REVOKED → PUBLISHED без новой версии и проверки |
| 15 | CANDIDATE → COMPATIBLE → APPROVED → REVOKED | замена поля approved manifest |
| 16 | NEW → BINDING_VALID → RETRIEVED → FILTERED → DELIVERED | доставка после отзыва |
| 17 | NEW → REDACTED → DURABLY_RECORDED | receipt до durable write |
| 18 | NEW → HASHED → ATTESTED → VERIFIED | VERIFIED только на основании SHA256 |
| 19 FULL | NEW → DRAFT → REVIEW_REQUIRED → REVIEWED/REJECTED | публикация метода без мандата |
| 20 FULL | NEW → INDEPENDENT_OPINIONS → CONSOLIDATED | удаление несогласного мнения из ledger |
| 21 FULL | NEW → SPLIT_FROZEN → BACKTESTED → REVIEWED | feature после cutoff |
| 22 FULL | NEW → AUTHORIZED → PACKAGED → SIGNED → EXPORTED | экспорт без явного разрешения |

Состояния внутри процесса пока проектные; схемы фиксируют наблюдаемые результирующие статусы. Переходы с авторизацией и durability требуют интеграционных испытаний, а не только проверки структуры JSON. 


### Бизнес-трассировка CMP (BRD → функциональный блок)
Источник: [BRD v0.2, B01–B08 и BR-21-01…22](https://github.com/VictorKVS/alina-knowledge-worker/blob/docs/alina-architecture-album-v0.1/docs/architecture/album/BRD_ALINA_v0.1.md). Это many-to-many связка бизнес-потребностей и функций, не утверждение полного покрытия всех FR/VC родительской группы. MVP-трасса SYS/TZ и типы — в [реестре портов](contracts/alina-domain-ports.json). Все BR ID проверены по исходной таблице. Для FULL связь кандидатная.
| CMP | Бизнес-операция | BR-группа | Конкретный результат |
|---|---|---|---|
| CMP-01 | B01/B02/B06 | BR-21-01, BR-21-03, BR-21-17, BR-21-22 | Приём запроса, мандат и контролируемая доставка. |
| CMP-02 | B01/B04/B08 | BR-21-01, BR-21-03, BR-21-17, BR-21-22 | Проверка области, полномочий и отзыва. |
| CMP-03 | B02 | BR-21-01, BR-21-02, BR-21-21 | Паспорт, редакция и отдельное событие поступления. |
| CMP-04 | B02 | BR-21-04, BR-21-06 | Текст/скан и структурированный локатор; полный мультимодальный анализ вне среза. |
| CMP-05 | B03 | BR-21-07, BR-21-08, BR-21-21 | Evidence-атомы и разделение наблюдения/интерпретации. |
| CMP-06 | B03 | BR-21-07, BR-21-08, BR-21-21 | Сохраняемые связи и конфликты. |
| CMP-07 | B03/B05 | BR-21-07, BR-21-19, BR-21-21 | Производная разрешённая проекция для RAG. |
| CMP-08 | B05/B06 | BR-21-03, BR-21-07, BR-21-19 | Выбор ограниченной стратегии и средств. |
| CMP-09 | B06/B08 | BR-21-07, BR-21-17, BR-21-21 | Доказательства, запрет доступа и отзыв. |
| CMP-10 | B05/B06 | BR-21-03, BR-21-07, BR-21-14, BR-21-19 | Ограниченный рабочий процесс анализа, черновик и проверка гипотезы. |
| CMP-11 | B05 | BR-21-19 | Проект prompt под профиль. |
| CMP-12 | B05 | BR-21-14, BR-21-19, BR-21-20 | Выбор retrieval на DEV, независимый эксперимент. |
| CMP-13 | B04/B07 | BR-21-16, BR-21-20, BR-21-22 | Независимая приёмка и отказ при дефектах. |
| CMP-14 | B04/B08 | BR-21-15, BR-21-16, BR-21-17, BR-21-21 | Публикация и отзыв производных знаний. |
| CMP-15 | B05/B07 | BR-21-18, BR-21-19, BR-21-20 | Версионная конфигурация профессионального агента. |
| CMP-16 | B06/B08 | BR-21-17, BR-21-19, BR-21-22 | Контролируемый доступ агента к scoped KB. |
| CMP-17 | B01/B07/B08 | BR-21-01, BR-21-17, BR-21-20, BR-21-21 | Квитанции операций и обнаружение дефектов. |
| CMP-18 | B04/B07 | BR-21-16, BR-21-20, BR-21-21 | Происхождение артефакта и связь с независимой приёмкой. |
| CMP-19 | FULL | BR-21-13, BR-21-18 | Профили, методы, компетенции. |
| CMP-20 | FULL | BR-21-09, BR-21-10, BR-21-11, BR-21-12, BR-21-16 | Раздельные экспертные мнения и контекст. |
| CMP-21 | FULL | BR-21-14, BR-21-20 | Измерение перспективных гипотез без временной утечки. |
| CMP-22 | FULL | BR-21-15, BR-21-17, BR-21-19, BR-21-22 | Контролируемая выдача переносимого пакета. |
Не включаются без отдельной реализации: перевод BR-21-05 и полный визуальный анализ BR-21-06; многоперспективная экспертиза, полный профиль, прогноз и экспорт. В рамках MVP сохранены минимальные зависимости. Не изменены исторические 389 VC и 22 BR-группы.


## Том 07 — детализация редакции 0.4
[детальные модели 22 CMP](ALINA_COMPONENT_DETAILED_MODELS_v0.4.md) — нормативный для проектной редакции дочерний инженерный артефакт, не новый план. Индивидуальные DFD/Class/Sequence для CMP-01–22, логическая ERD, формулы, источники и ADR; [машинный реестр моделей](contracts/alina-component-models.json) связан с исходными портами и отдельным FULL каталогом. FULL-T19–22 имеют конкретные positive/negative oracles (gap, independence, temporal availability, allowed export members). [Референсные функции](../../tools/architecture/validate_full_oracles.py) и [контрактные проверки](../../tests/architecture/test_full_design_models.py), [CI 48155111128](https://github.com/VictorKVS/alina-knowledge-worker/actions/runs/48155111128) 71 passed. 23 проектные позиции на CMP представлены, 24 (код целевого компонента) и 25 (квалификация) не приняты. Не использовать диаграммы как свидетельство существующих классов/сервисов.


# FILE: ALINA_C4_L1_L2_FULL_MVP_v0.1.md

SHA256: FD11E95E15B06CAE5AB0A6FEE5EE981BDB659E19D0299C1176567B99DBDB2EA3

# ALINA-C4-BASELINE-001 — System Context L1 и Container L2 для FULL и MVP

**Версия:** 0.1 · **Дата:** 2026-12-06 · **Статус:** DRAFT / STATIC STRUCTURAL CHECK PASSED / NOT_QUALIFIED · **Источник диаграмм:** [c4/alina.dsl](c4/alina.dsl) · **Предмет:** полный продукт ALINA и вертикальный MVP GraphRAG для OTUS.

## 0. Научное основание прямо по месту решения

Системный контекст — внешние лица и системы, без раскрытия внутренних программных компонентов. В книге Simon Brown, *The C4 Model: Visualizing Software Architecture* (O'Reilly, 2026), Chapter 2, открытый фрагмент, C4 назван подходом с иерархическими абстракциями [^BROWN]. Дополнительно Gough, Bryant, Auburn показывают последовательность рисунков 1-1 Context → 1-2 Container → 1-3 Component в пользовательском раннем PDF *Mastering API Architecture*, Chapter 1, PDF страницы 15–20 [^GOUGH].

**Локальная проверенная короткая цитата** из указанного PDF при определении контейнера: “something that needs to be running” [^GOUGH]. Отсюда проектное следствие: C4-контейнер — **исполняемое приложение или хранилище**, не обязательно Docker-контейнер; CAP-A1–A8 — функции, они не обязаны совпадать с физической единицей. Подробный разбор источников и 10 проверок: [ALINA_C4_LITERATURE_AND_QUALITY_v0.1.md](ALINA_C4_LITERATURE_AND_QUALITY_v0.1.md).

Выбор **одного Structurizr DSL workspace** обоснован поддержкой отдельных views одного model и синтаксисом `systemContext`/`container` [^DSL]. Это предложение ADR-001, пока не окончательный выбор технологии или средство независимой квалификации.

## 1. C4 L1 — внешний контекст

**Система:** ALINA-Аналитик — автономная локальная система извлечения и анализа корпоративных знаний с доказательствами. **Люди:** аналитик, руководитель, эксперт/проверяющий, администратор/ИБ.

| Внешняя система | FULL | MVP | Обмен / граница безопасности |
|---|---|---|---|
| Репозиторий разрешённых документов | Да | Локальный импорт | Только одобренные документы, checksum, import policy, provenance |
| Корпоративная ERP/CRM/СЭД | Да | Нет, FUTURE | Authorised integration only; secrets and classification rules |
| Корпоративный IdP | Да | Локальный IAM-adapter вместо внешней интеграции | Identity and role attribution, fail-closed when unavailable |
| Внешние профессиональные агенты | Да, planned | Нет | Только подписанные/проверенные пакеты, отдельные права |

**Поток запроса MVP:** аналитик задаёт вопрос по разрешённым материалам → ALINA извлекает данные и делает evidence-backed анализ → эксперт проверяет вывод → руководитель получает разрешённую справку.

**Нельзя утверждать:** что ERP/CRM/IdP интегрированы с MVP или что внешние агенты работают в текущем продукте. Эти элементы присутствуют для описания TO-BE.

## 2. C4 L2 — контейнерная структура

| ID в DSL | Контейнер | Плоскость | Input → Output | Функциональные обязанности IDEF0 / CAP | MVP |
|---|---|---|---|---|---|
| web | Web UI | Control | User action → authorized request / review state | A3/A4; CAP-A5/A6 | PROPOSED |
| api | API Gateway | Control | HTTPS input → identity-scoped job / response | A1/A3/A4; CAP-A1/A5/A6 | PROPOSED |
| iam | Identity & Policy | Control/Security | UserContext, data labels → PolicyDecision | all nodes; CAP-A8 | PROPOSED |
| ingest | Ingestion / Doc Processing | Data | Accepted document → StructuredDocument / ContentBlock | A1; CAP-A1/A2 | PROPOSED |
| evidence | Evidence and Graph Builder | Data | ContentBlocks → Claim, EvidenceLink, GraphDelta | A2; CAP-A3 | PROPOSED |
| retrieval | GraphRAG & Retrieval | Data | Query + ACL → EvidenceContext with graph traversal | A3; CAP-A4 | PROPOSED |
| orchestrator | Stateful Agent Orchestrator | Control | Question + EvidenceContext → DraftAnswer, AgentRun | A3; CAP-A5 | PROPOSED |
| quality | Review & Evaluation | Control/Security | DraftAnswer → Verify / Reject / ReleaseReceipt | A4; CAP-A6/A8 | PROPOSED |
| serving | Local LLM Serving | Data | Inference request → local generation/extraction | A2/A3; CAP-A3/A5 | PROPOSED |
| metadata | Metadata/Workflow Store | Data/Store | editions, ACL refs, sessions → versioned metadata | A1–A4; CAP-A1/A3/A5/A8 | PROPOSED |
| blobs | Source Object Store | Data/Store | SourceArtifact → immutable/raw/artifacts | A1; CAP-A1/A2 | PROPOSED |
| vectors | Vector Store | Data/Store | chunks/embeddings → query results | A2/A3; CAP-A4 | PROPOSED |
| graph | Knowledge Graph Store | Data/Store | entities/relationships → graph traversal results | A2/A3; CAP-A3/A4 | PROPOSED |
| telemetry | Observability / Audit | Control | OTLP/reduced logs → metrics, trace IDs, audit | A1–A4; CAP-A8 | PROPOSED |
| profiles | Method/Profile Registry | Control | Method mandate → versioned domain profile | A3; CAP-A7 | FUTURE |
| commissions | Expert Commission | Control | Evidence/mandate → independent decision | A4; CAP-A7/A6 | FUTURE |
| experiments | Research/Backtesting | Data | Dataset/hypothesis → experiment evidence | A2/A3; CAP-A7 | FUTURE |
| packages | Knowledge Package Publisher | Control | Verified knowledge → approved agent package | A4; CAP-A7 | FUTURE |

**Техническая поправка:** `serving`, `metadata`, `graph`, `vectors`, `blobs` — реальные логические границы хранения/исполнения; выбранные технологии в исходном DSL указаны как candidates. В MVP ряд приложений может быть модульно объединён в один процесс по ADR, сохраняя интерфейсные контракты. Никакой строки `PROPOSED` не следует понимать как `RUNNING`.

## 3. Границы безопасности по обменам

| ID | Source → Destination | Риски / нарушение | Контрмеры (проект) | Test |
|---|---|---|---|---|
| C4-F01 | Analyst → Web → API | bypass auth, untrusted prompt | Auth/session, role/tenant, input guardrails | C4-T01/T05, SEC-01 |
| C4-F02 | API → IAM → Ingest | unauthorized read, document poisoning | admission, data classification, document hash | SEC-ACL-A1 |
| C4-F03 | Ingest → Evidence → Graph/Vectors | data laundering/false provenance | source locators, edition and access labels, schema validation | DATA-01 |
| C4-F04 | Orchestrator → GraphRAG → Graph/Vector | neighbor/citation/cache leak | authorize before query and per-derived-result; denial test | SEC-ACL-01 |
| C4-F05 | Orchestrator → Local LLM | injection, external egress | policy-enforced local inference and bounded tools | AI-SEC-01 |
| C4-F06 | Review → API → User | unsupported claim or excessive disclosure | citation check + policy check + human review | QUAL-01 |
| C4-F07 | Services → Observability | PII/secrets in logs | minimisation, restricted telemetry and retention | SEC-AUDIT-01 |

**Decision gap:** точный способ сохранения ACL через производные графовые узлы и summaries должен быть принят в ADR-009. C4 показывет границу, но не заменяет доказательную реализацию.

## 4. Сопоставление C4 с четырьмя IDEF0-функциями

| IDEF0 A0 node | Главная обязанность | Контейнеры |
|---|---|---|
| A1 Приём/восстановление | SourcePassport, OCR, ContentBlocks | api, iam, ingest, blobs, metadata, serving (optional) |
| A2 Доказательные знания | Entity, Claim, EvidenceLink, GraphDelta | evidence, graph, vectors, metadata, serving |
| A3 Контекстный анализ | authorized EvidenceContext, DraftAnswer | api, iam, retrieval, orchestrator, graph, vectors, serving, profiles(FULL) |
| A4 Проверка/выдача | ReviewedReport and receipts | quality, iam, api, web, metadata, commissions(FULL), packages(FULL) |

**Invariant:** каждый тип результата IDEF0 E12/E23/E34/O1/O2 имеет ровно определённого ответственного производителя по контракту, даже если данные проходят через несколько контейнеров; последующая спецификация OpenAPI/JSON Schema обязательна.

## 5. Представления в едином исходнике

| Key | C4-уровень | Описание | Статус |
|---|---|---|---|
| `ALINA-C4-L1-FULL` | System Context | FULL actors/external systems | MODEL_CREATED / NOT_RENDERED |
| `ALINA-C4-L1-MVP` | System Context | MVP actors/local import | MODEL_CREATED / NOT_RENDERED |
| `ALINA-C4-L2-FULL` | Container | FULL 18 logical containers | MODEL_CREATED / NOT_RENDERED |
| `ALINA-C4-L2-MVP` | Container | MVP 14 proposed containers | MODEL_CREATED / NOT_RENDERED |

Важно: исходник DSL действительно записан в GitHub, но синтаксическая валидация официальным CLI/рендером **ещё не выполнена**. Достоверный статус `MODEL_CREATED / NOT_RENDERED / NOT_QUALIFIED`. Дальнейшие диаграммы L3, Dynamic, Deployment и RTM должны ссылаться на те же ID.

## 6. ПМИ к архитектуре: C4-T01…C4-T10

Обязательная серия [C4 архитектурных проверок](ALINA_C4_LITERATURE_AND_QUALITY_v0.1.md) дополнена проверкой отсутствия внешнего LLM API, верификацией инвариантов путей доступа, сравнением C4 L2 с реальным Compose и подтверждением link `CAP-Ax → Container → REQ/TEST`. Первичная статическая проверка может подтвердить только наличие ID и трассировки, но не правильность diagrams или безопасность runtime.

## 7. Критерий перехода к AR-04

- [x] Создан canonical Structurizr DSL с моделью и четырьмя views.
- [x] Описаны контейнеры, классификация Control/Data и границы FULL/MVP.
- [x] Сопоставлены основные IDEF0-функции и C4-контейнеры.
- [ ] Выполнен Structurizr DSL validate/render; схемы визуально проверены.
- [ ] Определён утверждённый физический срез Compose (вместо предлагаемого списка логических контейнеров).
- [ ] Выполнен полный RTM для каждого внешнего отношения/системы и API contract.
- [ ] Приняты ADR-001 (физическое разбиение) и ADR-009 (ACL derivation).
- [ ] Независимая архитектурная экспертиза и owner approval.

## Локальные сноски

[^BROWN]: Simon Brown. *The C4 Model: Visualizing Software Architecture*. O'Reilly, 2026, ISBN 9798341660113, Chapter 2 *The Basics*, доступный издательский фрагмент, https://www.oreilly.com/library/view/the-c4-model/9798341660113/ch02.html . Проверено содержание открытого фрагмента, не вся книга. См. также https://c4model.com/ .

[^GOUGH]: James Gough, Daniel Bryant, Matthew Auburn. *Mastering API Architecture*. O'Reilly, пользовательский PDF ранней редакции, Chapter 1, Figure 1-1–1-3, PDF страницы 15–20, издательская ссылка https://www.oreilly.com/library/view/mastering-api-architecture/9781492090625/ . Цитата взята из пользовательского PDF и относится к нему; пагинация других изданий может различаться.

[^DSL]: Structurizr. *DSL Tutorial*, §§1–4, https://docs.structurizr.com/dsl/tutorial; *Container view*, https://docs.structurizr.com/dsl/cookbook/container-view/ . Проверено 2026-12-06, используется для формы исходного workspace и представлений, не доказывает развертывание/валидность архитектуры.


## 8. Результат первой структурной проверки (2026-12-06)

- 18 уникальных container ID, 45 явно записанных отношений, 4 именованных C4 views — **структурно подтверждены** по исходному DSL.
- MVP L2 включает все 14 перечисленных в паспорте ключевых контейнеров, без Future контейнеров.
- Баланс открывающих и закрывающих фигурных скобок — 0; маршрут retrieval → iam (policy) явно присутствует.
- Проверка выполнена на извлечённом исходном DSL; **не является** разбором официального языка Structurizr, проверкой изображений или runtime-тестом.
- Добавлен воспроизводимый статический тест [tests/architecture/test_c4_static.py](../../tests/architecture/test_c4_static.py). Его выполнение в GitHub CI пока **NOT_RUN**. Следующий gate — официальный DSL CLI validate + export с сохранёнными evidence и версиями toolchain.


## 9. Исправление KB lifecycle и границ безопасности (06.12.2026)

**Обязательный смысловой результат ALINA — не только сгенерированный ответ, но и отдельная, контролируемая база знаний для собственных и профессиональных агентов.** Добавлен самостоятельный логический C4 контейнер `kb` — *Knowledge Base Registry and Publication* (проектная часть MVP): кандидат KB → независимый review → immutable KBVersion → разрешённый scoped retrieval → отзыв. Фабрика расширенных Knowledge Packages (`packages`) остаётся FULL/FUTURE. Это разграничивает **извлечение**, **проверку**, **публикацию** и **потребление**. Полная схема и threat boundaries: [ALINA-KB-SEC-001](ALINA_KNOWLEDGE_BASE_SECURITY_ARCHITECTURE_v0.1.md).

Обязательные связи C4 (продуктовые решения, не подтверждённый runtime): `evidence → kb` (candidate), `quality → kb` (approve/revoke), `kb → iam` (policy), `kb → metadata` (versions), `retrieval → kb` (scoped KBVersion), `packages → kb` (FULL package manifest). **GraphRAG не должен выдавать необработанные или неразрешённые KB фрагменты.** C4 показывает зоны ответственности, но не является доказательством ACL: запретные сценарии тестируются отдельно.

| Изменение | FULL | MVP OTUS | Проверка |
|---|---|---|---|
| Контейнер `kb` | Управление доменными наборами и версиями | Одна управляемая KB для security.regulation | KB-QUAL-01/02 |
| Scoped KB access | Per tenant/agent/edition/purpose | User A/B denied + scoped agent query | KB-SEC-02/04/05 |
| Review/publication | Стандартный approval/rollback/revocation | Ручное утверждение и отзыв | KB-SEC-03/06 |
| Knowledge packages | Пакет профиля/методов/знаний для агентов | FUTURE, не требование MVP | KB-SEC-07 (план) |

Количество контейнеров в первоначальном разделе «18» относится к предыдущему commit; после введения `kb` **19 логических контейнеров в FULL и 15 в предложенном MVP**. Исходный `alina.dsl` является источником истины о текущем составе. Не смешивать значения старого замера с новым.

## 10. ALINA проектирует Prompt и RAG под конкретного агента (06.12.2026)

Отдельно от извлечения и публикации знаний ALINA формирует **управляемые профили поведения агента**: `PromptTemplateVersion`, `RAGProfileVersion`, `AgentRequirement` и проверенный `AgentDesignManifest`. Эти артефакты связаны с `KnowledgeBaseVersion` и `AgentPolicy`, с отдельным правом review/publish. Создан логический C4 контейнер `agentdesign` — **Agent Prompt and RAG Design**. В FULL проектируем конфигурации множества агентов, в MVP одну целевую конфигурацию и проверяем альтернативы retrieval. Подробный паспорт: [ALINA-AGENT-DESIGN-001](ALINA_AGENT_PROMPT_RAG_DESIGN_v0.1.md).

Новые связи C4: `agentdesign→kb`, `agentdesign→iam`, `agentdesign→quality`, `agentdesign→metadata`, `quality→agentdesign`, `orchestrator→agentdesign`, `retrieval→agentdesign`, `packages→agentdesign`. Они проектные, а не свидетельство запущенных API. Теперь текущая модель содержит **20 логических контейнеров FULL, 16 в предлагаемом MVP** (исторические 18/14, 19/15 в прежних секциях являются замерами прошлых commits). Для фактической MVP реализации число физических процессов уточняется ADR.

Выбор retrieval следует проверять на сопоставимых тестах, а не по названию алгоритма: Lewis et al., *Retrieval-Augmented Generation*, NeurIPS 2020, [abstract](https://papers.nips.cc/paper/2020/hash/6b493230205f780e1bc26945df7481e5-Abstract.html); Edge et al., *From Local to Global: A Graph RAG Approach...*, arXiv:2404.16130, [abstract](https://arxiv.org/abs/2404.16130). Основание ограничено прочитанными аннотациями. Параметры качества, latency и действительные выводы — будущие эксперименты ALINA. 


# FILE: FATHER_ALINA_L3_SEQUENCE_DFD_ER_DEPLOYMENT_v0.1.md

SHA256: 3974F27B290C3428AFBF23F5EBFE347299D9D530221DFD18E5F99B07A1F1BC13

# FATHER-ALINA-ARCH-DIAGRAMS-001 — C4 L3, Security DFD, UML Sequence, ER, Deployment

**v0.1 · 2026-12-07 · DESIGN / NOT QUALIFIED.** Источник C4 элементов: [канонический workspace](c4/alina.dsl), который дополнен шестью C4 Component views. Ниже — отдельные логические/поведенческие схемы; они не заменяют C4, не являются рисунком физической сертифицированной сети и нуждаются в проверки нотации. Методика C4 component view: [Structurizr cookbook](https://docs.structurizr.com/dsl/cookbook/component-view/), официальная документация, раздел *Component view*, прочитан публичный текст, 07.12.2026. IDEF0 функции A1–A4 остаются функциональной иерархией, не C4 container names.

## 1. C4 Level 3 — указатель шести представлений

| View key в DSL | Компоненты | История / обоснование | Проверка |
|---|---|---|---|
| ALINA-C4-L3-IAM | Identity Context, PDP, Rights/Lineage, Revocation Guard, Audit Adapter | [CMP-02](FATHER_CMP02_IAM_POLICY_ARCHITECT_DECISION_v0.1.md) | policy deny and revoke |
| ALINA-C4-L3-EVIDENCE | Claim Extractor, Provenance Linker, Graph Normalizer, Index Outbox | CMP-05/06 | unsupported claim and source provenance |
| ALINA-C4-L3-RETRIEVAL | Query Gate, Planner, Executors, ACL Filter, Context Composer | [CMP-08/09](FATHER_CMP08_09_GRAPHRAG_ARCHITECT_DECISION_v0.1.md) | deny graph edge/cache |
| ALINA-C4-L3-KB | Candidate, Manifest Registry, Publication Gate, Agent Binding, Revocation | [CMP-14](FATHER_CMP14_KB_LIFECYCLE_ARCHITECT_DECISION_v0.1.md) | immutable version and deny-at-read |
| ALINA-C4-L3-AGENT-DESIGN | Requirement Compiler, Prompt Designer, RAG Designer, Benchmark, Config Registry | [CMP-11/12](FATHER_CMP11_12_PROMPT_RAG_DESIGNER_ARCHITECT_DECISION_v0.1.md) | frozen test, version and review |
| ALINA-C4-L3-QUALITY | Citation Checker, Independent Eval, Human Review, Release Receipt | CMP-13 | no unsupported claim release |

**Статус C4 DSL:** на GitHub есть 28 L3 components, шесть именованных views и модель отношений. Официальный Structurizr CLI validate/export и визуальный review ещё не выполнялись. Наличие элемента в DSL означает только проектную структуру.

## 2. Security DFD — разделение границ доверия

~~~mermaid
flowchart LR
 subgraph TZ0["TZ0: Недоверенная внешняя зона"]
  USR["User / agent principal"]
  DOC["PDF, scan, source"]
 end
 subgraph TZ1["TZ1: Доверенная граница API/IAM"]
  API["API Gateway / PEP"]
  PDP["Identity / PDP + revocation"]
 end
 subgraph TZ2["TZ2: Извлечение и неутвержденное знание"]
  ING["Sandboxed Parser"]
  EV["Evidence Builder"]
  CND["KB Candidates / Graph Index"]
 end
 subgraph TZ3["TZ3: Независимое утверждение"]
  REVIEW["Citation+Independent Test+HITL"]
  KB["Approved KBVersion + AgentBinding"]
 end
 subgraph TZ4["TZ4: Изолированный запрос агента"]
  RAG["Policy-gated GraphRAG"]
  AG["Agent / Local LLM"]
 end
 subgraph TZ5["TZ5: Администрирование и защита"]
  AUD["Redacted audit + policy store"]
 end
 USR --> API
 DOC --> API
 API --> PDP
 PDP -->|admission only if allowed| ING
 ING --> EV
 EV --> CND
 CND --> REVIEW
 REVIEW -->|release decision and evidence| KB
 API -->|authenticated scoped request| RAG
 RAG --> PDP
 RAG --> KB
 RAG --> AG
 PDP --> AUD
 REVIEW --> AUD
~~~

**Trust invariants:**
- TZ0 source text cannot become system/developer role or a tool policy.
- TZ2 holds unreviewed candidate knowledge; no public agent direct access.
- TZ3 publication requires independent evaluation and authorised reviewer decision.
- TZ4 cannot directly read GraphDB/Qdrant; every derived source/node/edge and citation is permission-filtered.
- Revocation epoch checked at read *before* stale index/cache use. Audit does not carry raw PII, prompt secrets or full restricted documents.

**Справка по риску:** OWASP [LLM01 Prompt Injection](https://genai.owasp.org/llm2026/llm012026-prompt-injection/) (группа угроз), не подтверждение выполнения контроля ALINA. Полные меры ГИС/КИИ/ПДн — через [матрицу применимости](ALINA_RU_GIS_KII_PDN_GOST_REQUIREMENTS_v0.1.md).

## 3. Sequence S-KB-01 — документ → утверждённая KBVersion

~~~mermaid
sequenceDiagram
 actor Owner
 participant API
 participant IAM
 participant Ingest
 participant EV as Evidence
 participant KB
 participant QA as Independent Review
 participant Store as Version Store
 Owner->>API: register source with labels and permissions
 API->>IAM: admit principal/source
 alt admission denied
   IAM-->>API: DENY
   API-->>Owner: 403
 else admitted
   API->>Ingest: ingest(SourceVersion)
   Ingest->>EV: ContentBlocks + provenance
   EV->>KB: create KBCandidate(graph/index/source digests)
   KB->>QA: require citation + test + human decision
   alt missing TEST / unsupported source / denied
     QA-->>KB: REJECTED or REVIEW_REQUIRED
     KB-->>API: NOT_PUBLISHED
   else independently approved
     QA-->>KB: ReviewDecision + EvidenceReceipt
     KB->>IAM: authorize publication
     IAM-->>KB: ALLOW
     KB->>Store: commit immutable manifest atomically
     Store-->>KB: KBVersion + sha
     KB-->>API: Published KBVersion receipt
   end
   API-->>Owner: status and redacted receipt
 end
~~~

**Error gate:** if Policy unavailable / index revision mismatch / reviewer absent → no publication. Atomicity between metadata and vector/graph snapshots needs a selected consistency mechanism (ADR; currently OPEN).

## 4. Sequence S-AG-02 — агент → разрешённые знания

~~~mermaid
sequenceDiagram
 actor Agent
 participant API
 participant IAM
 participant KB
 participant RAG
 participant GRAPH as Graph/Vector
 participant LLM as Local LLM
 Agent->>API: query(agent_id, KBVersion, purpose)
 API->>IAM: authenticate and authorize
 alt DENY/unknown
   IAM-->>API: DENY
   API-->>Agent: 403
 else allowed
   API->>KB: resolve approved KBVersion+binding
   KB->>IAM: check policy and revocation epoch
   IAM-->>KB: effective scope
   KB-->>API: scoped manifest
   API->>RAG: bound QueryContext
   RAG->>IAM: authorize source/node/edge
   IAM-->>RAG: ALLOW / restricted scope
   RAG->>GRAPH: constrained retrieval
   GRAPH-->>RAG: candidates
   RAG->>IAM: post-check derived result and citation scope
   alt no evidence or forbidden
     RAG-->>API: NO_EVIDENCE / DENIED
     API-->>Agent: abstain or 403
   else supported
     RAG->>LLM: allowed context + fixed policies
     LLM-->>RAG: draft
     RAG-->>API: output + evidence links
     API-->>Agent: filtered answer + receipt
   end
 end
~~~

**Разграничение ролей:** в данном сценарии API возвращает лишь предварительно policy-filtered результат. Для юридически значимого или требующего экспертного решения отчёта обязательно выполнить независимый Review Gate перед выпуском, как в S-KB-01.

## 5. Sequence S-KB-03 — отзыв источника/KB, запрет до переиндексации

~~~mermaid
sequenceDiagram
 actor Admin
 participant IAM
 participant Registry as KB Registry
 participant Cache
 participant Index as Graph/Vector
 participant Query as Retrieval
 Admin->>IAM: revoke source/KB with reason
 IAM->>Registry: increment revocation epoch atomically
 Registry-->>IAM: receipt(epoch+1)
 IAM-->>Admin: revoked + audit receipt
 par async invalidation
   Registry->>Cache: invalidate old version
 and async index rebuild
   Registry->>Index: reindex affected derived objects
 end
 Query->>IAM: authorize old KBVersion (epoch mismatch)
 IAM-->>Query: DENY
 Note over Query,Index: No stale cache or index read may bypass DENY
~~~

Требует реальной проверки атомарности policy state и отказов сети; визуальный рисунок не доказывает работоспособность.

## 6. ER/Graph — минимальная предметная схема данных

~~~mermaid
erDiagram
 SOURCE_VERSION ||--o{ FRAGMENT : contains
 FRAGMENT ||--o{ EVIDENCE_LINK : anchors
 CLAIM ||--o{ EVIDENCE_LINK : supported_by
 CLAIM ||--o{ GRAPH_RELATION : participates
 KNOWLEDGE_BASE ||--o{ KB_VERSION : versions
 KB_VERSION ||--o{ KB_SOURCE_MEMBER : includes
 SOURCE_VERSION ||--o{ KB_SOURCE_MEMBER : referenced_by
 KB_VERSION ||--o{ AGENT_BINDING : accessible_by
 AGENT_BINDING }o--|| AGENT_DESIGN_MANIFEST : selected_in
 PROMPT_VERSION ||--o{ AGENT_DESIGN_MANIFEST : binds
 RAG_PROFILE_VERSION ||--o{ AGENT_DESIGN_MANIFEST : binds
 KB_VERSION ||--o{ REVOCATION_RECORD : can_be_revoked
 KB_VERSION ||--o{ REVIEW_DECISION : reviewed_as
~~~

Отдельный [JSON Schema contract](contracts/alina-core-draft.schema.json) фиксирует только обменные структуры. Физическая ER, нормализация, composite PK, transactional release, rights lineage и графовая онтология остаются предметом AR-05/ADR, не выведены этим рисунком автоматически.

## 7. Deployment — альтернативы DEP-0, DEP-1, DEP-2/3

~~~mermaid
flowchart TB
 subgraph DEP0["DEP-0 / единый локальный host — учебный MVP"]
  APP0["Modular Python API + IAM + KB + Agent"]
  OCR0["OCR/background worker"]
  GPU0["Local LLM GPU"]
  STORE0["SQL / Graph / Vector / source volumes"]
  APP0 --> OCR0
  APP0 --> GPU0
  APP0 --> STORE0
 end
 subgraph DEP1["DEP-1 / on-prem пилот"]
  IN1["Gateway + IAM"]
  WORK1["Ingestion + GraphRAG + Approval workers"]
  GP1["Isolated GPU Serving"]
  DB1["Versioned data stores + backup"]
  IN1 --> WORK1
  WORK1 --> GP1
  WORK1 --> DB1
 end
 subgraph DEP2["DEP-2/3 / корпоративное масштабирование"]
  LB2["Ingress / quotas"]
  API2["API + policy replicas"]
  WK2["Task queues / OCR / Index / Agent workers"]
  GPU2["GPU pool / scheduler"]
  HA2["HA metadata, graph, vector, object stores"]
  AUD2["Isolated audit / backup / DR"]
  LB2 --> API2
  API2 --> WK2
  WK2 --> GPU2
  WK2 --> HA2
  API2 --> AUD2
 end
~~~

**Нельзя:** считать эту диаграмму реализацией Kubernetes или аттестованной ГИС/КИИ. Инстансы, сети, порты, firewall/СКЗИ, RPO/RTO и реальное количество реплик требуют расчётных и испытательных исходных данных. Профиль regulated DEP-4 добавляется отдельным overlay после точного установления статуса конкретной системы.

## 8. История архитектурного решения и критерии приёмки

**2026-12-06:** C4 L1/L2 и IDEF0 разделены на functional/system views. **2026-12-07:** обнаружена необходимость отдельного KB Producer, Prompt/RAG Designer и всех trust gates; сформированы 28 компонентов на шести C4 L3 views. Теперь добавлены поведенческие схемы S-KB-01, S-AG-02, S-KB-03 и ER/DFD/DEP candidate. Это проектная история по Git/запросам, а не реконструкция коммерческого производства.

**Gate:** независимое моделирование C4 CLI, визуальный review, согласование потоков с SRS/BRD/RTM, реальные API schemas + tests, security+perf benchmark и выпущенный ADR. До этого статус DRAFT / NOT_APPROVED.


## HLD v0.2 — вертикальный срез по единому ТЗ (08.12.2026)
[ТЗ](../04_TECHNICAL_SPECIFICATION.md) TZ-M01–M16. Не изменяются имена C4 контейнеров и CMP. Логические границы сохраняются в модульном монолите; отдельные worker parser и LLM serving для ограничения ресурсов/доверия. SQL + object store authoritative, graph/vector projections закрыты от клиентов. Не публиковать внешние порты БД. Схема — проектное функциональное размещение, не формальный C4/DFD; базовый DSL остаётся неизменным.
```mermaid
flowchart TD
 U[Аналитик или агент] -->|HTTPS scoped request| G[API CMP01]
 G --> P[PDP CMP02]
 G --> W[Workflow CMP10]
 W --> I[Ingest CMP03-04]
 I --> E[Evidence CMP05-07]
 E --> K[KB CMP14]
 K --> Q[Review CMP13]
 Q -->|receipt| K
 W --> R[Retrieval CMP08-09]
 R --> K
 R --> L[Local LLM]
 L --> Q
 Q -->|checked draft| G
 K --> D[(SQL manifest)]
 E --> X[(Closed graph/vector)]
 R --> X
 P -.-> K
 P -.-> R
 P -.-> G
 classDef trust fill:#dbeafe,stroke:#2563eb,color:#172554
 classDef data fill:#ede9fe,stroke:#7c3aed,color:#2e1065
 classDef gate fill:#fef3c7,stroke:#b45309,color:#451a03
 class U,G,P trust
 class I,E,K,D,X,R,L,W data
 class Q gate
```
PDP applies to all resource reads/writes; dotted links show representative checkpoints only. CMP11/12/15/16 produce and bind approved agent tuple; CMP17/18 audit/provenance cross-cutting.
| Flow | Producer → consumer | Contract | Security / fault |
|---|---|---|---|
| H01 | CMP01→02/03 | trusted principal + upload admission | unknown scope: no read |
| H02 | CMP03→04 | SourceVersionRef + bounded file handle | sandbox, no internet, immutable bytes |
| H03 | CMP04→05→06/07 | ContentBlock→Claim/EvidenceLink→Graph/Index revision | derived ACL, candidate only |
| H04 | CMP06/07→14→13 | KBCandidate + pinned digests → ReviewDecision | no independent evidence: reject |
| H05 | CMP14→15/16 | KBVersion + AgentBinding | publish CAS and current epoch |
| H06 | CMP08→09→10 | RetrievalPlan → scoped evidence and bounded context | no forbidden paths / cache / fallback |
| H07 | CMP11/12→13→15 | prompt/RAG profiles + config fingerprint | sealed TEST, no self-approval |
| H08 | CMP10→13→01 | Draft + evidence + reviewer decision | final policy and receipt check; no raw streaming |
| H09 | CMP02/14→17/18 | revocation/manifest/audit event | transactional receipt, deny stale |
Physical design: single host, restricted API endpoint, internal network, workers non-root, read-only base FS with bounded scratch, serving network isolated without external egress, local durable volumes, encrypted backup when operationally applicable. Deployment specifics and security hardening require tomes 09/10/14; no production readiness claim. ADR-FTH-009/010/011 proposed. During restore keep API blocked until source hashes, active manifests, policy epoch and projection revisions reconcile. Existing official CLI validation and architectural CI refer to earlier snapshots; new diagram/render and actual runtime NOT_RUN.


## Детализация всех компонентов v0.4
[детальные модели 22 CMP](ALINA_COMPONENT_DETAILED_MODELS_v0.4.md): 22 DFD, 22 class views, 22 sequence views, 7 ER views. Границы доступа, data-flow и durable receipt в каждой карточке; логические store names не означают физические сервисы. C4 DSL не изменён; [CI 48155111128](https://github.com/VictorKVS/alina-knowledge-worker/actions/runs/48155111128) официально проверил DSL и экспортировал 10 C4 views. Новые Mermaid views проверены структурно по наличию и трассе, их визуальный рендер не подтверждён. Полный runtime deployment/нагрузка/изоляция NOT_RUN.


# DEMO IMPLEMENTATION

alina.py
demo_graphrag.py
demo_knowledge.py
demo_quality.py
demo_storage.py
demo_web.py
extract.py
formats.py
ocr.py
pdf_batch.py
preview_notification.py
process_engine.py
source_filter.py
study.py
test_alina.py
test_formats.py
test_process_engine.py
test_visual_review.py
visual_review.py
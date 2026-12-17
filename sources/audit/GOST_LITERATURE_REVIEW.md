
# FILE: ALINA_RU_GIS_KII_PDN_GOST_REQUIREMENTS_v0.1.md

SHA256: D549DB417D4B180F90FC1ECE3D3FD90F7D63DE51C3FF77441998DCAEACC81CAC

# ALINA-REG-BASELINE-001 — Нормативное проектирование ГИС, КИИ и ПДн + ГОСТ к ПО

**Дата оценки:** 2026-12-07. **Статус:** VERIFIED_METADATA_AND_SCOPE + CLAUSE_EXTRACTION_REQUIRED + APPLICABILITY_PENDING. Источники найдены и названы; наличие нормативного акта в реестре не делает весь его текст обработанным и не означает юридического соответствия ALINA. Важно различать действующую редакцию, будущую редакцию и проекты изменений.

## 1. Сначала определяем применимость по статусу системы

| Профиль | Входные факты для решения | Правило | Проектное следствие |
|---|---|---|---|
| P-GIS | акт создания/эксплуатации, оператор, собственник, вид ГИС/ИС госоргана, уровень/класс, данные | Применять требования к реально подпадающим системам, а не по одному названию заказчика | GIS applicability card, controls и отдельный deployment/attestation plan |
| P-KII | субъект КИИ, перечень объектов, сфера деятельности, акт категорирования, значимость (или отсутствие статуса) | Не объявлять платформу ЗОКИИ 1-й категории без установленных фактов | KII profile, boundaries/segmentation, incident and security obligations |
| P-PDN | состав данных, цели, категории субъектов, оператор/обработчик, модели угроз, уровень защищённости ИСПДн | Установить фактическую обработку ПДн и применимый режим | privacy data flow, access/legal basis, consent/retention/destruction controls |
| P-MIXED | пересечение GIS + KII + PDN | Объединять требования по источникам/областям действия, отмечать перекрытия и противоречия | Unified controls matrix with each originating normative clause |
| P-OTUS | учебный локальный MVP | учебная модель не имеет аттестата ГИС/ЗОКИИ/ИСПДн | тестировать архитектурные меры, не заявлять нормативную аттестацию |

## 2. Реестр — нормативная первичная проверка и текущие риски

| ID | Документ, редакция и источник | Область применения / архитектурный результат | Проверка и оговорка |
|---|---|---|---|
| LAW-149 | 149-ФЗ, ст. 14/16, [правовой портал/официальная база — проверить актуальный текст](https://www.consultant.ru/document/cons_doc_LAW_61798/) | ГИС и защита информации, цели/обмен и доступ | REGISTERED; pinpoint text pending |
| GIS-117 | ФСТЭК № 117 от 11.04.2025, вступил в силу **01.03.2026**, редакция с изменениями № 137 от 08.05.2026, [документ](https://base.garant.ru/483426442/), [изменения](https://base.garant.ru/414739103/) | Требования защиты информации в ГИС и иных предусмотренных системах, безопасная интеграция, защита жизненного цикла | VERIFIED ACT/CHANGE; №137 частично **01.09.2026**, отдельный пункт **01.03.2027** — не смешивать; точная действующая редакция на дату review обязана сверяться по пунктам |
| GIS-17 | ФСТЭК № 17 от 11.02.2013 | Историческая база; с 01.03.2026 заменена приказом №117 для рассматриваемой области | SUPERSEDED_FOR_NEW_BASELINE; сохранён для history/legacy audit, не считать параллельным общим обязательным документом |
| PDN-152 | 152-ФЗ, особенно ст. 6, 18.1, 19, 21; [Минтруд](https://mintrud.gov.ru/docs/laws/130), [ст.19 редакция 2026](https://www.consultant.ru/document/cons_doc_LAW_61801/ca9e5658710519f09ab2fdb8196fcb3eb024a051/) | Основание обработки, организационные меры, защита, прекращение обработки, обезличивание/удаление | LAW VERIFIED; exact latest clauses pending |
| PDN-1119 | ПП РФ № 1119 от 01.11.2012, [текст](https://base.garant.ru/70252506/) | Требования безопасности ПДн в ИСПДн и выбор уровня защищённости | VERIFIED DOCUMENT; applicability by factual processing |
| PDN-21 | ФСТЭК № 21 от 18.02.2013, [текст](https://base.garant.ru/70380924/) | Некриптографические организационные и технические меры ИСПДн | VERIFIED; проект замены в 2026 отдельно как DRAFT_NOT_EFFECTIVE until official entry |
| PDN-378 | Приказ ФСБ № 378 от 10.07.2014 | Требования при использовании СКЗИ для защиты ПДн (если применяется) | REGISTERED / OFFICIAL_TEXT_AND_APPLICABILITY_REQUIRED |
| KII-187 | 187-ФЗ от 26.07.2017, [официальный CERT.GOV](https://www.cert.gov.ru/materialy/pravovye-osnovaniya/federalnyy-zakon-ot-26-07-2017-g-187-fz-o-bezopasnosti-kriticheskoy-informatsionnoy-infrastruktury-r/), [редакция](https://www.consultant.ru/document/cons_doc_LAW_220885/) | Обязанности субъекта, оценка объекта, устойчивость и взаимодействие | REGISTERED, partial official description verified; actual category still requires act |
| KII-127 | ПП РФ № 127 от 08.02.2018 | Правила и критерии категорирования объектов КИИ | REGISTERED / CLAUSE_REQUIRED |
| KII-235 | ФСТЭК № 235 от 21.12.2017, [редакции](https://base.garant.ru/71886248/) | Создание и функционирование системы безопасности значимых объектов | VERIFIED DOCUMENT; изменения с будущей датой **01.03.2027** учитывать отдельно; конкретные пункты pending |
| KII-239 | ФСТЭК № 239 от 25.12.2017 | Требования безопасности значимых объектов КИИ | REGISTERED / CLAUSES_AND_CHANGES_REQUIRED; проекты изменений не принимать за действующую норму |
| KII-236 | ФСТЭК № 236 от 22.12.2017 | Сведения о категорировании | REGISTERED / CLAUSE_REQUIRED |
| KII-FSB | НПА ФСБ по ГосСОПКА, выявлению, реагированию и уведомлениям | Протоколы SOC/IR, внешние интерфейсы и журналирование | REGISTERED AS FAMILY / EXACT ORDERS AND REVISIONS REQUIRED |
| STD-TZ | [ГОСТ 34.602-2020](https://protect.gost.ru/gost/details/5876f733-ee91-431a-8cb6-9e02ea2436ac), Росстандарт | Структура и правила оформления ТЗ автоматизированной системы | OFFICIAL METADATA VERIFIED; область применения определяется основанием включения стандарта в проект |
| STD-STAGES | ГОСТ 34.601 (версию/действие уточнить) | Стадии создания АС, архитектурные gate | VERSION_AND_TEXT_REQUIRED |
| STD-DOCS | ГОСТ 34.201 (версию/действие уточнить) | Комплект проектных/эксплуатационных документов | VERSION_AND_TEXT_REQUIRED |
| STD-PMI | ГОСТ 19.301-79, [требования к содержанию ПМИ](https://base.garant.ru/70411264/948c9c0734b6e944a4727660f2d5a027/) | Объект испытаний, требования, методы/условия, документы | TEXT_SECTION VERIFIED; precise applicability to program vs AS-level test TBD |
| STD-SSDLC | [ГОСТ Р 56939-2024](https://protect.gost.ru/gost/details/f3818925-a96f-4f55-96e9-46b44720ee64), Росстандарт | Безопасная разработка ПО и устранение уязвимостей | OFFICIAL METADATA VERIFIED, clause 5.6.3.1 secondary text checked, full text/license pending |
| STD-ARCH | ISO/IEC/IEEE 42010:2022, ISO/IEC/IEEE 29148:2018, ISO/IEC 25010:2023 | Architectures/viewpoints, requirements, product quality | STANDARDS RECORD VERIFIED, full clause text pending |

## 3. Реальные архитектурные последствия (обязательный «design response»)

| REQ candidate | Обоснование и область | Архитектурный отклик ALINA | Схемы и испытание |
|---|---|---|---|
| SEC-DATA-01 | 152-ФЗ/ПП1119/ФСТЭК21 когда P-PDN применим | классификация данных, policies, RBAC/ABAC, шифрование при основании, уничтожение/retention, ограничение LLM context | DFD/ER, ACL tests, privacy review |
| SEC-GIS-01 | ФСТЭК117 когда P-GIS применим | secure deployment, segmented trust zones, supplier/connector boundary, logging, integration controls | C4/Deployment/DFD, security testing |
| SEC-KII-01 | 187-ФЗ/ПП127/235/239 когда P-KII применим | resilience, incident integration, boundary controls and operator obligations, no unverified category assumption | threat model, backup/IR tests, compliance evidence |
| DEV-SSDLC-01 | ГОСТ Р 56939-2024 (применимость по ТЗ/закупке/оценке) | secure-by-design, code review, SAST/SCA/DAST when relevant, SBOM/provenance, vulnerability handling | CI/qualification/evidence, threat model |
| DOC-TZ-01 | ГОСТ 34.602-2020 при выбранной нормативной базе ТЗ | ТЗ с назначением, функциями, качеством, информационными связями, безопасностью и приёмкой | BRD→SRS→Architecture→TEST |
| QA-PMI-01 | ГОСТ 19.301-79 при применимости к программной части | ПМИ и методики проверки требований из ТЗ | test plan, fixtures, oracle, signed report |
| KB-ACL-01 | продуктовый инвариант ALINA: права source и derived knowledge | Policy checks at source, chunks, graph nodes/edges, summaries, embeddings, caches, release | deny User B, source revocation, tenant isolation |
| KB-PROV-01 | продуктовый инвариант ALINA: traceable source/evidence | SourceVersion → Claim → KBVersion → AgentBinding → answer | ER/Graph/Sequence/citation tests |

**Важное ограничение:** строки SEC-DATA/GIS/KII являются **кандидатами проектных мер**, а не утверждениями, что каждый конкретный пункт названных НПА предписывает все перечисленные меры. Для правового соответствия нужен отдельный verified `NormClause → ApplicabilityDecision → ImplementationControl → TEST` по каждому актуальному пункту.

## 4. Формат карточки обязательного пункта

Никакая норма не должна попадать в SRS без `norm_id`, `exact edition/effective_from`, `source URL/document SHA`, `clause`, `verified text/paraphrase`, `subject/object applicability`, `mandatory_or_recommended`, `controlled process/data`, `REQ ID`, `C4/DFD/ADR`, `TEST ID`, `reviewer`, `verification status`. Если не установлен факт ГИС/ЗОКИИ/ИСПДн, ставить `APPLICABILITY_PENDING`, но проектировать возможный будущий профиль как FULL target.

## 5. Правила актуализации

- Разделять дату публикации, регистрации, вступления в силу, дату изменения и будущие требования.
- Для №117 и №137 фиксировать статус пункта на **07.12.2026**, не переносить нормы с 01.03.2027 в CURRENT baseline.
- Не превращать публичный проект нового приказа по ИСПДн (2026) в действующий приказ №21.
- Для изменения 235/239 проверять опубликованный приказ и дату вступления; сообщения о проекте — не источник обязательной нормы.
- Фактическую систему классифицировать как ГИС/КИИ/ПДн по документам заказчика, а не потому, что проект ориентирован на госкорпорацию.

## 6. Не закрытые нормативные задачи

1. Получить/проверить полные тексты и изменения (особенно 117/137, 235/239 и замену 21), выписать пункты и дату действия.
2. Определить границы объекта, категорию/класс и актуальные угрозы по утверждённым документам конкретного заказчика.
3. Отдельно составить обязательную матрицу применимости ГИС/КИИ/ПДн и определить совмещение мер без двойного зачёта.
4. Извлечь требования к безопасной разработке и программе/методике испытаний из ГОСТ с конкретным пунктом.
5. Согласовать с правовым/ИБ экспертом; не объявлять ни аттестацию, ни сертификацию, ни соответствие до evidence.


# FILE: ALINA_LITERATURE_ALGORITHM_TRACE_v0.1.md

SHA256: F343AAE9756E4F2E1A41684D2BA2736D8DDCA219B225A5E986242B86D185FE02

# ALINA-LITERATURE-TO-DESIGN-001 — Книги и стандарты в архитектуре

**Дата:** 2026-12-07. **Статус:** SOURCE-MAPPING / FULL READING REQUIRED. Привязка литературы к архитектурным решениям, а не ложный отчёт о чтении всех книг. Реестр [литературы](ALINA_ARCHITECTURE_SOURCES_REGISTER_v0.1.md), [C4-методика](ALINA_C4_LITERATURE_AND_QUALITY_v0.1.md), [правила цитирования](ALINA_CITATION_POLICY_v0.1.md).

## 1. Откуда берём методы и как используем

| Источник | Конкретная архитектурная цель | Ступень AR | Выход и приёмка |
|---|---|---|---|
| Вигерс, ISO/IEC/IEEE 29148 | ТЗ, требования заказчика, прослеживаемость | AR-00/02 | BRD/SRS, RTM, качество формулировки |
| Simon Brown C4, Bass/Clements/Kazman, Richards/Ford, ISO 42010 | viewpoints, C4, quality scenarios, архитектурные стили | AR-01/03/04/13 | C4, ADR, model validation |
| Nygard, ADR | альтернативы, последствия, статус решения | AR-03/13 | ADR+review |
| Kleppmann/Riccomini DDIA; W3C PROV-DM | consistency, версии, provenance, KB lifecycle | AR-05/11 | ER/Graph/lineage and tests |
| Document AI, OCR и книги по анализу изображений | PDF/OCR/layout/table/figure extraction | AR-06 | benchmark fixtures, page/region evidence |
| Chip Huyen AI Engineering, Lewis RAG, Edge GraphRAG | модель, prompt/RAG, graph paths, сравнение вариантов | AR-07/08/10/12 | comparative experiments, source citations |
| RAGAS и исследования evaluation | retrieval, groundedness, citation / human oracle | AR-12 | gold dataset and evidence |
| ГОСТ Р 56939-2024, NIST SSDF и AppSec | secure software lifecycle | AR-09/11 | security controls, CI, SBOM, vulnerability tests |
| ГОСТ 34.602-2020, ГОСТ 19.301-79 | состав ТЗ и ПМИ | AR-00/12/14 | requirement→test→evidence |

**Ограничение:** публичная карточка книги или аннотация статьи ≠ прочитанная глава. Каждая фактическая рекомендация обязана иметь проверенный точный локатор, статус и собственную область применимости.

## 2. Протокол обработки первоисточника

1. SOURCE-ID, автор, название, издание, редакция, файл+SHA-256, права на использование и классификация.
2. Содержание источника в исходном контексте; точный раздел/страница/рисунок/таймкод. Статусы: INVENTORIED / SECTION_READ / VERIFIED_QUOTE / METHOD_REPRODUCED / TESTED.
3. Карточка конкретного тезиса: оригинальная короткая цитата, пересказ, область применения, ограничения, противоречия.
4. Каждое архитектурное решение: SOURCE → Requirement → Algorithm/ADR → C4/IDEF0/Data Contract → Test → Evidence.
5. Если метод альтернативный — сравнение с простым baseline; неизвестные величины помечать TBD, не придумывать.
6. Отделять научную, методическую и юридически обязательную силу источника.

## 3. Паспорта алгоритмов

| Поле | Содержание |
|---|---|
| ALG-ID | Требуемая задача и конкретный I/O |
| Источник и locator | Автор / стандарт / страница, издание/дата |
| Реализация | Псевдокод и разделение вероятностного/детерминированного |
| Альтернативы и NFR | baseline, сложность, ресурсы, задержка |
| Security | DFD/trust boundary, ACL, tool policy, data labels |
| TEST oracle | положительный/отрицательный fixture, ожидаемый выход |
| Evidence | commit SHA, model+KB+prompt, dataset hash, trace, reviewer |

## 4. Примеры локальных ссылок

**AR-07 GraphRAG:** Edge et al., *From Local to Global*, [arXiv:2404.16130](https://arxiv.org/abs/2404.16130), Abstract — научная основа одного вида поиска по графу/коллекции; нельзя переносить выводы о превосходстве на ALINA без собственного эксперимента против lexical/dense/hybrid. Источник: ABSTRACT_READ, тесты NOT_RUN.

**AR-05 provenance:** Moreau/Missier (eds.), [W3C PROV-DM](https://www.w3.org/TR/prov-dm/), 2013, §§2–5. Проектные модели SourceVersion/Claim/EvidenceLink/KBVersion — расширения ALINA; они не являются официальными типами PROV-DM целиком.

**AR-11 secure software:** [ГОСТ Р 56939-2024, Росстандарт](https://protect.gost.ru/gost/details/f3818925-a96f-4f55-96e9-46b44720ee64). Зафиксирована предметная область стандарта; для mapping обязательных процессов SSDLC ещё нужны точные проверенные пункты и применимость по ТЗ.

## 5. Незавершённая работа

Сверить имеющиеся книги/редакции/главы с фактическими файловыми экземплярами, заполнить карточки алгоритмов и цитат, проверить применимость каждого ГОСТ, воспроизвести методы и провести независимые тесты. Пока это **реестр извлечения и трассировки**, не квалификация.


# FILE: ALINA_ARCHITECTURE_SOURCES_REGISTER_v0.1.md

SHA256: 31DE1C3EF30000FC9229D8A4899266ED91832F77AB09F9D5149F333D8C945B43

# ALINA-ARCH-SOURCES-001 — Реестр литературы и первоисточников для архитектурного проектирования

**Редакция:** 0.1 · **Дата:** 2026-12-06 · **Статус:** DRAFT / SOURCES REGISTER · **Назначение:** полная целевая архитектура ALINA + реализуемый срез MVP GraphRAG по OTUS.

> **Главное правило:** источник — не украшение списка литературы. Каждая запись должна обосновывать конкретный проектный тезис, альтернативу, критерий или метод проверки. Обязательная цепочка: **SOURCE → конкретный тезис и локатор → ARCH/ADR/REQ → TEST/EVIDENCE → экспертное решение**. Ссылка на карточку книги подтверждает библиографию и общую тему, но **не доказывает содержание непрочитанной главы**, не даёт права придумывать цитаты/страницы. Короткие цитаты в других документах — только после проверки оригинала с изданием и локатором.

Этот реестр дополняет, но **не заменяет** `docs/architecture/album/SOURCE_CITATION_AUDIT.md` в PR #8. Дубли нужно согласовать после review, сохранив историческую provenance.

## 1. Библиографический регистр: источники, применимость, ограничения

| ID | Библиографическая запись | Тип/предмет | Ссылка на первоисточник/издателя | Применение к ALINA | ADR/артефакт | Статус просмотра | Ограничение |
|---|---|---|---|---|---|---|---|
| ARC-01 | ISO/IEC/IEEE 42010:2022 | Architecture description / viewpoints | [Источник](https://www.iso.org/standard/74393.html) | C4, architecture views, stakeholders | ADR-001, ADR-014 | OFFICIAL_METADATA_VERIFIED | Full text/clauses require licensed copy |
| ARC-02 | Len Bass, Paul Clements, Rick Kazman — Software Architecture in Practice, 4th ed., Addison-Wesley, 2021/2022 | Architecture quality attributes & trade-offs | [Источник](https://www.sei.cmu.edu/library/software-architecture-in-practice-fourth-edition/) | Quality scenarios, design evaluation, architecture reviews | ADR-001, ADR-014 | PUBLISHER_RECORD_VERIFIED | Chapter/page citation only after reading owned edition |
| ARC-03 | Mark Richards, Neal Ford — Fundamentals of Software Architecture, 2nd ed., O'Reilly, 2025 | Architecture styles, modularity, architecture decisions | [Источник](https://www.oreilly.com/library/view/fundamentals-of-software/9781098175504/) | Microservices vs modular, decision risks, diagramming | ADR-001, ADR-016 | PUBLISHER_TOC_VERIFIED | Do not claim chapter content not inspected |
| ARC-04 | Simon Brown — C4 model (original author website) | C4 context/container/component/code and supporting diagrams | [Источник](https://c4model.com/) | Define consistent diagram levels for FULL and MVP overlays | ADR-001 | PRIMARY_AUTHOR_WEBSITE_VERIFIED | C4 is communication method, not deployment certification |
| ARC-05 | Michael Nygard — Documenting Architecture Decisions (2011) | ADR method | [Источник](https://www.cognitect.com/blog/2011/11/15/documenting-architecture-decisions) | ADR headings: context, decision, status, consequences | ADR REGISTER | PRIMARY_AUTHOR_ARTICLE_VERIFIED | Architecture decisions still require project evidence |
| REQ-01 | ISO/IEC/IEEE 29148:2018 | Requirements engineering | [Источник](https://www.iso.org/standard/72089.html) | Stakeholder needs, requirements quality, RTM | SRS/RTM | OFFICIAL_METADATA_VERIFIED | Exact clauses require full licensed text |
| QUAL-01 | ISO/IEC 25010:2023 | Product quality model | [Источник](https://www.iso.org/standard/78176.html) | Architecture quality attribute taxonomy, tests | ADR-012, QUAL | OFFICIAL_METADATA_VERIFIED | No claim of conformity |
| DATA-01 | Martin Kleppmann, Chris Riccomini — Designing Data-Intensive Applications, 2nd ed., O'Reilly, 2026 | Reliable scalable data systems | [Источник](https://www.oreilly.com/library/view/designing-data-intensive-applications/9781098119058/) | Storage/consistency/indexing and operational design | ADR-005, ADR-006, ADR-008 | PUBLISHER_RECORD_VERIFIED | Exact method/page requires chapter verification |
| AI-01 | Chip Huyen — AI Engineering: Building Applications with Foundation Models, O'Reilly, 2025 | AI engineering lifecycle | [Источник](https://www.oreilly.com/library/view/ai-engineering/9781098166298/ch01.html) | Model/agent design, evaluation, iteration | ADR-007, ADR-012, ADR-016 | PUBLISHER_CHAPTER_INDEX_VERIFIED | Only publisher content and earlier fragments reviewed; not entire book |
| RAG-01 | Patrick Lewis et al. — Retrieval-Augmented Generation for Knowledge-Intensive NLP Tasks, NeurIPS 2020 | Foundational RAG research | [Источник](https://papers.nips.cc/paper/2020/hash/6b493230205f780e1bc26945df7481e5-Abstract.html) | Specify retrieval + generation baseline | ADR-005, ADR-012 | PAPER_ABSTRACT_VERIFIED | Not an argument that GraphRAG always wins |
| GRAPH-01 | Darren Edge et al. — From Local to Global: A Graph RAG Approach to Query-Focused Summarization, 2024 | GraphRAG research | [Источник](https://arxiv.org/abs/2404.16130) | Compare local graph/global summaries with vector baseline | ADR-006, ADR-012 | PAPER_ABSTRACT_VERIFIED | Reported improvement is task/corpus dependent |
| GRAPH-02 | Microsoft Research — GraphRAG project | Reference implementation | [Источник](https://github.com/microsoft/graphrag) | Review extraction/graph/index/search patterns as alternatives | ADR-006 | OFFICIAL_PROJECT_REPO_VERIFIED | Default configurations may depend on external API; offline integration must be proven |
| EVAL-01 | Shahul Es et al. — RAGAS: Automated Evaluation of Retrieval Augmented Generation, 2023 | RAG evaluation research | [Источник](https://arxiv.org/abs/2309.15217) | Select metrics and triangulate with human references | ADR-012, QUAL | PAPER_ABSTRACT_VERIFIED | LLM judges are not independent ground truth |
| SEC-01 | NIST AI 600-1 — AI RMF Generative AI Profile, 2024 | GenAI risks and risk management | [Источник](https://doi.org/10.6028/NIST.AI.600-1) | Model/hallucination/indirect injection/sensitive-data risk register | ADR-009, ADR-010, QUAL | OFFICIAL_RECORD_VERIFIED | Voluntary risk guidance; not Russian legal compliance |
| SEC-02 | NIST SP 800-218 — SSDF v1.1, 2022 | Secure software lifecycle | [Источник](https://csrc.nist.gov/pubs/sp/800/218/final) | DevSecOps, CI, SBOM, release gates | ADR-013 | OFFICIAL_RECORD_VERIFIED | Check subsequent revisions/drafts before compliance claims |
| SEC-03 | ГОСТ Р 56939-2024 — Защита информации. Разработка безопасного ПО | Secure development in RF | [Источник](https://protect.gost.ru/gost/details/f3818925-a96f-4f55-96e9-46b44720ee64) | Secure SDLC, vulnerability handling, testing | ADR-010, ADR-013 | OFFICIAL_CARD_VERIFIED | Applicability and detailed clauses subject to review |
| DOC-01 | Docling project (IBM / Docling contributors) | Open-source PDF layout/table extraction reference | [Источник](https://github.com/docling-project/docling) | Candidate OCR/layout/table pipeline, benchmark against alternatives | ADR-004 | OFFICIAL_REPO_VERIFIED | Offline model assets and licenses need test, engineering tool not normative document |
| BPMN-01 | OMG BPMN 2.0.2 | Formal process notation | [Источник](https://www.omg.org/spec/BPMN/2.0.2) | Validate business flow XML and semantics | BPMN, BA-GATE | OFFICIAL_SPEC_VERIFIED | Schema validation alone does not prove semantic correctness |
| DMN-01 | OMG DMN 1.5 | Decision logic and FEEL | [Источник](https://www.omg.org/spec/DMN/1.5/) | Validate decision tables and FEEL interpretation | DMN, BA-GATE | OFFICIAL_SPEC_VERIFIED | Check actual XML version before applying 1.5 schema |
| GIS-01 | ФСТЭК России — приказ №117 от 11.04.2025, изменения 2026 | GIS protection requirements | [Источник](https://www.consultant.ru/document/cons_doc_LAW_507869/) | Future GIS applicability register, access/threat requirements | ADR-014, SEC | REQUIREMENTS_SCOPE_PRELIMINARY | Only after operator, system class, protected information and legal applicability determined |

## 2. Обязательное место научного основания в архитектуре

**Референс на книге, статье или стандарте не означает принятие технологии.**

| Проектный вопрос | Литературная опора | Применяемая методика (наш дизайн, не цитата) | Требуемая независимая проверка |
|---|---|---|---|
| Architecture FULL vs MVP | ARC-01–05, REQ-01 | Views, quality scenarios, trade-off и ADR | C4 walkthrough, реализационный срез, RTM |
| Ingestion сложных PDF | DOC-01, REQ-01 | Контракт сохраняет page/region и сырой файл | Тест scan, 2-column PDF, таблицы, locator accuracy |
| GraphRAG vs Vector RAG | RAG-01, GRAPH-01, GRAPH-02 | Реальный графовый обход; сравнение на общих задачах и корпусах | Проверка multi-hop, offline network egress, regression |
| Доказательная KB | DATA-01, RAG-01, SEC-01 | Различать источник, claim, expert inference, contradiction, evidence | Размеченный эталон, проверки источника и редакции |
| Security/ACL | SEC-01–03, GIS-01 | Распространить ACL/политику на derived artifacts и graph traversals; fail closed | Negative User A/B, graph side channels, poisoning |
| AI evaluation | EVAL-01, QUAL-01, AI-01 | Separate retrieval, citation, factual and task completion scores | Human reviewed gold TEST, no leakage |
| Production/GPU/Cost | ARC-02/03, DATA-01, AI-01 | Benchmark exact engine/model/quantization/GPU, budget VRAM including KV-cache, TCO | Raw measurements, ADR, sensitivity |
| BPMN/DMN decisions | BPMN-01, DMN-01 | Formal XML + human walkthrough | XSD + FEEL + exception coverage |

## 3. Поэтапное чтение, извлечение и трансформация в проектные решения

**P0 — до фиксации контекста / C4 / ADR:** ARC-01, ARC-02, ARC-03, ARC-04, ARC-05, REQ-01, SEC-03. Извлекаем viewpoints, decision records, architecture quality scenarios и регламент безопасной разработки; точные параграфы — после доступа к первотексту.

**P1 — информационная модель / GraphRAG / мультимодальность:** DATA-01, RAG-01, GRAPH-01, GRAPH-02, DOC-01. Строим 3–4 типа узлов *для MVP*, полноразмерную модель сущностей/evidence *для target*, сравниваем альтернативы, оформляем ADR-004/005/006/008.

**P2 — LLM, агент, eval, безопасность:** AI-01, EVAL-01, SEC-01/02, QUAL-01. Разделяем качество retrieval, answer и citation, проектируем guardrails и independent test. Не использовать оценку модели самой собой как достаточное доказательство.

**P3 — реализационная квалификация:** BPMN-01, DMN-01, SRS/RTM, ГОСТ РФ, тестовый и нагрузочный отчёты. Для ГОСТы/НПА отдельно добавляем применимый пункт и редакцию. Изменение законодательства или требований влечёт impact analysis.

## 4. Шаблон доказательной карточки на каждый значимый тезис
```yaml
evidence_id: ALINA-EVID-ARCH-0001
claim: "Краткий проверяемый инженерный тезис"
claim_type: source_statement | derived_assumption | project_hypothesis | observed_measurement
source_id: GRAPH-01
edition_or_revision: "версия/год"
locator: "глава/страница/раздел/рисунок/URL"
verified_excerpt: "только проверенная короткая цитата либо null"
paraphrase: "собственное обобщение, отличное от цитаты"
applicability: "для каких нагрузок/документов/моделей справедливо"
limitations: ["..."]
alternatives: ["..."]
decision_id: ADR-006
requirement_id: OTUS-I01
test_id: T-02
evidence_status: PROPOSED | SOURCE_READ | EXPERIMENT_PLANNED | VERIFIED | REJECTED
reviewed_by: null
```

## 5. Критерии допуска литературы в архитектурный baseline
1. Источник идентифицирован по первоиздателю/официальному сайту, сохранены авторы, год, издание, URL, дата сверки.
2. Для цитаты/алгоритма/формулы прочитан именно релевантный раздел и известен точный локатор; иначе `SOURCE_SECTION_REQUIRED`.
3. Отдельно указаны нормативный статус, юридическая применимость (для РФ), уровень научной доказательности и область переносимости результатов.
4. Выбор альтернативы опирается также на реальные условия ALINA и сравнение с baseline. Для научной статьи результат на чужом датасете не заменяет тест на нашем.
5. Связаны ADR, RTM, ПМИ, критерий и evidence. Никаких «на основании книги, значит принято».
6. Не размещать в публичном GitHub полный текст книг и документы ограниченного доступа; только легальные библиографические данные, короткие разрешённые цитаты и локаторы.

## 6. Открытые вопросы
- Полный текст ряда платных книг/стандартов ещё не прочитан; точные страницы и главы не утверждены.
- Перечень книг/ГОСТ из PR #8 нуждается в сверке на дубли и в сопоставлении тезисов с проверенными первотекстами.
- Требования уроков 21–30 OTUS пока `SOURCE_REQUIRED`; привязку литературы к ним нельзя выдавать за подлинные лекции.
- По ГИС требуется отдельный register applicability. Учебный MVP не имеет статуса аттестованной ГИС.

## 7. Матрица обновления в GitHub
`source_id + edition + local fragment + citation` → `requirement_id` → `adr_id` → `architecture_view` → `test_id` → `evidence_bundle_sha256` → `human_approval`.

**Решение на сегодня:** сформирован библиографический shortlist по официальным записям и первичным публикациям; **не заявляем прочтение полных книг, нормативную сертификацию или завершённую проверку ADR**.


## 8. Дополнение: профильная литература для C4 — проверенные фрагменты (06.12.2026)

| ID | Точный источник | Проверенный фрагмент / статус | Применение в ALINA |
|---|---|---|---|
| C4-BOOK-01 | **Simon Brown. The C4 Model: Visualizing Software Architecture.** O'Reilly Media, июнь 2026, ISBN 9798341660113. [Издатель](https://www.oreilly.com/library/view/the-c4-model/9798341660113/). | **SECTION_READ:** Preface и открытый фрагмент Chapter 2: *The Basics*; названия Chapter 3–8 и Appendix известны по издательскому TOC, но содержание соответствующих глав **не прочитано полностью**. | Принципы «карта архитектуры», уровни L1–L4; дополнительные Dynamic и Deployment; входной чек-лист ревью. |
| C4-BOOK-02 | **James Gough, Daniel Bryant, Matthew Auburn. Mastering API Architecture: Design, Operate, and Evolve API-Based Systems.** O'Reilly Media, 2022, ISBN 9781492090625. [Издатель](https://www.oreilly.com/library/view/mastering-api-architecture/9781492090625/). | **SECTION_READ (пользовательский PDF, early release):** Chapter 1, *API Architecture Case Study* и *A Brief Introduction to APIs*, PDF стр. 15–18 и 20; Figure 1-1 (Context), 1-2 (Container), 1-3 (Component). Поскольку early-release и книжная редакция могут различаться, локаторы **не переносить автоматически** в печатную 2022. | Реальный пример C4 от контекста к контейнерам и компонентам, граница API, связь схем и тестируемых интерфейсов. |
| C4-TOOLS-01 | **Structurizr. DSL Documentation**, https://docs.structurizr.com/dsl; разделы *Basics*, *Cookbook*, *Dynamic view*, *Deployment view*. | **OFFICIAL_DOCUMENTATION_READ**: DSL описывает модель и разные представления; средство моделирования, не самостоятельный стандарт C4. | Единый исходный workspace для C4 L1–L3 + dynamic/deployment; не плодить несовместимые рисунки. |
| C4-PRIMARY-01 | **Simon Brown. C4 Model for Visualising Software Architecture.** https://c4model.com/faq | **PRIMARY_AUTHOR_SITE_READ**: цели C4 — коммуникация и снижение разрыва между моделью и кодом. | Независимое определение Container vs deployment; риски ложного микросервисного дробления. |

**Обязательная оговорка:** C4-BOOK-02 реально найден в библиотеке пользователя; мы проверили конкретные страницы Chapter 1. C4-BOOK-01 проверен по доступным фрагментам сайта издателя, **не** полным платным текстом. Сноски и короткие цитаты по месту находятся в [C4 методической модели](ALINA_C4_LITERATURE_AND_QUALITY_v0.1.md).

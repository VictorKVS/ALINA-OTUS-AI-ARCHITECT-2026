# Математические основания RAG и GraphRAG

[Информационный проект](INFORMATION_ARCHITECTURE.md) · [ADR](../04-decisions/ADR_NAVIGATION.md) · [KPI](../02-business/KPI_AND_EXPERIMENT.md) · [Reference checks](reference/REFERENCE_CHECK_REPORT.json) · [Главная](../../README.md).

## 1. Индексация и выбор chunking

Документ D версии v разбивается на блоки b_i с координатой/локатором и SHA-256 исходника. Если окно L токенов, overlap o, шаг s=L-o>0, для T>0 число окон примерно n=1+ceil(max(0,T-L)/s). Это оценка равномерного fixed-token chunking, структура документа может изменить n. Альтернативы: semantic/section-aware chunks, layout/OCR regions. Сначала добиться корректного извлечения и локаторов; размер окна и overlap выбирать по DEV, не фиксировать произвольные значения как оптимальные.

Embedding f_theta(b) ∈ R^d и q=f_theta(query) при закреплённой версии модели. Для N векторов float32 базовая память 4×N×d байт; индекс, payload, копии, граф, WAL и RAM runtime сверху. Например, N=100000, d=1024: 409600000 байт ≈ 390.625 MiB только сырых векторов; это условный расчёт, не измерение ALINA.

## 2. Сходство и baseline

$$
cos(q,x)=\frac{q\cdot x}{\|q\|_2\|x\|_2}
$$

Нулевые, нечисловые или несовместимые векторы должны отклоняться. Cosine не является вероятностью истинности; высокий score не гарантирует доказательность. Exact scan O(Nd) для N*d; сложность ANN зависит от реализации и параметров. В историческом M1 выбран cosine и BGE-M3 d=1024; сравнить альтернативы на закреплённой конфигурации.

Лексический baseline BM25: сумма по термам IDF(t) × tf(t,D)(k1+1)/(tf(t,D)+k1(1-b+b×len(D)/avglen)). k1,b и корпусный IDF выбираются/вычисляются по процедуре DEV. Лексический поиск хорош для точных терминов, dense для семантических соответствий, но преимущество измеряется.

Hybrid rank fusion как кандидат: RRF(d)=Σ_i 1/(k0+rank_i(d)) по ранжированным спискам, документ отсутствующий в списке не добавляет вклад; k0>0 согласовать. Смешивание сырых score разных шкал без калибровки не обосновано.

## 3. GraphRAG и контроль прав

Граф G=(V,E), узлы и ребра имеют provenance и policy revision. Для допустимого пути p длины ≤h получить все узлы, ребра и необходимые исходные доказательства. Пусть A(u,r,e) — permit авторитетной политики пользователя u по ресурсу r при epoch e. Тогда Access(u,p,e)=AND по всем r из обязательных dependencies p. Неопределённая или пустая lineage → deny/review; проверять e=current_epoch перед выдачей. Не включать запрещённые соседи даже в summary/cache/метаданные. Это упрощённый проектный инвариант, не полная ABAC модель.

Для branching factor b и depth h верхняя оценка количества посещённых узлов без pruning — сумма b^i, i=0..h; в реальном графе visited set, бюджеты и policy-filter изменяют стоимость, поэтому сравнить с dense baseline. Рёбра и score нельзя считать достоверным знанием без evidence.

## 4. Оценивание

- Precision@k = |top-k ∩ gold| / k, если k задан и неполная выдача считается незаполненными местами. Recall@k = |top-k ∩ gold| / |gold|. Для пустого gold определить отдельный класс NO_EVIDENCE; не делить на ноль.
- MRR = среднее 1/rank первого релевантного результата; если релевантного нет, вклад 0. Для graded relevance nDCG@k = DCG@k/IDCG@k, DCG=Σ(2^rel_i−1)/log2(i+1); IDCG=0 обработать отдельно.
- Citation precision = valid supporting citations / all citations; claim support = grounded verifiable claims / all verifiable claims. Для critical facts отдельное требование 100% на согласованном наборе (цель-кандидат).
- Correct refusal rate и false refusal rate отдельно; unauthorized disclosures считать абсолютным количеством по фиксированным negative cases, 0 на наборе не абсолютная гарантия.
- Cost per accepted report = (compute + storage + expert labor + operations allocation) / accepted reports. При 0 accepted — undefined, не 0. Активные минуты analyst и wall latency измерять отдельно.

В reference примере precision считается по числу уникальных возвращённых элементов (precision over returned set, не Precision@k с пустыми местами); не смешивать формулы. Нулевой знаменатель возвращает None. Reference не использует настоящую модель/индекс.

## 5. Почему не сразу GraphRAG и обучение

Сравнить одинаковую выборку и rights: ручной baseline, lexical/dense, hybrid, hybrid+graph. Раздельно локальные facts и relational/global questions, одинаковые reviewer criteria, latency, context budget, цена результата. GraphRAG не обязательно улучшает локальный поиск. Fine-tuning не заменяет актуальные источники, ACL или проверяемые цитаты, требует отдельного корпуса и цели; не входит в исторический M1.

Источники по проектной аргументации: [R02 SOURCE_REGISTER](../01-research/SOURCE_REGISTER.csv): RES-01 (RAG), RES-02–05 (GraphRAG), RES-06 (PROV), RES-07 (оценивание), RES-12–13 (retrieval/evaluation), RES-15 (filtering). Применимость проверяется экспериментом; здесь не добавлены новые внешние исследования.

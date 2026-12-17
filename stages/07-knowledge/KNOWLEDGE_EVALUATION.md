# Протокол проверки знаний и retrieval — кандидат

[Информационная архитектура](INFORMATION_ARCHITECTURE.md) · [RAG математика](RAG_MATHEMATICS.md) · [KPI](../02-business/KPI_AND_EXPERIMENT.md) · [Приёмка](../03-requirements/ACCEPTANCE_CASES.csv) · [Главная](../../README.md).

## Согласуемый эксперимент

Корпус содержит защищённые синтетические A/B сценарии, многоредакционные документы, OCR, exact/semantic/relational вопросы, пустые/противоречивые случаи, запросы отозванных данных. Объём и threshold TBD до регистрации корпуса. Независимая разметка gold evidence/locators, reviewer решения и authorized scope, DEV/TEST по source family. Не использовать закрытые реальные данные в публичной защите.

| Профиль | Сравнить | Что измерять |
|---|---|---|
| V0 | Ручной поиск | KPI01/02, активные минуты и приемлемость |
| V1 | Lexical/dense | Recall@k, MRR, citation precision, p95, cost |
| V2 | Hybrid/RRF | те же показатели на том же корпусе |
| V3 | Hybrid+graph | relation/global subset отдельно, path evidence, ACL и прирост относительно V2 |
| M3 release | Prompt/RAG + KB version | Correct refusal, reviewer gate, revoke, drift |
| M5 | Temporal / professional package | Leakage-free forecast, независимая приёмка, export policy |

Фиксировать sample ID, source hash, разрешённый scope, query type, model/embedding/config, index revision, runtime/hardware, cold/warm, quality gold, latency, resources и verdict. Для KPI-03/04 кандидат ≥95%, критические факты 100% на наборе; KPI-05 0 раскрытий на negative set; KPI-06 ≥90% корректных отказов. Эти пороги взяты из R02 как предложения, не результаты. Порог retrieval, nDCG, p95 и cost согласовать отдельно. Если graph не улучшает качество при сопоставимой стоимости и правах — сохранять simpler baseline.

## Изолированные учебные проверки R07

[Исходник](reference/knowledge_reference_checks.py) · [Отчёт](reference/REFERENCE_CHECK_REPORT.json).

Получено **15/15 PASS** на крошечных вымышленных массивах, без моделей, сетевых запросов, БД или запуска snapshot. Проверки: cosine (identical/orthogonal/zero/dimension/nonfinite), prefilter и missing/empty grants, epoch, locator, precision/recall, нулевой знаменатель, disjoint split, cutoff и hash. Они проверяют лишь реализованный reference-код; не подменяют TC-FR, security qualification или comparison benchmark. Новые runtime тесты не запускались.

# План экспериментов: качество, нагрузка, стоимость

[Результаты](TEST_RESULTS.md) · [Математика retrieval](../07-knowledge/RAG_MATHEMATICS.md) · [Эксперименты KPI](../02-business/KPI_AND_EXPERIMENT.md) · [Экономика](../12-economics/README.md).

**План, не фактические измерения.** Не считать smoke latency показателем AI.

| Эксперимент | Сравнение и условия | Метрики / оракул |
|---|---|---|
| Q1 Retrieval | Один gold corpus, query splits и scope; lexical / dense / hybrid / graph | Recall@k, MRR, nDCG@k, citation precision, прирост GraphRAG |
| Q2 Generation | Один prompt set и версии источников, фиксированная конфигурация | Доля supported claims, точность цитат, correct refusal, false refusal |
| Q3 Policy | Матрица A/B, denied nodes/edges/chunks, cache, revocation, logs | 0 leakage на наборе; один fail блокирует gate |
| P1 Inference | GPU/CPU, model digest, quantization; cold/warm, concurrency 1/2/4/8 если позволяет память | TTFT, output tokens/s, end-to-end p50/p95, error rate, VRAM/RAM |
| P2 Retrieval/ingestion | 100/1k/10k synthetic docs как предложенные уровни, без закрытых данных | docs/min, p95, storage bytes/doc, CPU/GPU, очереди |
| P3 Resilience | Отключение только disposable сервисов, restore | RTO/RPO (пороги TBD), целостность, fail-closed |
| B1 Business | Ручной поиск vs помощник; reviewer blind to mode where practical | Активные минуты / принятую справку, acceptance rate |
| F1 FinOps | Один и тот же workload, допущения и тарифы | ₽/принятую справку, GPU-h, ₽/месяц, TCO |

Регистрировать corpus hash, model digest, config, software versions, hardware, sample size, concurrency, warmup, request timeout, seed где поддерживается, policy scope, source/reviewer labels, outcome, timestamps, raw totals. Для p95 предложить квантиль nearest-rank на однородной серии; публиковать N, число timeout/errors, метод расчёта. Не выбрасывать ошибки из знаменателя. Повторять серии; фиксировать изменение версии отдельным run ID. Кандидатные пороги из R02/R03 согласовать до теста. Для расчёта стоимости отдельно измерять time/energy/prices и не приписывать учебной RTX стоимость enterprise SLA.

Шаблон полей [реестра замеров](BENCHMARK_MEASUREMENT_TEMPLATE.csv) пуст: измерения не выполнены.

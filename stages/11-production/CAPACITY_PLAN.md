# Capacity planning — измерения сначала, масштабирование потом

[Production](PRODUCTION_ARCHITECTURE.md) · [Эксперименты R10](../10-evaluation/BENCHMARK_PROTOCOL.md) · [Экономика R12](../12-economics/README.md).

## Иллюстративные входные сценарии (не требования и не нагрузка реальных пользователей)

| Сценарий | Пользователи | Запросы/раб. день | Часы активности | Peak factor | LLM вызовов/запрос | Документы |
|---|---:|---:|---:|---:|---:|---:|
| PILOT | 10 | 80 | 8 | 4 | 1 | 1000 |
| DEPARTMENT | 50 | 400 | 10 | 5 | 2 | 10000 |
| ENTERPRISE_ILLUSTRATIVE | 200 | 2000 | 12 | 6 | 3 | 100000 |

[Числовые строки с единицами](SIZING_SCENARIOS.csv). Сценарии могут использоваться для R12 sensitivity; их не отождествлять с M2/M4/M5 без согласования бизнеса. Все входы — придуманные плановые предположения.

- Средняя интенсивность = requests/day / (active_hours × 3600); условный пик = средняя × peak_factor. Реальный burst distribution и длительность пика TBD.
- Demand prefill/decode (tokens/s) = peak RPS × model_calls/request × avg input/output tokens/call. Prefill и decoding разные ресурсы; не складывать с measured single-stream tokens/s как одинаковые показатели.
- Объём токенов/день = requests × calls × (input + output). Включать повторные вызовы/timeout/retry отдельно. Измерять prompt retrieval/context, tool calls и длинные хвосты.
- Оценка concurrency ориентировочно L = arrival_rate × mean residence time только для устойчивого режима с подтверждённым средним; p95 нельзя подставлять как mean. При очереди и отказах измерять отдельно.
- Raw vectors GB(10^9) = documents × chunks/doc × dim × bytes/element / 10^9. Copies — гипотеза, не доказанная пригодность конкретного кластера. Не включает HNSW/metadata, payload, WAL, snapshots, temp rebuild, page cache, graph/SQL и бэкапы.
- Source originals GB(10^9) = docs × mean MB(10^6) / 1000. Добавить versions, OCR outputs, backups, audit retention и рост по отдельным измерениям.
- GPU sizing: weights ~ params × quantization bits / 8 (нижняя оценка), KV-cache зависит от layers, heads, dtype, token context и concurrency, плюс runtime workspace, allocator overhead, fragmentation. Фактический VRAM/RAM измерять на разрешённой версии и representative prompt; не выводить количество GPU только из модельного размера.
- N capacity replicas: определить по measured throughput при выбранном latency/error gate; учесть failover capacity и reserve, проверить распределение и узкие места SQL/graph/vector. Для одной GPU лаборатории не обещать HA.
- Для DB: индексы и query plan на версии схемы, размер/кардинальность, cache hit, read/write IOPS, p95, lock waits, backup windows. Исторический проектный источник: [ART-0086](../../sources/mvp/docs/architecture/ALINA_POSTGRESQL_PERFORMANCE_v0.1.md).

Арифметический reference test: [отчёт](SIZING_REFERENCE_REPORT.json) 11/11 PASS — проверка формул на учебных числах, не нагрузочный эксперимент. Фактическая capacity и SLO TBD. Никакого GPU benchmark, обучения или autoscaling в R11.

## Этапы нагрузочного выбора

1. Утвердить workload/peak/p95 и допустимый отказ. Фиксировать input/output length distribution, quality set и scope.
2. Сравнить candidate local model servers на том же железе/model/prompt — cold/warm, batching, queue, p50/p95 TTFT и full timing, tokens/s, VRAM, CPU, errors/timeout.
3. Раздельно измерить ingestion/OCR, retrieval/graph and SQL, then full E2E; записывать successful and failed counts и времена.
4. Определить safe capacity, квоты, backpressure, headroom and fault load; рассчитать ₽/accepted answer. Не ослаблять ACL для ускорения.
5. Если одна нода или Compose выдерживают согласованный уровень доступны дешевле, не добавлять Kubernetes без отдельной причины.

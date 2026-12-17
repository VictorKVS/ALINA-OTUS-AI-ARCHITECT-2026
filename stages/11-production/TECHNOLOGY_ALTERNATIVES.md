# Технологический радар и условия выбора

[Production](PRODUCTION_ARCHITECTURE.md) · [R04 ADR register](../04-decisions/ADR_REGISTER.csv) · [Sizing](CAPACITY_PLAN.md). Это уточнение существующих ADR-кандидатов, не утверждение новых решений.

| Проблема | Кандидат | Альтернатива / почему не default | Проверка решения |
|---|---|---|---|
| Orchestration | Ограниченный stateful graph / LangGraph | Custom FSM для малой цепочки; alternative workflows для сложных integration | Retry/recovery, state trace, budget constraints |
| Store | PostgreSQL authority + vector/graph projection | PostgreSQL+vector only: simpler operations; separate stores only if graph improves quality | Recall/citation/path, p95, consistency, backup/TCO |
| Serving | Local pinned Ollama/llama.cpp pilot | vLLM/SGLang GPU serving after compatibility and load; no hosted API by default | Model license/support, quality, TTFT, VRAM, throughput, ops |
| Deployment | Compose/VM for small on-prem | Kubernetes if measurable scaling/rollout/failure domain need; managed/serverless convenient elsewhere but dependency/egress/limits/accelerator and data-class issues | Clean deployment, operator time, recovery, cost |
| Sync versus EDA | Sync bounded query + durable async ingestion/index | Fully synchronous ingestion simpler but long tasks block; full EDA adds replay/ordering overhead | queue, duplicate event, idempotent state, latency |
| Tenant | Dedicated logical/physical isolation where sensitivity requires | Shared multi-tenant SaaS only after scope-aware cache/index/policy and tenant negative tests; not proven by R10 | cross-tenant graph/cache/log tests; cost and threat model |
| Hybrid/multi-cloud | Single on-prem control boundary | Other site/cloud only approved classification/routes, separate authority/DR agreement and measured transfer costs | no forbidden egress, restoration, residency and support |
| Privacy | Data minimization, scope, local model, review | Federated learning / DP only if separate validated need; trade-off utility and privacy; no blanket compliance claim | rights, leakage, approved privacy/utility experiment |
| Governance | Review + immutable version tuple | Automatic promotion forbidden; auto signals can open review only | release/revoke, reviewer receipt, drift and rollback |
| Observability | Local OTel/metrics/traces + protected audit candidate | Simpler structured logs at pilot; audit is not sampled telemetry | trace completeness, overhead, minimization, no egress |

Technology radar status: historical stack tested in limited M1, new components PROPOSED/SPIKE. No claim current compatibility or tool version. Before choosing: source documentation/license, fixed version, threat model, experiment, cost and approved ADR.

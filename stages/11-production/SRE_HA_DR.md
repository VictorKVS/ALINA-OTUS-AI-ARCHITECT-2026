# SRE, Observability, HA/DR и операционные процедуры

[Production](PRODUCTION_ARCHITECTURE.md) · [Recovery sequence](views/OPS-03.md) · [Quality and load](../10-evaluation/BENCHMARK_PROTOCOL.md) · [Gate](OPERATION_GATES.csv).

## SLI → SLO → error budget
[Реестр SLO/SLI](SLO_CANDIDATES.csv) описывает предложенные метрики, знаменатели, владельцев и требуемые evidence. Все числовые SLO для производительности/доступности/RPO/RTO TBD после business impact и испытаний, не SLA. Quality/privacy oracle из R03 сохраняет candidate targets. Ошибка policy или unauthorized disclosure — critical stop, не разрешённая трата error budget.
 
Сервисный measured availability: eligible requests correctly served / eligible requests; корректный policy refusal — допустимый ответ отдельной категории; ошибки/timeout counted, не скрывать failed requests; agreed exclusions/workload class/window. Error budget = (1 − SLO) × eligible count; burn rate = observed bad fraction / allowed bad fraction, применять после подтверждения SLO. Time-based availability и request-based не смешивать. HTTP 200 сам по себе не означает корректную AI-выдачу.

## Наблюдаемость
Корреляция request id, trace id, tenant opaque id, component, policy decision code, KB/config version, latency, result type, resource usage и review/receipt ID. Metrics: request rate/errors/duration by class, queue length/age, tokens & TTFT, CPU/GPU/memory, ingestion backlog, DB latency and locks, cache/replica lag, index version mismatch, auth deny counts, audit delivery failures, quality sampling/drift. Avoid high-cardinality labels (document/user raw IDs), no raw prompts, protected documents, secrets, access tokens. OTel candidate collector + Prometheus/Grafana + local tracing/Jaeger or approved equivalents; SIEM only minimized authorized events. No telemetry automatically leaves perimeter. Protect audit receipts separately, detect gap and tamper; retention policy TBD. Distinguish metric, log, trace, durable security evidence.

## HA and DR
M2 single node and backup can support learning/pilot with accepted downtime; not HA. M4 candidates redundant ingress/workers/model service, DB replication only if validated with authoritative ACL and failover semantics, explicit failure domains; separate backup media/identity and restore tests. Separate model serving, worker pool, SQL, graph/vector limits; readiness blocks routing while dependency/epoch unavailable. Liveness does not restart healthy slow inference. Autoscale bounded queue/latency against SLA and compute budget, admission control first. HA avoids some failure; backup/DR addresses corruption/loss, not interchangeable.

Backup authoritative metadata/ACL, source originals/version, policy/revoke journal, review receipts, audit, manifests/config and model artifact references; derivative graph/index recoverable by versioned rebuild. Coordinated checkpoint or replay watermark; verify source hashes, schema/version, retention, authorization, encrypted storage and restore path. Restore test in isolated namespace, no automatic destructive operations. Record data loss RPO (actual latest consistent checkpoint/event) and RTO (time to recover validated service), not just copy completion; after restore reassess current revocation epoch, do not resurrect denied content. Rebuild projections with current policy, acceptance A/B and safe staged reopen. If unclear remain closed.

## Incident runbooks (proposed)
| Incident | First response (authorized operator) | Acceptance before reopening |
|---|---|---|
| PDP down or stale policy | Stop affected admissions/output, page IAM owner, no allow fallback | Current policy recovered + negative and positive ACL tests |
| Missing citation / critical wrong answer | Stop affected release, quarantine tuple, record minimized event | Reviewer exact source/semantic gate, corrected test and approved release |
| GPU overload / OOM | Stop new heavy jobs, bounded queue/cancel; no external API fallback | Model resource + latency tests, safe retry policy and quotas |
| Data corruption / unexpected version | Isolate affected namespace; authorized restore and reindex | Hash/epoch, scoped result tests and recorded RPO/RTO |
| Missing audit receipt or unauthorized disclosure | Fail closed where gate required, triage and contain, preserve evidence under approved process | Incident owner+ИБ review, evidence, recovery and change decision |
| Failed rollout | Halt promotion; previous non-revoked compatible tuple or remain closed | Valid signature/schema/policy, smoke and targeted regression |

R11 does not run chaos drills, alerts, SIEM, backup or restore. Operators/SLAs not assigned, RACI candidate below.

[Функциональные роли](OPERATING_ROLES.csv) · [Открытые runtime checks](../10-evaluation/SECURITY_QUALIFICATION_GAPS.csv).

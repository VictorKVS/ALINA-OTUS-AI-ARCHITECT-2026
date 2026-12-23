# EXP-19 — Verified Streaming
Status: IMPLEMENTED_BASELINE / TEST_PENDING / NOT_QUALIFIED
Base: docs/r18-teacher-review-closure. TR-04A (P2_AFTER_DEFENSE).
## ADR-EXP-19-001 — PROPOSED
Choose buffered verified output over raw LLM token streaming. Preserve R18 deterministic grounding and JSON route. Compare A: JSON, B: verified SSE, C: safe fixed progress events plus verified SSE (C not implemented).
References for verification: [WHATWG SSE](https://html.spec.whatwg.org/multipage/server-sent-events.html), [NIST SP 800-207](https://csrc.nist.gov/pubs/sp/800/207/final), [RFC 6750](https://www.rfc-editor.org/rfc/rfc6750), [Python HTTP server](https://docs.python.org/3/library/http.server.html). Detailed source review pending.
## Implementation evidence
- 33b2ef4398abcf6c60135abb6bb176482f8115f5: r19_stream.py, bounded 256 KiB serialized buffer, 128-character chunks, explicit source projection.
- 06d077de22b938207675a2956023833cc6dcb56a: r19_security_gate.py, session and all traced context ACL checks.
- db997f6a11add0f0e54a3455a6a7758f8474a6c3: r19_http.py, POST /api/ask/stream, loopback only.
## Traceability and planned acceptance
| Test | Requirement | Acceptance |
|---|---|---|
| ST-01 | SR-FR-02 | Supported response reconstructed |
| ST-02 | SR-NFR-02 | Unauthorized request denied before executor |
| ST-03 | SR-FR-13 | Injection cannot publish unsupported facts |
| ST-04 | SR-NFR-02 | Restricted content absent |
| ST-05 | SR-FR-13 | Invalid source rejected |
| ST-06 | SR-NFR-05 | Model failure safe |
| ST-07 | SR-NFR-02 | Checker failure denies |
| ST-08 | SR-NFR-05 | Disconnect terminates writing |
| ST-09 | SR-NFR-02 | Session/ACL revocation stops subsequent content |
| ST-10 | SR-NFR-02 | Request isolation; concurrency deferred until supported |
| ST-11 | SR-FR-02 | Answer and projected source equivalence to JSON |
| ST-12 | SR-NFR-05 | Buffer overflow rejected |
| ST-13 | SR-FR-02/13 | R18 regression passes |
| ST-14 | SR-NFR-02 | No sensitive logging |
All tests NOT_RUN. Compare TTFT, total latency, p95, RAM, model calls, authorization checks. Use synthetic data and local services.
## Known limitations
Single-threaded HTTPServer; session registry not qualified for concurrent use; ACL check/write race; sent bytes cannot be recalled. R18 store uses temporary tables and a single connection, so external concurrent revocation is not demonstrated. Trace completeness relies on R18 integration. Empty trace currently fails closed and needs safe abstention regression. SSE source projection intentionally differs from JSON. HTTP telemetry and early status variant pending. No industrial readiness claim. Economics unchanged.
## Next
Unit tests, HTTP integration, local live service tests, comparative benchmark, evidence, root diary and registry updates.


## EXP-19.05 — 2026-12-22 controlled HTTP gate
24/24 PASS, 4.537 s, tested commit 3d04453; evidence commit 2296d48. Combined log hash independently verified. Runner defects resolved in user run. LangChainPendingDeprecationWarning tracked for compatibility review. Controlled executor only; live GraphRAG, concurrency, prompt injection and qualification pending. Decision: proceed to live integration. Economics unchanged.


## EXP-19.06 — bounded live gate
3/3 PASS, 21/21 predicates, tested commit 5bea5ed. See reviews/EXP-19/evidence/LIVE_FINAL_RESULT.md. Environment restored with pinned direct dependencies in isolated Windows venv. Prior failures retained; test questions aligned with existing bounded grammar, not a general language fix. Sequential only; qualification pending. Next variant C and regression.


## EXP-19.07 controlled acceptance
34/34 PASS; DEF-EXP19-PRG-001 closed. Fixed acknowledgement before execution, checked content after gate. See reviews/EXP-19/evidence/PROGRESS_FINAL_RESULT.md. Live A/B/C pending; no industrial qualification.

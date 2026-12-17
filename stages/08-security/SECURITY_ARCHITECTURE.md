# Реализация Security by Design: проект и evidence

[Модель угроз](THREAT_MODEL.md) · [Контрольные меры](SECURITY_CONTROL_REGISTER.csv) · [Кейсы](SECURITY_TEST_PLAN.csv) · [ADR](../04-decisions/ADR_NAVIGATION.md) · [Главная](../../README.md).

| Слой | Минимальная граница M1/M2 | Целевая доработка |
|---|---|---|
| Identity / access | Server identity, closed contract, deny by default, A/B | IdP/MFA по согласованному профилю, tenant isolation, secrets lifecycle M4 |
| Data ingestion | Hash, quarantine candidates, limits, exact locator | Изолированный worker, coverage/format validation и controlled import M2 |
| Knowledge/RAG | Authoritative source ACL, scoped query, reject unknown lineage | Pre/post per-edge checks, safe summary/cache, concurrent revoke M2/M3 |
| LLM / tools | Локальный inference, ограниченный workflow, no policy decision by LLM | Allowed tools/bindings, scoped side effects, resource quota and egress tests M3/M4 |
| Output | Evidence validation, refusal, final authorization | Atomic output/revoke gate, independent review, signed approval M3 |
| Audit / build | Ограниченный trace и historical hash manifests | Durable reduced audit, SBOM/signature, isolated backups and restore M4 |
| FULL export | Не входит в M1 | Scope-level and member-level check, approval, provenance M5 |

### Критический путь технической приёмки

1. Авторитетная policy + server identity before read. Сравнить principal/tenant/action/purpose/resource epoch.
2. Перепроверить ACL всех необходимых ресурсов: node, edge, evidence, chunk, hidden intermediate path, derived summary/cache. Проекции не authoritative.
3. Tool gate проверяет identity, allowlist, schema, budget и side-effect mandate независимо от LLM.
4. Validator проверяет факты, цитаты, версию, конфликт и final policy; ошибка возвращает закрытый ответ без protected payload.
5. Для выпуска знаний — отдельная maker/checker проверка с receipt на exact digest и действующим правом; CAS/outbox и отзыв на authoritative store.
6. Audit хранит только разрешённые поля, correlation ID, result и необходимые receipts; при отказе обязательной защиты — safe fail. Реальный retention, masking и integrity требуют отдельного теста.

### Исторические механизмы

[ART-0019 demo authentication](../../sources/demo/docs/defense/M1_BASELINE_20261213-164109-021531/source_snapshot/demo_auth.py) · [ART-0029 policy](../../sources/demo/docs/defense/M1_BASELINE_20261213-164109-021531/source_snapshot/demo_policy.py) · [ART-0030 HTTP](../../sources/demo/docs/defense/M1_BASELINE_20261213-164109-021531/source_snapshot/demo_secure_http.py) · [ART-0040 ACL](../../sources/demo/docs/defense/M1_BASELINE_20261213-164109-021531/source_snapshot/e2e_acl_registry.py) · [ART-0041 retrieval](../../sources/demo/docs/defense/M1_BASELINE_20261213-164109-021531/source_snapshot/e2e_secure_retrieval.py) · [ART-0042 secure workflow](../../sources/demo/docs/defense/M1_BASELINE_20261213-164109-021531/source_snapshot/e2e_secure_workflow.py) · [ART-0034 telemetry](../../sources/demo/docs/defense/M1_BASELINE_20261213-164109-021531/source_snapshot/demo_telemetry.py). Это static source trace и исторические отчёты, ни один из этих модулей здесь не запускался.

### Результаты R08

**13/13 PASS** независимой учебной реализации: [код](reference/security_reference_checks.py) · [отчёт](reference/SECURITY_REFERENCE_REPORT.json). Проверены synthetic permit/deny, пересечение оснований, tenant, epoch, PDP unavailable, unknown action, tool schema, maker-checker exact digest, safe denial output и reduced event allowlist. Reference app не использует БД/LLM/HTTP, не тестирует реальную race, переиспользование сессий или политику ALINA; не выдавать за независимую security qualification. R07 15/15 отдельно. Новые runtime [SEC-TC](SECURITY_TEST_PLAN.csv) имеют статус NOT_RUN.

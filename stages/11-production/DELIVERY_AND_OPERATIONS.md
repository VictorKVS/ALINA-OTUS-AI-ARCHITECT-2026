# IaC, CI/CD, DevSecOps и эксплуатационный выпуск

[Production](PRODUCTION_ARCHITECTURE.md) · [DevSecOps G0–G7](../08-security/DEVSECOPS_GATES.md) · [OPS-02](views/OPS-02.md) · [R10 qualification gaps](../10-evaluation/QUALIFICATION_GAPS.csv).

## Репозиторий и окружения

Dev / isolated integration / staging / prod, разные DB/credentials/roles, production data не копируется без отдельного согласования. Защитить main, изменения via reviewed PR + linked SR/ADR/test/receipt. Branch policy, signed commits/tags и provenance кандидаты, факт подписи не заявлен. Configuration as code, version pinned images/models/dependencies by digest; no :latest for qualified release. Secrets supplied via isolated secret manager/least privilege; не в git, pipeline logs, screenshots или manifest. Infra state зашифрован и access controlled, reviewed IaC plan до apply, backout. Compose — кандидат простой M2; для M4 VM/Compose or Kubernetes, manifests/Helm or IaC chosen after benchmark and operational readiness. No generated runnable production YAML, поскольку неизвестны topology, IP, secret lifecycle, SLO, storage class и версии.

## Pipeline (проект процессов, не запущенный CI)

| Gate | Action | Stop conditions | Evidence |
|---|---|---|---|
| G0 | scope/RTM, ADR, risk | нет согласованных границ | requirement digest, reviewer |
| G1 | static, unit/negative, secret, SCA/license | unmet tests, secret, untriaged blocker | sanitized logs, exact tool/version/rules |
| G2 | build from lock/digest; SBOM; image scan; sign provenance/manifest | unverifiable dependency/model, signature missing, unknown policy | hashed SBOM, artifact digest, signatures |
| G3 | disposable integration, schema, ACL/injection/egress, failure checks | any policy leak, unresolved baseline | case IDs, run receipt, cleanup |
| G4 | model/prompt/RAG/KB evaluation + maker-checker | failed criteria, unsupported critical evidence, invalid reviewer | release tuple, eval, reviewer receipt |
| G5 | stage/canary, SLO, restore, operator drill | no RTO/RPO, unacceptable errors, no incident plan | benchmarks, drill and owner sign-off |
| G6 | FULL domain acceptance | missing professional/scoped export criteria | independent receipts, residual-risk decision |
| G7 | submission or public distribution as separate artifact | rights/privacy/secret review missing | sanitized own manifest + explicit authorization |

Suggested selection, not installed: pytest; Semgrep/Bandit; Gitleaks; pip-audit/Trivy; CycloneDX SBOM; internal registry/signing service; GitHub Actions/GitLab CI with isolated runners. Pin actual versions and rule sets, scan offline mirror controlled by owner; independent rerun on clean image. Security waiver only explicit signed scoped risk decision with expiry and compensating controls, no silent automatic PASS, never waive unapproved disclosure.

Promote identical signed artifact, not rebuild from mutable source after acceptance. Schema migrations expand→migrate→contract, compatibility window and reconciled rollback. DB restore not default rollback when data changed; evaluate restore loss and policy epoch, avoid revocation resurrection. Stop traffic and use previous approved compatible release only, or fail closed. No auto-deploy to actual user machines.

## API как продукт и эксплуатационная документация

OpenAPI/versioned contracts, consumer contract tests, server-derived auth, scoped service identities, rate/budget/error semantics, deprecation window agreed with consumer, usage metrics without raw data. Publish developer quickstart only after security review. Webhook/event contract includes idempotency, replay and DLQ semantics; read-only adapter by default, side effect requires scope/approval.

Шаблон [операционных gate](OPERATION_GATES.csv) и [проектные проверки](../10-evaluation/QUALIFICATION_MATRIX.csv). Gate acceptance only by actual receipts, current status PROPOSED.

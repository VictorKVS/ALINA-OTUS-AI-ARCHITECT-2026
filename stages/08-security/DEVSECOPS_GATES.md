# DevSecOps и gate публикации

[Модель угроз](THREAT_MODEL.md) · [ТЗ](../04-decisions/TECHNICAL_SPECIFICATION.md) · [Production](../11-production/README.md) · [Главная](../../README.md).

## Приёмочные барьеры по зрелости

| Gate | Минимальный критерий | Evidence |
|---|---|---|
| G0 — требования | Утверждённые SR/NFR, threat register, owners, applicable scope | RTM, ADR и согласование |
| G1 — source | Контракты, code review, SAST, secret scan, SCA/licenses, unit negative tests | Версии tools, exit codes, findings triage |
| G2 — build | Pinned image/dependencies/model; SBOM, integrity/signature, container scan | Hash, signed provenance, SBOM и отчёт scan |
| G3 — integration | Интеграционные positive/negative, ACL и отказ, prompt/tool, egress, policy outage | Конфигурация, TC results, sanitized receipts |
| G4 — M3 release | Independent reviewer, versioned KB/config, concurrent revoke, release gate | Review receipt, digest, failure/race tests |
| G5 — M4 operation | Load, resource/latency SLO, backup/restore, audit integrity, incident runbook | Benchmarks, recovery report, operator drill |
| G6 — M5 FULL | Qualify role/commission/forecast/export, независимая оценка | Отдельная приёмка и residual-risk sign-off |
| G7 — public submission | Content and rights review; секреты/закрытые данные исключены, presentation/README verified | Явное согласование владельца, sanitized package manifest |

Предлагаемые инструменты для выбора: Semgrep/Bandit (SAST), Gitleaks (secret), pip-audit/Trivy (dependencies/images), CycloneDX (SBOM), policy и negative pytest. Конкретную версию, лицензию, правила, scope и exit code зафиксировать перед использованием; их перечисление не означает установку, исполнение или нулевой риск.

## Не допускать публичную публикацию до проверки

- Ни .env, API key, credentials, внутренние документы, реальный ПДн или private URL с доступом; изображения/JSON/logs проверяются на скрытые данные.
- Проверка права на исходники, модели, иллюстрации и тестовые наборы; отделить оригинальный неизменный private evidence от публичного sanitized export. Не изменять архив для сокрытия дефекта; новый release имеет собственный manifest.
- Пересмотреть недоступные ранние оригиналы и ссылочную целостность; реальный репозиторий не обновлять автоматически.
- Утверждение/исключение residual risk уполномоченным владельцем после доказательств, с датой, планом remediation и сроком.

Пока все gate-пункты требуют review, ни один не объявлен принятым. Формирование хеш-манифеста частного кандидата не является разрешением на публикацию.

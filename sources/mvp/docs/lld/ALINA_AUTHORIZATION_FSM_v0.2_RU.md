> Восстановленная редакция после DEF-BUILD-003.
> Статус: RECONSTRUCTED_REVIEW_REQUIRED.
> Побайтовое совпадение с первоначальной
> редакцией не подтверждено.
> Независимая квалификация: NOT_PERFORMED.

# Формальная модель авторизации ALINA

ID: ALINA-AUTH-FSM-002.
Версия: 0.2.0.
Статус: PROPOSED.

Компоненты: CMP01, CMP02, CMP17.
Алгоритмы: CMP01-ALG04, CMP01-ALG05.

## Назначение

Управление жизненным циклом
доверенного разрешения.

## Формальная модель

M = (S, E, delta, s0, F).

S — восемь состояний.
E — восемь событий.
delta — частичная функция переходов.
s0 — CANDIDATE.

Терминальные состояния:
REJECTED, EXPIRED, REVOKED, CONSUMED.

Недопустимые переходы блокируются.

## Диаграмма состояний

```mermaid
stateDiagram-v2
    [*] --> CANDIDATE
    ACTIVE --> CONSUMED: CONSUME
    ACTIVE --> EXPIRED: EXPIRE
    ACTIVE --> REVOKED: REVOKE
    AUDIT_PENDING --> VERIFIED: AUDIT_CONFIRMED
    AUDIT_PENDING --> EXPIRED: EXPIRE
    AUDIT_PENDING --> REJECTED: REJECT
    AUDIT_PENDING --> REVOKED: REVOKE
    CANDIDATE --> EXPIRED: EXPIRE
    CANDIDATE --> REJECTED: REJECT
    CANDIDATE --> REVOKED: REVOKE
    CANDIDATE --> AUDIT_PENDING: SUBMIT
    VERIFIED --> ACTIVE: ACTIVATE
    VERIFIED --> EXPIRED: EXPIRE
    VERIFIED --> REJECTED: REJECT
    VERIFIED --> REVOKED: REVOKE
```

## Таблица переходов

| Состояние | Событие | Результат | Предикаты |
|---|---|---|---|
| ACTIVE | CONSUME | CONSUMED | identity_verified, explicit_allow, tenant_matches, scope_matches, digest_matches, revision_current, epoch_current, not_expired, durable_audit_verified, atomic_job_commit |
| ACTIVE | EXPIRE | EXPIRED | expiration_verified |
| ACTIVE | REVOKE | REVOKED | revocation_verified |
| AUDIT_PENDING | AUDIT_CONFIRMED | VERIFIED | durable_audit_verified, receipt_matches, revision_current, epoch_current, not_expired |
| AUDIT_PENDING | EXPIRE | EXPIRED | expiration_verified |
| AUDIT_PENDING | REJECT | REJECTED | rejection_verified |
| AUDIT_PENDING | REVOKE | REVOKED | revocation_verified |
| CANDIDATE | EXPIRE | EXPIRED | expiration_verified |
| CANDIDATE | REJECT | REJECTED | rejection_verified |
| CANDIDATE | REVOKE | REVOKED | revocation_verified |
| CANDIDATE | SUBMIT | AUDIT_PENDING | identity_verified, explicit_allow, tenant_matches, scope_matches, digest_matches, revision_current, epoch_current, not_expired |
| VERIFIED | ACTIVATE | ACTIVE | identity_verified, explicit_allow, tenant_matches, scope_matches, digest_matches, revision_current, epoch_current, not_expired, durable_audit_verified |
| VERIFIED | EXPIRE | EXPIRED | expiration_verified |
| VERIFIED | REJECT | REJECTED | rejection_verified |
| VERIFIED | REVOKE | REVOKED | revocation_verified |

## Временная действительность

issued_at <= now < expires_at.

Сохранённое состояние ACTIVE
не является достаточным доказательством
действительного права доступа.

## Математическое обоснование

N = sum(3 ** k_i).

Переходов: 15.
Комбинаций: 85569.
Допустимых комбинаций: 15.
Заблокированных комбинаций: 85554.

## Испытания

FSM STRUCTURAL GATE: PASS.
SYNTHETIC GUARD GATE: PASS.
TEMPORAL TESTS: 9/9.

## Доказательства

evidence/authorization-fsm-v02/

SHA256 манифеста:

ce3ab831dbb21f935d04de353120f7bcf9165503723b752ce953e325cfed1fb7

## Архитектурные основания

ADR-ALINA-CMP01-003.
ADR-ALINA-CMP01-004.
ADR-ALINA-CMP01-005.
AUTH_EVIDENCE_DESIGN_RTM_v0.1.csv.

## Источники

Hopcroft, Motwani, Ullman.
Introduction to Automata Theory,
Languages, and Computation.

David Harel. Statecharts, 1987.

Leslie Lamport. Specifying Systems, 2002.

Amir Pnueli.
The Temporal Logic of Programs, 1977.

https://www.omg.org/spec/UML/2.5.1/

Точная трассировка разделов: PENDING.

## Ограничения

Предикаты синтетические.
Независимый оракул отсутствует.
Реальный CMP02 и CMP17 не интегрированы.
Конкурентность не проверена.
Синхронизация часов не проверена.
Рендеринг Mermaid не проверен.

Промышленный допуск: BLOCKED.

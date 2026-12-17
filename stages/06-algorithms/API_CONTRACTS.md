# API и контракты данных — проект R06

[LLD](DETAILED_DESIGN.md) · [Альбом](../05-architecture/ARCHITECTURE_ALBUM.md) · [ТЗ](../04-decisions/TECHNICAL_SPECIFICATION.md) · [Главная](../../README.md).

## Три уровня контрактов

| Уровень | Что зафиксировано |
|---|---|
| Исторические domain ports | 18 LLD методов + 4 FULL из ART-0091, внутренние проектные интерфейсы |
| Исторический JSON контракт | [ART-0038](../../sources/demo/docs/defense/M1_BASELINE_20261213-164109-021531/source_snapshot/docs/architecture/contracts/alina-core-draft.schema.json), не изменён |
| HTTP | [Статические path literals](HTTP_SURFACE_REVIEW.csv) в Python, не OpenAPI и не live discovery |
| R06 | [22 candidate ports](contracts/DOMAIN_PORTS_CANDIDATE.json), поля и отрицательные границы |

Исторический demo HTTP adapter ART-0030: в review описан loopback POST /api/ask, server-side Bearer identity и закрытый request с question. Это ограниченный сценарий, не контракт всех CMP и не описание FastAPI core. Источники: [ART-0030](../../sources/demo/docs/defense/M1_BASELINE_20261213-164109-021531/source_snapshot/demo_secure_http.py) · [ART-0092](../../sources/audit/SECURE_E2E_REVIEW.md). Фактические статус-коды, headers, body limits и ошибки проверить на этапе 09/10.

## Общий внутренний envelope-кандидат

[Trusted context schema](contracts/trusted_context.schema.json) — principal, tenant, purpose, policy revision, epoch, trace. Формируется сервером после аутентификации. Схема не гарантирует происхождение контекста: это обеспечивает middleware/PDP.

[Result envelope schema](contracts/result_envelope.schema.json) — OK с payload либо закрытая ошибка без payload. Необязательный receipt должен быть безопасным для адресата. Предметные payload names — кандидаты, точные типы, обязательность, nullability, версия, совместимость и сериализация требуют допроектирования. JSON Schema прочитана только как JSON, без metaschema и runtime payload; не заменять оригинальную схему.

При deny не выдавать секреты, закрытую версию, путь или факт существования ресурса. Роль не принимается из свободного поля запроса. Для защищённого результата повторная policy проверка и журнал до выдачи; для release/revoke — согласованный atomic gate.

## Версии и приёмка

Фиксировать версии схем, моделей, source revision, policy epoch, graph/index revision, config hash и независимое решение; immutable version refs вместо implicit latest. Изменение контракта → impact TZ/SRS/ADR/views/code/test → повторная приёмка.

[34 приёмочных случая](../03-requirements/ACCEPTANCE_CASES.csv) и [алгоритмы](ALGORITHM_REGISTER.csv). Проверки positive/negative schema, неизвестных полей, scope/версия/epoch, лимитов, timeout, idempotency и prohibited output. В R06 новые тесты NOT_RUN. OpenAPI, полный набор subject schemas и проверка контрактов на стенде остаются открытыми.

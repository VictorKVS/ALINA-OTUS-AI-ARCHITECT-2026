# 09 — Реализация MVP и запуск ALINA

**R09 — исполняемый демонстрационный комплект-кандидат, не Production.** 2026-12-16T16:59:26.021510+03:00.

[Главная](../../README.md) · [Quickstart](QUICKSTART.md) · [Сценарий защиты](DEMO_SCENARIO.md) · [Архитектура](../05-architecture/ARCHITECTURE_ALBUM.md) · [LLD](../06-algorithms/DETAILED_DESIGN.md) · [Безопасность](../08-security/README.md) · [Дневники архитектора](../../ARCHITECT_DIARY.md) и [разработчика](../../DEVELOPMENT_DIARY.md).

## Три отдельных исполняемых/исторических контура

| Контур | Статус и назначение |
|---|---|
| M1 E2E | Исторические 14/14, отдельные CMP04 15/15, реальные локальные модели/временные DB. Не перезапущен в R09. |
| M1 defense site | Локальный статический обзор: архивный HTML, схемы/доказательства. Это не работа retrieval. |
| Studio V04 | Отдельная лаборатория извлечения знаний и составления черновика agent package; проверка offline и отдельный запуск UI. Не заменяет M1 E2E, не доказывает полноценный agent execution или обучение. |

Архив M1: [ART-0002](../../sources/demo/docs/defense/M1_BASELINE_20261213-164109-021531/M1_DEFENSE.md) · [ART-0013](../../sources/demo/docs/defense/M1_BASELINE_20261213-164109-021531/evidence/m1_final_report.json) · [ART-0003](../../sources/demo/docs/defense/M1_BASELINE_20261213-164109-021531/M1_TRACEABILITY.md). Studio: [ART-0046](../../sources/demo/releases/ALINA_STUDIO_V04_20261213-214327-395211/README.md) · [ART-0048](../../sources/demo/releases/ALINA_STUDIO_V04_20261213-214327-395211/ALINA_KNOWLEDGE_STUDIO_V04.py) · [ART-0061](../../sources/demo/releases/ALINA_STUDIO_V04_20261213-214327-395211/evidence/studio_v04_acceptance_report.json). Site: [ART-0065](../../sources/demo/docs/defense/ALINA_SITE_M1_20261213-165340-338390/index.html).

## R09: фактическая проверка состава

- [M1 baseline](M1_BASELINE_PREFLIGHT.csv): 12/12 хешей совпали с литералами frozen retest; prior CMP04 matches expected: True.
- [Preflight](M1_RUNTIME_PREFLIGHT.json): Python, наличие пакетов/команд, исходная .env только проверена по существованию, никаких секретов не считано/скопировано; сервисы не опрашивались. Наличие пакета не доказывает version compatibility.
- [Studio deterministic tests](STUDIO_OFFLINE_REPORT.json): status=PASS; 26/26 PASS. Это результат фактических функций frozen Studio, не игрушечные R07/R08 checks, не реальный inference. Оригинальный main() не вызван; отдельный процесс с копией source и запретом вызова Ollama через module function. Не утверждаем OS-level sandbox.
- [Launcher](launch/ALINA_DEMO_LAUNCH.py) и [config](launch/LAUNCH_CONFIG.json): обёртка проверяет SHA256 и работает в новой внешней runtime-папке; исходники и дневники архивных проектов не изменяет целенаправленно. Live Studio только по явной команде, loopback; model/training paths не вызываются автоматически.

## Запуск и ограничения

[QUICKSTART.md](QUICKSTART.md) — четыре явно разных режима: offline-test, static site, Studio preview без модели, Studio live с уже установленной локальной моделью. Offline UI не симулирует LLM, анализ недоступен. Live Studio не имеет промышленной авторизации, только localhost и синтетические данные; обёртка отключает training/validation POST. Обёртка не является sandbox; не размещать на общедоступном IP или использовать с закрытым содержимым. Локальный Ollama должен быть доверенным и настроенным оператором; отсутствие egress не доказано.

M1 retest требует отдельной подготовленной локальной тестовой инфраструктуры (Docker services, PostgreSQL/Neo4j/Qdrant и Ollama Qwen3/BGE-M3, версии Python-зависимостей, prior CMP04 report и оригинальные .env). Не запускать против production stores. Исходный retest [ART-0017](../../sources/demo/docs/defense/M1_BASELINE_20261213-164109-021531/source_snapshot/ALINA_M1_FINAL_RETEST_2.py) использует CWD, временные DB/graph/vector объекты и пишет внешний дневник; поэтому R09 не запускает его автоматически. Для преподавателя сначала показать воспроизводимый Studio и отдельно исторический M1; фактическое повторение M1 и cleanup — этап 10 после согласованного изолированного стенда.

Важно: runtime папки создаются вне кандидата и не входят в замороженный manifest. Для архивирования нового evidence создать новую ревизию после проверки безопасности содержимого.

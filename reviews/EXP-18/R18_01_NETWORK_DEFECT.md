# DEF-R18-01 — Docker 29: host TCP недоступен при внутренней сети

22.12.2026. Источник: консоль владельца Windows, Docker Compose v5.6.1, Docker CLI 29.9.2, коммит fa1cd75. Факты: локальные модели qwen3:8b и bge-m3:latest найдены; pins/pip check PASS, 13/13 unit/HTTP PASS; контейнеры alina-r18 Running, но PORTS содержал только внутренние 5432/tcp, 7687/tcp, 6333/tcp. Живой runner 7 раз ожидал сервисы, после чего завершился ConnectionTimeout / FAILED. Путь отчёта: evidence/20261222T190437913863Z/R18_LIVE_REPORT.json; файл ещё не получен для независимой сверки SHA.

Причина-кандидат: все контейнеры подключены только к internal bridge, Docker 29 может не публиковать порты при такой конфигурации. Совпадает с [Moby discussion #53256](https://github.com/moby/moby/discussions/53256). Официальное [описание Docker Desktop networking](https://docs.docker.com/desktop/features/networking/) подтверждает использование host loopback binding для host-side клиента. Точная первопричина считается подтверждённой после повторного запуска.

Решение: отдельный обычный bridge проекта, неизменные loopback bindings, ACL, секреты и версии образов. Альтернативы: перенос runner в контейнер и дополнительный адаптер Ollama либо отдельная host-network схема; отклонены для текущего узкого MVP из-за дополнительной сложности. Обычная bridge-сеть не является запретом egress: автономный режим требует отдельной сетевой политики/контролируемого отключения сети; не заявлять air-gap по этому тесту.

При миграции: down только alina-r18 без -v; сохраняются именованные тома и .env. Другие проекты не трогать. Добавлены проверки фактического Compose port mapping, TCP и безопасная диагностика стадии соединения. Локально YAML, compileall, TCP positive (три временных loopback listener) и negative (подмена socket с таймаутом) PASS. Docker/PowerShell повторно не запускались в текущей среде. G18-01/02 OPEN.

Критерий: фактические три mapping 127.0.0.1:25432/27687/26333, TCP PASS, затем R18_LIVE_REPORT.json и SHA-256. Связь: TR-01, SR-FR-18, SR-NFR-09, ADR-SUB-04-10. Ответственный: владелец проекта.

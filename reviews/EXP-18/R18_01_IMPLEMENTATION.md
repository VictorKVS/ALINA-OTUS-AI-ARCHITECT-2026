# R18.1 — доступный и воспроизводимый MVP GraphRAG (TR-01)

Дата: 22.12.2026. Состояние: IMPLEMENTED_CANDIDATE / LIVE_NOT_RUN. Ответственный: владелец проекта. [План](CHANGE_PLAN.md) · [MVP](../../mvp/graphrag/README.md).

## Обоснование и архитектурное решение

Исходный снимок содержит ACL, Qdrant/Neo4j retrieval, LangGraph, верификатор и E2E, однако legacy HTTP импортирует отсутствующие demo_acl_registry и demo_secure_workflow. Исторический runner использует локальные пути, .env, prior CMP04 и набор хешей; часть ожидаемых хешей не совпадает с текущей архивной копией (например demo_grounded_answer.py). Нельзя просто выдать старый runner за повторяемую сборку.

Решение: отдельный рабочий каталог с сохранением исторических файлов, точная копия шести исходников, явный HTTP executor, адаптер к выделенному стенду и тестовая фикстура. [Происхождение](../../mvp/graphrag/SOURCE_ORIGINS.json). Адаптер не заявляется как байт-идентичный старому M1. Ссылки: SR-FR-02/06/09/10/13/18, SR-NFR-02/09; ADR-SUB-04-01/03/04/05/07/08/10 остаются кандидатами; это решение о реализации узкого учебного среза, а не изменённая FULL архитектура.

```mermaid
flowchart LR
 U[HTTP loopback / A B] --> P[SessionRegistry + ACL]
 P --> S[LangGraph StateGraph]
 S --> Q[Qdrant seed]
 Q --> G[Neo4j authorized expansion]
 G --> E[PostgreSQL ACL and evidence]
 E --> V[CMP13 grounded answer]
 V --> U
 S --> L[Ollama local intent and embeddings]
```

Альтернативы: только ссылка на архив (не воспроизводимо); переписать всё (не соответствует цели); отдельный адаптер (выбран). Риск: непроверенный реальный контейнерный запуск/Windows, доступность портов и моделей, зависимость от локальных драйверов, отсутствие полной SBOM, concurrency, live telemetry и общего корпуса. Риски явно остаются открыты.

## Проверки

- Установлены в отдельном Python 3.12 Linux виртуальном окружении четыре прямых pinned пакета. pip check PASS, compileall PASS. Полный freeze Linux сохранён; Windows lock предстоит снять.
- Проверены существование OCI manifest и digest всех трёх выбранных образов ответом Docker Registry HTTP 200; образы ещё не скачивались/запускались. Compose YAML проверен статически, Docker Compose CLI в текущем окружении отсутствует.
- Реальные LangGraph, HTTP loopback, ACL, grounding и тестовые подмены хранилищ/model: 13/13 PASS; [лог](R18_01_TEST_REPORT.txt). Это не runtime GraphRAG с Neo4j/Qdrant и не повтор M1.
- Новый live runner добавлен как подготовка следующего этапа, с заранее заданными позитивным/негативным/отзывным oracle и cleanup. G18-01/02 ещё OPEN / NOT_RUN.
- G18-03 экономика не менялась в этом шаге. G18-04 закрывается после реальных прогонов и согласования.

Следующий шаг: владелец получает ветку, выполняет локальную диагностику и запускает Compose + live runner по README. При FAIL сохранить новый evidence, анализировать причину; не подменять проверку подгонкой значений.

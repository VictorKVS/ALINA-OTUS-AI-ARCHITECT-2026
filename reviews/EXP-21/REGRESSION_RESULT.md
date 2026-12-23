# EXP-21.02 — результат единой регрессии ALINA

23.12.2026. **PASS_CONTROLLED / NOT_QUALIFIED**. Пользовательский Windows прогон на `c69600e5cce4feb4f75da94c2cef428155c33ae4`, Python 3.10.11. [Исходные файлы](evidence/regression-20261223/). SHA-256 REGRESSION_REPORT.json независимо вычислен: `e4a9dbb404f938c936d0a9e5b02e18b8404c2a7bc06d1854f173df688a979340`, совпадает с SHA256.txt. COMMIT.txt соответствует проверенному head; TRACKED_STATUS.txt = CLEAN_TRACKED (только tracked files; не независимая аттестация машины). Файлы сохранены без преобразования байтов.

| Набор | PASS / ожидается |
|---|---:|
| R18 core | 13/13 |
| R19 HTTP | 9/9 |
| R19 progress | 10/10 |
| R19 stream/gate | 15/15 |
| R20 judge | 10/10 |
| R20 prompt | 12/12 |
| R21 adversarial | 7/7 |
| Всего | **76/76** |

76 уникальных test IDs, все PASS; counts по каждому модулю совпали с expected/discovered, loader_errors=0, fixture_errors пусто. Зависимости: LangGraph 0.6.11, psycopg 3.2.13, neo4j 5.28.2, qdrant-client 1.15.1. Синтетическое хранилище/заглушка модели, реальные loopback маршруты JSON/SSE и LangGraph, 0 вызовов Ollama/живых БД в этом прогоне. Это одна версия, не сумма исторических live и offline наборов.

Новые 7 проверок: одинаковый запрос разрешённой/запрещённой роли на трёх HTTP маршрутах; injection suffix; лишнее поле, malformed JSON/SSE, неверная сущность модели; превышение scope retrieval до LLM; синтетические маркеры не опубликованы при контролируемой ошибке/захвате журналов. ST-13 PASS_CONTROLLED; ST-03, ST-14 и R19-GAP-01/03 остаются PARTIAL. ST08 реальный disconnect и ST09 конкурентная внешняя revocation не доказаны; JG06 независимая экспертная оценка не выполнена. TR-01–03/04A/04B остаются в зарегистрированных статусах ожидания преподавателя. Нет production qualification, clean machine deployment, доказанного air-gap или коммерческого пилота.

Далее: [карта сдачи](MVP_DELIVERY_FOCUS.md), согласование требований/схем с реальным MVP, устранение только критических несоответствий, сверка документов и демонстрации. Новые функции не добавлялись.

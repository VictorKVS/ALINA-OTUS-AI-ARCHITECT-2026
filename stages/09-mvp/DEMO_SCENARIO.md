# Сценарий демонстрации преподавателю (7–10 минут, проект)

[Главная](../../README.md) · [Quickstart](QUICKSTART.md) · [MVP обзор](MVP_IMPLEMENTATION.md) · [Результаты испытаний](../10-evaluation/README.md).

| Время | Показываем | Доказательство/оговорка |
|---|---|---|
| 0–1 | Задача и 7 BA | README → паспорт → BRD |
| 1–2 | M1 vs FULL | C4 L2 и scope matrix, 22 CMP с 9 tested subset |
| 2–3 | Архитектурная безопасность | DFD, deny-by-default, lineage и final gate |
| 3–4 | Исторический M1 | Site или M1 report 14/14, CMP04 отдельные 15/15, public query 0.8 s не SLA |
| 4–5 | Реальный offline запуск Studio | STUDIO_OFFLINE_REPORT: PASS 26/26 на момент R09; повторить при защите |
| 5–7 | Studio UI и при доступном Ollama синтетический пример | Черновик evidence, algorithms/meanings/relations, trace; production auth и утверждённые знания не доказаны |
| 7–8 | Roadmap M2–M5 | Ограничения, развитие, отдельно экономика и готовность |
| 8–10 | Выводы и вопросы | Трассировка, эксперименты, почему GraphRAG не всегда нужен, security gates |

В live UI используйте предлагаемый учебный фрагмент из оригинального Studio, а не реальные корпоративные сведения. Если модель недоступна — честно отметить, показать offline test и исторические screenshots. [Home](../../sources/demo/releases/ALINA_STUDIO_V04_20261213-214327-395211/evidence/01_home.png) · [Knowledge](../../sources/demo/releases/ALINA_STUDIO_V04_20261213-214327-395211/evidence/02_knowledge.png) · [Trace](../../sources/demo/releases/ALINA_STUDIO_V04_20261213-214327-395211/evidence/03_trace.png) · [Agent](../../sources/demo/releases/ALINA_STUDIO_V04_20261213-214327-395211/evidence/04_agent.png) · [Models/training](../../sources/demo/releases/ALINA_STUDIO_V04_20261213-214327-395211/evidence/05_models_training.png). Эти картинки подтверждают только прошлый UI snapshot, не текущий render, не обучение или запуск агента.

# ALINA — Architecture Defense

**Виктор Куличенко · OTUS AI Architect 2026**

[← Главная проекта](../../README.md) | [Видеозащита](https://github.com/VictorKVS/ALINA-OTUS-AI-ARCHITECT-2026/releases/tag/v1.0.0-otus)

> Дополнение к выпуску R17. Научно-технические предложения не означают реализацию или промышленную квалификацию.

## Маршрут защиты

| Раздел | Материал |
|---|---|
| 01 | [Основной доклад по слайдам](../../stages/14-defense/DEFENSE_GUIDE.md) |
| 02 | [Архитектурный альбом](../../stages/05-architecture/ARCHITECTURE_ALBUM.md) |
| 03 | [Алгоритмы и контракты](../../stages/06-algorithms/README.md) |
| 04 | [Инженерия знаний](../../stages/07-knowledge/README.md) |
| 05 | [Безопасность](../../stages/08-security/README.md) |
| 06 | [Испытания и evidence](../../stages/10-evaluation/README.md) |
| 07 | [Промышленная архитектура](../../stages/11-production/README.md) |
| 08 | [Экономика и FinOps](../../stages/12-economics/README.md) |
| 09 | [Покрытие OTUS](../../stages/13-otus/OTUS_COVERAGE_MATRIX.csv) |
| 10 | [Вопросы преподавателя](../../stages/13-otus/TEACHER_DEFENSE_QUESTIONS.md) |
| 11 | [Итоговое заключение](../../stages/15-retrospective/FINAL_CONCLUSION.md) |

## Целевая концепция Enterprise Agent Factory

```mermaid
flowchart LR
 A[Бизнес-цели] --> B[Инженерия знаний]
 B --> C[Проектирование агента]
 C --> D[Экспериментальная оценка]
 D --> E{Допуск экспертом}
 E -->|Да| F[Эксплуатация]
 E -->|Нет| C
 F --> G[Наблюдаемость]
 G --> D
```

Схема представляет перспективный замкнутый контур управления качеством, а не реализованный целиком MVP.

## Расширение альбома

Научно-техническая речь версии 0.4, математические модели, словарь архитектора и исследовательская программа подлежат отдельному переносу и проверке. Пока доступны исходные материалы R17 по ссылкам выше.

[← Главная проекта](../../README.md)

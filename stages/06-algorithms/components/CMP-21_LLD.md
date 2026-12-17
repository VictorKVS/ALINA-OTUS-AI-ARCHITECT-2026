# CMP-21 — Forecast/Backtesting: детальное проектирование

[LLD](../DETAILED_DESIGN.md) · [Карточка R05](../../05-architecture/components/CMP-21.md) · [ТЗ](../../04-decisions/TECHNICAL_SPECIFICATION.md) · [Контракты](../API_CONTRACTS.md) · [Главная](../../../README.md).

**Статус:** проектный LLD-кандидат; исторический scope M1 FULL_DESIGN; цель M5.

- SR-FR-21 / TZ-CAND-FR-21; тест TC-FR-21 (NOT_RUN).
- ALG-CAND-21; логический порт PORT-CAND-21.
- ADR: [ADR-SUB-04-12](../../04-decisions/adr/ADR-SUB-04-12.md).

## 1. Исторический интерфейс и алгоритм

**backtest(data,cutoff,model) → temporal split metrics**. Источник: [ART-0091](../../../sources/audit/ARCHITECTURE_IMPLEMENTATION_REVIEW.md); FULL_DERIVED_DETAIL_CANDIDATE.

Алгоритм: Проверить время доступности данных; temporal split, fitting только на прошлом, проверить прогноз, сохранить split manifest.

Исторический оракул: FULL-T21: temporal availability. Не заменять исторические TZ-T/FULL-T новым TC-FR.

## 2. Альтернативы и сложность

Random split против temporal/walk-forward; второй нужен при прогнозе.

**Аналитическая сложность, не benchmark:** O(W×train_cost+predict_cost) по W окнам; сортировка O(N log N) если нужна.

## 3. Контракт и отказ

- Поля входа-кандидата: dataset_ref,availability_cutoff,model_ref.
- Поля результата-кандидата: forecast,temporal_metrics,split_manifest.
- Trusted context формируется сервером, а не клиентом.
- Требование: Регистрировать прогноз, горизонты, допущения и тестировать на данных, доступных на момент прогноза..
- Отрицательный оракул: Утечка будущих данных или нарушение временной границы делает тест недействительным..
- Версии, типы, размерность, обязательность и фактические payload уточнить по оригинальным схемам.

## 4. Исходный код и доказательства

- Нет подтверждённого кандидата кода в замороженном M1; контракт проектный.

Полный [инвентарь файлов](../CODE_FILE_INVENTORY.csv) и [деклараций AST](../CODE_SYMBOL_INVENTORY.csv). Ссылки на файл и обнаружение декларации не доказывают реализацию исторического метода или его семантику.

## 5. Испытания и ограничения

FULL-T21: temporal leakage, baseline, timestamp и uncertainty.

Историческое evidence/пробел: FULL проект; исполнение не подтверждено. Новые тесты, benchmark и квалификация не выполнены.

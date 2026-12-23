# Правила единой трассировки

[Главная](README.md)

Для каждого существенного решения: OTUS-Uxx → BUS/REQ/NFR → ADR → C4/DFD/Sequence → CMP/ALG/API/DATA → файл/коммит → TEST → Evidence (SHA-256) → вывод → запись в обоих дневниках.

Идентификаторы действия одинаковы в обоих дневниках. Новая запись добавляется; историю не переписываем. В рабочей RTM фиксируются ссылки на конкретные артефакты, статус, критерий и версия. В FULL-проекте без реализации указывается DESIGN_ONLY и план будущей проверки. Не применимая тема получает аргументированный NOT_APPLICABLE. UNKNOWN не является PASS.

Копирование подтверждает только наличие и совпадение байтов в момент сборки. Оно не подтверждает качество, безопасность, соответствие нормативам или подлинность исторических протоколов.

## Обязательные поля последующих записей
- ID, дата, задача, требования, источник и версия.
- Архитектор: решение, альтернативы, основание, риски, ADR, схема, критерий.
- Разработчик: файл/коммит, изменения, тест, результат, хеш доказательства, ограничения.
- Оба: общий ID, взаимная ссылка, ответственный и следующий шаг.

Файлы sources/ являются историческими копиями: не изменять ради исправления ссылок, переносить актуальные версии отдельно после экспертизы. Ссылки внутри исходных исторических документов могут указывать на отсутствующие в пакете файлы.

## EXP-19 — TR-04A
[Досье](reviews/EXP-19/README.md) → [ADR](reviews/EXP-19/ADR-EXP-19-001.md) → [RTM](reviews/EXP-19/RTM.csv) → [результаты](reviews/EXP-19/BENCHMARK_ANALYSIS.md) → [доказательства](reviews/EXP-19/evidence/benchmark-20261223/) → EXP-19.09 в обоих дневниках. Частичная верификация MVP, преподаватель не подтвердил. Изменяемые рабочие документы и новые доказательства учитываются в локальном манифесте EXP-19, исходный SHA256SUMS.txt остаётся историческим снимком сборки, не актуальным хешем всей ветки.

## EXP-20 — TR-04B
[Протокол/ADR](reviews/EXP-20/README.md) → [RTM](reviews/EXP-20/RTM.csv) → [синтетический набор](reviews/EXP-20/JUDGE_CALIBRATION.json) → [offline evidence](reviews/EXP-20/evidence/OFFLINE_RESULT.txt). Live, human agreement и prompt comparison пока NOT_RUN. Манифест новых файлов: [SHA256SUMS](reviews/EXP-20/SHA256SUMS.txt).

EXP-20.02: [калибровка](reviews/EXP-20/CALIBRATION_RESULT.md) → [PC protocol](reviews/EXP-20/PROMPT_PROTOCOL.md) → [RTM](reviews/EXP-20/RTM.csv). JG01–05 PASS_PILOT, JG06 pending, prompt live not run.

EXP-20.03: [результат](reviews/EXP-20/PROMPT_RESULT.md) → [RTM](reviews/EXP-20/RTM.csv) → [исходные доказательства](reviews/EXP-20/evidence/prompts-20261223/). PC02 PASS_BOUNDED, PC03 PARTIAL, JG06 pending. P0 baseline сохранен; EXP-21 аудит.

## EXP-21 — интегральный аудит
[План](reviews/EXP-21/README.md) → [матрица](reviews/EXP-21/AUDIT_MATRIX.csv) → [precheck](reviews/EXP-21/evidence/RUNNER_PRECHECK.txt). 76 контролируемых тестов NOT_RUN, остальное PLANNED/PENDING. Исторический manifest EXP-20 соответствует предыдущей версии 2e4ee11, новый [manifest](reviews/EXP-21/SHA256SUMS.txt) описывает этот этап.

EXP-21.02: [76/76 controlled PASS](reviews/EXP-21/REGRESSION_RESULT.md) → [исходные evidence](reviews/EXP-21/evidence/regression-20261223/) → [матрица аудита](reviews/EXP-21/AUDIT_MATRIX.csv) → [приоритеты передачи](reviews/EXP-21/MVP_DELIVERY_FOCUS.md). ST13 PASS_CONTROLLED, ST03/ST14 и JG06 не закрыты. [Agent Lab](stages/11-production/AGENT_LAB_CONCEPT.md) DESIGN_ONLY / POST_DEFENSE, связан с существующими CMP; не условие сдачи. Исторические манифесты описывают соответствующие commit snapshots.

EXP-21.03: [сверка фактической архитектуры](reviews/EXP-21/MVP_ARCHITECTURE_AUDIT.md) → [34 SR](reviews/EXP-21/MVP_REQUIREMENT_EVIDENCE.csv) → [17 угроз](reviews/EXP-21/MVP_SECURITY_EVIDENCE.csv) → [демонстрация](stages/14-defense/DEMO_CURRENT_MVP.md) → [чек-лист](stages/14-defense/DEFENSE_CHECKLIST.md). Проектные и архивные матрицы сохранены, новая сверка не означает полной квалификации. Исторический R14 slide trace — снимок, не актуализация PPTX.

EXP-21.04: [единый пакет преподавателю](stages/14-defense/TEACHER_PACKET.md) → [доклад](stages/14-defense/DEFENSE_CURRENT_TALK.md) → [актуальный запуск](stages/14-defense/DEMO_CURRENT_MVP.md) → [чек-лист](stages/14-defense/DEFENSE_CHECKLIST.md). Исходный отзыв/реестр статусов сохраняются; повторная проверка не означает согласование. Исторический релиз, PPTX и видео не изменены.

# Управление данными, знаниями и обучением

[Информационный проект](INFORMATION_ARCHITECTURE.md) · [Правила качества](DATA_QUALITY_RULES.csv) · [План оценивания](KNOWLEDGE_EVALUATION.md) · [Главная](../../README.md).

## Раздельные назначения корпуса

| Набор | Назначение | Доступ/контроль |
|---|---|---|
| SOURCE | Оригиналы, только разрешённые для ingestion | Источник, редакция, право, лицензия, classification |
| KNOWLEDGE_CANDIDATE | Извлечённые блоки, связи, claims | Не утверждённые факты, provenance и ACL |
| RELEASED_KB | Независимо проверенная версия знаний | Reviewer, manifest и scope |
| DEV | Подбор chunk, retrieval, prompt/RAG profile | Group-aware split, фиксирование конфигураций |
| TEST | Независимая sealed assessment | Не доступен optimizer; метрики и версии по протоколу |
| TRAIN | Отдельный допустимый обучающий корпус | Права, лицензия, редактирование, цель, approval, независимые holdout |
| DEMO_SYNTHETIC | Минимальная демонстрация и reference tests | NOT_FOR_TRAINING, не реальные персональные данные |

Разбиение по source family/group ID (включая редакции, near-duplicates) до чанкинга; для прогноза по времени доступности, а не только дате события. TRAIN/DEV/TEST не смешивать. Нельзя считать retrieval KB автоматически допустимым к обучению. При отзыве источника проверить derived index, кэш, summary, пакеты и разрешение повторного использования; если модель обучена на отозванном содержимом, отдельное решение о её выводе/переобучении, не обещать удаление влияния простым удалением записи.

## Историческая Studio V04

[ART-0052 training preflight inventory](../../sources/demo/releases/ALINA_STUDIO_V04_20261213-214327-395211/training_preflight_inventory.json) · [ART-0062 SYNTHETIC_TEST_DATASET_NOT_FOR_TRAINING](../../sources/demo/releases/ALINA_STUDIO_V04_20261213-214327-395211/evidence/SYNTHETIC_TEST_DATASET_NOT_FOR_TRAINING.json) · [ART-0059 agent draft synthetic](../../sources/demo/releases/ALINA_STUDIO_V04_20261213-214327-395211/evidence/agent_draft_synthetic.json) · [ART-0060 analysis synthetic](../../sources/demo/releases/ALINA_STUDIO_V04_20261213-214327-395211/evidence/analysis_synthetic.json). Проверены хеши файлов, не семантика каждой строки датасета. Статус обучения и его качество не подтверждены. Замороженные файлы не используются для запуска reference checks.

## Как подготовить профессионального агента (M3–M5, проект)

1. Определить роль, бизнес-процесс и критерий эффективности.
2. Собрать разрешённые источники и экспертные методы; проверить качество и происхождение.
3. Подготовить версионные KB и профиль retrieval, prompt и allowed tools.
4. Независимо оценить draft на sealed TEST; отклонить неподтверждённое.
5. Закрепить approved manifest; ограничить agent scope, refresh/rollback/revoke.
6. Рассматривать обучение только после доказанного пробела baseline, отдельно с модельной, data и security экспертизой.

[Шаблон manifest](DATASET_MANIFEST_TEMPLATE.json) предназначен для заполнения, не является зарегистрированным реальным датасетом. Все владельцы, ставки, data retention и права согласовать до реальной работы.

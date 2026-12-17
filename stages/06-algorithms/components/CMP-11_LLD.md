# CMP-11 — Prompt Designer: детальное проектирование

[LLD](../DETAILED_DESIGN.md) · [Карточка R05](../../05-architecture/components/CMP-11.md) · [ТЗ](../../04-decisions/TECHNICAL_SPECIFICATION.md) · [Контракты](../API_CONTRACTS.md) · [Главная](../../../README.md).

**Статус:** проектный LLD-кандидат; исторический scope M1 DESIGN_ONLY; цель M3.

- SR-FR-11 / TZ-CAND-FR-11; тест TC-FR-11 (NOT_RUN).
- ALG-CAND-11; логический порт PORT-CAND-11.
- ADR: [ADR-SUB-04-06](../../04-decisions/adr/ADR-SUB-04-06.md) · [ADR-SUB-04-08](../../04-decisions/adr/ADR-SUB-04-08.md).

## 1. Исторический интерфейс и алгоритм

**propose_prompt(requirement, kb, ctx) → PromptTemplateVersion**. Источник: [ART-0091](../../../sources/audit/ARCHITECTURE_IMPLEMENTATION_REVIEW.md); HISTORICAL_LLD_CANDIDATE.

Алгоритм: compose approved instructions separate from untrusted data; validate slots and allowed tools; hash canonical version; status CANDIDATE

Исторический оракул: TZ-T09/T14: input cannot alter tools. Не заменять исторические TZ-T/FULL-T новым TC-FR.

## 2. Альтернативы и сложность

Свободный prompt против versioned template со slots; второй контролирует tools и drift.

**Аналитическая сложность, не benchmark:** O(L) проверки и hash L символов плюс оценочные вызовы.

## 3. Контракт и отказ

- Поля входа-кандидата: agent_requirement,kb_version_ref,approved_template_ref.
- Поля результата-кандидата: prompt_version,allowed_tools,digest,status.
- Trusted context формируется сервером, а не клиентом.
- Требование: Хранить версионированный prompt с назначением, профилем, ограничениями и критериями оценки..
- Отрицательный оракул: Неутверждённая или несовместимая версия не выпускается..
- Версии, типы, размерность, обязательность и фактические payload уточнить по оригинальным схемам.

## 4. Исходный код и доказательства

- Нет подтверждённого кандидата кода в замороженном M1; контракт проектный.

Полный [инвентарь файлов](../CODE_FILE_INVENTORY.csv) и [деклараций AST](../CODE_SYMBOL_INVENTORY.csv). Ссылки на файл и обнаружение декларации не доказывают реализацию исторического метода или его семантику.

## 5. Испытания и ограничения

Невалидный slot, injection, отсутствие review, версия.

Историческое evidence/пробел: Не подтверждено исполнением M1. Новые тесты, benchmark и квалификация не выполнены.

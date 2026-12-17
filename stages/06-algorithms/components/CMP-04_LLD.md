# CMP-04 — Multimodal Parser: детальное проектирование

[LLD](../DETAILED_DESIGN.md) · [Карточка R05](../../05-architecture/components/CMP-04.md) · [ТЗ](../../04-decisions/TECHNICAL_SPECIFICATION.md) · [Контракты](../API_CONTRACTS.md) · [Главная](../../../README.md).

**Статус:** проектный LLD-кандидат; исторический scope M1 M1_TESTED_SUBSET; цель M2.

- SR-FR-04 / TZ-CAND-FR-04; тест TC-FR-04 (NOT_RUN).
- ALG-CAND-04; логический порт PORT-CAND-04.
- ADR: [ADR-SUB-04-02](../../04-decisions/adr/ADR-SUB-04-02.md) · [ADR-SUB-04-11](../../04-decisions/adr/ADR-SUB-04-11.md).

## 1. Исторический интерфейс и алгоритм

**parse(source, profile, ctx) → ContentBlock[], coverage**. Источник: [ART-0091](../../../sources/audit/ARCHITECTURE_IMPLEMENTATION_REVIEW.md); HISTORICAL_LLD_CANDIDATE.

Алгоритм: validate type by content; iterate each page/region; text-first if usable, else OCR; bounded worker; record missing/blank distinction

Исторический оракул: TZ-T02: mixed PDF no double/omitted page; no execution. Не заменять исторические TZ-T/FULL-T новым TC-FR.

## 2. Альтернативы и сложность

OCR всех страниц против text-first+selective OCR; экономит ресурсы при проверенном coverage.

**Аналитическая сложность, не benchmark:** O(P) проход P страниц плюс стоимость OCR изображений, зависящая от размера/модели.

## 3. Контракт и отказ

- Поля входа-кандидата: source_version_ref,parser_profile.
- Поля результата-кандидата: content_blocks,coverage,defects.
- Trusted context формируется сервером, а не клиентом.
- Требование: Извлекать текст PDF/TXT/MD и поддерживаемого скана с проверяемым локатором и версией..
- Отрицательный оракул: Повреждённый или неподдерживаемый вход помещается в карантин/отклоняется, без фиктивного текста..
- Версии, типы, размерность, обязательность и фактические payload уточнить по оригинальным схемам.

## 4. Исходный код и доказательства

- [ART-0020](../../../sources/demo/docs/defense/M1_BASELINE_20261213-164109-021531/source_snapshot/demo_cmp04_m1_en.py): STATIC_DECLARATIONS_FOUND; 18 AST declarations. Примеры: sha, error, fixture_source, block, parse_text.
- [ART-0021](../../../sources/demo/docs/defense/M1_BASELINE_20261213-164109-021531/source_snapshot/demo_cmp04_ocr_en/ocr.ps1): FILE_LINK_ONLY_OR_NO_DECLARATIONS; 0 AST declarations. Нет доказанной привязки метода.
- [ART-0022](../../../sources/demo/docs/defense/M1_BASELINE_20261213-164109-021531/source_snapshot/demo_cmp04_ocr_en/ocr.py): STATIC_DECLARATIONS_FOUND; 1 AST declarations. Примеры: recognize_pdf.

Полный [инвентарь файлов](../CODE_FILE_INVENTORY.csv) и [деклараций AST](../CODE_SYMBOL_INVENTORY.csv). Ссылки на файл и обнаружение декларации не доказывают реализацию исторического метода или его семантику.

## 5. Испытания и ограничения

Раздельные PDF/TXT/MD/en-US OCR, RU+layout, mixed PDF, sandbox. Исторический 15/15 не FULL.

Историческое evidence/пробел: M1-02,03; PARSE-01–15 (ограниченный набор, en-US OCR). Новые тесты, benchmark и квалификация не выполнены.

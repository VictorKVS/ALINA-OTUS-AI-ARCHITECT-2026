# CMP-18 — Source/Model/Build Provenance: детальное проектирование

[LLD](../DETAILED_DESIGN.md) · [Карточка R05](../../05-architecture/components/CMP-18.md) · [ТЗ](../../04-decisions/TECHNICAL_SPECIFICATION.md) · [Контракты](../API_CONTRACTS.md) · [Главная](../../../README.md).

**Статус:** проектный LLD-кандидат; исторический scope M1 PARTIAL; цель M4.

- SR-FR-18 / TZ-CAND-FR-18; тест TC-FR-18 (NOT_RUN).
- ALG-CAND-18; логический порт PORT-CAND-18.
- ADR: [ADR-SUB-04-03](../../04-decisions/adr/ADR-SUB-04-03.md) · [ADR-SUB-04-05](../../04-decisions/adr/ADR-SUB-04-05.md) · [ADR-SUB-04-08](../../04-decisions/adr/ADR-SUB-04-08.md) · [ADR-SUB-04-09](../../04-decisions/adr/ADR-SUB-04-09.md) · [ADR-SUB-04-10](../../04-decisions/adr/ADR-SUB-04-10.md) · [ADR-SUB-04-11](../../04-decisions/adr/ADR-SUB-04-11.md).

## 1. Исторический интерфейс и алгоритм

**attest(artifact,build,ctx) → ProvenanceManifest**. Источник: [ART-0091](../../../sources/audit/ARCHITECTURE_IMPLEMENTATION_REVIEW.md); HISTORICAL_LLD_CANDIDATE.

Алгоритм: hash stable artifacts, pin dependencies/model/license, SBOM and provenance; signature verification at release; never claim a hash proves authorship

Исторический оракул: TZ-T13: modified build/artifact invalidates manifest. Не заменять исторические TZ-T/FULL-T новым TC-FR.

## 2. Альтернативы и сложность

Hash-only против verified signature/provenance; hash не доказывает авторство.

**Аналитическая сложность, не benchmark:** O(B) чтение B байтов + O(D) записей зависимости.

## 3. Контракт и отказ

- Поля входа-кандидата: artifact_refs,build_ref,model_refs,dependency_manifest.
- Поля результата-кандидата: provenance_manifest,sbom_ref,integrity_status.
- Trusted context формируется сервером, а не клиентом.
- Требование: Фиксировать версию источника, модели, конфигурации и сборки для повторяемости результата..
- Отрицательный оракул: Изменение хеша/версии выявляется; непроверенная сборка не утверждается..
- Версии, типы, размерность, обязательность и фактические payload уточнить по оригинальным схемам.

## 4. Исходный код и доказательства

- [ART-0017](../../../sources/demo/docs/defense/M1_BASELINE_20261213-164109-021531/source_snapshot/ALINA_M1_FINAL_RETEST_2.py): STATIC_DECLARATIONS_FOUND; 8 AST declarations. Примеры: sha, norm, dump, candidate, main.
- [ART-0033](../../../sources/demo/docs/defense/M1_BASELINE_20261213-164109-021531/source_snapshot/demo_storage.py): FILE_LINK_ONLY_OR_NO_DECLARATIONS; 0 AST declarations. Нет доказанной привязки метода.

Полный [инвентарь файлов](../CODE_FILE_INVENTORY.csv) и [деклараций AST](../CODE_SYMBOL_INVENTORY.csv). Ссылки на файл и обнаружение декларации не доказывают реализацию исторического метода или его семантику.

## 5. Испытания и ограничения

SBOM, pin, hash failure, signature, лицензии, воспроизводимость.

Историческое evidence/пробел: M1-01,05; PARSE-03. Новые тесты, benchmark и квалификация не выполнены.

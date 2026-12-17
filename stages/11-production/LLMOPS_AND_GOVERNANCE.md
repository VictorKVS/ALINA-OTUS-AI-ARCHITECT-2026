# MLOps, LLMOps и AI Governance

[Production](PRODUCTION_ARCHITECTURE.md) · [Модель данных](../07-knowledge/INFORMATION_ARCHITECTURE.md) · [Dataset governance](../07-knowledge/DATASET_GOVERNANCE.md) · [Quality protocol](../07-knowledge/KNOWLEDGE_EVALUATION.md) · [OPS-04](views/OPS-04.md).

## Управляемые версии и ответственность

- Data owner: классификация/права, source version, provenance, admission/withdrawal. Train eligibility отдельна от права retrieval.
- ML/LLM engineer: модель, digest, family, quantization, tokenizer, serving config, card, licence, evaluation run. Prompt/RAG version — отдельная сущность, не часть модели по умолчанию.
- Reviewer: независимая проверка релизного tuple (model digest, prompt digest, RAG config, KB/index revision, data/eval hash, policy epoch, component build digest). Автор не утверждает свой результат исключительно самостоятельно.
- Service owner + ИБ: решение об эксплуатационном scope, residual risk, approval и отзыв. Администратор не заменяет бизнес-эксперта.

Цепочка: REGISTERED → CANDIDATE → EVALUATED → REVIEW_REQUIRED → APPROVED → STAGED → ACTIVE → REVOKED/RETIRED. Любое несовпадение digest/reviewer/epoch — запрет promotion; active config сменяется только контролируемо. Повторное утверждение после замены зависимостей/данных/модели по impact analysis. Историческая модель M1 не автоматически production model.

## Evaluation и change management

Проверять exact evidence, semantic support и правильность отказов отдельно; gold LC/semantic/relational, temporal split, distinct source families, запрет train/test leakage, по ACL tenant slices. Сначала lexical/vector/hybrid/graph и prompt refinements — если retrieval достигает результата, fine-tuning не обязательна. Если требуется LoRA/SFT — отдельное обоснование, approved TRAIN corpus, licences, holdout, compute budget, reproducible run, quality/security comparison, human gate; не обучать автоматически по feedback. Синтетические наборы NOT_FOR_TRAINING остаются исключёнными. User feedback хранить как заявку на review, не как ground truth.

Shadow → restricted pilot → canary по policy-equivalent cohorts → promote exact digest. На shadow не передавать сведения в другой tenant или внешний API; сравнение только с разрешённым контекстом. Если новые ошибки, unsupported critical claims, deny bypass или degradation: остановить, открыть defect, rollback лишь к совместимому и не отозванному tuple; иначе remain closed. Drift monitoring: входные length/language/query types (агрегаты), distribution retrieval scores и no-answer, acceptance rate, severe policy alarms, model latency/resource. Сравнение с approved baseline, threshold TBD, ручной triage; нет автообучения/автопубликации.

## AI Governance и privacy

Никакого автоматического юридически значимого решения; человек отвечает за итог. Цель, разрешённые источники, версия, uncertainty, citations и review status видимы. Error reporting and correction/withdrawal path. Minimize PII, tenant boundaries, no raw prompt in common logs; отдельный controlled review storage по необходимости. Federated Learning — не нужен для M1/M2, не гарантирует конфиденциальность; если несколько независимых владельцев данных не могут обмениваться ими, отдельный threat model, consent/rights, aggregation/privacy budget, experiment and ADR. Hybrid/multi-cloud тоже требует отдельно разрешённого канала, classification и проверок egress, не default для закрытой ALINA.

[Шаблон release manifest](RELEASE_MANIFEST_TEMPLATE.json) — пустые null entries намеренно; не утверждённый артефакт. Никаких production credentials/личных данных.

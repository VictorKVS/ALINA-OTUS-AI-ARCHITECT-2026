# Дорожная карта M1 → M5 и рабочие пакеты

[Production](PRODUCTION_ARCHITECTURE.md) · [Матрица R10](../10-evaluation/QUALIFICATION_MATRIX.csv) · [Экономика](../12-economics/README.md).

[Реестр WP](WORK_PACKAGE_REGISTER.csv) · [SR/SEC/gaps → WP](MATURITY_TRACE.csv) · [WP → ADR/cost drivers](WP_ADR_COST_TRACE.csv) · [Риски и контроли → WP](CONTROL_MATURITY_TRACE.csv).

Рабочие пакеты являются incremental WBS. У каждого основной accountable function, predecessor, exit evidence, cost scope. Роли не назначены конкретным сотрудникам и ставки не определены. M1 исторический и отдельная учебная сдача SUBMISSION не считаются стоимостью разработки M2–M5. Параллельные работы допускаются только с явно разделёнными interface contract и gate; predecessor означает зависимость финальной приёмки, не запрет раннего spike. M2 policy design обязателен с самого начала, а WP-M2-05 — финальная интеграционная проверка, не позднее включение безопасности.

| WP | Результат | Ответственный профиль | Evidence выхода |
|---|---|---|---|
| WP-M2-01 | Изолированный стенд и совместимый M1 retest | Архитектор + QA | Отдельные DB namespaces, замороженный runner/diff, полный E2E + cleanup; render/contract проверки |
| WP-M2-02 | Реестр документов, ingestion, OCR и карантин | Data engineer | Версии, locator, hash, PDF/TXT/MD и согласованные OCR-профили; отказ corrupted input |
| WP-M2-03 | Авторитетное хранение, индексы и retrieval | Data + RAG engineer | Scoped vector baseline vs hybrid/graph; provenance, rebuild, gold retrieval metrics |
| WP-M2-04 | API, bounded workflow и evidence validation | Backend + LLM engineer | Закрытый API, draft/refusal, лимит и качественная проверка на golden cases |
| WP-M2-05 | ACL, PEP/PDP, egress и negative test baseline | ИБ + backend | A/B leakage matrix, output check, policy outage, egress, access isolation; zero leakage on set |
| WP-M2-06 | Пилот бизнес-эффекта и RAG quality | Product + reviewer | Интервью и согласованный gold set; измерения vs ручной baseline; решение GO/HOLD |
| WP-M3-01 | Версии prompt/RAG и Knowledge/Model release | LLMOps + reviewer | Версии prompt/index/model, независимый eval, train eligibility, candidate→review→approval |
| WP-M3-02 | Жизненный цикл знаний, reviewer и отзыв | Data governance + ИБ | Maker-checker, exact digest, current epoch, crash/race и revoke test |
| WP-M3-03 | Конфигурации агента, scoped knowledge API и tools | Agent engineer + ИБ | Pinned config, tool allowlist, idempotency, approval, blocked revoked version |
| WP-M4-01 | Observability, аудит и эксплуатационные SLO | SRE + ИБ | Correlated safe events, durable receipts, monitoring/alerts, tamper detection |
| WP-M4-02 | Sizing, нагрузка и inference serving | ML platform + SRE | p50/p95/TTFT/throughput/VRAM, quotas, queue/backpressure, cost/accepted answer |
| WP-M4-03 | HA/DR и согласованное восстановление данных | SRE + DBA | Backup/restore on disposable replica; RPO/RTO measured; fail-closed and rebuild |
| WP-M4-04 | Поставочная цепочка, IaC и gated CI/CD | DevSecOps | Pin digest, signed manifest/provenance, dependency/licence/scans, clean rebuild |
| WP-M4-05 | Production rollout, runbooks и FinOps | Service owner + SRE/ИБ | SLO/OLA approved, operator drills, incident/release rollback, acceptance + signed risk decision |
| WP-M5-01 | Профессиональные профили | Product + domain expert | Верифицируемые компетенции и пробелы, independent domain review |
| WP-M5-02 | Экспертная комиссия и разногласия | Domain reviewer | Независимые мнения, evidence, dissent/decision records |
| WP-M5-03 | Прогноз и leakage-free backtesting | ML engineer + expert | Temporal split, as-of knowledge, baseline forecast, recorded hypotheses & metrics |
| WP-M5-04 | Контролируемый экспорт FULL и квалификация | Product + ИБ | Per-member scope/version/review, redaction/export receipt, independent qualification |
| WP-SUB-01 | Комплект преподавателя и проверка прав | Автор + reviewer | Browser smoke, content/rights review, presentation and final teacher walkthrough |

**Вход → выход gate:**

- M2: принять согласованный scope и среду; выполнить WP-M2-01…06; требования с историческим target M1 не считаются закрытыми без полного TC. Нужны baseline проверки security cases, в том числе early_baseline_wp.
- M3: M2 gates приняты; выполнить WP-M3-01…03; дополнить release/revoke и tool controls; split security cases на M2/M3 закрыть только после обеих стадий.
- M4: M3 принят; WP-M4-01…05; проверить устойчивость, supply chain и работу в режиме эксплуатации. Release only after owner/ИБ/SRE authorization, включая решение по остаточным рискам. Для конкретного заказчика возможен промышленный rollout core на M4, но не FULL.
- M5: M4 operational gate; WP-M5-01…04; отдельный domain acceptance, privacy/rights, exit criteria FULL. Не считать обучение обязательной функцией, если качество RAG/prompt удовлетворяет цель.
- SUBMISSION: отдельно проверить browser и право публикации; не заявлять промышленную готовность с учебной презентации.

[MATURITY_TRACE.csv](MATURITY_TRACE.csv) содержит 34 SR/TC, 17 SEC-TC и 9 gaps, сохраняя исходные target и статусы R10. Primary closure WP не означает, что другие WP не реализуют часть контроля. QG-04 требует не только WP-M2-05, но всех соответствующих SEC-TC на последующих стадиях; QG-05 также WP-M4-03; QG-06 также полный clean build; SUBMISSION не закрывает QG-01. 

Для R12 использовать каждую строку WP один раз (часы по ролям + unique infrastructure CAPEX/OPEX); ADR links — объясняющие драйверы, не суммировать повторно один и тот же ресурс. Зависимости и границы проверить с владельцем до оценивания.

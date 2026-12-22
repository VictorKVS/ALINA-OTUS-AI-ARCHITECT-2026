# Бизнес-ценность, unit economics и FinOps

[Смета и TCO](TCO_MODEL.md) · [Эксперименты KPI](../02-business/KPI_AND_EXPERIMENT.md) · [Оценка RAG](../07-knowledge/KNOWLEDGE_EVALUATION.md) · [Sizing](../11-production/SIZING_SCENARIOS.csv).

## 1. Ценность не равна выручке

ALINA рассматривается как внутренний помощник аналитика, не SaaS с автоматически продаваемыми подписками. Гипотеза: меньше активного времени подготовки **принятой** справки при сохранении качества; устранение части ручной работы. Сэкономленные часы имеют ценность, но не становятся денежным потоком, если штат/нагрузка не изменились и высвобождение труда не реализовано. Не монетизировать неподтверждённое снижение риска/штрафов или юридически значимые решения. До пилота — только условная оценка.

| Workload из R11 | Запросы/день | Запросов на задачу | Доля принятых | Часов экономии на принятую | Доля реализуемой экономии | Ставка аналитика ₽/ч |
|---|---:|---:|---:|---:|---:|---:|
| PILOT | 80 | 4 | 65% | 0.35 | 50% | 1400 |
| DEPARTMENT | 400 | 4 | 75% | 0.6 | 65% | 1800 |
| ENTERPRISE_ILLUSTRATIVE | 2000 | 5 | 80% | 0.8 | 75% | 2200 |

Формулы (20 рабочих дней — гипотеза):
- Tasks_attempted = requests/day × days / requests/task; accepted = attempted × acceptance rate. AI запрос не равен принятой справке.
- Valued saving per accepted = saved active hours × loaded analyst rate × realization fraction. Сравнение только с manual baseline эквивалентного качества, включая непринятые задачи.
- Gross monthly productivity value = accepted × valued saving; monthly net = gross − endpoint OPEX.
- OPEX per accepted = monthly OPEX / accepted; если accepted=0 показатель undefined. Break-even operating tasks = ceil(OPEX / valued saving).
- Simple payback (после достижения stage) = cumulative incremental investment / positive monthly net; если net ≤ 0, положительного расчётного потока нет. Не обещание cash payback; без инфляции/discount, налогов и ramp-up. ROI 12m = (gross×12 − OPEX×12 − investment)/investment. Прогноз NPV/IRR не выполнен, ставки дисконтирования не заданы.

Отдельные illustrative сравнения, BASE cost (тыс. ₽/мес):

| Контур | Нагрузка | Принятых задач/мес | Валовая оценка ценности | OPEX | Условная чистая ценность | Payback, мес | Break-even принятых задач/мес |
|---|---|---:|---:|---:|---:|---|---:|
| M2 | PILOT | 260,0 | 64 | 216 | -152 | нет положительного потока | 882 |
| M3 | DEPARTMENT | 1 500,0 | 1 053 | 409 | 644 | 21,6 | 584 |
| M4 | DEPARTMENT | 1 500,0 | 1 053 | 1 067 | -14 | нет положительного потока | 1520 |
| M4 | ENTERPRISE_ILLUSTRATIVE | 6 400,0 | 8 448 | 1 067 | 7 381 | 3,9 | 809 |
| M5 | ENTERPRISE_ILLUSTRATIVE | 6 400,0 | 8 448 | 1 506 | 6 942 | 5,7 | 1141 |

[Все 36 сочетаний](model/results/BENEFIT_SENSITIVITY.csv): 4 endpoints × 3 cost × 3 demand cases. Это sensitivity, а не совместно доказанные capacity/demand; в том числе enterprise нагрузка M4/M5 должна быть подтверждена отдельно. Если результат отрицательный, не скрывать; выбрать меньший scope, проверить более высокую бизнес-ценность, изменить workflow после измерения или HOLD. Нельзя улучшать ROI искусственным уменьшением security/quality gates или включением фиктивной экономии.

## 2. Измерение для подтверждения

- Product: выбрать реальные задачи и контроль, сравнить ручной baseline и assistant, не исключать непринятые/ошибочные, reviewer blind where possible. Measure active minutes, принятие, retraining/support burden, quality/privacy.
- FinOps: месячный реестр CPU/GPU hours, power-meter kWh, storage GB-month, requests/model calls, input/output token counts, reviewer hours, incidents, access scope. Теги по environment, service, model, stage и агрегированному tenant; raw content не логировать.
- Определить business cost per accepted draft: OPEX/accepted count; отдельный marginal cost vs full cost incl investment amortization — не суммировать амортизацию с CAPEX в TCO. cost per 1000 tokens не заменяет бизнес unit. Budget alert thresholds предлагаются после измеренного baseline; hard quotas и отказ безопасны для ИБ.
- Сценарий экономии: smaller/local model если quality gate met, reduced context and chunk design, reuse authorized stable embedding, controlled cache by ACL/version/epoch, batch ingestion, evaluate graph increment vs vector baseline; не ослаблять проверку прав. Measure GPU utilization, queue and avoid idle overprovision. 
- Buy vs rent сравнить только equivalent validated load/license/SLA/egress; on-prem default. GPU-rent price alone not total infrastructure quote.

Решение GO/HOLD по бизнес-пилоту и финансовой модели после интервью, actual rates/quotes, bench, независимой review. Пока инвестиции и выгода не утверждены.

## R18.3 — дополнение для преподавателя

[Коммерческий бизнес-кейс](BUSINESS_CASE_R18.md) раскрывает цену запроса и справки, полную удельную стоимость, break-even, условную окупаемость, реализацию и лишний труд на отказах. Проверка 36/36 исходных сочетаний и 11 новых арифметических тестов. Исходные значения R12 не изменены; пилот и денежный эффект не измерены.


### R18.3 — рыночный срез 22.12.2026 и паспорта формул
[Рыночная чувствительность](MARKET_RESEARCH_R18.md) · [Методические источники и формулы](FORMULA_REGISTER_R18.md). R12 предпосылки сохранены.

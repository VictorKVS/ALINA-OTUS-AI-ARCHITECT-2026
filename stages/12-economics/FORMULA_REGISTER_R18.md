# R18.3 — реестр формул и научно-методических оснований
Дата 22.12.2026. Ссылки проверены по открытым источникам. Автор источника не обязательно первооткрыватель формулы; ниже различены опубликованная методика, элементарное тождество и адаптация автора проекта. Номера формул указаны лишь при проверке оригинала.

## Библиография
- **F01** Joshua D. Kneifel, David Webb. *Life Cycle Costing Manual for the Federal Energy Management Program*, NIST HB 135e2022, 2022, [DOI](https://doi.org/10.6028/NIST.HB.135e2022); [обновление](https://doi.org/10.6028/NIST.HB.135e2022-upd1). §5.1.1, формула (5–1); §6.4.1, формула (6–11), стр. 83 оригинала. Руководство для объектов FEMP; принцип LCC применим к ИТ, нормативные ставки США не переносим.
- **F02** Leland Blank, Anthony Tarquin. *Engineering Economy*, 5th ed., McGraw-Hill. [Гл. 2](https://glencoe.mheducation.com/sites/0072432349/student_view0/chapter2/learning_objectives.html), [гл. 5](https://glencoe.mheducation.com/sites/0072432349/student_view0/chapter5/chapter_overview.html), [гл. 13](https://glencoe.mheducation.com/sites/0072432349/student_view0/chapter13/chapter_overview.html). Официальные материалы издателя; полное печатное издание не проверялось.
- **F03** FinOps Foundation. *FinOps Framework: Unit Economics*, [раздел](https://framework.finops.org/framework/capabilities/unit-economics/). Технические метрики и экономические показатели бизнес-единиц; формулы частных метрик — адаптация ALINA.
- **F04** George E. Dieter, Linda C. Schmidt. *Engineering Design*, 6th ed., дополнительная [гл. 17: Economic Decision Making—Time Value of Money](https://semmedia.mhhe.com/engineering/2021c_dieter6e/dieter6e_additional_chapters/die13299_ch17_001-040.pdf#page=37). Классическая ROI на среднюю годовую прибыль и вложенный капитал; R18 использует явно другую метрику накопленной недисконтированной ценности, не приписывает её авторам.
- **F05** Erik Brynjolfsson, Danielle Li, Lindsey R. Raymond. *Generative AI at Work*, QJE 140(2), 2025, pp. 889–942, [DOI](https://doi.org/10.1093/qje/qjae044). 5172 сотрудников поддержки, в среднем +15% решённых обращений в час. Пример эмпирического измерения производительности, не прогноз эффекта ALINA, не источник коэффициентов R12.
- **F06** HM Treasury. [The Green Book (2026)](https://www.gov.uk/government/publications/the-green-book--2/the-green-book-2026), раздел 6, дисконтирование затрат и выгод. Британская методика общественной оценки; её нормативная ставка не применяется к предприятию РФ.
- **F07** Виктор Куличенко, проект ALINA: [параметры R12](model/ASSUMPTIONS.json), [R18.3](BUSINESS_CASE_R18.md), [рыночные параметры](market_20261222/PRICE_INPUTS.json). Авторские модели, цели и предпосылки, не опубликованные теоремы.

## Паспорт формул
| ID | Формула / смысл | Источник и классификация | Входы и ограничение |
|---|---|---|---|
| EQ-01 | LCC = Σ C_t/(1+d)^t, t=0…N | F01 §5.1.1 (5–1) | C_t — затраты периода, включая инвестиции, остаток со знаком минус; единый горизонт и ставка |
| EQ-02 | TCO36 = I + 36·O | EQ-01 при d=0, постоянном O и нулевой остаточной стоимости; адаптация F07 | ₽; I — накопленная инвестиция R12, O — месячный OPEX после зрелости |
| EQ-03 | NPV = −I + Σ (B_t−O_t)/(1+d)^t | F02 гл. 2,5; F06; собственная запись | B — реализованные денежные выгоды для финансового NPV; в расчёте proxy — экономическая ценность, не cash |
| EQ-04 | r_month=(1+r_year)^(1/12)−1 | F02 гл. 2, эквивалентность сложного процента | эффективная годовая ставка; 15% — тестовое допущение, не рыночная ставка/рекомендация |
| EQ-05 | Payback = min{n: Σ discounted net_t ≥ I}; simple I/net | F01 §6.4.1 (6–11); частный случай d=0, constant net>0 | месяцы, не от начала разработки; при net≤0 отсутствует |
| EQ-06 | ROI_H = (H·net−I)/I | F04 контекст; F07 явная авторская недисконтированная метрика | I>0; не годовой IRR или бухгалтерская ROI |
| EQ-07 | C_query=O/Q; C_brief=O/A; C_full=TCO/(36·A) | F03; адаптация F07 | Q — все запросы, A — принятые справки; 0 → не определено |
| EQ-08 | Q=q·days·adoption; attempts=Q/k; A=attempts·acceptance | F07, определение объёма | k — запросов на попытку; ожидаемые значения, не гарантии |
| EQ-09 | B=A·Δh·rate·realization; F=(attempts−A)·h_fail·rate; net=B−O−F | F07, экономическая декомпозиция; F05 метод эмпирической проверки | Δh — чистая экономия с учётом ревью успешных задач, F — дополнительный труд; нет двойного учёта |
| EQ-10 | BE_attempts=ceil(O/(a·Δh·rate·realization−(1−a)·h_fail·rate)) | F02 гл. 13; адаптация F07 | знаменатель положителен; фиксированный O; операционная, не инвестиционная безубыточность |
| EQ-11 | C_rent=tariff_VM_hour·billable_hours | Правило тарификации поставщика P01/P02; арифметика | ₽/VM-час, вся конфигурация, не отдельно GPU; не включает иные сервисы |
| EQ-12 | C_energy=P_kW·h·facility_factor·tariff_kWh | определение kWh; F01 §5.1 жизненный цикл; F07 модель | средняя измеряемая мощность, коэффициент инфраструктуры; значения условны |
| EQ-13 | rate_proxy=salary_median·loading_factor/productive_hours | F07 расчётный proxy, не налоговая формула | коэффициент 1.2/1.4/1.6 не норматив; база налогообложения не верифицирована, у работодателя запросить фактический ФОТ |
| EQ-14 | PV_36=I+Σ O/(1+r_month)^t | EQ-01/EQ-04 | месяцы 1…36; нулевой остаток; сравнение допустимо только при эквивалентном SLO/security |
| EQ-15 | D_hours=A·Δh·realization; FTE_equivalent=D_hours/productive_hours | F07 | высвобождённая мощность труда, не сокращённый штат |
| EQ-16 | C_expanded=TCO+36·F | F07, аддитивность непересекающихся затрат | только дополнительные затраты непринятых попыток, не дублировать OPEX |

Все формулы и параметры привязаны к расчётным файлам; реальные данные будут регистрироваться отдельно. Функции: business_case.calculate (EQ-02,05–10,15–16), market_20261222.calculate_market (EQ-01,03–04,11–14). Источники цен P01–P05 приведены в PRICE_INPUTS.json.


## Дополнение R18.3-PM.1 — формулы поставщика

[Отдельный реестр PM-EQ-01…09](../02-business/product_management/VENDOR_ECONOMICS_METHOD.md) с источниками OpenStax (Franklin/Graybeal/Cooper, §3.1–3.3, §7.2), Kaplan/Anderson TDABC, SBA, Blank/Tarquin гл.13. Вывод N/P/V/F и авторские адаптации помечены отдельно; исходный R12/R18 реестр сохраняется.

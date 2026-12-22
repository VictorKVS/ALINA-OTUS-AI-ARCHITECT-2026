"""R18.3 — unit economics, SR-NFR-04/06, ADR-SUB-04-11.
Derives existing R12 scenario estimates; no measured ROI, market quote or financial advice.
No external packages, no network. Run from any directory. All arithmetic Decimal.
"""
import csv
import hashlib
import json
from decimal import Decimal as D, ROUND_CEILING, ROUND_HALF_UP
from pathlib import Path

HERE = Path(__file__).resolve().parent
R12 = HERE.parent / "model"
ZERO, ONE = D(0), D(1)
HORIZON = D(36)

def dec(value):
    return D(str(value))

def divide(n, d):
    return n / d if d > 0 else None

def fmt(value):
    if value is None:
        return "UNDEFINED"
    if isinstance(value, D):
        return str(value.quantize(D("0.01"), rounding=ROUND_HALF_UP))
    return value

def calculate(cost, demand, *, adoption=ONE, acceptance=None, realization=None,
              failed_extra_hours=ZERO):
    """Fixed endpoint OPEX; adoption scales request volume, not infrastructure cost.
    Monthly platform cost includes every request; incremental failed-task labor separate.
    Saved hours per accepted brief assumed net of review and rework on that brief.
    """
    factor = dec(adoption)
    ar = dec(demand["acceptance_rate"] if acceptance is None else acceptance)
    rf = dec(demand["realized_fraction"] if realization is None else realization)
    extra = dec(failed_extra_hours)
    rate = dec(demand["analyst_loaded_rub_hour"])
    saved = dec(demand["saved_hours_per_accepted_task"])
    volume = dec(demand["requests_per_day"])
    days = dec(demand["workdays"])
    per_task = dec(demand["requests_per_task"])
    opex = dec(cost["endpoint_opex_rub_month"])
    investment = dec(cost["cumulative_investment_from_M1_rub"])
    if not all(ZERO <= x <= ONE for x in (factor, ar, rf)):
        raise ValueError("adoption, acceptance and realization must be in [0,1]")
    if per_task <= 0 or min(extra, rate, saved, volume, days, opex, investment) < 0:
        raise ValueError("invalid nonnegative parameters / requests per task")
    requests = volume * days * factor
    attempted = requests / per_task
    accepted = attempted * ar
    rejected = attempted - accepted
    hours = accepted * saved
    realized_hours = hours * rf
    unit_value = saved * rf * rate
    gross = realized_hours * rate
    failure_burden = rejected * extra * rate
    net = gross - failure_burden - opex
    tco = investment + HORIZON * opex
    expanded_cost = tco + HORIZON * failure_burden
    net36 = HORIZON * net - investment
    # Effective contribution per attempted task; if <=0, scale cannot cover OPEX.
    contribution = ar * unit_value - (ONE - ar) * extra * rate
    threshold_attempts = (opex / contribution).to_integral_value(rounding=ROUND_CEILING) if contribution > 0 else None
    threshold_accepted = (opex / (contribution / ar)).to_integral_value(rounding=ROUND_CEILING) if contribution > 0 and ar > 0 else None
    return {
        "cost_case":cost["case"], "stage":cost["stage"], "demand_scenario":demand["scenario"],
        "adoption":factor, "acceptance_rate":ar, "realization":rf,
        "requests_month":requests, "attempted_briefs_month":attempted,
        "accepted_briefs_month":accepted, "rejected_briefs_month":rejected,
        "saved_hours_month":hours, "realized_equivalent_hours_month":realized_hours,
        "saved_hours_per_accepted":saved, "loaded_rate_rub_hour":rate,
        "failed_extra_hours_per_rejection":extra,
        "investment_rub":investment, "opex_rub_month":opex,
        "tco_36m_rub":tco, "platform_opex_per_request_rub":divide(opex, requests),
        "platform_opex_per_accepted_brief_rub":divide(opex, accepted),
        "platform_full_cost_per_request_36m_rub":divide(tco, requests * HORIZON),
        "platform_full_cost_per_accepted_brief_36m_rub":divide(tco, accepted * HORIZON),
        "additional_failed_labor_rub_month":failure_burden,
        "expanded_cost_per_accepted_brief_36m_rub":divide(expanded_cost, accepted * HORIZON),
        "realized_value_per_accepted_rub":unit_value,
        "gross_productivity_value_rub_month":gross, "net_monthly_economic_value_rub":net,
        "break_even_attempts_month":threshold_attempts,
        "break_even_accepted_briefs_month":threshold_accepted,
        "payback_months_after_target":divide(investment, net) if net > 0 else None,
        "roi_12m_on_investment_pct":divide((D(12)*net-investment)*100, investment),
        "roi_36m_on_investment_pct":divide(net36*100, investment),
        "net_36m_economic_value_rub":net36,
        "status":"ILLUSTRATIVE_NOT_MEASURED",
    }

def load_inputs(root=R12):
    a = json.loads((root / "ASSUMPTIONS.json").read_text(encoding="utf-8-sig"))
    with (root / "results/MATURITY_COSTS.csv").open(encoding="utf-8-sig", newline="") as f:
        costs = list(csv.DictReader(f, delimiter=";"))
    return costs, a["benefit_scenarios"]

def csv_rows(path, rows):
    with path.open("w", encoding="utf-8-sig", newline="") as f:
        w=csv.DictWriter(f, fieldnames=list(rows[0]), delimiter=";", lineterminator="\n")
        w.writeheader()
        w.writerows({k:fmt(v) for k,v in row.items()} for row in rows)

def main():
    costs, scenarios = load_inputs()
    base_rows=[calculate(c,s) for s in scenarios for c in costs]
    assert len(base_rows)==36
    m4=next(c for c in costs if c["case"]=="BASE" and c["stage"]=="M4")
    enterprise=next(s for s in scenarios if s["scenario"]=="ENTERPRISE_ILLUSTRATIVE")
    stress=[
        {"scenario_label":"R12_BASE", **calculate(m4,enterprise)},
        {"scenario_label":"HALF_ADOPTION_REWORK", **calculate(m4,enterprise,adoption="0.5",
                                  acceptance="0.7",realization="0.5",failed_extra_hours="0.1")},
        {"scenario_label":"LOW_ADOPTION_REWORK", **calculate(m4,enterprise,adoption="0.25",
                                  acceptance="0.6",realization="0.35",failed_extra_hours="0.25")},
        {"scenario_label":"NO_MONETIZED_SAVING", **calculate(m4,enterprise,realization="0")},
    ]
    out=HERE/"results"
    out.mkdir(exist_ok=True)
    csv_rows(out/"UNIT_ECONOMICS_36.csv",base_rows)
    csv_rows(out/"M4_STRESS_CASES.csv",stress)
    with (R12/"results/BENEFIT_SENSITIVITY.csv").open(encoding="utf-8-sig",newline="") as f:
        baseline={(row["cost_case"],row["endpoint"],row["demand_scenario"]):row for row in csv.DictReader(f,delimiter=";")}
    # Cross-check exactly the old R12 output, not just self-consistency.
    keys=set()
    for row in base_rows:
        key=(row["cost_case"],row["stage"],row["demand_scenario"])
        old=baseline[key]; keys.add(key)
        for new_key,old_key in (
            ("requests_month","requests_month"),
            ("accepted_briefs_month","expected_accepted_tasks_month"),
            ("opex_rub_month","endpoint_opex_rub_month"),
            ("gross_productivity_value_rub_month","gross_value_rub_month"),
            ("net_monthly_economic_value_rub","net_value_rub_month"),
            ("net_36m_economic_value_rub","net_value_36m_after_target_rub"),
        ):
            assert row[new_key] == dec(old[old_key]), (key,new_key)
        new=row["payback_months_after_target"]
        old_value=old["payback_months_after_target"]
        assert (new is None and old_value=="NO_POSITIVE_MONTHLY_NET") or (new is not None and abs(new-dec(old_value))<=D("0.005")), key
    assert keys==set(baseline)
    report={
        "status":"PASS", "scope":"ARITHMETIC_AND_R12_RECONCILIATION_ONLY",
        "r12_scenarios_checked":len(keys), "stress_scenarios":len(stress),
        "inputs_sha256":{str(p.relative_to(R12)):hashlib.sha256(p.read_bytes()).hexdigest() for p in (R12/"ASSUMPTIONS.json",R12/"results/MATURITY_COSTS.csv",R12/"results/BENEFIT_SENSITIVITY.csv")},
        "limitations":["No measured productivity or commercial quote", "No validated enterprise capacity", "No discounting, tax, deployment-time or ramp-up cash flow", "Economic value is not cash flow without actual realization"],
    }
    (out/"CALCULATION_REPORT.json").write_text(json.dumps(report,indent=2)+"\n",encoding="utf-8")
    print("R12 RECONCILIATION: 36/36 PASS; STRESS SCENARIOS: 4; HYPOTHETICAL ONLY")

if __name__=="__main__":
    main()

"""Generate offline product dashboard from market register and canonical R12 assumptions.
No external packages/network. No new economic parameters inferred."""
import csv
import json
from pathlib import Path
HERE = Path(__file__).resolve().parent
ECON = HERE.parent.parent / "12-economics"
def build():
    market=json.loads((HERE/"COMPETITOR_REGISTER.json").read_text(encoding="utf-8-sig"))
    info=json.loads((ECON/"model/ASSUMPTIONS.json").read_text(encoding="utf-8-sig"))
    keys=("cumulative_investment_from_M1_rub","endpoint_opex_rub_month","tco_36m_after_target_rub")
    with (ECON/"model/results/MATURITY_COSTS.csv").open(encoding="utf-8-sig",newline="") as f:
        costs=[{"case":r["case"],"stage":r["stage"],**{k:int(r[k]) for k in keys}} for r in csv.DictReader(f,delimiter=";")]
    assert len(costs)==12 and len(info["benefit_scenarios"])==3
    assert len(market["competitors"])==13 and len(market["prices"])==13
    data={"market":market,"costs":costs,"scenarios":info["benefit_scenarios"]}
    template=(HERE/"dashboard.template.html").read_text(encoding="utf-8")
    assert template.count("__DATA__")==1
    # Prevent accidental script termination in embedded public-source data.
    payload=json.dumps(data,ensure_ascii=False,separators=(",",":")).replace("<","\\u003c")
    html=template.replace("__DATA__",payload)
    (HERE/"PRODUCT_DASHBOARD.html").write_text(html,encoding="utf-8",newline="\n")
    print("DASHBOARD BUILT: 13 alternatives incl. ALINA, 13 tariff rows, 12 cost x 3 demand scenarios")
if __name__=="__main__":
    build()

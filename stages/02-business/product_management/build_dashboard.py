"""Generate offline product dashboard from market register and canonical R12 assumptions.
No external packages/network. No new economic parameters inferred."""
import csv
import json
from html import escape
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
    vendor_inputs=json.loads((HERE/"VENDOR_INPUT_REGISTER.json").read_text(encoding="utf-8-sig"))
    assert len(vendor_inputs["fields"])==18
    for field,role in (("supportRate","SRE"),("devRate","BE"),("secRate","SEC")):
        assert next(x for x in vendor_inputs["fields"] if x["id"]==field)["value"]==info["roles"][role]["loaded_hour_rub_base"]
    data={"market":market,"costs":costs,"scenarios":info["benefit_scenarios"],"vendorInputs":vendor_inputs}
    template=(HERE/"dashboard.template.html").read_text(encoding="utf-8")
    assert template.count("__DATA__")==1
    # Prevent accidental script termination in embedded public-source data.
    payload=json.dumps(data,ensure_ascii=False,separators=(",",":")).replace("<","\\u003c")
    html=template.replace("__DATA__",payload)
    def field_html(x):
        maximum="" if x["max"] is None else f' max="{x["max"]}"'
        value="" if x["value"] is None else f' value="{x["value"]}"'
        return (f'<label>{escape(x["label"])} ({escape(x["unit"])})'
                f'<input type="number" id="{x["id"]}" min="{x["min"]}" step="{x["step"]}"{maximum}{value}>'
                f'<small><b>{escape(x["status"])}</b> · {escape(x["source"])}</small></label>')
    fields=vendor_inputs["fields"]
    for token,items in (("DEMAND",fields[:5]),("VARIABLE",fields[5:9]),("FIXED",fields[9:15]),("PRICE",fields[15:])):
        marker="__VENDOR_"+token+"__"
        assert html.count(marker)==1
        html=html.replace(marker,"".join(field_html(x) for x in items))
    (HERE/"PRODUCT_DASHBOARD.html").write_text(html,encoding="utf-8",newline="\n")
    print("DASHBOARD BUILT: 13 alternatives incl. ALINA, 13 tariff rows, 12 cost x 3 demand scenarios")
if __name__=="__main__":
    build()

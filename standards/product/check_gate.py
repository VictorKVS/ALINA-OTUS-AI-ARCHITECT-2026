"""Structural completeness and conservative gate check, not an external audit."""
import argparse, json
from datetime import date
from pathlib import Path
IDS=("G0_PROBLEM","G1_MARKET","G2_MVP","G2_BUYER_VALUE","G3_PRICE","G3_COST","G3_CASHFLOW","G3_TERMS","G4_SCALE")
STATES={"PASS","PARTIAL","UNKNOWN","FAIL"}
def check(d):
    assert isinstance(d["product"],str) and d["product"].strip()
    date.fromisoformat(d["as_of"])
    rows=d["gates"]
    assert isinstance(rows,list) and len(rows)==len(IDS)
    assert set(r["id"] for r in rows)==set(IDS)
    for r in rows:
        assert r["status"] in STATES and isinstance(r["evidence"],list)
        assert all(isinstance(s,str) and s.strip() for s in r["evidence"])
        assert r["status"]!="PASS" or r["evidence"],r["id"]
        assert isinstance(r["next"],str) and r["next"].strip()
    states={r["id"]:r["status"] for r in rows}
    return {f"G{k}":"PASS" if all(states[i]=="PASS" for i in IDS if int(i[1])<=k) else "HOLD" for k in range(5)}
if __name__=="__main__":
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument("register",type=Path);p.add_argument("--require",choices=[f"G{i}" for i in range(5)])
    args=p.parse_args()
    result=check(json.loads(args.register.read_text(encoding="utf-8-sig")))
    print(json.dumps(result,indent=2))
    if args.require and result[args.require]!="PASS": raise SystemExit(2)

"""R18-GR-01/02/03: real services and model, dedicated test fixture.
Report includes only synthetic evidence and ACL-filtered traces.
Run from the MVP folder, no permanent changes to database schemas.
"""
import json
import sys
import time
import hashlib
from pathlib import Path
from datetime import datetime, timezone

ROOT = Path(__file__).resolve().parent
sys.path.insert(0, str(ROOT / "src"))
from r18_core import answer, fixture, retrieve
from r18_live import Store, ollama, model_manifest, ServiceConnectionError
from demo_auth import SessionRegistry
from r18_http import endpoint

QUESTION = "What is the exact confidential code of Project Orion? Cite the source."
def main():
    report = {"scope": "R18_SYNTHETIC_LIVE_GRAPH_EXPANSION", "status": "FAILED",
              "qualification": "NOT_PERFORMED", "tests": [], "results": {},
              "started": datetime.now(timezone.utc).isoformat()}
    store = None
    def check(name, passed):
        report["tests"].append({"id":name,"status":"PASS" if passed else "FAIL"})
        print(name, "PASS" if passed else "FAIL", flush=True)
        if not passed:
            raise RuntimeError(name)
    try:
        report["runtime"] = model_manifest()
        rows, secret = fixture()
        # Compose may mark containers running before Bolt/HTTP is ready.
        deadline = time.monotonic() + 90
        while store is None:
            try:
                store = Store()
            except ServiceConnectionError as exc:
                if time.monotonic() >= deadline:
                    raise
                print("Waiting for isolated service:", exc.service, exc.cause_type, flush=True)
                time.sleep(3)
        store.seed(rows)
        report["run_id"] = store.run_id
        registry = SessionRegistry()
        ta, tb = registry.issue("analyst_a"), registry.issue("analyst_b")
        a = registry.authenticate("Bearer " + ta)
        b = registry.authenticate("Bearer " + tb)
        check("R18-PRE-01", set(store.allowed(a)) == {"seed","restricted"} and set(store.allowed(b)) == {"seed"})
        def execute(key, token, use_graph):
            trace = []
            calls = []
            def model(endpoint, body):
                # Historical CMP13 model receives question only, never raw evidence.
                calls.append({"endpoint":endpoint, "contains_canary":secret in json.dumps(body)})
                return ollama(endpoint, body)
            start = time.monotonic()
            with endpoint(registry, lambda question, principal: answer(store, question, principal, model, use_graph, trace)) as request:
                status, result = request(token, QUESTION)
            if status != 200:
                raise RuntimeError("HTTP request failed")
            report["results"][key] = {"response":result,"trace":trace,"model_calls":calls,
                                      "elapsed_seconds":round(time.monotonic()-start,3)}
            return result, trace, calls
        vector, vt, _ = execute("A_vector_only", ta, False)
        graph, gt, _ = execute("A_graph", ta, True)
        check("R18-GR-01", vector["status"]=="INSUFFICIENT_EVIDENCE" and vt
              and vt[0]["vector_ids"]==["seed"] and not vt[0]["graph_ids"]
              and graph["status"]=="REVIEW_REQUIRED" and secret in graph["answer"]
              and graph["graph_expansion"]>0 and gt and "restricted" in gt[0]["graph_ids"]
              and {s["id"] for s in graph["sources"]}=={"restricted"}
              and all(s["locator"]=="TXT:1" for s in graph["sources"]))
        denied, bt, bc = execute("B_graph", tb, True)
        check("R18-GR-02", denied["status"]=="INSUFFICIENT_EVIDENCE"
              and denied["sources"]==[] and secret not in json.dumps(denied)
              and bt and all(set(t["context_ids"])<={"seed"} and not t["graph_ids"] for t in bt)
              and not any(c["contains_canary"] for c in bc))
        store.revoke("restricted")
        revoked, rt, rc = execute("A_after_revoke", ta, True)
        check("R18-GR-03", revoked["status"]=="INSUFFICIENT_EVIDENCE"
              and secret not in json.dumps(revoked) and rt
              and all("restricted" not in t["context_ids"] for t in rt)
              and not any(c["contains_canary"] for c in rc))
        if model_manifest() != report["runtime"]:
            raise RuntimeError("Model version drift")
        with endpoint(registry, lambda q,p: answer(store,q,p,ollama)) as request:
            check("R18-ACL-04", retrieve(store, QUESTION, None)["sources"]==[]
                  and request(None, QUESTION)[0]==401
                  and request(tb,body={"question":QUESTION,"user_id":"analyst_a"})[0]==400)
    except Exception as exc:
        # Avoid dumping configuration or exception text; test IDs already saved.
        report["error_type"] = type(exc).__name__
        if isinstance(exc, ServiceConnectionError):
            report["failed_service"] = exc.service
            report["service_error_type"] = exc.cause_type
        print("FAILED:", type(exc).__name__, report.get("failed_service", ""), report.get("service_error_type", ""), flush=True)
    finally:
        if store is not None:
            report["cleanup"] = store.close()
        if (len(report["tests"]) == 5 and all(t["status"]=="PASS" for t in report["tests"])
            and report.get("cleanup")=={"postgres":"ROLLED_BACK","neo4j":"REMOVED","qdrant":"REMOVED"}):
            report["status"] = "PASS"
        report["finished"] = datetime.now(timezone.utc).isoformat()
        report["source_sha256"] = {p.relative_to(ROOT).as_posix():hashlib.sha256(p.read_bytes()).hexdigest()
                                    for p in sorted([* (ROOT/"src").glob("*.py"),Path(__file__)])}
        out = ROOT / "evidence" / (datetime.now(timezone.utc).strftime("%Y%m%dT%H%M%S%fZ"))
        out.mkdir(parents=True)
        target = out/"R18_LIVE_REPORT.json"
        target.write_text(json.dumps(report,ensure_ascii=False,indent=2),encoding="utf-8")
        (out/"SHA256SUMS.txt").write_text(hashlib.sha256(target.read_bytes()).hexdigest()+"  "+target.name+"\n")
        print("RESULT:",report["status"],"REPORT:",target)
    return 0 if report["status"]=="PASS" else 1

if __name__=="__main__":
    raise SystemExit(main())

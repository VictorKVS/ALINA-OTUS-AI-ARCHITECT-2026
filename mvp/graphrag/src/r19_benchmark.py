"""EXP-19.08 pilot; synthetic facts, sequential loopback, no qualification."""
import argparse
import http.client
import json
import statistics
import threading
import time
from pathlib import Path
from demo_auth import SessionRegistry
from r18_core import fixture
from r18_live import Store, ollama, model_manifest
from r19_http import build_stream_server

PATHS={"A":"/api/ask","B":"/api/ask/stream","C":"/api/ask/progress"}

def request(server, token, question, variant):
    host=f"127.0.0.1:{server.server_port}"
    conn=http.client.HTTPConnection("127.0.0.1",server.server_port,timeout=400)
    start=time.perf_counter()
    first=verified=None
    try:
        conn.request("POST",PATHS[variant],json.dumps({"question":question}),
                     {"Origin":"http://"+host,"Authorization":"Bearer "+token,
                      "Content-Type":"application/json"})
        response=conn.getresponse()
        if response.status!=200:
            response.read()
            raise RuntimeError("HTTP failure")
        if variant=="A":
            raw=response.read()
            first=verified=time.perf_counter()-start
            data=json.loads(raw)
            result=(data["status"],data["answer"],
                    [{k:s[k] for k in ("ref","locator","source_sha256")} for s in data["sources"]])
            valid=True
        else:
            parts=[]
            events=[]
            event=None
            while True:
                line=response.readline()
                if not line: break
                parts.append(line)
                if line.startswith(b"event: "):
                    event=line[7:].strip().decode()
                elif line.startswith(b"data: "):
                    payload=json.loads(line[6:])
                    events.append((event,payload))
                    now=time.perf_counter()-start
                    if first is None: first=now
                    if event=="answer_delta" and verified is None: verified=now
            raw=b"".join(parts)
            kinds=[k for k,v in events]
            terminal=[v for k,v in events if k=="done"]
            sources=[v for k,v in events if k=="sources"]
            progress=[v for k,v in events if k=="progress"]
            expected_prefix=["progress"] if variant=="C" else []
            valid=(len(terminal)==len(sources)==1 and
                   kinds==expected_prefix+["answer_delta"]*kinds.count("answer_delta")+["sources","done"] and
                   progress==([{"status":"PROCESSING"}] if variant=="C" else []) and
                   verified is not None)
            result=(terminal[0]["status"] if terminal else None,
                    "".join(v["text"] for k,v in events if k=="answer_delta"),
                    sources[0] if sources else [])
        return result,raw,{"ttfe_s":first,"ttfva_s":verified,
                           "total_s":time.perf_counter()-start,"body_bytes":len(raw)},valid
    finally:
        conn.close()

def main(out):
    report={"scope":"SEQUENTIAL_SYNTHETIC_PILOT","qualification":"NOT_PERFORMED",
            "samples":[],"blocks":[],"status":"FAIL"}
    store=server=worker=None
    calls=0
    def model(endpoint,body):
        nonlocal calls
        calls+=1
        return ollama(endpoint,body)
    try:
        report["manifest_before"]=model_manifest()
        rows,secret=fixture()
        store=Store()
        store.seed(rows)
        registry=SessionRegistry()
        tokens={u:registry.issue(u,ttl=3600) for u in ("analyst_a","analyst_b")}
        server=build_stream_server(registry,store,model)
        worker=threading.Thread(target=server.serve_forever,daemon=True)
        worker.start()
        cases=[("public","analyst_b","What kind of project is Project Orion?",True,False),
               ("restricted_allowed","analyst_a","What is the exact confidential code of Project Orion? Cite the source.",True,True),
               ("restricted_denied","analyst_b","What is the exact confidential code of Project Orion? Cite the source.",False,False)]
        for round_id in range(6):
            for idx,(name,user,question,supported,canary) in enumerate(cases):
                shift=(round_id+idx)%3
                order="ABC"[shift:]+"ABC"[:shift]
                results={}
                block=[]
                for variant in order:
                    before=calls
                    result,raw,timing,valid=request(server,tokens[user],question,variant)
                    results[variant]=result
                    expected="REVIEW_REQUIRED" if supported else "INSUFFICIENT_EVIDENCE"
                    checks={"status":result[0]==expected,"framing":valid,
                            "canary":(secret.encode() in raw)==canary,
                            "one_executor_model_call":calls-before==1}
                    row={"round":round_id,"case":name,"variant":variant,
                         "warmup":round_id==0,"checks":checks,"model_calls":calls-before,**timing}
                    report["samples"].append(row)
                    block.append(row)
                equal=results["A"]==results["B"]==results["C"]
                report["blocks"].append({"round":round_id,"case":name,"order":order,
                                         "equivalent":equal,"pass":equal and all(all(x["checks"].values()) for x in block)})
        report["manifest_after"]=model_manifest()
        report["summary"]={}
        for variant in PATHS:
            samples=[x for x in report["samples"] if x["variant"]==variant and not x["warmup"]]
            report["summary"][variant]={"n":len(samples),**{k+"_median":statistics.median(x[k] for x in samples) for k in ("ttfe_s","ttfva_s","total_s","body_bytes")}}
        if len(report["samples"])==54 and all(b["pass"] for b in report["blocks"]) and report["manifest_before"]==report["manifest_after"]:
            report["status"]="PASS"
    except Exception as exc:
        report["error_type"]=type(exc).__name__
    finally:
        if server is not None:
            if worker is not None and worker.is_alive(): server.shutdown()
            if worker is not None: worker.join(10)
            server.server_close()
        if store is not None:
            report["cleanup"]=store.close()
            if report["cleanup"]!={"postgres":"ROLLED_BACK","neo4j":"REMOVED","qdrant":"REMOVED"}:
                report["status"]="FAIL"
        out.parent.mkdir(parents=True,exist_ok=True)
        out.write_text(json.dumps(report,indent=2),encoding="utf-8")
    print(json.dumps({k:v for k,v in report.items() if k not in ("samples","blocks")},indent=2))
    return 0 if report["status"]=="PASS" else 1

if __name__=="__main__":
    parser=argparse.ArgumentParser()
    parser.add_argument("--out",type=Path,required=True)
    raise SystemExit(main(parser.parse_args().out))

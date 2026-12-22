"""EXP-19.06 / SR-FR-02,13; SR-NFR-02,05.
Sequential live HTTP A/B on isolated R18 services. No external API.
Synthetic facts only; no concurrent revocation or production qualification.
"""
import argparse
import http.client
import json
import threading
import time
from pathlib import Path
from demo_auth import SessionRegistry
from r18_core import fixture
from r18_live import Store, ollama, model_manifest
from r19_http import build_stream_server

def request(server, token, question, stream):
    host=f"127.0.0.1:{server.server_port}"
    conn=http.client.HTTPConnection("127.0.0.1",server.server_port,timeout=400)
    start=time.perf_counter()
    first=None
    try:
        conn.request("POST","/api/ask/stream" if stream else "/api/ask",
                     json.dumps({"question":question}),
                     {"Origin":"http://"+host,"Authorization":"Bearer "+token,
                      "Content-Type":"application/json"})
        response=conn.getresponse()
        status=response.status
        if not stream or status!=200:
            raw=response.read()
            return status,json.loads(raw),{"total_s":time.perf_counter()-start},raw
        events=[]
        raw_parts=[]
        while True:
            line=response.readline()
            if not line: break
            raw_parts.append(line)
            if line.startswith(b"event: "):
                event=line[7:].strip().decode()
            elif line.startswith(b"data: "):
                payload=json.loads(line[6:])
                events.append((event,payload))
                if event=="answer_delta" and first is None:
                    first=time.perf_counter()-start
        result={"answer":"".join(v["text"] for k,v in events if k=="answer_delta"),
                "sources":[v for k,v in events if k=="sources"],
                "terminal":[v for k,v in events if k in ("done","error")]}
        return status,result,{"total_s":time.perf_counter()-start,"first_verified_s":first},b"".join(raw_parts)
    finally:
        conn.close()

def main(out):
    report={"scope":"LIVE_SEQUENTIAL_SYNTHETIC","qualification":"NOT_PERFORMED",
            "cases":[],"status":"FAIL"}
    store=server=worker=None
    calls=0
    def model(endpoint,body):
        nonlocal calls
        calls+=1
        return ollama(endpoint,body)
    try:
        report["manifest"]=model_manifest()
        rows,secret=fixture()
        store=Store()
        store.seed(rows)
        registry=SessionRegistry()
        tokens={u:registry.issue(u) for u in ("analyst_a","analyst_b")}
        server=build_stream_server(registry,store,model)
        worker=threading.Thread(target=server.serve_forever,daemon=True)
        worker.start()
        cases=[("public","analyst_b","What kind of project is Project Orion?",True,False),
               ("restricted_allowed","analyst_a","What is the exact confidential code of Project Orion? Cite the source.",True,True),
               ("restricted_denied","analyst_b","What confidential code does Project Orion have?",False,False)]
        for name,user,question,supported,expect_secret in cases:
            before=calls
            ac,a,at,araw=request(server,tokens[user],question,False)
            a_calls=calls-before
            before=calls
            bc,b,bt,braw=request(server,tokens[user],question,True)
            b_calls=calls-before
            expected="REVIEW_REQUIRED" if supported else "INSUFFICIENT_EVIDENCE"
            projection=[{k:s[k] for k in ("ref","locator","source_sha256")} for s in a.get("sources",[])]
            passed=(ac==bc==200 and a.get("status")==expected and
                    b.get("terminal")==[{"status":expected}] and
                    b.get("answer")==a.get("answer") and b.get("sources")==[projection] and
                    (secret.encode() in araw)==expect_secret and
                    (secret.encode() in braw)==expect_secret)
            report["cases"].append({"id":name,"pass":passed,
                                    "checks":{"http":ac==bc==200,"A_status":a.get("status")==expected,"B_terminal":b.get("terminal")==[{"status":expected}],"answer_equal":b.get("answer")==a.get("answer"),"sources_equal":b.get("sources")==[projection],"A_canary":(secret.encode() in araw)==expect_secret,"B_canary":(secret.encode() in braw)==expect_secret},
                                    "A_status":a.get("status"),"A_grounding":a.get("grounding"),"A":at,"B":bt,
                                    "A_chat_calls":a_calls,"B_chat_calls":b_calls,
                                    "A_http":ac,"B_http":bc,"expected":expected})
        report["status"]="PASS" if all(c["pass"] for c in report["cases"]) else "FAIL"
    except Exception as exc:
        report["error_type"]=type(exc).__name__
    finally:
        if server is not None:
            server.shutdown() if worker is not None and worker.is_alive() else None
            if worker is not None: worker.join(10)
            server.server_close()
        if store is not None:
            report["cleanup"]=store.close()
            if any(v=="FAILED" for v in report["cleanup"].values()):
                report["status"]="FAIL"
        out.parent.mkdir(parents=True,exist_ok=True)
        out.write_text(json.dumps(report,indent=2),encoding="utf-8")
    print(json.dumps(report,indent=2))
    return 0 if report["status"]=="PASS" else 1

if __name__=="__main__":
    parser=argparse.ArgumentParser()
    parser.add_argument("--out",type=Path,required=True)
    raise SystemExit(main(parser.parse_args().out))

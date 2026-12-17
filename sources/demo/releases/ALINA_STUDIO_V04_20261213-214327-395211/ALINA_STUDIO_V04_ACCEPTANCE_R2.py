"""STUDIO-04-ACCEPTANCE-R2: isolated browser/HTTP acceptance of ALINA Knowledge Studio V04.

Uses a browser against an isolated loopback instance of the exact downloaded V04.
One real Ollama analysis by default; --mock is clearly labelled and not live evidence.
Synthetic-only input; no real training, no model installation, no writes to M1.
Outputs JSON, sanitized synthetic screenshots/downloads, trace log, SHA-256 manifest,
and brief developer diary entry. No secrets, external browser navigation or proxy config changes.
"""
import argparse
import hashlib
import importlib.util
import json
import os
from pathlib import Path
import re
import threading
import time
import uuid
from datetime import datetime, timezone
from urllib.request import Request, build_opener, ProxyHandler
from urllib.error import HTTPError
import sys

ROOT=Path(r"F:\ALINA_DEMO")
EXPECTED_SHA256="bea9f2becb102e4873d191ebdff35e7a9578abbe8d18a5841c7b0e31c5a49ec5"
MISSING="BLOCKED"
class Skip(Exception):pass

def sha(p):return hashlib.sha256(Path(p).read_bytes()).hexdigest()
def write_json(p,x):Path(p).write_text(json.dumps(x,ensure_ascii=False,indent=2)+"\n",encoding="utf-8")

def find_studio(explicit):
    if explicit:return Path(explicit).resolve()
    candidates=[p for p in (Path.home()/"Downloads").glob("ALINA_KNOWLEDGE_STUDIO_V04*.py") if p.is_file()]
    matching=[p for p in candidates if sha(p)==EXPECTED_SHA256]
    if not matching:
        raise FileNotFoundError("Download the exact V04 script first (or specify --studio).")
    return max(matching,key=lambda p:p.stat().st_mtime).resolve()

def import_studio(path):
    if sha(path)!=EXPECTED_SHA256:raise ValueError("V04_SOURCE_SHA256_MISMATCH")
    spec=importlib.util.spec_from_file_location("alina_studio_v04_acceptance_target",path)
    m=importlib.util.module_from_spec(spec);spec.loader.exec_module(m)
    return m

def mock_ollama(m):
    names=["qwen3:8b","qwen2.5:3b","bge-m3:latest"]
    def mock(path,payload=None,timeout=5):
        if path=="tags":
            return {"models":[{"name":n,"size":1000000000,"digest":hashlib.sha256(n.encode()).hexdigest(),"details":{"format":"gguf","family":"fixture","parameter_size":"3B","quantization_level":"Q4"}} for n in names]}
        if path=="show":
            return {"details":{"format":"gguf"},"capabilities":["embedding"] if payload["model"]=="bge-m3:latest" else ["completion"]}
        if path=="chat":return {"message":{"content":json.dumps(m.fixtures(),ensure_ascii=False)},"done_reason":"stop"}
        raise RuntimeError("Unexpected fixture path")
    return mock

def assert_true(ok,msg):
    if not ok:raise AssertionError(msg)

def verify_evidence(result,text):
    assert_true(result.get("source",{}).get("sha256")==hashlib.sha256(text.encode("utf-8")).hexdigest(),"Source digest mismatch")
    encoded=text.encode("utf-8")
    quotes=[]
    for k in ("algorithms","meanings","relations"):
        for item in result[k]:
            quotes.append(item["evidence"])
            if k=="algorithms":quotes.extend(s["evidence"] for s in item["steps"])
    for ev in quotes:
        q=ev["quote"]
        assert_true(text[ev["start_char"]:ev["end_char"]]==q,"Character span mismatch")
        assert_true(encoded[ev["start_byte"]:ev["end_byte"]].decode("utf-8")==q,"Byte span mismatch")
    assert_true(len(quotes)>0,"No evidence to verify")
    assert_true(result.get("approved_knowledge")==0 and result.get("qualification")=="NOT_PERFORMED","Approval boundary violated")
    return len(quotes)

def synthetic_example(i):
    samples=[
        ("Устройство Лира содержит модуль А.", "Устройство Лира","содержит","модуль А"),
        ("Система Сова проверяет журнал.", "Система Сова","проверяет","журнал"),
        ("Документ Бета описывает процесс.", "Документ Бета","описывает","процесс"),
        ("Модуль Вега создаёт отчёт.", "Модуль Вега","создаёт","отчёт"),
        ("Реестр Дельта хранит запись.", "Реестр Дельта","хранит","запись"),
        ("Проект Гамма использует шаблон.", "Проект Гамма","использует","шаблон"),
        ("Контур Омега содержит правило.", "Контур Омега","содержит","правило"),
    ]
    text,subj,pred,obj=samples[i]
    return text,{"algorithms":[],"meanings":[{"statement":text,"evidence":text}],"relations":[{"subject":subj,"predicate":pred,"object":obj,"evidence":text}]}

def main():
    p=argparse.ArgumentParser()
    p.add_argument("--studio",help="Exact path to ALINA_KNOWLEDGE_STUDIO_V04.py")
    p.add_argument("--model",help="Installed text model; default qwen3:8b or first completion-capable local model")
    p.add_argument("--mock",action="store_true",help="Fixture-only, no live Ollama call")
    p.add_argument("--out",help="Evidence parent directory")
    args=p.parse_args()
    parent=Path(args.out) if args.out else ROOT/"data"/"studio-acceptance"
    if not args.out and not ROOT.is_dir():
        print("F:\\ALINA_DEMO not found");return 2
    out=parent/datetime.now().strftime("%Y%m%d-%H%M%S-%f")
    out.mkdir(parents=True)
    report={"stage":"STUDIO-04-ACCEPTANCE-R2","scope":"MOCK_ONLY" if args.mock else "LIVE_OLLAMA_BROWSER",
            "status":"RUNNING","qualification":"NOT_PERFORMED","corpus":"SYNTHETIC_ONLY","gpu_training":"NOT_RUN","csp":"UNCHANGED","harness_revision":"R2_LOCATOR_POLLING_NO_WAIT_FOR_FUNCTION_EVAL",
            "existing_m1":"NOT_MODIFIED","tests":[],"evidence":{},"started_utc":datetime.now(timezone.utc).isoformat()}
    errors=[];http_observed=[];server=None;thread=None;browser=None;context=None
    result=None;package=None;dataset=None;trace=None;selected=None;source=None;pages=None
    def test(name,fn,requires=True):
        begin=time.monotonic()
        try:
            if not requires:raise Skip("Prerequisite not met")
            value=fn()
            entry={"id":name,"status":"PASS"}
            if value is not None:entry["details"]=value
        except Skip as e:entry={"id":name,"status":"SKIP","reason":str(e)}
        except Exception as e:
            entry={"id":name,"status":"FAIL","error_type":type(e).__name__,"reason":str(e)[:350]}
            if pages is not None:
                try:pages.screenshot(path=str(out/("failure_"+name.split()[0]+".png")),timeout=5000)
                except Exception:pass
        entry["seconds"]=round(time.monotonic()-begin,3)
        report["tests"].append(entry);print(f"{name}: {entry['status']}",flush=True)
        return entry["status"]=="PASS"
    def json_request(path,body=None,headers=None,timeout=8):
        h={"X-ALINA-Local":"1","Content-Type":"application/json","Origin":url}
        if headers is not None:h=headers
        data=None if body is None else json.dumps(body,ensure_ascii=False).encode("utf-8")
        try:
            with build_opener(ProxyHandler({})).open(Request(url+path,data=data,headers=h),timeout=timeout) as r:
                return r.status,json.loads(r.read())
        except HTTPError as e:return e.code,json.loads(e.read())
    def startup():
        nonlocal source,m,server,thread,url
        source=find_studio(args.studio);m=import_studio(source)
        report["studio_sha256"]=sha(source)
        if args.mock:m.ollama=mock_ollama(m)
        # No daemon main(), no diary writes by target, no conflict with existing port 18772.
        m.TRACE=m.TraceStore(out/"trace_events.jsonl")
        server=m.ThreadingHTTPServer(("127.0.0.1",0),m.Handler)
        thread=threading.Thread(target=server.serve_forever,daemon=True);thread.start()
        url=f"http://127.0.0.1:{server.server_port}"
        report["isolated_url"]=url
    m=None;url=""
    try:
        if not test("SITE-01 EXACT_SOURCE_AND_ISOLATED_SERVER",startup):
            report["status"]=MISSING;return 2
        def kernel():
            rows=m.unit_tests()+m.trace_unit_tests()+m.model_dataset_tests()
            assert_true(all(x["status"]=="PASS" for x in rows),"Kernel suite failed")
            return {"passed":len(rows),"total":len(rows)}
        test("SITE-02 KERNEL_REGRESSION",kernel)
        registry=[]
        def models():
            nonlocal registry
            code,data=json_request("/api/models")
            assert_true(code==200 and data.get("models"),"Local Ollama registry empty or unavailable")
            registry=data["models"]
            return {"local_models":len(registry),"names":[a["name"] for a in registry]}
        registry_ok=test("SITE-03 REAL_LOCAL_REGISTRY" if not args.mock else "SITE-03 FIXTURE_REGISTRY",models)
        def invalid_model():
            code,_=json_request("/api/model/check",{"model":"alina-definitely-not-installed:local"})
            assert_true(code==422,"Unknown model not rejected")
        test("SITE-04 UNKNOWN_MODEL_DENIED",invalid_model,registry_ok)
        def unauthorized():
            code,_=json_request("/api/training/validate",{},headers={"Content-Type":"application/json","Origin":"http://foreign.invalid","X-ALINA-Local":"1"})
            assert_true(code==403,"Cross-origin request not blocked")
            code,_=json_request("/api/trace/"+uuid.uuid4().hex,headers={})
            assert_true(code==403,"Trace not protected by local request header")
        test("SITE-05 LOCAL_HTTP_GUARDS",unauthorized)
        try:
            from playwright.sync_api import sync_playwright
        except ImportError:
            report["blocker"]="PLAYWRIGHT_NOT_INSTALLED";report["status"]=MISSING;print("Install Playwright in the existing demo venv only if needed.");return 2
        with sync_playwright() as pw:
            def browser_start():
                nonlocal browser,context,pages
                opts={"headless":True,"timeout":15000,"args":["--no-proxy-server"]}
                for channel in ("chrome","msedge",None):
                    try:
                        browser=pw.chromium.launch(**opts,**({"channel":channel} if channel else {}))
                        report["browser_channel"]=channel or "playwright-chromium";break
                    except Exception:pass
                if browser is None:raise RuntimeError("NO_CHROMIUM_BROWSER_AVAILABLE")
                context=browser.new_context(viewport={"width":1440,"height":1000},accept_downloads=True)
                pages=context.new_page();pages.set_default_timeout(12000)
                pages.on("pageerror",lambda e:errors.append({"type":"PAGE_ERROR","message":str(e)[:200]}))
                def response_seen(resp):
                    from urllib.parse import urlsplit
                    path=urlsplit(resp.url).path
                    if path in ("/api/analyze","/api/models","/api/model/check","/api/training/validate") and len(http_observed)<100:
                        http_observed.append({"path":path,"status":resp.status,"method":resp.request.method})
                pages.on("response",response_seen)
            if not test("SITE-06 BROWSER_START",browser_start):
                report["status"]=MISSING;return 2
            page=pages
            def poll(predicate,timeout=12000,label="condition",interval=100):
                # Use Playwright locator operations rather than wait_for_function's
                # dynamic evaluation. Do not bypass or modify the site's CSP.
                deadline=time.monotonic()+timeout/1000
                while True:
                    if predicate():return
                    if time.monotonic()>=deadline:raise TimeoutError("Timed out waiting for "+label)
                    page.wait_for_timeout(interval)
            def w(selector,needle,timeout=12000):
                poll(lambda: needle in (page.locator(selector).text_content(timeout=1000) or ""),timeout,selector+" text: "+needle)
            def download(selector,filename,timeout=12000):
                with page.expect_download(timeout=timeout) as pending:page.locator(selector).click()
                dest=out/filename;pending.value.save_as(str(dest));return json.loads(dest.read_text(encoding="utf-8"))
            def home():
                r=page.goto(url+"/?utm_source=acceptance",wait_until="domcontentloaded",timeout=15000)
                assert_true(r is not None and r.status==200 and "ALINA" in page.title(),"Page unavailable")
                assert_true(page.locator("#models").count()==1 and page.locator("#trace").count()==1 and page.locator("#agent").count()==1,"Required sections missing")
                poll(lambda: page.locator(".portrait").evaluate("img => img.complete && img.naturalWidth > 0"),10000,"portrait loaded")
                page.screenshot(path=str(out/"01_home.png"),full_page=False)
            page_ok=test("SITE-07 PAGE_ASSETS_AND_SECTIONS",home)
            def ui_registry():
                poll(lambda: page.locator("#modelSelect option").count()>0 and bool(page.locator("#modelSelect").input_value(timeout=1000)),15000,"model list populated")
                ui=[o.get_attribute("value") for o in page.locator("#modelSelect option").all()]
                assert_true(set(ui)=={x["name"] for x in registry},"UI / backend registry mismatch")
            ui_ok=test("SITE-08 MODEL_REGISTRY_UI",ui_registry,page_ok and registry_ok)
            def choose_model():
                nonlocal selected
                names=[x["name"] for x in registry]
                order=[args.model] if args.model else (["qwen3:8b"] if "qwen3:8b" in names else [])+names
                for name in dict.fromkeys(n for n in order if n):
                    if name not in names:continue
                    code,data=json_request("/api/model/check",{"model":name},timeout=15)
                    if code==200 and data.get("can_generate"):
                        selected=name;break
                assert_true(selected is not None,"No local completion-capable model")
                page.locator("#modelSelect").select_option(selected)
                page.locator("#checkModel").click();w("#modelCheck","генерация доступна",18000)
                assert_true(page.locator("#analyze").is_enabled(),"Analysis button disabled")
                report["selected_model"]=selected
            model_ok=test("SITE-09 MODEL_CAPABILITY_AND_SELECTION",choose_model,ui_ok)
            def switching():
                names=[x["name"] for x in registry if x["name"]!=selected]
                alt=None
                for name in names:
                    code,j=json_request("/api/model/check",{"model":name},timeout=15)
                    if code==200 and j.get("can_generate"):alt=name;break
                if alt is None:raise Skip("No second completion-capable model installed")
                page.locator("#modelSelect").select_option(alt)
                w("#activeModel",alt)
                page.locator("#checkModel").click();w("#modelCheck","генерация доступна",18000)
                page.locator("#modelSelect").select_option(selected);w("#activeModel",selected)
                return {"second_model":alt,"actual_inference":"primary_model_only"}
            test("SITE-10 SWITCH_SECOND_MODEL",switching,model_ok)
            def embedding():
                candidate=next((a["name"] for a in registry if "bge" in a["name"].lower()),None)
                if candidate is None:raise Skip("No BGE embedding model in registry")
                code,j=json_request("/api/model/check",{"model":candidate},timeout=15)
                if code!=200 or "embedding" not in j.get("capabilities",[]) or j.get("can_generate"):raise Skip("Installed BGE model not embedding-only per capabilities")
                try:
                    page.locator("#modelSelect").select_option(candidate);page.locator("#checkModel").click()
                    w("#modelCheck","для извлечения не подходит",18000)
                    assert_true(page.locator("#analyze").is_disabled(),"Embedding model can trigger generation")
                finally:page.locator("#modelSelect").select_option(selected)
            test("SITE-11 EMBEDDING_GENERATION_BLOCKED",embedding,model_ok)
            def empty():
                page.locator("#clear").click();page.locator("#analyze").click()
                w("#status","Введите текст")
            test("SITE-12 EMPTY_INPUT_HANDLED",empty,model_ok)
            def live_analysis():
                nonlocal result
                # Exactly one actual model invocation in LIVE mode.
                page.locator("#modelCtx").select_option("8192")
                page.locator("#modelTemp").fill("0")
                page.locator("#modelOut").fill("2500")
                page.locator("#example").click()
                text=page.locator("#sourceText").input_value()
                assert_true(text==m.SAMPLE,"Unexpected synthetic source")
                print("LIVE MODEL: waiting for one synthetic extraction (up to 270 seconds)",flush=True)
                page.locator("#analyze").click()
                terminal=("Извлечение завершено","Не найдено кандидатов","Анализ не завершён","Превышено время")
                def finished():
                    status=page.locator("#status").inner_text(timeout=1000)
                    return page.locator("#analyze").is_enabled(timeout=1000) and any(t in status for t in terminal)
                poll(finished,275000,"analysis terminal status",interval=500)
                assert_true(page.locator("#export").is_enabled(),"No exportable analysis result")
                result=download("#export","analysis_synthetic.json")
                assert_true(result.get("model")==selected,"Wrong selected model")
                assert_true(result.get("model_options",{}).get("num_ctx")==8192,"Wrong context profile")
                assert_true(len(result.get("model_digest",""))>=64,"Model digest missing")
                return {"model":selected,"seconds":result.get("seconds"),"counts":{k:len(result[k]) for k in ("algorithms","meanings","relations")}}
            analysis_ok=test("SITE-13 LIVE_BROWSER_ANALYSIS" if not args.mock else "SITE-13 MOCK_BROWSER_ANALYSIS",live_analysis,model_ok)
            def all_categories():
                assert_true(all(len(result[k]) for k in ("algorithms","meanings","relations")),"One or more knowledge categories empty")
            test("SITE-14 ALL_KNOWLEDGE_CATEGORIES",all_categories,analysis_ok)
            def evidence():
                return {"verified_quotes":verify_evidence(result,m.SAMPLE)}
            test("SITE-15 EXACT_QUOTES_OFFSETS_AND_SHA256",evidence,analysis_ok)
            def tabs():
                for category in ("algorithms","meanings","relations","evidence"):
                    page.locator(f'.tab[data-tab="{category}"]').click()
                    assert_true(page.locator(f'.tab[data-tab="{category}"]').get_attribute("aria-selected")=="true","Tab not activated")
                    assert_true(page.locator("#result").inner_text().strip()!="","No visible result")
                page.locator('.tab[data-tab="relations"]').click()
                if result["relations"]:assert_true(page.locator("canvas.graph-canvas").count()==1,"Graph canvas missing")
                page.locator("#workbench").screenshot(path=str(out/"02_knowledge.png"))
            test("SITE-16 RESULT_TABS_AND_GRAPH",tabs,analysis_ok)
            def trace_test():
                nonlocal trace
                w("#traceRows","Результат отображён",20000)
                trace=download("#traceExport","trace_browser.json")
                server_trace=trace.get("server_trace") or {}
                events=server_trace.get("events",[])
                stages={e["stage"] for e in events}
                expected={"REQUEST_RECEIVED","INPUT_VALIDATION","MODEL_CAPABILITY_CHECK","OLLAMA_WAIT","OLLAMA_RESPONSE","MODEL_JSON_PARSE","EVIDENCE_VALIDATION","HTTP_SENT","UI_RENDER_OK"}
                assert_true(expected<=stages,"Missing trace stages: "+str(sorted(expected-stages)))
                assert_true(trace["trace_id"]==result["trace_id"]==server_trace["trace_id"],"Correlation ID mismatch")
                page.locator("#trace").screenshot(path=str(out/"03_trace.png"))
            test("SITE-17 TRACE_CORRELATION_AND_RENDER",trace_test,analysis_ok)
            def wizard():
                nonlocal package
                page.locator("#agentExample").click()
                assert_true(bool(page.locator("#agentName").input_value()),"Example did not fill")
                page.locator("#attachKnowledge").click();w("#agentSourceCount","1 источников")
                page.locator("#buildAgent").click();w("#agentStatus","Проект пакета сформирован")
                package=download("#downloadAgent","agent_draft_synthetic.json")
                assert_true(package.get("status")=="DESIGN_REVIEW_REQUIRED" and package.get("approved_knowledge")==0,"Wrong release status")
                assert_true(package.get("rag_profile",{}).get("generator")==selected and package["rag_profile"]["status"]=="PROPOSED_NOT_BUILT","RAG profile binding incorrect")
                assert_true(len(package.get("knowledge_sources",[]))==1 and all(x["status"]=="NOT_RUN" for x in package["test_plan"]),"Package contract mismatch")
                page.locator("#agent").screenshot(path=str(out/"04_agent.png"))
            test("SITE-18 AGENT_DRAFT_EXPORT",wizard,analysis_ok)
            def user_review():
                page.locator("#fromAnalysis").click()
                assert_true(page.locator("#trainDocument").input_value()==m.SAMPLE,"Training input not copied")
                assert_true(not page.locator("#trainReviewed").is_checked(),"Model output auto-approved")
                page.locator("#addTrain").click();w("#trainStatus","Требуется подтверждение эксперта")
                assert_true(page.locator("#trainCount").inner_text()=="Train: 0","Unreviewed sample accepted")
            test("SITE-19 NO_AUTOMATIC_TRAIN_APPROVAL",user_review,analysis_ok)
            def add_example(i,split):
                document,expected=synthetic_example(i)
                page.locator("#trainDocument").fill(document)
                page.locator("#trainExpected").fill(json.dumps(expected,ensure_ascii=False))
                page.locator("#trainSplit").select_option(split)
                page.locator("#trainReviewed").check()
                page.locator("#addTrain").click()
                w("#trainStatus","Пример добавлен",15000)
                poll(lambda: page.locator("#addTrain").is_enabled(timeout=1000),10000,"training form unlocked")
            def train_first():
                add_example(0,"train");w("#trainCount","Train: 1")
            first_ok=test("SITE-20 REVIEWED_TRAIN_EXAMPLE",train_first,page_ok)
            def duplicate():
                page.locator("#trainSplit").select_option("eval");page.locator("#trainReviewed").check()
                page.locator("#addTrain").click();w("#trainStatus","Этот текст уже в наборе",15000)
                assert_true(page.locator("#evalCount").inner_text()=="Eval: 0","Duplicate crossed into eval")
            test("SITE-21 CROSS_SPLIT_DUPLICATE_DENIED",duplicate,first_ok)
            def dataset_export():
                nonlocal dataset
                for i in range(1,7):add_example(i,"train" if i<5 else "eval")
                w("#trainCount","Train: 5");w("#evalCount","Eval: 2")
                dataset=download("#exportDataset","SYNTHETIC_TEST_DATASET_NOT_FOR_TRAINING.json")
                assert_true(dataset.get("schema_version")=="ALINA_SFT_V1","Wrong dataset contract")
                t,e=m.load_sft_dataset(out/"SYNTHETIC_TEST_DATASET_NOT_FOR_TRAINING.json")
                assert_true(len(t)==5 and len(e)==2,"Split validation failed")
                page.locator("#models").screenshot(path=str(out/"05_models_training.png"))
            test("SITE-22 REVIEWED_DATASET_EXPORT",dataset_export,first_ok)
            def mobile():
                page.set_viewport_size({"width":390,"height":844})
                page.evaluate("() => window.scrollTo(0,0)")
                page.wait_for_timeout(500)
                wdim=page.evaluate("() => ({viewport:innerWidth,document:document.documentElement.scrollWidth})")
                assert_true(wdim["document"]<=wdim["viewport"]+2,"Horizontal overflow")
                page.screenshot(path=str(out/"06_mobile.png"),full_page=False)
                return wdim
            test("SITE-23 MOBILE_LAYOUT",mobile,page_ok)
            test("SITE-24 NO_UNCAUGHT_BROWSER_ERRORS",lambda:assert_true(not errors,"Browser errors: "+str(errors[:3])),page_ok)
            def trace_privacy():
                path=out/"trace_events.jsonl"
                assert_true(path.is_file() and path.stat().st_size>0,"No persisted trace")
                rows=[json.loads(l) for l in path.read_text(encoding="utf-8").splitlines()]
                permitted={"trace_id","seq","time_utc","elapsed_ms","stage","state","origin","code","http_status","client_elapsed_ms"}
                assert_true(all(set(x)<=permitted for x in rows),"Unexpected trace fields")
                text=path.read_text(encoding="utf-8")
                assert_true(m.SAMPLE not in text and "Устройство Лира содержит модуль А." not in text,"Source contents in trace")
                return {"events":len(rows)}
            test("SITE-25 TRACE_PERSISTED_AND_MINIMIZED",trace_privacy,page_ok)
            context.close();browser.close();context=None;browser=None
        failed=sum(t["status"]=="FAIL" for t in report["tests"])
        skipped=sum(t["status"]=="SKIP" for t in report["tests"])
        report["status"]="FAILED" if failed else ("PARTIAL" if skipped else "PASS")
        return 1 if failed else 0
    except KeyboardInterrupt:
        report["status"]="CANCELLED";return 130
    except Exception as exc:
        report["status"]="FAILED";report["harness_error_type"]=type(exc).__name__;report["harness_error"]=str(exc)[:350];return 1
    finally:
        if context is not None:
            try:context.close()
            except Exception:pass
        if browser is not None:
            try:browser.close()
            except Exception:pass
        if server:
            server.shutdown();server.server_close()
        report["ended_utc"]=datetime.now(timezone.utc).isoformat()
        report["passed"]=sum(t["status"]=="PASS" for t in report["tests"])
        report["failed"]=sum(t["status"]=="FAIL" for t in report["tests"])
        report["skipped"]=sum(t["status"]=="SKIP" for t in report["tests"])
        report["total"]=len(report["tests"])
        report["browser_errors"]=errors[:10]
        report["observed_http"]=http_observed
        for f in sorted(out.iterdir()):
            if f.is_file():report["evidence"][f.name]=sha(f)
        rp=out/"studio_v04_acceptance_report.json";write_json(rp,report)
        files=sorted(f for f in out.iterdir() if f.is_file())
        (out/"SHA256SUMS.txt").write_text("".join(f"{sha(f)}  {f.name}\n" for f in files),encoding="utf-8")
        entry=f"\n## STUDIO-04-ACCEPTANCE-R2 — {datetime.now():%Y-%m-%d %H:%M:%S}\n- Scope: {report['scope']}; synthetic only.\n- Status: {report['status']}; {report['passed']}/{report['total']} PASS; {report['failed']} FAIL; {report['skipped']} SKIP.\n- Qualification: NOT_PERFORMED; training NOT_RUN.\n- Evidence: {rp}\n- SHA256: {sha(rp)}\n"
        if not args.out:
            for diary in (ROOT/"docs"/"DEVELOPMENT_DIARY.md",Path(r"F:\FATHER_CODEX_MATH_MVP\docs\engineering\DEVELOPMENT_DIARY.md")):
                if diary.is_file():
                    try:
                        with diary.open("a",encoding="utf-8") as f:f.write(entry)
                        print("DIARY UPDATED:",diary)
                    except OSError:print("DIARY WRITE FAILED:",diary)
        print("\nSTATUS:",report["status"],"PASS:",report["passed"],"FAIL:",report["failed"],"SKIP:",report["skipped"],flush=True)
        print("REPORT:",rp,flush=True)
        if os.name=="nt":
            try:os.startfile(str(out))
            except OSError:pass

if __name__=="__main__":raise SystemExit(main())

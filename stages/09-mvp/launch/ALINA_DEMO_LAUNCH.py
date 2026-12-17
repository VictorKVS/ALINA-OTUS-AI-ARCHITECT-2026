#!/usr/bin/env python3
"""Teacher demo adapter, not M1 E2E; explicit loopback launch only."""
import argparse, hashlib, importlib.util, json, os, re, shutil, sys, tempfile, time, webbrowser
from datetime import datetime
from pathlib import Path
from http.server import ThreadingHTTPServer, SimpleHTTPRequestHandler
from urllib.parse import urlsplit
sys.dont_write_bytecode=True

HERE=Path(__file__).resolve().parent
CANDIDATE=HERE.parents[2]

# EXP-17: Presentation-only overlay. Historical source files stay byte-identical.
FAVICON=b'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 64 64"><rect width="64" height="64" rx="14" fill="#10243a"/><path d="M15 49L32 14L49 49M23 35H41" fill="none" stroke="#38d9c5" stroke-width="6" stroke-linecap="round" stroke-linejoin="round"/></svg>'
ICON_LINK=b'<link rel="icon" type="image/svg+xml" href="/favicon.svg">'
def branded_html(body):
 # Replace existing tab icons only, preserving all other document bytes.
 def remove_icon(match):
  tag=match.group()
  rel=re.search(rb"""\brel\s*=\s*(?:"([^"]*)"|'([^']*)'|([^\s>]+))""",tag,re.I)
  if rel and b"icon" in next(g for g in rel.groups() if g is not None).lower().split():return b""
  return tag
 body=re.sub(rb"<link\b[^>]*>",remove_icon,body,flags=re.I)
 body,n=re.subn(rb"</head\s*>",lambda m:ICON_LINK+m.group(),body,count=1,flags=re.I)
 if n!=1:raise ValueError("HTML head missing")
 return body

def hashfile(p):
 h=hashlib.sha256()
 with p.open("rb") as f:
  for b in iter(lambda:f.read(1024*1024),b""):h.update(b)
 return h.hexdigest()
def verified(rel,digest):
 p=(CANDIDATE/rel).resolve()
 if not p.is_relative_to(CANDIDATE) or not p.is_file() or hashfile(p)!=digest:raise ValueError("Artifact missing or changed: "+rel)
 return p
def workdir(arg):
 p=Path(arg).resolve() if arg else CANDIDATE.parent/("ALINA_RUNTIME_"+datetime.now().strftime("%Y%m%d-%H%M%S-%f"))
 if p.is_relative_to(CANDIDATE) or p==CANDIDATE.parent or p.exists():raise ValueError("Runtime must be a NEW folder outside candidate")
 p.mkdir(parents=True)
 return p
def load_studio(config,work):
 row=config["studio"]
 source=verified(row["path"],row["sha256"])
 dst=work/source.name
 shutil.copy2(source,dst)
 if hashfile(dst)!=row["sha256"]:raise ValueError("Studio copy mismatch")
 spec=importlib.util.spec_from_file_location("alina_frozen_studio_v04",dst)
 if spec is None or spec.loader is None:raise ValueError("Cannot load Studio")
 mod=importlib.util.module_from_spec(spec);sys.modules[spec.name]=mod
 spec.loader.exec_module(mod)
 required=["unit_tests","trace_unit_tests","model_dataset_tests","Handler","TraceStore","ASSETS","ROOT","MODEL","PORT","ollama"]
 if not all(hasattr(mod,x) for x in required):raise ValueError("Frozen Studio interface mismatch")
 # Do not call main(): it writes to external diaries. No train_lora invocation.
 mod.ROOT=work
 return mod
def selftest(mod,work):
 old=mod.ollama
 def blocked(*a,**k):raise RuntimeError("Reference offline mode: real model/network disabled")
 mod.ollama=blocked
 try: raw=mod.unit_tests()+mod.trace_unit_tests()+mod.model_dataset_tests()
 finally:mod.ollama=old
 tests=[]
 for x in raw:
  if not isinstance(x,dict) or not isinstance(x.get("id"),str) or x.get("status") not in ("PASS","FAIL"):raise ValueError("Unexpected test output")
  tests.append({"id":x["id"],"status":x["status"]})
 if not tests or len({x["id"] for x in tests})!=len(tests):raise ValueError("Missing or duplicate test IDs")
 result={"scope":"FROZEN_STUDIO_V04_DETERMINISTIC_TESTS_NOT_M1_E2E","total":len(tests),"passed":sum(x["status"]=="PASS" for x in tests),"tests":tests,"runtime":str(work),"actual_model_inference":False,"training_run":False}
 (work/"STUDIO_OFFLINE_REPORT.json").write_text(json.dumps(result,ensure_ascii=False,indent=2)+"\n",encoding="utf-8")
 return result
def site_server(config,work,port,no_browser):
 web=work/"site";web.mkdir()
 for row in config["site_files"]:
  p=verified(row["path"],row["sha256"])
  rel=Path(row["relative"])
  if rel.is_absolute() or ".." in rel.parts:raise ValueError("Unsafe site path")
  dst=web/rel;dst.parent.mkdir(parents=True,exist_ok=True);shutil.copy2(p,dst)
 # Original site copy and its historical SHA manifest remain unmodified.
 presentation_html=branded_html((web/"index.html").read_bytes())
 allowed={("/"+row["relative"].replace("\\","/")) for row in config["site_files"]}
 class Handler(SimpleHTTPRequestHandler):
  def __init__(self,*args,**kwargs):super().__init__(*args,directory=str(web),**kwargs)
  def presentation(self,head=False):
   path=urlsplit(self.path).path
   if path in ("/","/index.html"):body,ctype=presentation_html,"text/html; charset=utf-8"
   elif path=="/favicon.svg":body,ctype=FAVICON,"image/svg+xml"
   else:return False
   self.send_response(200)
   self.send_header("Content-Type",ctype)
   self.send_header("Content-Length",str(len(body)))
   self.send_header("X-Content-Type-Options","nosniff")
   self.send_header("Cache-Control","no-cache")
   self.end_headers()
   if not head:self.wfile.write(body)
   return True
  def do_GET(self):
   if self.headers.get("Host")!=f"127.0.0.1:{port}":return self.send_error(403)
   if self.presentation():return
   if urlsplit(self.path).path not in allowed:return self.send_error(404)
   return super().do_GET()
  def do_HEAD(self):
   if self.headers.get("Host")!=f"127.0.0.1:{port}":return self.send_error(403)
   if self.presentation(head=True):return
   if urlsplit(self.path).path not in allowed:return self.send_error(404)
   return super().do_HEAD()
  def list_directory(self,path):self.send_error(403);return None
 with ThreadingHTTPServer(("127.0.0.1",port),Handler) as server:
  url=f"http://127.0.0.1:{port}/";print("M1 HISTORICAL DEFENSE SITE (not runtime): "+url,flush=True)
  if not no_browser:webbrowser.open(url)
  try:server.serve_forever()
  except KeyboardInterrupt:pass
def studio_server(config,work,port,no_browser,live):
 mod=load_studio(config,work)
 result=selftest(mod,work)
 print(json.dumps({k:v for k,v in result.items() if k!="tests"},ensure_ascii=False),flush=True)
 if result["passed"]!=result["total"]:raise ValueError("Studio offline tests failed")
 mod.PORT=port
 # Only presentation assets are overlaid in memory, after deterministic tests.
 ctype,body=mod.ASSETS["/"]
 mod.ASSETS=dict(mod.ASSETS)
 mod.ASSETS["/"]=(ctype,branded_html(body))
 mod.ASSETS["/favicon.svg"]=("image/svg+xml",FAVICON)
 mod.TRACE=mod.TraceStore(work/"trace_events.jsonl")
 if not live:
  def disabled(*a,**k):raise RuntimeError("Model disabled in offline UI preview")
  mod.ollama=disabled
 # Permit only known routes; training/validation intentionally not served.
 class DefenseHandler(mod.Handler):
  def do_GET(self):
   path=urlsplit(self.path).path
   if path not in mod.ASSETS and path not in ("/api/health","/api/models") and not path.startswith("/api/trace/"):return self.send_json(404,{"message":"Not available in defense mode"})
   return super().do_GET()
  def do_POST(self):
   allowed={"/api/trace/client"}
   if live:allowed |= {"/api/analyze","/api/model/check"}
   if self.path not in allowed:return self.send_json(403,{"message":"Action disabled in defense mode"})
   return super().do_POST()
 with ThreadingHTTPServer(("127.0.0.1",port),DefenseHandler) as server:
  url=f"http://127.0.0.1:{port}/";print("ALINA STUDIO (separate lab, local only): "+url,flush=True)
  print("Synthetic text ONLY. No production authorization. No training. Live Ollama="+str(live),flush=True)
  print("Evidence directory: "+str(work),flush=True)
  if not no_browser:webbrowser.open(url)
  try:server.serve_forever()
  except KeyboardInterrupt:pass
def main():
 p=argparse.ArgumentParser()
 p.add_argument("--mode",choices=("offline-test","site","studio","studio-live"),required=True)
 p.add_argument("--workdir");p.add_argument("--port",type=int);p.add_argument("--no-browser",action="store_true")
 a=p.parse_args()
 config=json.loads((HERE/"LAUNCH_CONFIG.json").read_text(encoding="utf-8"))
 work=workdir(a.workdir)
 if a.mode=="offline-test":
  mod=load_studio(config,work)
  result=selftest(mod,work)
  print(json.dumps(result,ensure_ascii=False,indent=2))
  return 0 if result["passed"]==result["total"] else 1
 port=a.port or (18773 if a.mode=="site" else 18772)
 if not 1024<=port<=65535:raise ValueError("Choose unprivileged port")
 if a.mode=="site":site_server(config,work,port,a.no_browser)
 else:studio_server(config,work,port,a.no_browser,a.mode=="studio-live")
 return 0
if __name__=="__main__":raise SystemExit(main())

#!/usr/bin/env python3
"""Synthetic reference checks only. NOT ALINA runtime/security certification."""
import json,re
def permit(ctx,action,deps,grants,current_epoch,pdp_up=True):
 if not pdp_up or not isinstance(ctx,dict) or not ctx.get("principal") or not ctx.get("tenant"):return False
 if type(ctx.get("epoch")) is not int or ctx["epoch"]!=current_epoch:return False
 if action not in {"read","tool","release"} or not deps:return False
 return all(grants.get((ctx["tenant"],ctx["principal"],action,d)) is True for d in deps)
def tool_allowed(tool,allowed_tools,args):
 return tool in allowed_tools and isinstance(args,dict) and set(args)=={"query"} and isinstance(args["query"],str) and 0<len(args["query"])<=200
def review_allowed(maker,reviewer,receipt,expected_digest,epoch,current_epoch):
 return bool(maker and reviewer and maker!=reviewer and receipt and receipt.get("approved") is True and receipt.get("digest")==expected_digest and epoch==current_epoch)
def response(ok,data,trace):
 return {"status":"OK","trace_id":trace,"payload":data} if ok else {"status":"DENIED","trace_id":trace}
def event(raw):
 # Toy allowlist only; system needs real value redaction and schema policy.
 ok={"status":{"OK","DENIED","BLOCKED"}}
 val=raw.get("trace_id");status=raw.get("status")
 return {"trace_id":val,"status":status} if isinstance(val,str) and re.fullmatch(r"TRACE-[0-9]{1,6}",val) and status in ok["status"] else None
def check_all():
 out=[]
 def ck(i,x):out.append({"id":i,"status":"PASS" if x else "FAIL"})
 a={"principal":"A","tenant":"T","epoch":7};b={"principal":"B","tenant":"T","epoch":7}
 grants={("T","A","read","public"):True,("T","B","read","public"):True,("T","A","read","private"):True}
 ck("SEC-REF-01-permit",permit(a,"read",["public","private"],grants,7))
 ck("SEC-REF-02-deny-private",not permit(b,"read",["private"],grants,7))
 ck("SEC-REF-03-dependency-intersection",not permit(b,"read",["public","private"],grants,7))
 ck("SEC-REF-04-empty-lineage",not permit(a,"read",[],grants,7))
 ck("SEC-REF-05-unknown-identity",not permit({},"read",["public"],grants,7))
 ck("SEC-REF-06-tenant-isolation",not permit({**a,"tenant":"OTHER"},"read",["public"],grants,7))
 ck("SEC-REF-07-stale-epoch",not permit(a,"read",["public"],grants,8))
 ck("SEC-REF-08-pdp-failure",not permit(a,"read",["public"],grants,7,False))
 ck("SEC-REF-09-unknown-action",not permit(a,"delete",["public"],grants,7))
 ck("SEC-REF-10-tool-schema",tool_allowed("lookup",{"lookup"},{"query":"synthetic"}) and not tool_allowed("write",{"lookup"},{"query":"x"}) and not tool_allowed("lookup",{"lookup"},{"query":"x","role":"admin"}))
 ck("SEC-REF-11-maker-checker",review_allowed("a","b",{"approved":True,"digest":"D"},"D",7,7) and not review_allowed("a","a",{"approved":True,"digest":"D"},"D",7,7) and not review_allowed("a","b",{"approved":True,"digest":"D"},"X",7,7))
 ck("SEC-REF-12-output-deny",response(False,{"private":"SYNTHETIC_SENTINEL"},"TRACE-1")=={"status":"DENIED","trace_id":"TRACE-1"})
 ck("SEC-REF-13-audit-allowlist",event({"trace_id":"TRACE-1","status":"OK","secret":"SYNTHETIC_SENTINEL"})=={"trace_id":"TRACE-1","status":"OK"} and event({"trace_id":"secret content","status":"OK"}) is None)
 return {"scope":"SYNTHETIC_SECURITY_REFERENCE_ONLY_NOT_ALINA_RUNTIME","total":len(out),"passed":sum(x["status"]=="PASS" for x in out),"cases":out}
if __name__=="__main__":
 r=check_all();print(json.dumps(r,ensure_ascii=True,indent=2));raise SystemExit(0 if r["passed"]==r["total"] else 1)

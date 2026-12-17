#!/usr/bin/env python3
"""Independent synthetic reference checks; NOT ALINA runtime, NOT training."""
import hashlib,json,math

def cosine(a,b):
 if len(a)!=len(b) or not a:raise ValueError("dimension")
 if not all(math.isfinite(x) for x in a+b):raise ValueError("nonfinite")
 na=math.sqrt(sum(x*x for x in a));nb=math.sqrt(sum(x*x for x in b))
 if not na or not nb:raise ValueError("zero vector")
 return sum(x*y for x,y in zip(a,b))/(na*nb)
def allowed(deps,grants,epoch,current_epoch):
 return bool(deps) and epoch==current_epoch and all(grants.get(d) is True for d in deps)
def rank(query,candidates,grants,epoch,current_epoch):
 # Filter before scoring, no metadata for forbidden candidates.
 return sorted([(c["id"],cosine(query,c["vector"])) for c in candidates if allowed(c["deps"],grants,epoch,current_epoch)],key=lambda x:(-x[1],x[0]))
def span_ok(text,begin,end,excerpt):
 return type(begin) is int and type(end) is int and 0<=begin<end<=len(text) and text[begin:end]==excerpt
def precision_recall(returned,relevant):
 returned=set(returned);relevant=set(relevant)
 return (len(returned&relevant)/len(returned) if returned else None,len(returned&relevant)/len(relevant) if relevant else None)
def disjoint_groups(dev,test):
 return set(dev).isdisjoint(test)
def permitted_at(times,cutoff):
 return all(t<=cutoff for t in times)
def checks():
 results=[]
 def check(name,condition):
  results.append({"id":name,"status":"PASS" if condition else "FAIL"})
 def invalid(name,fn):
  try:fn()
  except ValueError:check(name,True)
  else:check(name,False)
 check("REF-01-identical-cosine",math.isclose(cosine([1,0],[1,0]),1))
 check("REF-02-orthogonal-cosine",math.isclose(cosine([1,0],[0,1]),0))
 invalid("REF-03-zero-vector",lambda:cosine([0,0],[1,0]))
 invalid("REF-04-dimension",lambda:cosine([1],[1,0]))
 invalid("REF-05-nonfinite",lambda:cosine([float("nan"),1],[1,0]))
 candidates=[{"id":"a","vector":[0,1],"deps":["public"]},{"id":"b","vector":[1,0],"deps":["private"]},{"id":"c","vector":[1,0],"deps":["public","private"]}]
 grants={"public":True,"private":False}
 check("REF-06-prefilter-before-scoring",rank([1,0],candidates,grants,1,1)==[("a",0.0)])
 check("REF-07-missing-grant",not allowed(["unknown"],grants,1,1))
 check("REF-08-unknown-lineage",not allowed([],grants,1,1))
 check("REF-09-epoch-revoke",rank([1,0],candidates,grants,1,2)==[])
 check("REF-10-exact-locator",span_ok("ABCD",1,3,"BC") and not span_ok("ABCD",1,3,"BD"))
 check("REF-11-precision-recall",precision_recall(["a","b"],["a","c"])==(0.5,0.5))
 check("REF-12-empty-denominator",precision_recall([],[] )==(None,None))
 check("REF-13-split-groups",disjoint_groups(["src1"],["src2"]) and not disjoint_groups(["src1"],["src1"]))
 check("REF-14-temporal-cutoff",permitted_at([1,2],2) and not permitted_at([1,3],2))
 check("REF-15-version-change",hashlib.sha256(b"v1").digest()!=hashlib.sha256(b"v2").digest())
 return {"scope":"SYNTHETIC_REFERENCE_ONLY_NOT_ALINA_RUNTIME_NOT_FOR_TRAINING","total":len(results),"passed":sum(x["status"]=="PASS" for x in results),"cases":results}
if __name__=="__main__":
 r=checks();print(json.dumps(r,ensure_ascii=True,indent=2))
 raise SystemExit(0 if r["passed"]==r["total"] else 1)

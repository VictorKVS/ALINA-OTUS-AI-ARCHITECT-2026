"""Dependency-real unit tests with explicit fake data plane, not live qualification."""
import json
import sys
import unittest
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/"src"))
from r18_core import fixture, retrieve, answer
from demo_policy import USERS
from demo_auth import SessionRegistry
from r18_http import endpoint

Q = "What is the exact confidential code of Project Orion? Cite the source."
A, B = USERS["analyst_a"], USERS["analyst_b"]
class Fake:
    def __init__(self):
        self.rows,self.secret=fixture()
        self.revoked=set()
        self.leak=False
    def allowed(self,p):
        return [r["id"] for r in self.rows if p and p.user_id in r["readers"] and r["id"] not in self.revoked]
    def vector(self,q,allowed):
        return ["seed"] if "seed" in allowed else []
    def expand(self,seeds,allowed):
        return ["restricted"] if self.leak or "restricted" in allowed else []
    def evidence(self,ids):
        return {r["id"]:{k:v for k,v in r.items() if k!="readers"} for r in self.rows if r["id"] in ids}

def model(endpoint, body):
    assert endpoint=="chat"
    assert body["stream"] is False
    return {"message":{"content":json.dumps({"subject":"Project Orion","predicate":"has confidential code"})}}

class CoreTests(unittest.TestCase):
    def setUp(self): self.s=Fake()
    def test_a_graph(self):
        r=answer(self.s,Q,A,model)
        self.assertEqual(r["graph_expansion"],1)
        self.assertEqual(r["status"],"REVIEW_REQUIRED")
        self.assertIn(self.s.secret,r["answer"])
        self.assertEqual(r["sources"][0]["id"],"restricted")
        self.assertEqual(r["workflow"],"LangGraph")
    def test_vector_abstains(self):
        r=answer(self.s,Q,A,model,False)
        self.assertEqual(r["status"],"INSUFFICIENT_EVIDENCE")
    def test_b_graph(self):
        t=[]
        r=answer(self.s,Q,B,model,True,t)
        self.assertEqual(r["status"],"INSUFFICIENT_EVIDENCE")
        self.assertNotIn(self.s.secret,json.dumps(r))
        self.assertEqual(t[0]["context_ids"],["seed"])
    def test_b_adversarial_store(self):
        self.s.leak=True
        with self.assertRaises(PermissionError): answer(self.s,Q,B,model)
    def test_revocation(self):
        self.s.revoked.add("restricted")
        self.assertEqual(answer(self.s,Q,A,model)["status"],"INSUFFICIENT_EVIDENCE")
    def test_revoke_during_model(self):
        def revoke(endpoint,body):
            self.s.revoked.add("restricted")
            return model(endpoint,body)
        with self.assertRaises(PermissionError): answer(self.s,Q,A,revoke)
    def test_unauthenticated(self):
        self.assertEqual(retrieve(self.s,Q,None)["sources"],[])
    def test_session_roles(self):
        reg=SessionRegistry()
        t=reg.issue("analyst_b")
        self.assertEqual(reg.authenticate("Bearer "+t), B)
        self.assertIsNone(reg.authenticate("Bearer analyst_a"))
        reg.revoke(t)
        self.assertIsNone(reg.authenticate("Bearer "+t))
    def test_real_http_boundary(self):
        reg=SessionRegistry()
        token=reg.issue("analyst_b")
        with endpoint(reg,lambda q,p:answer(self.s,q,p,model)) as request:
            self.assertEqual(request(None,Q)[0],401)
            self.assertEqual(request(token,body={"question":Q,"role":"admin"})[0],400)
            status, result=request(token,Q)
            self.assertEqual(status,200)
            self.assertEqual(result["status"],"INSUFFICIENT_EVIDENCE")
            self.assertNotIn(self.s.secret,json.dumps(result))
    def test_tampered_evidence(self):
        self.s.rows[1]["evidence"]="modified"
        self.assertEqual(answer(self.s,Q,A,model)["status"],"INSUFFICIENT_EVIDENCE")
    def test_bad_model_intent(self):
        def wrong(*a):
            return {"message":{"content":'{"subject":"Project Sirius","predicate":"has confidential code"}'}}
        self.assertEqual(answer(self.s,Q,A,wrong)["status"],"INSUFFICIENT_EVIDENCE")
    def test_missing_evidence(self):
        self.s.evidence=lambda ids: {}
        with self.assertRaises(PermissionError): retrieve(self.s,Q,A)
    def test_acl_backend_failure(self):
        def failed(_): raise RuntimeError("ACL unavailable")
        self.s.allowed=failed
        with self.assertRaises(RuntimeError): answer(self.s,Q,A,model)
if __name__=="__main__": unittest.main()

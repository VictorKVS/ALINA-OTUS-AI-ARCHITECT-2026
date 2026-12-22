"""EXP-19 HTTP integration: real loopback transport, controlled GraphRAG executor."""
import sys
import json
import threading
import http.client
import unittest
from unittest.mock import patch
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/"src"))
from demo_auth import SessionRegistry
from r19_http import build_stream_server

class Store:
    ids = ["a","b"]
    def allowed(self, principal):
        return self.ids

class HTTPTests(unittest.TestCase):
    def setUp(self):
        self.registry=SessionRegistry()
        self.token=self.registry.issue("analyst_a")
        self.store=Store()
        self.calls=0
        self.result={"status":"REVIEW_REQUIRED","grounding":"SUPPORTED",
                     "answer":"Synthetic verified fact [S1]",
                     "sources":[{"id":"a","ref":"S1","locator":"TXT:1",
                                 "source_sha256":"a"*64,"evidence":"private fixture"}]}
        def executor(store,question,principal,model,trace=None):
            self.calls+=1
            if trace is not None:
                trace.append({"context_ids":["a","b"]})
            return self.result
        patcher=patch("r19_http.answer",side_effect=executor)
        self.mock=patcher.start()
        self.addCleanup(patcher.stop)
        self.server=build_stream_server(self.registry,self.store,None)
        self.worker=threading.Thread(target=self.server.serve_forever,daemon=True)
        self.worker.start()
        self.addCleanup(self.cleanup_server)
    def cleanup_server(self):
        self.server.shutdown()
        self.worker.join(5)
        self.server.server_close()
    def request(self,path="/api/ask/stream",token=True,body=None,origin=None):
        host=f"127.0.0.1:{self.server.server_port}"
        headers={"Origin":origin or "http://"+host,"Content-Type":"application/json"}
        if token: headers["Authorization"]="Bearer "+self.token
        conn=http.client.HTTPConnection("127.0.0.1",self.server.server_port,timeout=10)
        try:
            conn.request("POST",path,json.dumps({"question":"test"} if body is None else body),headers)
            r=conn.getresponse()
            return r.status,r.getheader("Content-Type"),r.read()
        finally: conn.close()
    def test_ST01_ST11_equivalence(self):
        code,_,raw=self.request("/api/ask")
        self.assertEqual(code,200)
        baseline=json.loads(raw)
        code,kind,raw=self.request()
        self.assertEqual(code,200)
        self.assertTrue(kind.startswith("text/event-stream"))
        events=[(e.splitlines()[0][7:],json.loads(e.splitlines()[1][6:]))
                for e in raw.decode().strip().split("\n\n")]
        self.assertEqual("".join(v["text"] for k,v in events if k=="answer_delta"),baseline["answer"])
        self.assertEqual(events[-1],("done",{"status":"REVIEW_REQUIRED"}))
        self.assertEqual([v for k,v in events if k=="sources"][0],
                         [{k:s[k] for k in ("ref","locator","source_sha256")} for s in baseline["sources"]])
        self.assertNotIn(b"private fixture",raw)
    def test_ST02_no_token(self):
        self.assertEqual(self.request(token=False)[0],401)
        self.assertEqual(self.calls,0)
    def test_ST02_revoked_token(self):
        self.registry.revoke(self.token)
        self.assertEqual(self.request()[0],401)
        self.assertEqual(self.calls,0)
    def test_ST02_foreign_origin(self):
        self.assertEqual(self.request(origin="http://example.invalid")[0],403)
        self.assertEqual(self.calls,0)
    def test_ST02_role_injection(self):
        self.assertEqual(self.request(body={"question":"test","role":"admin"})[0],400)
        self.assertEqual(self.calls,0)
    def test_ST09_context_denied(self):
        self.store.ids=["a"]
        code,_,raw=self.request()
        self.assertEqual(code,403)
        self.assertNotIn(b"Synthetic",raw)
    def test_ST05_unsupported(self):
        self.result["grounding"]="UNSUPPORTED"
        self.assertEqual(self.request()[0],503)
    def test_ST06_executor_failure(self):
        with patch("r19_http.answer",side_effect=RuntimeError("private failure")):
            code,_,raw=self.request()
        self.assertEqual(code,503)
        self.assertNotIn(b"private failure",raw)
    def test_ST12_oversized_request(self):
        self.assertEqual(self.request(body={"question":"x"*17000})[0],413)
        self.assertEqual(self.calls,0)

if __name__=="__main__":
    unittest.main()

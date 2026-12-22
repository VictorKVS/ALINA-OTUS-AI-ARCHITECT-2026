"""EXP-19 unit tests; synthetic fixtures, no external services."""
import sys
import json
from pathlib import Path
import unittest
sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "src"))
from r19_stream import prepare, transmit, frame, MAX_BUFFER
from r19_security_gate import build_gate

def result():
    return {"status":"REVIEW_REQUIRED","grounding":"SUPPORTED",
            "answer":"Проверенный ответ [S1]",
            "sources":[{"id":"a","ref":"S1","locator":"TXT:1",
                        "source_sha256":"a"*64,"readers":["private"],"evidence":"secret"}]}

class Registry:
    current = "analyst"
    def authenticate(self, header):
        return self.current

class Store:
    ids = ("a","b")
    def allowed(self, principal):
        return self.ids

class StreamTests(unittest.TestCase):
    def test_ST01_reconstruct(self):
        frames = prepare(result())
        text = "".join(json.loads(f.decode().splitlines()[1][6:])["text"]
                       for f in frames if f.startswith(b"event: answer_delta"))
        self.assertEqual(text,result()["answer"])
    def test_ST04_projection(self):
        wire = b"".join(prepare(result()))
        self.assertNotIn(b"secret",wire)
        self.assertNotIn(b"readers",wire)
    def test_ST05_unsupported(self):
        r=result(); r["grounding"]="UNSUPPORTED"
        with self.assertRaises(ValueError): prepare(r)
    def test_ST05_missing_source(self):
        r=result(); r["sources"]=[]
        with self.assertRaises(ValueError): prepare(r)
    def test_ST07_checker_failure(self):
        def fail(): raise RuntimeError("private")
        out=[]
        self.assertFalse(transmit(prepare(result()),fail,out.append))
        self.assertEqual(out,[frame("error",{"status":"UNAVAILABLE"})])
    def test_ST09_stop_after_revocation(self):
        out=[]
        self.assertFalse(transmit(prepare(result()),lambda: not out,out.append))
        self.assertEqual(len(out),2)
        self.assertTrue(out[-1].startswith(b"event: error"))
    def test_ST12_limit(self):
        r=result(); r["answer"]="я"*MAX_BUFFER
        with self.assertRaises(ValueError): prepare(r)
    def test_ST03_sse_framing(self):
        data=frame("answer_delta",{"text":"\nevent: done\n\n"})
        self.assertEqual(len(data.splitlines()),3)
    def test_ST08_disconnect(self):
        def write(data): raise BrokenPipeError()
        with self.assertRaises(BrokenPipeError):
            transmit(prepare(result()),lambda:True,write)

class GateTests(unittest.TestCase):
    def setUp(self):
        self.registry=Registry(); self.store=Store()
    def gate(self):
        return build_gate(self.registry,self.store,"Bearer test","analyst",
                          [{"context_ids":["a","b"]}],result())
    def test_ST09_context_revocation(self):
        gate=self.gate(); self.assertTrue(gate())
        self.store.ids=("a",)
        self.assertFalse(gate())
    def test_ST09_session_revocation(self):
        gate=self.gate(); self.registry.current=None
        self.assertFalse(gate())
    def test_ST02_identity_change(self):
        gate=self.gate(); self.registry.current="other"
        self.assertFalse(gate())
    def test_ST05_unexpected_source(self):
        with self.assertRaises(PermissionError):
            build_gate(self.registry,self.store,"Bearer test","analyst",
                       [{"context_ids":["b"]}],result())
    def test_ST07_acl_failure(self):
        gate=self.gate()
        def fail(principal): raise RuntimeError()
        self.store.allowed=fail
        self.assertFalse(gate())
    def test_ST05_empty_trace(self):
        with self.assertRaises(PermissionError):
            build_gate(self.registry,self.store,"Bearer test","analyst",[],result())

if __name__ == "__main__":
    unittest.main()

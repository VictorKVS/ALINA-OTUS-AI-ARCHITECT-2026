"""Controlled loopback PRG tests; no live model or concurrency qualification."""
import json
import http.client
import threading
import unittest
from unittest.mock import patch
from test_r19_http import HTTPTests

# Reuse fixture without inheriting or rediscovering its test cases.
class ProgressTests(unittest.TestCase):
    setUp = HTTPTests.setUp
    cleanup_server = HTTPTests.cleanup_server
    request = HTTPTests.request

    def progress(self, **kwargs):
        return self.request(path="/api/ask/progress", **kwargs)

    def test_PRG01_early_event(self):
        entered = threading.Event()
        release = threading.Event()
        original = self.mock.side_effect
        def delayed(*args, **kwargs):
            entered.set()
            if not release.wait(5):
                raise RuntimeError("test timeout")
            return original(*args, **kwargs)
        self.mock.side_effect = delayed
        host = f"127.0.0.1:{self.server.server_port}"
        conn = http.client.HTTPConnection("127.0.0.1", self.server.server_port, timeout=3)
        try:
            conn.request("POST", "/api/ask/progress", json.dumps({"question":"test"}),
                         {"Origin":"http://"+host,"Authorization":"Bearer "+self.token})
            response = conn.getresponse()
            self.assertEqual(response.status, 200)
            self.assertEqual(response.readline(), b"event: progress\n")
            self.assertEqual(response.readline(), b'data: {"status":"PROCESSING"}\n')
            self.assertTrue(entered.wait(2))
            self.assertFalse(release.is_set())
            release.set()
            self.assertIn(b"event: done", response.read())
        finally:
            release.set()
            conn.close()

    def test_PRG02_no_token(self):
        code, _, raw = self.progress(token=False)
        self.assertEqual(code, 401)
        self.assertNotIn(b"PROCESSING", raw)
        self.assertEqual(self.calls, 0)

    def test_PRG03_fixed_payload(self):
        code, _, raw = self.progress(body={"question":"private query marker"})
        self.assertEqual(code, 200)
        self.assertTrue(raw.startswith(b'event: progress\ndata: {"status":"PROCESSING"}\n\n'))
        self.assertNotIn(b"private query marker", raw)
        self.assertNotIn(b"private fixture", raw)

    def test_PRG04_invalid_grounding(self):
        self.result["grounding"] = "UNSUPPORTED"
        code, _, raw = self.progress()
        self.assertEqual(code, 200)
        self.assertIn(b"event: error", raw)
        self.assertNotIn(b"answer_delta", raw)
        self.assertNotIn(b"event: done", raw)

    def test_PRG05_revoke_during_execution(self):
        original = self.mock.side_effect
        def revoked(*args, **kwargs):
            result = original(*args, **kwargs)
            self.registry.revoke(self.token)
            return result
        self.mock.side_effect = revoked
        _, _, raw = self.progress()
        self.assertIn(b"event: error", raw)
        self.assertNotIn(b"answer_delta", raw)

    def test_PRG06_equivalence(self):
        _, _, a = self.request(path="/api/ask")
        _, _, b = self.request()
        _, _, c = self.progress()
        self.assertEqual(c.split(b"\n\n", 1)[1], b)
        self.assertIn(json.loads(a)["answer"].encode(), b)

    def test_PRG07_generic_error(self):
        self.mock.side_effect = RuntimeError("private failure marker")
        _, _, raw = self.progress()
        self.assertIn(b'event: error\ndata: {"status":"UNAVAILABLE"}', raw)
        self.assertNotIn(b"private failure marker", raw)

    def test_PRG08_single_executor(self):
        self.progress()
        self.assertEqual(self.calls, 1)

    def test_PRG09_invalid_origin(self):
        code, _, raw = self.progress(origin="http://example.invalid")
        self.assertEqual(code, 403)
        self.assertNotIn(b"PROCESSING", raw)

    def test_PRG10_invalid_contract(self):
        code, _, raw = self.progress(body={"question":"test","role":"admin"})
        self.assertEqual(code, 400)
        self.assertNotIn(b"PROCESSING", raw)

# Avoid unittest discovery of imported fixture class.
del HTTPTests

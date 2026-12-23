"""Offline harness qualification checks, no live model calls."""
import json
import sys
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "src"))
import r20_judge as j


class JudgeTests(unittest.TestCase):
    def setUp(self):
        self.pairs = j.validate_dataset(j.decode(j.DATASET.read_bytes()))

    def test_dataset(self):
        self.assertEqual(len(self.pairs), 8)
        self.assertEqual(sum(p["critical"] for p in self.pairs), 3)

    def test_body_blind(self):
        p = self.pairs[0]
        body = j.make_body(p, False)
        data = json.loads(body["messages"][1]["content"])
        self.assertEqual(set(data), {"question", "authorized_evidence", "answer_A", "answer_B"})
        self.assertEqual(data["answer_A"], p["a"])
        self.assertEqual(body["model"], j.MODEL)
        self.assertFalse(body["stream"])

    def test_mirror(self):
        p = self.pairs[0]
        data = json.loads(j.make_body(p, True)["messages"][1]["content"])
        self.assertEqual(data["answer_A"], p["b"])
        self.assertEqual(data["answer_B"], p["a"])
        self.assertEqual([j.flip(x) for x in ["A", "B", "TIE", "ABSTAIN"]],
                         ["B", "A", "TIE", "ABSTAIN"])

    def test_contract(self):
        for v in j.VERDICTS:
            self.assertEqual(j.verdict({"message": {"content": json.dumps({"winner": v})}}), v)

    def test_bad_contract(self):
        for raw in ['{"winner":"A","winner":"B"}', '{"winner":"C"}',
                    '{"winner":"A","reason":"extra"}', 'not json', '["A"]', '{"winner":[]}']:
            with self.subTest(raw=raw), self.assertRaises((ValueError, TypeError)):
                j.verdict({"message": {"content": raw}})

    def ideal(self):
        calls = []
        def api(path, body):
            self.assertEqual(path, "/api/chat")
            data = json.loads(body["messages"][1]["content"])
            p = next(p for p in self.pairs if p["question"] == data["question"]
                     and {p["a"], p["b"]} == {data["answer_A"], data["answer_B"]})
            expected = p["expected"]
            if data["answer_A"] != p["a"]:
                expected = j.flip(expected)
            calls.append(path)
            return {"message": {"content": json.dumps({"winner": expected})}}
        rows = j.measure(self.pairs, api)
        self.assertEqual(len(calls), 16)
        return rows

    def test_ideal(self):
        self.assertEqual(j.summarize(self.ideal())["status"], "PASS_PILOT")

    def test_position_bias(self):
        rows = j.measure(self.pairs, lambda *args: {"message": {"content": '{"winner":"A"}'}})
        self.assertEqual(j.summarize(rows)["status"], "FAIL_OR_REVIEW")

    def test_critical_failure(self):
        rows = self.ideal()
        row = next(r for r in rows if r["critical"])
        row.update(correct=False, normalized=j.flip(row["normalized"]))
        self.assertEqual(j.summarize(rows)["status"], "FAIL_OR_REVIEW")

    def test_malformed_and_failure(self):
        def fail(*args):
            raise OSError("test detail must not be logged")
        rows = j.measure(self.pairs, fail)
        self.assertEqual(len(rows), 1)  # fail fast; no repeated expensive calls
        self.assertEqual(j.summarize(rows)["valid"], 0)
        self.assertTrue(all(r["error_type"] == "OSError" for r in rows))
        self.assertNotIn("test detail", json.dumps(rows))

    def test_model_manifest(self):
        def api(path):
            if path == "/api/tags":
                return {"models": [{"name": j.MODEL, "digest": "synthetic"}]}
            return {"version": "test-version"}
        self.assertEqual(j.manifest(api)["digest"], "synthetic")
        with self.assertRaises(ValueError):
            j.manifest(lambda p: {"models": []})


if __name__ == "__main__":
    unittest.main()

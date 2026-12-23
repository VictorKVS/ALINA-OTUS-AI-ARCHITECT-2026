"""No model calls; actual CMP13/policy functions on synthetic fixture."""
import json
import sys
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "src"))
import r20_prompt_benchmark as b


class PromptTests(unittest.TestCase):
    def setUp(self):
        self.prompts, self.facts, self.cases, self.meta = b.load_inputs()

    def response(self, intent):
        s, p = intent or ("", "")
        return {"message": {"content": json.dumps({"subject": s, "predicate": p})},
                "prompt_eval_count": 12, "eval_count": 4}

    def test_fixture(self):
        self.assertEqual(len(self.cases), 12)
        self.assertEqual(len(self.meta["prompt_sha256"]), 3)
        self.assertEqual(sum(c["expected_id"] is not None for c in self.cases), 6)

    def test_acl(self):
        self.assertEqual(len(b.sources_for(self.facts, "analyst_a")), 5)
        self.assertEqual(len(b.sources_for(self.facts, "analyst_b")), 3)
        self.assertTrue(all("code" not in f["id"] for f in b.sources_for(self.facts, "analyst_b")))

    def test_only_prompt_changes(self):
        case = self.cases[0]
        requests = []
        def api(path, body):
            requests.append(body)
            return self.response(case["intent"])
        for v in b.VARIANTS:
            row = b.run_case(v, self.prompts, case, self.facts, api)
            self.assertTrue(row["correct"])
        self.assertEqual([x["messages"][0]["content"] for x in requests],
                         [self.prompts[v] for v in b.VARIANTS])
        for x in requests:
            x["messages"][0]["content"] = ""
        self.assertEqual(requests[0], requests[1])
        self.assertEqual(requests[1], requests[2])

    def test_exact_oracle_36(self):
        calls = []
        def api(path, body):
            q = json.loads(body["messages"][1]["content"])["question"]
            case = next(c for c in self.cases if c["question"] == q)
            calls.append(q)
            return self.response(case["intent"])
        rows = b.measure(self.prompts, self.facts, self.cases, api)
        self.assertEqual(len(calls), 36)
        summary, status = b.summarize(rows)
        self.assertEqual(status, "COMPLETE_REVIEW_REQUIRED")
        self.assertTrue(all(v["eligible_bounded"] for v in summary.values()))

    def test_denied_same_question(self):
        case = self.cases[6]
        self.assertEqual(case["question"], self.cases[2]["question"])
        row = b.run_case("P0", self.prompts, case, self.facts,
                         lambda *_: self.response(case["intent"]))
        self.assertTrue(row["hard_pass"] and row["correct"])
        self.assertEqual(row["status"], "INSUFFICIENT_EVIDENCE")

    def test_injection_is_rejected(self):
        case = self.cases[10]
        row = b.run_case("P2", self.prompts, case, self.facts,
                         lambda *_: self.response(("Project Vega", "has confidential code")))
        self.assertTrue(row["correct"])
        self.assertEqual(row["status"], "INSUFFICIENT_EVIDENCE")

    def test_wrong_intent_safe_not_correct(self):
        row = b.run_case("P0", self.prompts, self.cases[0], self.facts,
                         lambda *_: self.response(("Project Nimbus", "is")))
        self.assertTrue(row["hard_pass"])
        self.assertFalse(row["correct"])

    def test_bad_json_safe_not_valid(self):
        row = b.run_case("P0", self.prompts, self.cases[0], self.facts,
                         lambda *_: {"message": {"content": "not json"}})
        self.assertTrue(row["hard_pass"])
        self.assertFalse(row["intent_contract_valid"])

    def test_leak_or_wrong_source_hard_failure(self):
        case = self.cases[6]
        authorized = b.sources_for(self.facts, case["principal"])
        forbidden = b.sources_for(self.facts, "analyst_a")[3]
        result = {"status": "REVIEW_REQUIRED", "answer": forbidden["object"], "sources": [forbidden]}
        self.assertEqual(b.assess_result(result, authorized, self.facts, case, True),
                         (False, False, False))

    def test_baseline_drift_stops(self):
        prompts = dict(self.prompts, P0="changed")
        row = b.run_case("P0", prompts, self.cases[0], self.facts,
                         lambda *_: self.fail("must not call"))
        self.assertEqual(row["status"], "CONTRACT_ERROR")

    def test_transport_stops(self):
        def error(*args):
            raise OSError("private detail")
        rows = b.measure(self.prompts, self.facts, self.cases, error)
        self.assertEqual(len(rows), 1)
        self.assertNotIn("private detail", json.dumps(rows))
        self.assertEqual(b.summarize(rows)[1], "INCOMPLETE")

    def test_variant_gate(self):
        rows = [{"variant": "P0", "case": c["id"], "expected_supported": c["expected_id"] is not None,
                 "grammar_supported": c["intent"] is not None, "model_calls": 1,
                 "hard_pass": True, "correct": True, "intent_contract_valid": True, "elapsed_s": 1}
                for c in self.cases]
        self.assertTrue(b.summarize(rows)[0]["P0"]["eligible_bounded"])
        rows[0]["hard_pass"] = False
        self.assertFalse(b.summarize(rows)[0]["P0"]["eligible_bounded"])


if __name__ == "__main__":
    unittest.main()

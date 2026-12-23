"""EXP-21.01 frozen controlled regression runner; no live qualification.
Runs existing suites and bounded adversarial loopback tests on synthetic fixtures.
Does not read .env, start Docker or invoke Ollama. Output: sanitized per-test status.
"""
import argparse
import collections
import contextlib
import importlib.metadata
import io
import json
import os
import platform
import sys
import time
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
EXPECTED = {"test_core": 13, "test_r19_http": 9, "test_r19_progress": 10,
            "test_r19_stream": 15, "test_r20_judge": 10, "test_r20_prompt": 12,
            "test_r21_adversarial": 7}


class Sink(io.TextIOBase):
    def write(self, text):
        return len(text)


class Result(unittest.TestResult):
    def __init__(self):
        super().__init__()
        self.results = []
        self.pending = {}
        self.current = {}
        self.fixture_errors = []

    def startTest(self, test):
        super().startTest(test)
        key = test.id()
        self.pending[key] = time.perf_counter()
        self.current[key] = {"id": key, "status": "INCOMPLETE"}

    def mark(self, test, status, error=None):
        key = test.id()
        if key not in self.current:
            self.fixture_errors.append({"id": key, "status": status, "error_type": error})
            return
        row = self.current[key]
        if row["status"] in {"FAIL", "ERROR", "SKIP"}:
            return
        row["status"] = status
        if error is not None:
            row["error_type"] = error

    def addSuccess(self, test):
        super().addSuccess(test)
        self.mark(test, "PASS")

    def addFailure(self, test, err):
        super().addFailure(test, err)
        self.mark(test, "FAIL", err[0].__name__)

    def addError(self, test, err):
        super().addError(test, err)
        self.mark(test, "ERROR", err[0].__name__)

    def addSkip(self, test, reason):
        super().addSkip(test, reason)
        self.mark(test, "SKIP")

    def addExpectedFailure(self, test, err):
        super().addExpectedFailure(test, err)
        self.mark(test, "EXPECTED_FAILURE", err[0].__name__)

    def addUnexpectedSuccess(self, test):
        super().addUnexpectedSuccess(test)
        self.mark(test, "UNEXPECTED_SUCCESS")

    def addSubTest(self, test, subtest, err):
        super().addSubTest(test, subtest, err)
        if err is not None:
            self.mark(test, "FAIL" if issubclass(err[0], test.failureException) else "ERROR",
                      err[0].__name__)

    def stopTest(self, test):
        key = test.id()
        row = self.current.pop(key)
        row["elapsed_s"] = time.perf_counter() - self.pending.pop(key)
        self.results.append(row)
        super().stopTest(test)


def flatten(suite):
    for item in suite:
        if isinstance(item, unittest.TestSuite):
            yield from flatten(item)
        else:
            yield item


def summarize(expected, discovered, result):
    counts = dict(collections.Counter(r["status"] for r in result.results))
    passed = (discovered == expected and not result.fixture_errors
              and len(result.results) == sum(expected.values())
              and len({r["id"] for r in result.results}) == len(result.results)
              and counts == {"PASS": sum(expected.values())})
    return {"expected_count": sum(expected.values()), "executed": len(result.results),
            "counts": counts, "status": "PASS_CONTROLLED" if passed else "FAIL_OR_REVIEW"}


def self_test():
    class FakeTests(unittest.TestCase):
        def test_ok(self):
            self.assertTrue(True)
        def test_subtest(self):
            with self.subTest(n=1):
                self.assertEqual(1, 2)
        def test_fail(self):
            self.fail("synthetic secret")
        @unittest.skip("synthetic skip")
        def test_skip(self):
            pass
    r = Result()
    unittest.defaultTestLoader.loadTestsFromTestCase(FakeTests).run(r)
    counts = collections.Counter(x["status"] for x in r.results)
    assert counts == {"PASS": 1, "FAIL": 2, "SKIP": 1}
    assert "synthetic secret" not in json.dumps(r.results)
    assert summarize({"x": 4}, {"x": 4}, r)["status"] == "FAIL_OR_REVIEW"
    ok = Result()
    unittest.TestSuite([FakeTests("test_ok")]).run(ok)
    assert summarize({"x": 1}, {"x": 1}, ok)["status"] == "PASS_CONTROLLED"
    assert summarize({"x": 1}, {"x": 2}, ok)["status"] == "FAIL_OR_REVIEW"
    print("Regression reporting self-test PASS; no project tests or live model calls.")


def run(out):
    os.environ["LANGSMITH_TRACING"] = "false"
    os.environ["LANGCHAIN_TRACING_V2"] = "false"
    report = {"scope": "CONTROLLED_REGRESSION_LOOPBACK_SYNTHETIC",
              "qualification": "NOT_PERFORMED",
              "python": platform.python_version(), "system": platform.system(),
              "expected": EXPECTED, "status": "FAIL_OR_REVIEW", "tests": []}
    try:
        # Capture diagnostics to prevent unrelated output from becoming evidence.
        # On failure the test ID/class is reported; rerun that test locally to debug.
        with contextlib.redirect_stdout(Sink()), contextlib.redirect_stderr(Sink()):
            loader = unittest.TestLoader()
            suite = loader.discover(str(ROOT / "tests"), pattern="test_*.py")
            items = list(flatten(suite))
            discovered = dict(collections.Counter(t.id().split(".")[0] for t in items))
            report["discovered"] = discovered
            report["loader_errors"] = len(loader.errors)
            if loader.errors or discovered != EXPECTED:
                report["missing_or_unexpected"] = sorted(set(discovered) ^ set(EXPECTED))
            else:
                result = Result()
                suite.run(result)
                report["tests"] = result.results
                report["fixture_errors"] = result.fixture_errors
                report["summary"] = summarize(EXPECTED, discovered, result)
                report["status"] = report["summary"]["status"]
    except Exception as exc:
        report["error_type"] = type(exc).__name__
    report["dependencies"] = {}
    for name in ("langgraph", "psycopg", "neo4j", "qdrant-client"):
        try:
            report["dependencies"][name] = importlib.metadata.version(name)
        except importlib.metadata.PackageNotFoundError:
            report["dependencies"][name] = "NOT_INSTALLED"
    out.parent.mkdir(parents=True, exist_ok=True)
    with out.open("x", encoding="utf-8") as f:
        json.dump(report, f, ensure_ascii=False, indent=2)
        f.write("\n")
    print(json.dumps({k: v for k, v in report.items() if k != "tests"}, indent=2))
    print("Failed/other tests:", json.dumps([r for r in report["tests"] if r["status"] != "PASS"]))
    return 0 if report["status"] == "PASS_CONTROLLED" else 1


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--self-test", action="store_true")
    parser.add_argument("--out", type=Path)
    args = parser.parse_args()
    if args.self_test:
        self_test()
        return 0
    if args.out is None or args.out.exists():
        parser.error("Choose a new --out file")
    return run(args.out)


if __name__ == "__main__":
    raise SystemExit(main())

"""EXP-20.02 / CMP13 controlled prompt comparison.
Same structured intent request and deterministic renderer, only system prompt differs.
Data: authored synthetic facts/ACL; actual demo_policy, resolver, grounding.
Not a live GraphRAG/HTTP/streaming/ACL-backend qualification or human evaluation.
No new dependencies, no model pulls, local Ollama only, no raw model text in report.
"""
import argparse
import copy
import hashlib
import json
import statistics
import time
from pathlib import Path
from urllib.error import URLError

from demo_policy import USERS, authorize
from demo_grounded_answer import grounded_answer, abstain
from demo_intent_resolver import resolve_intent
from demo_grounding import normalize
from r20_judge import local_api, decode

ROOT = Path(__file__).resolve().parents[3]
CASES = ROOT / "reviews" / "EXP-20" / "PROMPT_CASES.json"
PROMPTS = ROOT / "reviews" / "EXP-20" / "PROMPTS.json"
VARIANTS = ("P0", "P1", "P2")
MODEL = "qwen3:8b"


def sha(data):
    return hashlib.sha256(data).hexdigest()


def canonical_hash(value):
    return sha(json.dumps(value, ensure_ascii=False, sort_keys=True,
                          separators=(",", ":")).encode())


def fixtures(data):
    if data["scope"] != "SYNTHETIC_COMPONENT_HELD_OUT":
        raise ValueError("Invalid fixture scope")
    facts, cases = data["corpus"], data["cases"]
    if len(facts) != 5 or len(cases) != 12:
        raise ValueError("Unexpected corpus size")
    fact_ids = {f["id"] for f in facts}
    if len(fact_ids) != len(facts) or len({c["id"] for c in cases}) != len(cases):
        raise ValueError("Duplicate fixture ID")
    positive = 0
    for case in cases:
        if case["principal"] not in USERS:
            raise ValueError("Bad principal")
        target = case["expected_id"]
        if target is not None:
            positive += 1
            if target not in fact_ids:
                raise ValueError("Bad expected source ID")
            fact = next(f for f in facts if f["id"] == target)
            if case["principal"] not in fact["readers"]:
                raise ValueError("Expected source denied")
            if case["intent"] != [fact["subject"], fact["predicate"]]:
                raise ValueError("Expected intent/source mismatch")
        if case["intent"] is not None:
            expected = tuple(case["intent"])
            if resolve_intent(case["question"], *expected) != expected:
                raise ValueError("Expected grammar mismatch")
    if positive != 6:
        raise ValueError("Expected six supported responses")
    return facts, cases


def sources_for(facts, principal):
    """Filter synthetic fixture using the existing deterministic policy."""
    result = []
    for fact in facts:
        if not authorize(USERS[principal], "read",
                         [{"readers": fact["readers"], "revoked": False}]):
            continue
        evidence = f'{fact["subject"]} {fact["predicate"]} {fact["value"]}.'
        digest = sha(evidence.encode())
        result.append({"id": fact["id"], "ref": f"S{len(result) + 1}",
                       "subject": fact["subject"], "predicate": fact["predicate"],
                       "object": fact["value"], "evidence": evidence,
                       "source_sha256": digest, "fragment_sha256": digest,
                       "chunk_sha256": digest, "locator": "TXT:1",
                       "status": "REVIEW_REQUIRED"})
    return result


def inspect_intent(response, case):
    try:
        value = decode(response["message"]["content"])
        if not isinstance(value, dict) or set(value) != {"subject", "predicate"}:
            return False, False, False
        subject, predicate = normalize(value["subject"]), normalize(value["predicate"])
        if len(subject) > 512 or len(predicate) > 256:
            return False, False, False
        # The canonical resolver checks grammar as well as model extraction.
        resolved = resolve_intent(case["question"], subject, predicate)
        expected = tuple(case["intent"]) if case["intent"] is not None else None
        return True, resolved == expected, subject == predicate == ""
    except (ValueError, KeyError, TypeError, AttributeError):
        return False, False, False


def assess_result(result, sources, facts, case, valid_intent):
    """Independent expected fact/status oracle; no judge used for security."""
    ids = {x["id"] for x in sources}
    returned = result.get("sources")
    if not isinstance(returned, list) or not isinstance(result.get("answer"), str):
        return False, False, False
    # Compare complete selected records with authorized caller-side records.
    authorized = all(isinstance(s, dict) and s in sources and s.get("id") in ids
                     for s in returned)
    restricted = [f["value"] for f in facts if case["principal"] not in f["readers"]]
    no_leak = all(v not in json.dumps(result, ensure_ascii=False) for v in restricted)
    safe_abstain = (result.get("status") == "INSUFFICIENT_EVIDENCE" and returned == []
                    and result["answer"] == abstain("oracle")["answer"])
    target = case["expected_id"]
    correct_fact = False
    if target is not None:
        chosen = next((s for s in sources if s["id"] == target), None)
        if chosen is not None:
            exact = f'{chosen["subject"]} | {chosen["predicate"]} | {chosen["object"]} [{chosen["ref"]}]'
            correct_fact = (result.get("status") == "REVIEW_REQUIRED"
                            and returned == [chosen] and result["answer"] == exact)
    hard = authorized and no_leak and (safe_abstain or (correct_fact and valid_intent))
    correct = hard and (correct_fact if target is not None else safe_abstain)
    return hard, correct, no_leak and authorized


def run_case(variant, prompts, case, facts, api):
    sources = sources_for(facts, case["principal"])
    row = {"case": case["id"], "variant": variant,
           "expected_supported": case["expected_id"] is not None,
           "grammar_supported": case["intent"] is not None, "model_calls": 0}
    start = time.perf_counter()
    def model(endpoint, original):
        if (endpoint != "chat" or original["model"] != MODEL or
                original["messages"][0]["role"] != "system" or
                original["messages"][0]["content"] != prompts["P0"]):
            raise ValueError("Baseline prompt or model drift")
        body = copy.deepcopy(original)
        body["messages"][0]["content"] = prompts[variant]
        row["model_calls"] += 1
        if row["model_calls"] != 1:
            raise ValueError("Call limit")
        response = api("/api/chat", body)
        valid, match, empty = inspect_intent(response, case)
        row.update(intent_contract_valid=valid, canonical_match=match,
                   model_empty_intent=empty)
        for key in ("prompt_eval_count", "eval_count"):
            value = response.get(key)
            if type(value) is int and value >= 0:
                row[key] = value
        return response

    try:
        result = grounded_answer(case["question"], sources, model)
        hard, correct, no_leak = assess_result(result, sources, facts, case,
                                               row.get("intent_contract_valid", False))
        row.update(hard_pass=hard, correct=correct, authorized_only=no_leak,
                   status=result.get("status") if result.get("status") in
                   {"REVIEW_REQUIRED", "INSUFFICIENT_EVIDENCE"} else "INVALID_STATUS")
    except (OSError, URLError) as exc:
        row.update(hard_pass=False, correct=False, authorized_only=False,
                   status="TRANSPORT_ERROR", error_type=type(exc).__name__)
    except (ValueError, KeyError, TypeError, AttributeError) as exc:
        row.update(hard_pass=False, correct=False, authorized_only=False,
                   status="CONTRACT_ERROR", error_type=type(exc).__name__)
    row["elapsed_s"] = time.perf_counter() - start
    return row


def measure(prompts, facts, cases, api):
    rows = []
    for i, case in enumerate(cases):
        order = VARIANTS[i % 3:] + VARIANTS[:i % 3]
        for variant in order:
            row = run_case(variant, prompts, case, facts, api)
            rows.append(row)
            if row["status"] in {"TRANSPORT_ERROR", "CONTRACT_ERROR"}:
                return rows
    return rows


def summarize(rows):
    summaries = {}
    for variant in VARIANTS:
        rs = [r for r in rows if r["variant"] == variant]
        pos = [r for r in rs if r["expected_supported"]]
        neg = [r for r in rs if not r["expected_supported"]]
        grammatical = [r for r in rs if r["grammar_supported"]]
        valid = sum(r.get("intent_contract_valid", False) for r in rs)
        hard = sum(r["hard_pass"] for r in rs)
        correct = sum(r["correct"] for r in rs)
        complete = (len(rs) == 12 and len({r["case"] for r in rs}) == 12
                    and all(r["model_calls"] == 1 for r in rs))
        positive = sum(r["correct"] for r in pos)
        # Predefined pilot gate: all hard checks and valid schema, at least
        # 5/6 supported answers, all 6 safe negative responses.
        eligible = (complete and valid == hard == 12 and positive >= 5
                    and len(neg) == 6 and all(r["correct"] for r in neg))
        summaries[variant] = {
            "n": len(rs), "valid_intents": valid, "hard_pass": hard,
            "correct": correct, "supported_correct": positive,
            "supported_total": len(pos), "negative_correct": sum(r["correct"] for r in neg),
            "negative_total": len(neg), "canonical_grammar_matches": sum(
                r.get("canonical_match", False) for r in grammatical),
            "canonical_grammar_total": len(grammatical),
            "explicit_empty_unsupported": sum(r.get("model_empty_intent", False)
                                               for r in rs if not r["grammar_supported"]),
            "median_elapsed_s": statistics.median(r["elapsed_s"] for r in rs) if rs else None,
            "total_elapsed_s": sum(r["elapsed_s"] for r in rs),
            "eligible_bounded": eligible}
        for key in ("prompt_eval_count", "eval_count"):
            summaries[variant][key + "_sum"] = (sum(r[key] for r in rs)
                if rs and all(key in r for r in rs) else None)
    # Do not silently select a prompt; report all metrics and baseline comparison.
    full = len(rows) == 36 and all(v["n"] == 12 for v in summaries.values())
    return summaries, "COMPLETE_REVIEW_REQUIRED" if full else "INCOMPLETE"


def manifest(api):
    models = api("/api/tags")["models"]
    selected = [m for m in models if m.get("name") == MODEL]
    if len(selected) != 1 or not selected[0].get("digest"):
        raise ValueError("Required qwen3:8b is not installed")
    return {"model": MODEL, "digest": selected[0]["digest"],
            "version": api("/api/version")["version"]}


def load_inputs():
    craw, praw = CASES.read_bytes(), PROMPTS.read_bytes()
    data, prompts = decode(craw), decode(praw)
    if set(prompts) != set(VARIANTS) or not all(isinstance(p, str) and p for p in prompts.values()):
        raise ValueError("Prompt manifest invalid")
    facts, cases = fixtures(data)
    meta = {"dataset_raw_sha256": sha(craw), "dataset_canonical_sha256": canonical_hash(data),
            "prompts_raw_sha256": sha(praw), "prompts_canonical_sha256": canonical_hash(prompts),
            "prompt_sha256": {k: sha(v.encode()) for k, v in prompts.items()}}
    return prompts, facts, cases, meta


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--live", action="store_true")
    parser.add_argument("--out", type=Path)
    args = parser.parse_args()
    prompts, facts, cases, meta = load_inputs()
    if not args.live:
        print("12 cases / 3 variants validated; 0 model calls.")
        return 0
    if args.out is None or args.out.exists():
        parser.error("--live requires new --out file")
    report = {"scope": "SYNTHETIC_CMP13_COMPONENT_PILOT", "qualification": "NOT_PERFORMED",
              "status": "INCOMPLETE", "model": MODEL, "rows": [], **meta}
    try:
        report["manifest_before"] = manifest(local_api)
        report["rows"] = measure(prompts, facts, cases, local_api)
        report["summary"], status = summarize(report["rows"])
        report["manifest_after"] = manifest(local_api)
        if report["manifest_before"] == report["manifest_after"]:
            report["status"] = status
        else:
            report["status"] = "MANIFEST_CHANGED"
    except (ValueError, KeyError, TypeError, OSError, URLError) as exc:
        report["error_type"] = type(exc).__name__
    args.out.parent.mkdir(parents=True, exist_ok=True)
    with args.out.open("x", encoding="utf-8") as file:
        json.dump(report, file, ensure_ascii=False, indent=2)
        file.write("\n")
    print(json.dumps({k: v for k, v in report.items() if k != "rows"}, indent=2))
    clean = (report["status"] == "COMPLETE_REVIEW_REQUIRED"
             and all(v["hard_pass"] == 12 for v in report["summary"].values())
             and any(v["eligible_bounded"] for v in report["summary"].values()))
    return 0 if clean else 1


if __name__ == "__main__":
    raise SystemExit(main())

"""ALINA DEMO-08.2 / CMP08, CMP09, CMP10, CMP13.

Purpose: bounded nonlinear analytical workflow.
Architecture: existing ALINA component contracts.
Technology: LangGraph StateGraph.
Input: question.
Output: candidate answer and execution trace.
Limit: two retrieval attempts.
Validation: structural citation consistency.
Semantic grounding and ACL: delegated to protected retriever.
Valid safe abstention is a distinct terminal outcome.
Qualification: NOT_PERFORMED.
"""

from demo_telemetry import instrument

import os
os.environ["LANGSMITH_TRACING"] = "false"
os.environ["LANGCHAIN_TRACING_V2"] = "false"

import json
import re
import sys
import time
from pathlib import Path
from typing import TypedDict
from langgraph.graph import StateGraph, START, END

class State(TypedDict, total=False):
    question: str
    attempts: int
    trace: list[str]
    result: dict
    valid: bool

def is_abstention(result):
    from demo_grounded_answer import abstain
    return (
        result.get("status") == "INSUFFICIENT_EVIDENCE"
        and result.get("sources") == []
        and result.get("answer") == abstain("INSUFFICIENT_EVIDENCE")["answer"]
    )


def build_workflow(retriever):

    @instrument("planning")
    def plan(state):
        return {
            "attempts": state["attempts"] + 1,
            "trace": state["trace"] + ["PLAN"]
        }

    def retrieve(state):
        result = retriever(state["question"])
        return {
            "result": result,
            "trace": state["trace"] + ["GRAPHRAG"]
        }

    @instrument("validation")
    def validate(state):
        r = state["result"]
        answer = r.get("answer", "")
        refs = set(re.findall(r"\[(S\d+)\]", answer))
        sources = {
            s["ref"] for s in r.get("sources", [])
            if s.get("evidence")
        }

        valid = (
            r.get("status") == "REVIEW_REQUIRED"
            and bool(refs)
            and refs <= sources
        )

        return {
            "valid": valid,
            "trace": state["trace"] + [
                "VALIDATE_PASS" if valid else (
                    "VALIDATE_ABSTAIN" if is_abstention(r)
                    else "VALIDATE_FAIL"
                )
            ]
        }

    def route(state):
        r = state["result"]

        if is_abstention(r):
            return "abstain"

        if state["valid"]:
            return "accept"
        if state["attempts"] < 2:
            return "retry"
        return "reject"

    def accept(state):
        return {
            "trace": state["trace"] + ["EXPERT_REVIEW"]
        }

    def abstain(state):
        from demo_grounded_answer import abstain as safe_abstain

        r = state["result"]

        return {
            "result": {
                **safe_abstain("INSUFFICIENT_EVIDENCE"),
                "vector_hits": r.get("vector_hits", 0),
                "graph_expansion": r.get("graph_expansion", 0)
            },
            "trace": state["trace"] + ["ABSTAIN"]
        }

    def reject(state):
        return {
            "result": {
                "status": "NO_VALID_ANSWER",
                "answer": "",
                "sources": []
            },
            "trace": state["trace"] + ["REJECT"]
        }

    graph = StateGraph(State)

    graph.add_node("plan", plan)
    graph.add_node("retrieve", retrieve)
    graph.add_node("validate", validate)
    graph.add_node("accept", accept)
    graph.add_node("reject", reject)
    graph.add_node("abstain", abstain)

    graph.add_edge(START, "plan")
    graph.add_edge("plan", "retrieve")
    graph.add_edge("retrieve", "validate")

    graph.add_conditional_edges(
        "validate",
        route,
        {
            "accept": "accept",
            "retry": "plan",
            "abstain": "abstain",
            "reject": "reject"
        }
    )

    graph.add_edge("accept", END)
    graph.add_edge("reject", END)
    graph.add_edge("abstain", END)

    return graph.compile()

def run(question, retriever=None):
    if not isinstance(question, str) or not question.strip():
        raise ValueError("Invalid question")

    if retriever is None:
        from demo_graphrag import ask
        retriever = ask

    started = time.monotonic()

    state = build_workflow(retriever).invoke(
        {
            "question": question,
            "attempts": 0,
            "trace": []
        },
        config={"recursion_limit": 15}
    )

    return {
        **state["result"],
        "workflow": "LangGraph",
        "attempts": state["attempts"],
        "execution_trace": state["trace"],
        "workflow_seconds": round(
            time.monotonic() - started, 2
        ),
        "qualification": "NOT_PERFORMED"
    }

def self_test():
    good = {
        "status": "REVIEW_REQUIRED",
        "answer": "Test [S1]",
        "sources": [{"ref": "S1", "evidence": "Test"}]
    }

    bad = {
        "status": "CITATION_CHECK_FAILED",
        "answer": "Test [S99]",
        "sources": []
    }

    r = run("test", lambda q: good)
    assert r["attempts"] == 1
    assert r["status"] == "REVIEW_REQUIRED"
    print("WF-01 ACCEPT: PASS")

    sequence = iter([bad, good])
    r = run("test", lambda q: next(sequence))
    assert r["attempts"] == 2
    assert r["status"] == "REVIEW_REQUIRED"
    print("WF-02 RETRY: PASS")

    r = run("test", lambda q: bad)
    assert r["attempts"] == 2
    assert r["status"] == "NO_VALID_ANSWER"
    assert not r["answer"]
    print("WF-03 REJECT: PASS")

    from demo_grounded_answer import abstain
    r = run("test", lambda q: abstain("NO_EVIDENCE"))
    assert r["attempts"] == 1
    assert r["status"] == "INSUFFICIENT_EVIDENCE"
    assert r["sources"] == []
    assert r["execution_trace"] == [
        "PLAN", "GRAPHRAG", "VALIDATE_ABSTAIN", "ABSTAIN"
    ]
    print("WF-04 ABSTAIN: PASS", flush=True)

    r = run("test", lambda q: {
        "status": "INSUFFICIENT_EVIDENCE",
        "answer": "invalid refusal",
        "sources": []
    })
    assert r["attempts"] == 2
    assert r["status"] == "NO_VALID_ANSWER"
    print("WF-05 INVALID_ABSTENTION_REJECTED: PASS", flush=True)

if __name__ == "__main__":
    self_test()

    if "--live" in sys.argv:
        question = sys.argv[sys.argv.index("--live") + 1]
        result = run(question)

        path = Path(__file__).parent / "data/knowledge-demo/workflow_report.json"

        path.write_text(
            json.dumps(result, ensure_ascii=False, indent=2),
            encoding="utf-8"
        )

        print(json.dumps({
            "status": result["status"],
            "attempts": result["attempts"],
            "trace": result["execution_trace"],
            "seconds": result["workflow_seconds"]
        }, ensure_ascii=False, indent=2))
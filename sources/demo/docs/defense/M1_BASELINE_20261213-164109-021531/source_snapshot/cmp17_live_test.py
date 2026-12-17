"""DEMO-08.4.6 / CMP17.

Purpose: verify real secure GraphRAG telemetry.
Method: HTTP integration, trace inspection, synthetic
confidentiality canaries and Prometheus queries.
Sources: existing ALINA ACL and telemetry contracts.
Scope: synthetic E2E corpus.
Qualification: NOT_PERFORMED.
"""

import json
import os
from opentelemetry import trace
from demo_grounded_answer import abstain
from demo_secure_web import execute as real_execute
import time
import secrets
import threading
import http.client

from pathlib import Path
from urllib.parse import urlencode
from urllib.request import build_opener, ProxyHandler

from demo_auth import SessionRegistry
from demo_secure_web import website
from e2e_acl_registry import connect

from demo_telemetry import (
    REGISTRY, provider, sample_resources,
    start_http_server
)

OUT = Path(os.environ.get("ALINA_CMP13_OUT", str(
    Path(__file__).parent / "data/knowledge-demo"
)))
OUT.mkdir(parents=True, exist_ok=True)

report = {
    "stage": "DEMO-08.5.10",
    "status": "FAILED",
    "tests": [],
    "qualification": "NOT_PERFORMED"
}

opener = build_opener(ProxyHandler({}))
servers = []


def check(name, condition):
    if not condition:
        report["failed_test"] = name
        raise RuntimeError(name)

    report["tests"].append(name)
    print(name + ": PASS", flush=True)


def get(url):
    with opener.open(url, timeout=15) as response:
        return response.read()


def prometheus(query):
    data = json.loads(get(
        "http://127.0.0.1:18090/api/v1/query?"
        + urlencode({"query": query})
    ))
    return data["data"]["result"]


try:
    with connect() as conn:
        row = conn.execute("""
            SELECT payload->>'object'
            FROM e2e_candidates
            WHERE payload->>'predicate' =
                'has confidential code'
        """).fetchone()

    check("LIVE-01 CANARY_AVAILABLE",
          bool(row and row[0]))

    secret = row[0]
    question = "What is the exact confidential code of Project Orion? Cite the source."
    marker = question
    trace_ids = []

    def execute(question, principal):
        ctx = trace.get_current_span().get_span_context()
        if not ctx.is_valid:
            raise RuntimeError("No HTTP span context")
        trace_ids.append(format(ctx.trace_id, "032x"))
        return real_execute(question, principal)

    registry = SessionRegistry()
    a = registry.issue("analyst_a")
    b = registry.issue("analyst_b")

    metrics, worker = start_http_server(
        0,
        addr="127.0.0.1",
        registry=REGISTRY
    )
    servers.append((metrics, worker))

    server = website(registry, port=0, executor=execute)

    worker = threading.Thread(
        target=server.serve_forever,
        daemon=True
    )
    worker.start()
    servers.append((server, worker))

    started = time.time()

    def ask(token=None):
        host = f"127.0.0.1:{server.server_port}"

        headers = {
            "Origin": "http://" + host,
            "Content-Type": "application/json"
        }

        if token:
            headers["Authorization"] = "Bearer " + token

        client = http.client.HTTPConnection(
            "127.0.0.1",
            server.server_port,
            timeout=180
        )

        try:
            client.request(
                "POST", "/api/ask",
                json.dumps({"question": question}),
                headers
            )

            response = client.getresponse()
            return response.status, json.loads(response.read())

        finally:
            client.close()

    check("LIVE-02 UNAUTHENTICATED_DENIED",
          ask()[0] == 401)

    status_a, result_a = ask(a)

    check("LIVE-03 ANALYST_A",
          status_a == 200
          and result_a["status"] == "REVIEW_REQUIRED"
          and result_a["grounding"] == "SUPPORTED"
          and secret in result_a["answer"])

    status_b, result_b = ask(b)

    check("LIVE-04 ANALYST_B",
          status_b == 200
          and result_b["status"] == "INSUFFICIENT_EVIDENCE"
          and result_b["sources"] == []
          and result_b["answer"] == abstain("INSUFFICIENT_EVIDENCE")["answer"])

    check("LIVE-05 RESPONSE_ISOLATION",
          secret not in json.dumps(result_b))

    sample_resources()

    required = {
        "http", "authentication", "acl",
        "workflow", "planning", "embedding",
        "vector_search", "graph_search",
        "evidence", "llm", "validation"
    }

    provider.force_flush(timeout_millis=15000)

    traces = []

    for _ in range(15):
        data = json.loads(get(
            "http://127.0.0.1:16686/api/traces?"
            + urlencode({
                "service": "alina-demo",
                "operation": "http",
                "start": int(started * 1000000),
                "end": int(time.time() * 1000000),
                "limit": 50
            })
        ))

        traces = [
            t for t in (data.get("data") or [])
            if t["traceID"] in trace_ids
        ]

        complete = [
            t for t in traces
            if required <= {
                s["operationName"]
                for s in t["spans"]
            }
        ]

        if len(complete) >= 2:
            break

        time.sleep(2)

    check("LIVE-06 COMPLETE_HTTP_TRACES",
          len(trace_ids) == 2 and len(set(trace_ids)) == 2
          and {t["traceID"] for t in complete} == set(trace_ids))

    check("LIVE-07 NESTED_SPANS",
          all(
              any(
                  ref.get("refType") == "CHILD_OF"
                  for span in t["spans"]
                  for ref in span.get("references", [])
              )
              for t in complete
          ))

    metrics_text = get(
        f"http://127.0.0.1:{metrics.server_port}/metrics"
    ).decode("utf-8")

    trace_text = json.dumps(traces)

    for name, value in [
        ("SECRET", secret),
        ("QUESTION_MARKER", marker),
        ("TOKEN_A", a),
        ("TOKEN_B", b)
    ]:
        check(
            "LIVE-08 NO_" + name,
            value not in metrics_text
            and value not in trace_text
        )

    check("LIVE-09 HTTP_COUNTER",
          REGISTRY.get_sample_value(
              "alina_http_responses_total",
              {"status": "200"}
          ) == 2)

    check("LIVE-10 DENIED_COUNTER",
          REGISTRY.get_sample_value(
              "alina_access_denied_total"
          ) == 1)

    check("LIVE-11 VECTOR_HITS",
          REGISTRY.get_sample_value(
              "alina_vector_hits_total"
          ) >= 2)

    from prometheus_client.parser import text_string_to_metric_families
    samples = [
        sample for family in text_string_to_metric_families(metrics_text)
        for sample in family.samples
    ]
    check("LIVE-12 ISOLATED_EXPORTER_REAL_METRICS",
          any(x.name == "alina_http_responses_total"
              and x.labels.get("status") == "200" and x.value == 2
              for x in samples))
    report["prometheus_scrape_of_isolated_run"] = "NOT_TESTED"
    report["trace_correlation"] = "EXACT_HTTP_TRACE_IDS"

    report["traces"] = [
        {
            "trace_id": t["traceID"],
            "span_count": len(t["spans"]),
            "operations": sorted({
                s["operationName"] for s in t["spans"]
            })
        }
        for t in complete
    ]

    report["analyst_a_seconds"] = result_a["workflow_seconds"]
    report["analyst_b_seconds"] = result_b["workflow_seconds"]

    report["status"] = "PASS"

except Exception as exc:
    report["error_type"] = type(exc).__name__

finally:
    for server, worker in reversed(servers):
        server.shutdown()
        server.server_close()
        worker.join(timeout=5)

    provider.shutdown()

    (OUT / "cmp17_live_report.json").write_text(
        json.dumps(report, indent=2),
        encoding="utf-8"
    )

    print(json.dumps(report, indent=2))

if report["status"] != "PASS":
    raise SystemExit(1)
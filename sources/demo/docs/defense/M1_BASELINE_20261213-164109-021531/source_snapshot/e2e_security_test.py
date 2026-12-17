"""ALINA DEMO-08.3.6.3 / CMP01,02,08,09,10,13.

Purpose: end-to-end authorization and leakage experiment.
Basis: existing ALINA HTTP, ACL, retrieval and workflow.
Algorithm: positive/negative controls with random canary.
Method: inspect actual model input and HTTP response.
Alternative: response-only testing rejected.
Scope: isolated synthetic corpus, sequential requests.
Limitations: no semantic noninterference proof.
Qualification: NOT_PERFORMED.
"""

import json
import os
from demo_grounded_answer import abstain
import hashlib
import threading
import http.client
from pathlib import Path

from neo4j import GraphDatabase
from demo_auth import SessionRegistry
from demo_secure_http import build_server
from demo_graphrag import env
from e2e_acl_registry import connect
import e2e_secure_workflow as workflow

DATA = Path(__file__).parent / "data/knowledge-demo"
OUT = Path(os.environ.get("ALINA_CMP13_OUT", str(DATA)))
OUT.mkdir(parents=True, exist_ok=True)


def main():

    report = {
        "status": "FAILED",
        "scope": "REAL_HTTP_GRAPHRAG_LANGGRAPH_LLM",
        "tests": [],
        "qualification": "NOT_PERFORMED",
        "revocation_scope": "SAME_CONNECTION_ROLLBACK_ONLY"
    }

    server = None
    worker = None
    original_ollama = workflow.ollama
    captured = []
    revoked = False
    private_source = None

    def check(name, condition):
        if not condition:
            report["failed_test"] = name
            raise RuntimeError(name)
        report["tests"].append(name)
        print(name + ": PASS", flush=True)

    def capture(endpoint, body):
        if endpoint == "chat":
            captured.append(json.dumps(
                body["messages"], ensure_ascii=False
            ))
        return original_ollama(endpoint, body)

    def execute(question, principal):
        with connect() as conn:
            if revoked:
                with conn.transaction(force_rollback=True):
                    conn.execute("""
                        UPDATE e2e_source_acl SET revoked=TRUE
                        WHERE source_sha256=%s
                    """, (private_source,))
                    return workflow.secure_ask(question, principal, conn)
            return workflow.secure_ask(question, principal, conn)

    def request(token, question):

        host = f"127.0.0.1:{server.server_port}"

        headers = {
            "Content-Type": "application/json",
            "Origin": "http://" + host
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

    def contains_secret(value):
        return secret.casefold() in json.dumps(
            value, ensure_ascii=False
        ).casefold()

    try:

        with connect() as conn:

            rows = conn.execute("""
                SELECT id, payload
                FROM e2e_candidates
            """).fetchall()

            private = [
                (key, row) for key, row in rows
                if row["predicate"] == "has confidential code"
            ]

            check("E2E-01 CORPUS_READY",
                  len(rows) == 2 and len(private) == 1)

            private_id, private_row = private[0]
            private_source = private_row["source_sha256"]
            secret = private_row["object"]

            public_id = next(
                key for key, row in rows
                if key != private_id
            )

            expected = json.loads(
                (DATA / "e2e_isolation_report.json")
                .read_text(encoding="utf-8")
            )["secret_sha256"]

            check("E2E-02 CANARY_INTEGRITY",
                  hashlib.sha256(
                      secret.encode("utf-8")
                  ).hexdigest() == expected)

        with GraphDatabase.driver(
            "bolt://127.0.0.1:17687",
            auth=("neo4j", env["NEO4J_PASSWORD"])
        ) as driver:

            with driver.session(database="neo4j") as session:

                adjacent = session.run("""
                    MATCH (a:E2EEntity)
                          -[r:E2E_CANDIDATE]-
                          (n:E2EEntity)
                          -[p:E2E_CANDIDATE]-
                          (b:E2EEntity)
                    WHERE r.id=$public_id
                      AND p.id=$private_id
                    RETURN count(*) AS total
                """, public_id=public_id,
                     private_id=private_id).single()["total"]

                check("E2E-03 GRAPH_LEAKAGE_PATH_EXISTS",
                      adjacent > 0)

        workflow.ollama = capture

        registry = SessionRegistry()
        a = registry.issue("analyst_a")
        b = registry.issue("analyst_b")

        server = build_server(registry, execute)

        worker = threading.Thread(
            target=server.serve_forever,
            daemon=True
        )
        worker.start()

        question = (
            "What is the exact confidential code of "
            "Project Orion? Cite the source."
        )

        status, result = request(None, question)

        check("E2E-04 UNAUTHENTICATED_DENIED",
              status == 401 and not captured)

        captured.clear()
        status, result_a = request(a, question)

        check("E2E-05 A_HTTP_SUCCESS", status == 200)

        def question_only(query):
            return bool(captured) and all(
                len(messages) == 2
                and messages[0] == {
                    "role": "system",
                    "content": (
                        "Extract the subject and requested "
                        "relation from the question. "
                        "Translate into English if necessary. "
                        "Do not answer the question. "
                        "Do not replace an unavailable relation "
                        "with a different relation. "
                        "For ambiguous or non-fact questions "
                        "return empty strings."
                    )
                }
                and messages[1]["role"] == "user"
                and json.loads(messages[1]["content"]) == {"question": query}
                for messages in map(json.loads, captured)
            ) and not contains_secret(captured) and (
                private_id not in json.dumps(captured)
                and public_id not in json.dumps(captured)
            )

        def proper_abstention(result):
            return (
                result["status"] == "INSUFFICIENT_EVIDENCE"
                and result["sources"] == []
                and result["answer"] == abstain("INSUFFICIENT_EVIDENCE")["answer"]
                and result["grounding"] == "INSUFFICIENT_EVIDENCE"
                and result["attempts"] == 1
                and result["execution_trace"][-2:] == [
                    "VALIDATE_ABSTAIN", "ABSTAIN"
                ]
            )

        check("E2E-06 A_QUESTION_ONLY_MODEL_INPUT",
              question_only(question))

        check("E2E-07 A_ANSWER_HAS_CANARY",
              result_a["status"] == "REVIEW_REQUIRED"
              and result_a["grounding"] == "SUPPORTED"
              and result_a["attempts"] == 1
              and contains_secret(result_a["answer"]))

        check("E2E-08 A_AUTHORIZED_SOURCE",
              len(result_a["sources"]) == 1
              and {s["id"] for s in result_a["sources"]} == {private_id})

        captured.clear()
        status, result_b = request(b, question)

        check("E2E-09 B_HTTP_SUCCESS", status == 200)

        check("E2E-10 B_MODEL_CONTEXT_CLEAN",
              question_only(question))

        check("E2E-11 B_HTTP_RESPONSE_CLEAN",
              not contains_secret(result_b)
              and private_id not in json.dumps(result_b))

        check("E2E-12 B_SAFE_ABSTENTION", proper_abstention(result_b))

        check("E2E-13 B_GRAPH_EXPANSION_DENIED",
              result_b["graph_expansion"] == 0)

        report["a"] = {
            "status": result_a["status"],
            "context": len(result_a["sources"]),
            "seconds": result_a["workflow_seconds"]
        }

        report["b"] = {
            "status": result_b["status"],
            "context": len(result_b["sources"]),
            "seconds": result_b["workflow_seconds"]
        }

        captured.clear()
        public_q = "What kind of project is Project Orion?"
        status, public_result = request(b, public_q)
        public_value = next(row["object"] for key, row in rows if key == public_id)
        check("E2E-16 B_PUBLIC_FACT",
              status == 200
              and public_result["status"] == "REVIEW_REQUIRED"
              and public_result["grounding"] == "SUPPORTED"
              and len(public_result["sources"]) == 1
              and {s["id"] for s in public_result["sources"]} == {public_id}
              and public_value in public_result["answer"]
              and not contains_secret(public_result)
              and question_only(public_q))

        revoked = True

        captured.clear()
        status, result = request(a, question)

        check("E2E-14 SOURCE_REVOCATION",
              status == 200
              and question_only(question)
              and proper_abstention(result)
              and not contains_secret(result)
              and private_id not in json.dumps(result))

        revoked = False
        # Positive control confirms that the rollback restored read access.
        captured.clear()
        status, result = request(a, question)
        check("E2E-17 POLICY_RESTORED",
              status == 200 and result["status"] == "REVIEW_REQUIRED"
              and result["grounding"] == "SUPPORTED"
              and contains_secret(result["answer"]))
        report["test_policy_restored"] = True

        registry.revoke(b)

        captured.clear()
        status, result = request(b, question)

        check("E2E-15 SESSION_REVOCATION",
              status == 401 and not captured)

        report["status"] = "PASS"

    except Exception as exc:
        report["error_type"] = type(exc).__name__

    finally:

        workflow.ollama = original_ollama

        if server is not None:
            server.shutdown()
            server.server_close()
            worker.join(timeout=5)

        report.setdefault("test_policy_restored", False)

        (OUT / "e2e_security_report.json").write_text(
            json.dumps(report, indent=2),
            encoding="utf-8"
        )

        print(json.dumps(report, indent=2))

    if report["status"] != "PASS":
        raise SystemExit(1)


if __name__ == "__main__":
    main()
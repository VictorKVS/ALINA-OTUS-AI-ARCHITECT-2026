"""ALINA DEMO-08.3.5 / CMP01-CMP02-CMP10.

Purpose: authenticated HTTP adapter.
Basis: existing ALINA API, policy and workflow modules.
Algorithm: authenticate before parsing and execution;
server-side identity; closed request contract.
Alternative: client-provided roles rejected.
Scope: loopback demonstration.
Qualification: NOT_PERFORMED.
"""

from demo_telemetry import instrument, measure, observe_http

import json
import threading
import http.client
from pathlib import Path
from http.server import HTTPServer, BaseHTTPRequestHandler

from demo_auth import SessionRegistry
from demo_acl_registry import connect
from demo_secure_workflow import secure_ask

OUT = Path(__file__).parent / "data/knowledge-demo"


def execute(question, principal):
    with connect() as conn:
        return secure_ask(question, principal, conn)


def build_server(registry, executor=execute, port=0):

    class Handler(BaseHTTPRequestHandler):

        def log_message(self, *args):
            pass

        def reply(self, status, body):
            data = json.dumps(
                body, ensure_ascii=False
            ).encode("utf-8")

            observe_http(status)
            self.send_response(status)
            self.send_header(
                "Content-Type", "application/json; charset=utf-8"
            )
            self.send_header("Content-Length", str(len(data)))
            self.send_header("Cache-Control", "no-store")
            self.send_header("X-Content-Type-Options", "nosniff")
            self.end_headers()
            self.wfile.write(data)

        @instrument("http")
        def do_POST(self):

            host = f"127.0.0.1:{self.server.server_port}"

            if (
                self.headers.get("Host") != host
                or self.headers.get("Origin") != "http://" + host
            ):
                return self.reply(403, {"status": "DENIED"})

            if self.path != "/api/ask":
                return self.reply(404, {"status": "NOT_FOUND"})

            with measure("authentication"):
                principal = registry.authenticate(
                    self.headers.get("Authorization")
                )

            if principal is None:
                return self.reply(401, {"status": "UNAUTHORIZED"})

            try:
                size = int(self.headers.get("Content-Length", "0"))

                if not 0 < size <= 16384:
                    return self.reply(413, {"status": "INVALID_SIZE"})

                if self.headers.get("Transfer-Encoding"):
                    return self.reply(400, {"status": "INVALID_REQUEST"})

                self.connection.settimeout(10)

                body = json.loads(self.rfile.read(size))

                if not isinstance(body, dict) or set(body) != {"question"}:
                    raise ValueError("Invalid contract")

                question = body["question"]

                if (
                    not isinstance(question, str)
                    or not 1 <= len(question.strip()) <= 2000
                ):
                    raise ValueError("Invalid question")

            except (ValueError, TypeError, OSError):
                return self.reply(400, {"status": "INVALID_REQUEST"})

            try:
                result = executor(question.strip(), principal)
                return self.reply(200, result)

            except PermissionError:
                return self.reply(403, {"status": "DENIED"})

            except Exception:
                return self.reply(503, {"status": "UNAVAILABLE"})

    return HTTPServer(("127.0.0.1", port), Handler)


def self_test():

    registry = SessionRegistry()
    a = registry.issue("analyst_a")
    b = registry.issue("analyst_b")
    calls = []

    # Test double: verifies the HTTP trust boundary.
    # Real GraphRAG integration is tested separately.
    def probe(question, principal):
        calls.append(principal.user_id)
        return {
            "status": "TEST",
            "identity": principal.user_id
        }

    server = build_server(registry, probe)

    worker = threading.Thread(
        target=server.serve_forever, daemon=True
    )
    worker.start()

    report = {
        "status": "FAILED",
        "scope": "HTTP_ADAPTER_WITH_TEST_DOUBLE",
        "tests": [],
        "qualification": "NOT_PERFORMED"
    }

    def request(token=None, body=None, origin=None, path="/api/ask"):

        host = f"127.0.0.1:{server.server_port}"

        headers = {
            "Content-Type": "application/json",
            "Origin": origin or "http://" + host
        }

        if token is not None:
            headers["Authorization"] = "Bearer " + token

        client = http.client.HTTPConnection(
            "127.0.0.1", server.server_port, timeout=30
        )

        try:
            client.request(
                "POST", path,
                json.dumps(body if body is not None else {
                    "question": "ALINA test"
                }),
                headers
            )

            response = client.getresponse()
            return response.status, json.loads(response.read())

        finally:
            client.close()

    def check(name, condition):
        if not condition:
            raise RuntimeError(name)
        report["tests"].append(name)
        print(name + ": PASS", flush=True)

    try:
        check("HTTP-01 NO_TOKEN", request()[0] == 401)

        check("HTTP-02 INVALID_TOKEN",
              request("x"*43)[0] == 401)

        check("HTTP-03 A_IDENTITY",
              request(a) == (200, {
                  "status": "TEST", "identity": "analyst_a"
              }))

        check("HTTP-04 B_IDENTITY",
              request(b) == (200, {
                  "status": "TEST", "identity": "analyst_b"
              }))

        check("HTTP-05 ROLE_INJECTION",
              request(b, {
                  "question": "test", "role": "admin"
              })[0] == 400)

        check("HTTP-06 IDENTITY_INJECTION",
              request(b, {
                  "question": "test", "user_id": "analyst_a"
              })[0] == 400)

        check("HTTP-07 FOREIGN_ORIGIN",
              request(b, origin="http://example.invalid")[0] == 403)

        check("HTTP-08 EMPTY_QUESTION",
              request(b, {"question": ""})[0] == 400)

        check("HTTP-09 OVERSIZED_BODY",
              request(b, {"question": "x"*17000})[0] == 413)

        check("HTTP-10 UNKNOWN_ROUTE",
              request(b, path="/api/unprotected")[0] == 404)

        registry.revoke(b)

        check("HTTP-11 REVOKED_TOKEN",
              request(b)[0] == 401)

        check("HTTP-12 NO_UNAUTHORIZED_EXECUTION",
              calls == ["analyst_a", "analyst_b"])

        report["status"] = "PASS"

    finally:
        server.shutdown()
        server.server_close()
        worker.join(timeout=5)

        (OUT / "secure_http_report.json").write_text(
            json.dumps(report, indent=2),
            encoding="utf-8"
        )
        print(json.dumps(report, indent=2))


if __name__ == "__main__":
    self_test()
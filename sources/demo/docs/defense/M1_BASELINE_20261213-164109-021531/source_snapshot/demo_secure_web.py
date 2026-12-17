"""ALINA DEMO-08.3.7 / CMP01,02,09,10,13.

Purpose: protected demonstration website.
Algorithm: reuse tested HTTP adapter and ACL workflow.
Storage: isolated synthetic E2E corpus.
Alternative: duplicate authorization logic rejected.
Scope: loopback, sequential inference, temporary tokens.
Qualification: NOT_PERFORMED.
"""

import json
import sys
import threading
import http.client
from pathlib import Path

from demo_auth import SessionRegistry
from demo_secure_http import build_server
from e2e_acl_registry import connect
from e2e_secure_workflow import secure_ask

BASE = Path(__file__).resolve().parent
OUT = BASE / "data/knowledge-demo"


def execute(question, principal):
    with connect() as conn:
        return secure_ask(question, principal, conn)


def website(registry, port=18769, executor=execute):

    server = build_server(registry, executor, port)
    parent = server.RequestHandlerClass

    class WebHandler(parent):

        def do_GET(self):

            host = f"127.0.0.1:{self.server.server_port}"

            if self.headers.get("Host") != host:
                return self.reply(403, {"status": "DENIED"})

            if self.path == "/api/health":
                return self.reply(200, {
                    "status": "ok",
                    "service": "ALINA-SECURE",
                    "scope": "SYNTHETIC_E2E"
                })

            if self.path != "/":
                return self.reply(404, {"status": "NOT_FOUND"})

            data = (BASE / "demo_secure_ui.html").read_bytes()

            self.send_response(200)
            self.send_header(
                "Content-Type", "text/html; charset=utf-8"
            )
            self.send_header("Content-Length", str(len(data)))
            self.send_header("Cache-Control", "no-store")
            self.send_header("X-Content-Type-Options", "nosniff")
            self.send_header("X-Frame-Options", "DENY")
            self.send_header("Referrer-Policy", "no-referrer")
            self.end_headers()
            self.wfile.write(data)

    server.RequestHandlerClass = WebHandler
    return server


def self_test():

    registry = SessionRegistry()
    token = registry.issue("analyst_a")
    calls = []

    def probe(question, principal):
        calls.append(principal.user_id)
        return {"identity": principal.user_id}

    server = website(registry, 0, probe)

    worker = threading.Thread(
        target=server.serve_forever, daemon=True
    )
    worker.start()

    report = {
        "status": "FAILED",
        "scope": "WEB_INTEGRATION_TEST_DOUBLE",
        "tests": [],
        "qualification": "NOT_PERFORMED"
    }

    def check(name, condition):
        if not condition:
            report["failed_test"] = name
            raise RuntimeError(name)
        report["tests"].append(name)
        print(name + ": PASS", flush=True)

    def request(method, path, auth=None):

        host = f"127.0.0.1:{server.server_port}"

        headers = {
            "Origin": "http://" + host,
            "Content-Type": "application/json"
        }

        if auth:
            headers["Authorization"] = "Bearer " + auth

        client = http.client.HTTPConnection(
            "127.0.0.1", server.server_port, timeout=30
        )

        try:
            client.request(
                method, path,
                json.dumps({"question": "test"})
                if method == "POST" else None,
                headers
            )

            response = client.getresponse()
            return response.status, response.read()

        finally:
            client.close()

    try:
        status, page = request("GET", "/")

        check("WEB-01 PAGE_AVAILABLE", status == 200)

        check("WEB-02 TOKEN_FIELD",
              b'id="token"' in page)

        check("WEB-03 AUTH_HEADER",
              b'"Authorization": "Bearer "' in page)

        check("WEB-04 NO_TOKEN_DENIED",
              request("POST", "/api/ask")[0] == 401)

        check("WEB-05 INVALID_TOKEN_DENIED",
              request("POST", "/api/ask", "invalid")[0] == 401)

        status, body = request("POST", "/api/ask", token)

        check("WEB-06 AUTHORIZED_IDENTITY",
              status == 200
              and json.loads(body)["identity"] == "analyst_a")

        check("WEB-07 LEGACY_ROUTE_DENIED",
              request("POST", "/api/unprotected", token)[0] == 404)

        check("WEB-08 HEALTH",
              json.loads(request("GET", "/api/health")[1])
              ["service"] == "ALINA-SECURE")

        check("WEB-09 NO_UNAUTHORIZED_EXECUTION",
              calls == ["analyst_a"])

        report["status"] = "PASS"

    finally:
        server.shutdown()
        server.server_close()
        worker.join(timeout=5)

        (OUT / "secure_web_report.json").write_text(
            json.dumps(report, indent=2),
            encoding="utf-8"
        )
        print(json.dumps(report, indent=2))


def main():

    registry = SessionRegistry()
    server = website(registry)

    a = registry.issue("analyst_a")
    b = registry.issue("analyst_b")

    print("\nALINA SECURE: http://127.0.0.1:18769")
    print("Local demonstration tokens, TTL 3600 seconds.")
    print("Analyst A:", a)
    print("Analyst B:", b)
    print("Do not upload or share these tokens.", flush=True)

    try:
        server.serve_forever()
    finally:
        server.server_close()


if __name__ == "__main__":
    if "--test" in sys.argv:
        self_test()
    else:
        main()
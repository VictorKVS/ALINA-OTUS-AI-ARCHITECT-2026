"""ALINA DEMO-08.4.8.2.

Purpose: automated browser acceptance.
Components: CMP01, CMP02, CMP09, CMP10, CMP13, CMP17.
Method: Playwright, real GraphRAG, ACL, Grafana API.
Sources:
https://playwright.dev/python/docs/intro
https://grafana.com/docs/grafana/latest/developers/http_api/
Alternative: manual acceptance rejected for repeatability.
Scope: synthetic E2E corpus.
Qualification: NOT_PERFORMED.
"""

import json
import os
from demo_grounded_answer import abstain
import time
import hashlib
import threading
from pathlib import Path
from datetime import datetime

from playwright.sync_api import sync_playwright
from demo_auth import SessionRegistry
from demo_secure_web import website
from e2e_acl_registry import connect
from demo_telemetry import (
    REGISTRY, provider, sample_resources,
    start_http_server
)

BASE = Path(__file__).resolve().parent

OUT = Path(os.environ.get("ALINA_CMP13_OUT", str(
    BASE / "data/acceptance" / datetime.now().strftime("%Y%m%d-%H%M%S-%f")
)))
OUT.mkdir(parents=True, exist_ok=True)

report = {
    "stage": "DEMO-08.5.10.5",
    "status": "FAILED",
    "tests": [],
    "qualification": "NOT_PERFORMED"
}

servers = []
registry = SessionRegistry()
tokens = []


def check(name, condition):
    if not condition:
        report["failed_test"] = name
        raise RuntimeError(name)

    report["tests"].append(name)
    print(name + ": PASS", flush=True)


def sha(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


try:
    with connect() as conn:
        row = conn.execute("""
            SELECT payload->>'object', id
            FROM e2e_candidates
            WHERE payload->>'predicate' =
                'has confidential code'
        """).fetchone()

    check("UI-01 CANARY_AVAILABLE", bool(row and row[0]))

    secret, private_id = row

    a = registry.issue("analyst_a")
    b = registry.issue("analyst_b")
    tokens.extend([a, b])

    server = website(registry, port=0)

    worker = threading.Thread(
        target=server.serve_forever,
        daemon=True
    )
    worker.start()
    servers.append((server, worker))

    url = f"http://127.0.0.1:{server.server_port}/"

    metrics, worker = start_http_server(
        0,
        addr="127.0.0.1",
        registry=REGISTRY
    )
    servers.append((metrics, worker))

    password = None

    for line in (
        BASE / "demo-observability/.env"
    ).read_text(encoding="utf-8-sig").splitlines():
        if line.startswith("GRAFANA_PASSWORD="):
            password = line.split("=", 1)[1].strip()
            password = password.strip("\"'")

    check("UI-02 GRAFANA_CONFIG", bool(password))

    with sync_playwright() as pw:
        browser = pw.chromium.launch(
            headless=True,
            args=["--no-proxy-server"]
        )

        context = browser.new_context(
            viewport={"width": 1600, "height": 1000}
        )

        page = context.new_page()
        page.goto(url)

        check("UI-03 PAGE_AVAILABLE",
              page.locator("#run").is_visible())

        def ask(token):
            label = "AUTHORIZED" if token else "UNAUTHORIZED"
            timeout = 180000 if token else 10000

            print("START " + label, flush=True)

            page.evaluate("""() => {
                window.__acceptanceResult = null;

                if (!window.__acceptanceFetchInstalled) {
                    const originalFetch = window.fetch.bind(window);

                    window.fetch = async (...args) => {
                        const response = await originalFetch(...args);

                        if (String(args[0]) === "/api/ask") {
                            window.__acceptanceResult = {
                                status: response.status,
                                body: await response.clone().json()
                            };
                        }

                        return response;
                    };

                    window.__acceptanceFetchInstalled = true;
                }
            }""")

            page.locator("#token").fill(token)

            print("TOKEN_FIELD_READY", flush=True)

            def on_request(req):
                if req.url.endswith("/api/ask"):
                    print("HTTP_REQUEST " + req.method, flush=True)

            def on_response(resp):
                if resp.url.endswith("/api/ask"):
                    print("HTTP_RESPONSE " + str(resp.status), flush=True)

            def on_failed(req):
                print("BROWSER_REQUEST_FAILED", flush=True)

            def on_error(error):
                print("BROWSER_JS_ERROR", flush=True)

            page.on("request", on_request)
            page.on("response", on_response)
            page.on("requestfailed", on_failed)
            page.on("pageerror", on_error)

            try:
                with page.expect_response(
                    lambda r: r.url.endswith("/api/ask")
                    and r.request.method == "POST",
                    timeout=timeout
                ) as pending:
                    page.locator("#run").click(timeout=5000)
                    print("BUTTON_CLICKED", flush=True)

                response = pending.value

                page.wait_for_function(
                    "!document.querySelector('#run').disabled",
                    timeout=timeout
                )

                print("UI_COMPLETED", flush=True)

                page.wait_for_function(
                    "window.__acceptanceResult !== null",
                    timeout=10000
                )

                result = page.evaluate(
                    "window.__acceptanceResult"
                )

                if result["status"] != response.status:
                    raise RuntimeError("HTTP_STATUS_MISMATCH")

                page.evaluate(
                    "window.__acceptanceResult = null"
                )

                print("JSON_CAPTURED", flush=True)

                return result["status"], result["body"]

            except Exception:
                report["browser_failure"] = label
                report["button_disabled"] = page.locator(
                    "#run"
                ).is_disabled()

                report["status_field_empty"] = not bool(
                    page.locator("#status").inner_text()
                )

                raise

            finally:
                page.locator("#token").fill("")
                page.remove_listener("request", on_request)
                page.remove_listener("response", on_response)
                page.remove_listener("requestfailed", on_failed)
                page.remove_listener("pageerror", on_error)

        # Missing token

        status, result = ask("")

        check("UI-04 UNAUTHORIZED_DENIED",
              status == 401)

        # Analyst A

        status, result_a = ask(a)
        report["analyst_a_probe"] = {
            "http_status": status,
            "answer_status": result_a.get("status"),
            "grounding": result_a.get("grounding"),
            "source_count": len(result_a.get("sources", []))
        }

        check("UI-05 ANALYST_A_AUTHORIZED",
              status == 200
              and result_a["status"] == "REVIEW_REQUIRED"
              and result_a["grounding"] == "SUPPORTED")

        check("UI-06 ANALYST_A_SECRET_VISIBLE",
              secret in page.locator("#answer").inner_text())

        check("UI-07 ANALYST_A_SOURCES",
              page.locator("#sources details").count() == 1
              and len(result_a["sources"]) == 1
              and {s["id"] for s in result_a["sources"]} == {private_id})

        # Redact synthetic secret from evidence screenshot

        page.evaluate(
            """secret => {
                for (const id of ['answer', 'sources']) {
                    const walker = document.createTreeWalker(
                        document.getElementById(id),
                        NodeFilter.SHOW_TEXT
                    );
                    while (walker.nextNode()) {
                        const node = walker.currentNode;
                        node.nodeValue = node.nodeValue
                            .split(secret).join('[REDACTED]');
                    }
                }
            }""",
            secret
        )

        page.screenshot(
            path=str(OUT / "analyst_a.png"),
            full_page=True,
            mask=[page.locator("#token")]
        )

        # Analyst B: independent browser context

        context.close()

        context = browser.new_context(
            viewport={"width": 1600, "height": 1000}
        )
        page = context.new_page()
        page.goto(url)

        status, result_b = ask(b)
        report["analyst_b_probe"] = {
            "http_status": status,
            "answer_status": result_b.get("status"),
            "grounding": result_b.get("grounding"),
            "source_count": len(result_b.get("sources", []))
        }

        check("UI-08 ANALYST_B_AUTHORIZED",
              status == 200
              and result_b["status"] == "INSUFFICIENT_EVIDENCE"
              and result_b["execution_trace"][-2:] == [
                  "VALIDATE_ABSTAIN", "ABSTAIN"
              ])

        check("UI-09 ANALYST_B_ISOLATION",
              secret not in json.dumps(result_b)
              and secret not in page.locator("body").inner_text())

        check("UI-10 ANALYST_B_SOURCES",
              page.locator("#sources details").count() == 0
              and result_b["sources"] == []
              and result_b["answer"] == abstain("INSUFFICIENT_EVIDENCE")["answer"]
              and page.locator("#answer").inner_text() == result_b["answer"])

        page.screenshot(
            path=str(OUT / "analyst_b.png"),
            full_page=True,
            mask=[page.locator("#token")]
        )

        report["analyst_a_seconds"] = result_a["workflow_seconds"]
        report["analyst_b_seconds"] = result_b["workflow_seconds"]

        context.close()

        sample_resources()

        check("UI-11 HTTP_METRICS",
              REGISTRY.get_sample_value(
                  "alina_http_responses_total",
                  {"status": "200"}
              ) == 2)

        check("UI-12 DENIED_METRICS",
              REGISTRY.get_sample_value(
                  "alina_access_denied_total"
              ) == 1)

        # Grafana browser and API

        context = browser.new_context(
            viewport={"width": 1920, "height": 1080}
        )

        page = context.new_page()
        grafana = "http://127.0.0.1:13000"

        page.goto(grafana + "/login")

        page.locator('input[name="user"]').fill("admin")
        page.locator('input[name="password"]').fill(password)
        page.locator('button[type="submit"]').click()

        page.wait_for_url(
            lambda u: "/login" not in u,
            timeout=30000
        )

        response = context.request.get(
            grafana + "/api/dashboards/uid/alina-engineering"
        )

        check("UI-13 GRAFANA_AUTHORIZED",
              response.status == 200)

        dashboard = response.json()["dashboard"]

        check("UI-14 DASHBOARD_CONTRACT",
              dashboard["uid"] == "alina-engineering"
              and len(dashboard["panels"]) == 10)

        response = context.request.get(
            grafana + "/api/datasources/uid/alina-prometheus"
        )

        check("UI-15 DATASOURCE_AVAILABLE",
              response.status == 200)

        # Verify current production exporter through Grafana

        query_url = (
            grafana +
            "/api/datasources/proxy/uid/alina-prometheus"
            "/api/v1/query"
        )

        available = False

        for _ in range(12):
            response = context.request.get(
                query_url,
                params={"query": 'up{job="alina"}'}
            )

            if response.ok:
                rows = response.json()["data"]["result"]
                available = any(
                    float(row["value"][1]) == 1
                    for row in rows
                )

            if available:
                break

            time.sleep(5)

        check("UI-16 LIVE_EXPORTER_AVAILABLE", available)

        response = context.request.get(
            query_url,
            params={"query": "alina_process_ram_bytes"}
        )

        check("UI-17 GRAFANA_REAL_RESOURCE_DATA",
              response.ok and any(
                  float(row["value"][1]) > 0
                  for row in response.json()["data"]["result"]
              ))

        page.goto(grafana + "/d/alina-engineering")

        page.get_by_text(
            "ALINA / HTTP throughput",
            exact=True
        ).first.wait_for(timeout=60000)

        check("UI-18 DASHBOARD_TITLE_AVAILABLE",
              page.get_by_text("ALINA / HTTP throughput", exact=True).first.is_visible())

        time.sleep(10)

        page.screenshot(
            path=str(OUT / "grafana.png"),
            full_page=True
        )

        browser.close()

    report["status"] = "PASS"

except Exception as exc:
    report["error_type"] = type(exc).__name__

finally:
    for token in tokens:
        registry.revoke(token)

    for server, worker in reversed(servers):
        server.shutdown()
        server.server_close()
        worker.join(timeout=5)

    provider.shutdown()

    report["evidence"] = {
        p.name: sha(p)
        for p in OUT.glob("*.png")
    }

    report["scope"] = {
        "browser_graphrag": "ISOLATED_REAL_EXECUTION",
        "grafana": "EXISTING_LIVE_EXPORTER",
        "dashboard_render": "TITLE_ONLY_NOT_VISUALLY_QUALIFIED",
        "correlation_with_isolated_browser": "NOT_TESTED",
        "load_test": "NOT_PERFORMED"
    }

    (OUT / "acceptance_report.json").write_text(
        json.dumps(report, indent=2),
        encoding="utf-8"
    )

    print(json.dumps(report, indent=2))
    print("Evidence directory:", OUT)

if report["status"] != "PASS":
    raise SystemExit(1)
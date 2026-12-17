"""ALINA DEMO-08.4.4 / CMP17.

Purpose: bounded operational telemetry.
Sources:
https://opentelemetry.io/docs/specs/otel/trace/api/
https://prometheus.io/docs/practices/naming/
https://prometheus.io/docs/practices/histograms/

Algorithm: monotonic duration, counters, histograms,
resource gauges and OTLP trace export.

Security: fixed operation names; no document content,
questions, tokens, identities or exception messages.

Alternative: unrestricted logging rejected.
Scope: local MVP.
Qualification: NOT_PERFORMED.
"""

import json
import time
import subprocess
from contextlib import contextmanager
from pathlib import Path
from urllib.request import build_opener, ProxyHandler

import psutil

from prometheus_client import (
    CollectorRegistry, Counter, Histogram,
    Gauge, start_http_server
)

from opentelemetry.sdk.resources import Resource
from opentelemetry.sdk.trace import TracerProvider
from opentelemetry.sdk.trace.export import BatchSpanProcessor
from opentelemetry.exporter.otlp.proto.http.trace_exporter import (
    OTLPSpanExporter
)
from opentelemetry.trace import Status, StatusCode


OUT = Path(__file__).parent / "data/knowledge-demo"

OPERATIONS = frozenset({
    "http", "authentication", "acl",
    "embedding", "vector_search", "graph_search",
    "evidence", "workflow", "llm",
    "validation", "self_test", "planning"
})

REGISTRY = CollectorRegistry()

REQUESTS = Counter(
    "alina_operations_total",
    "Completed ALINA operations",
    ["operation", "outcome"],
    registry=REGISTRY
)

ERRORS = Counter(
    "alina_errors_total",
    "Failed ALINA operations",
    ["operation"],
    registry=REGISTRY
)

DURATION = Histogram(
    "alina_operation_duration_seconds",
    "ALINA operation duration",
    ["operation"],
    buckets=(
        .001, .005, .01, .025, .05,
        .1, .25, .5, 1, 2, 5,
        10, 15, 20, 30, 60, 120, 300, 600
    ),
    registry=REGISTRY
)

RAM = Gauge(
    "alina_process_ram_bytes",
    "Current Python process RSS",
    registry=REGISTRY
)

VRAM = Gauge(
    "alina_gpu_vram_used_bytes",
    "GPU memory used across all processes",
    registry=REGISTRY
)

GPU_AVAILABLE = Gauge(
    "alina_gpu_sample_available",
    "GPU measurement availability",
    registry=REGISTRY
)

DENIED = Counter(
    "alina_access_denied_total",
    "Access denials",
    registry=REGISTRY
)

provider = TracerProvider(
    resource=Resource.create({
        "service.name": "alina-demo",
        "service.version": "0.1.0"
    })
)

provider.add_span_processor(
    BatchSpanProcessor(
        OTLPSpanExporter(
            endpoint="http://127.0.0.1:14318/v1/traces",
            timeout=10
        )
    )
)

tracer = provider.get_tracer("alina.cmp17")


@contextmanager
def measure(operation):

    if operation not in OPERATIONS:
        raise ValueError("Unknown telemetry operation")

    started = time.perf_counter()
    outcome = "success"

    with tracer.start_as_current_span(
        operation,
        record_exception=False,
        set_status_on_exception=False
    ) as span:

        try:
            yield span
            span.set_status(Status(StatusCode.OK))

        except BaseException:
            outcome = "error"
            ERRORS.labels(operation).inc()
            span.set_status(Status(StatusCode.ERROR))
            raise

        finally:
            DURATION.labels(operation).observe(
                time.perf_counter() - started
            )

            REQUESTS.labels(operation, outcome).inc()


def sample_resources():

    RAM.set(psutil.Process().memory_info().rss)

    try:
        raw = subprocess.check_output(
            [
                "nvidia-smi",
                "--query-gpu=memory.used",
                "--format=csv,noheader,nounits"
            ],
            text=True,
            timeout=5
        )

        used = sum(
            int(line.strip())
            for line in raw.splitlines()
            if line.strip()
        )

        VRAM.set(used * 1024 * 1024)
        GPU_AVAILABLE.set(1)

    except Exception:
        VRAM.set(float("nan"))
        GPU_AVAILABLE.set(0)




# DEMO-08.4.5.2 / CMP17 integration API.
from functools import wraps

VECTOR_HITS = Counter(
    "alina_vector_hits_total",
    "Authorized vector retrieval hits",
    registry=REGISTRY
)

GRAPH_HITS = Counter(
    "alina_graph_expansion_total",
    "Authorized graph expansion hits",
    registry=REGISTRY
)

HTTP_RESPONSES = Counter(
    "alina_http_responses_total",
    "HTTP responses by fixed status code",
    ["status"],
    registry=REGISTRY
)


def instrument(operation):
    if operation not in OPERATIONS:
        raise ValueError("Unknown operation")

    def decorate(function):
        @wraps(function)
        def wrapped(*args, **kwargs):
            with measure(operation):
                return function(*args, **kwargs)
        return wrapped

    return decorate


def observe_http(status):
    allowed = {200, 400, 401, 403, 404, 413, 503}
    label = str(status) if status in allowed else "other"

    HTTP_RESPONSES.labels(label).inc()

    if status in {401, 403}:
        DENIED.inc()


def observe_retrieval(vector_count, graph_count):
    VECTOR_HITS.inc(vector_count)
    GRAPH_HITS.inc(graph_count)


def self_test():

    report = {
        "stage": "DEMO-08.4.4",
        "status": "FAILED",
        "scope": "TELEMETRY_MODULE_SELF_TEST",
        "tests": [],
        "qualification": "NOT_PERFORMED"
    }

    server = None
    worker = None
    opener = build_opener(ProxyHandler({}))

    def check(name, condition):
        if not condition:
            report["failed_test"] = name
            raise RuntimeError(name)

        report["tests"].append(name)
        print(name + ": PASS", flush=True)

    def get(url):
        with opener.open(url, timeout=10) as response:
            return response.read()

    try:

        server, worker = start_http_server(
            18770,
            addr="127.0.0.1",
            registry=REGISTRY
        )

        with measure("self_test") as span:
            trace_id = format(
                span.get_span_context().trace_id, "032x"
            )
            with measure("validation"):
                time.sleep(.05)

        try:
            with measure("self_test"):
                raise RuntimeError("synthetic-test")
        except RuntimeError:
            pass

        DENIED.inc()
        sample_resources()

        check("TEL-01 COUNTER",
              REGISTRY.get_sample_value(
                  "alina_operations_total",
                  {"operation": "self_test",
                   "outcome": "success"}
              ) == 1)

        check("TEL-02 ERROR_COUNTER",
              REGISTRY.get_sample_value(
                  "alina_errors_total",
                  {"operation": "self_test"}
              ) == 1)

        check("TEL-03 HISTOGRAM",
              REGISTRY.get_sample_value(
                  "alina_operation_duration_seconds_count",
                  {"operation": "self_test"}
              ) == 2)

        check("TEL-04 RAM",
              REGISTRY.get_sample_value(
                  "alina_process_ram_bytes"
              ) > 0)

        check("TEL-05 GPU",
              REGISTRY.get_sample_value(
                  "alina_gpu_sample_available"
              ) == 1)

        check("TEL-06 ACCESS_DENIED",
              REGISTRY.get_sample_value(
                  "alina_access_denied_total"
              ) == 1)

        metrics = get(
            "http://127.0.0.1:18770/metrics"
        ).decode("utf-8")

        check("TEL-07 METRICS_ENDPOINT",
              "alina_operation_duration_seconds_bucket"
              in metrics)

        try:
            with measure("untrusted-label"):
                pass
        except ValueError:
            check("TEL-08 LABEL_ALLOWLIST", True)
        else:
            check("TEL-08 LABEL_ALLOWLIST", False)

        provider.force_flush(timeout_millis=15000)

        trace = None

        for _ in range(15):
            try:
                data = json.loads(get(
                    "http://127.0.0.1:16686/api/traces/"
                    + trace_id
                ))

                if data.get("data"):
                    trace = data["data"][0]
                    break

            except Exception:
                pass

            time.sleep(2)

        check("TEL-09 REAL_JAEGER_EXPORT",
              trace is not None)

        spans = trace["spans"]

        check("TEL-10 NESTED_SPANS",
              {"self_test", "validation"} <= {
                  s["operationName"] for s in spans
              }
              and any(
                  ref.get("refType") == "CHILD_OF"
                  for s in spans
                  for ref in s.get("references", [])
              ))

        check("TEL-11 NO_EXCEPTION_CONTENT",
              "synthetic-test" not in metrics
              and "synthetic-test" not in json.dumps(trace))

        report["trace_id"] = trace_id
        report["span_count"] = len(spans)

        # Verify Docker-to-host Prometheus scraping.
        scraped = False

        for _ in range(10):
            try:
                data = json.loads(get(
                    "http://127.0.0.1:18090/api/v1/query"
                    "?query=up%7Bjob%3D%22alina%22%7D"
                ))

                scraped = any(
                    row["value"][1] == "1"
                    for row in data["data"]["result"]
                )

                if scraped:
                    break

            except Exception:
                pass

            time.sleep(5)

        check("TEL-12 PROMETHEUS_SCRAPE", scraped)

        report["status"] = "PASS"

    except Exception as exc:
        report["error_type"] = type(exc).__name__

    finally:

        if server is not None:
            server.shutdown()
            server.server_close()
            worker.join(timeout=5)

        provider.shutdown()

        (OUT / "telemetry_module_report.json").write_text(
            json.dumps(report, indent=2),
            encoding="utf-8"
        )

        print(json.dumps(report, indent=2))

    if report["status"] != "PASS":
        raise SystemExit(1)


if __name__ == "__main__":
    self_test()
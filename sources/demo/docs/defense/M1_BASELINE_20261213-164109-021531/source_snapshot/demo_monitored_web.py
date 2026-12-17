"""ALINA DEMO-08.4.7 / CMP17 runtime lifecycle.

Reuse the tested secure website and telemetry registry.
Periodic resource sampling: 5 seconds.
Metrics listener: loopback only.
No new authorization or retrieval logic.
Qualification: NOT_PERFORMED.
"""

import threading

from demo_secure_web import main
from demo_telemetry import (
    REGISTRY, provider, sample_resources,
    start_http_server
)


def run():
    stop = threading.Event()

    server, worker = start_http_server(
        18770,
        addr="127.0.0.1",
        registry=REGISTRY
    )

    def sampler():
        while not stop.is_set():
            sample_resources()
            stop.wait(5)

    resources = threading.Thread(
        target=sampler, daemon=True
    )

    resources.start()

    try:
        main()
    finally:
        stop.set()
        resources.join(timeout=10)
        server.shutdown()
        server.server_close()
        worker.join(timeout=5)
        provider.shutdown()


if __name__ == "__main__":
    run()
"""R18: bounded, read-only TCP preflight of the three local database ports."""
import socket
import time

PORTS = {"postgres": 25432, "neo4j": 27687, "qdrant": 26333}

def main():
    remaining = dict(PORTS)
    deadline = time.monotonic() + 30
    while remaining and time.monotonic() < deadline:
        for name, port in list(remaining.items()):
            try:
                with socket.create_connection(("127.0.0.1", port), timeout=1):
                    pass
            except OSError:
                continue
            print(f"{name}: 127.0.0.1:{port} TCP PASS", flush=True)
            del remaining[name]
        if remaining:
            time.sleep(1)
    for name, port in remaining.items():
        print(f"{name}: 127.0.0.1:{port} TCP FAIL", flush=True)
    return int(bool(remaining))

if __name__ == "__main__":
    raise SystemExit(main())

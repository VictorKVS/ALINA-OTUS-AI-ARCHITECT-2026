"""R18: check direct dependency versions without network access."""
from importlib.metadata import PackageNotFoundError, version

EXPECTED = {
    "psycopg": "3.2.13",
    "psycopg-binary": "3.2.13",
    "neo4j": "5.28.2",
    "qdrant-client": "1.15.1",
    "langgraph": "0.6.11",
}

def main():
    errors = []
    for name, expected in EXPECTED.items():
        try:
            actual = version(name)
        except PackageNotFoundError:
            actual = "MISSING"
        if actual != expected:
            errors.append(f"{name}: {actual} (expected {expected})")
    if errors:
        print("\n".join(errors))
        return 1
    print("Direct dependency pins: PASS")
    return 0

if __name__ == "__main__":
    raise SystemExit(main())

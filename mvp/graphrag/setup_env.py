"""R18-01: generate only a new local credential file, never overwrite."""
import os
import secrets
from pathlib import Path

path = Path(__file__).resolve().parent / ".env"
try:
    fd = os.open(path, os.O_WRONLY | os.O_CREAT | os.O_EXCL, 0o600)
except FileExistsError:
    print("Existing .env preserved")
else:
    with os.fdopen(fd, "w", encoding="ascii") as f:
        for name in ("POSTGRES_PASSWORD", "NEO4J_PASSWORD", "QDRANT_API_KEY"):
            f.write(f"{name}={secrets.token_hex(32)}\n")
    print("New local .env created; never publish it")

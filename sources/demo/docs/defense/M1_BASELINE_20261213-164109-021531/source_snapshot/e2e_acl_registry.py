"""ALINA DEMO-08.3.2.1 / CMP02-CMP09.

Purpose: authoritative source ACL registry.
Basis: existing ALINA component architecture.
Algorithm: deny by default, source permission intersection.
Storage: PostgreSQL, parameterized SQL.
Scope: single-tenant demonstration.
Authentication and concurrent revocation pending.
Qualification: NOT_PERFORMED.
"""

from demo_telemetry import instrument

import json
from pathlib import Path
import psycopg
from demo_policy import USERS, authorize

BASE = Path(__file__).resolve().parent
OUT = BASE / "data/knowledge-demo"

env = dict(
    line.split("=", 1)
    for line in (BASE / "demo-infra/.env").read_text().splitlines()
    if "=" in line
)

def connect():
    return psycopg.connect(
        host="127.0.0.1",
        port=15432,
        dbname="alina_demo",
        user="alina",
        password=env["POSTGRES_PASSWORD"],
        connect_timeout=10
    )

def initialize(conn):
    conn.execute("""
        CREATE TABLE IF NOT EXISTS e2e_source_acl (
            source_sha256 TEXT PRIMARY KEY,
            readers TEXT[] NOT NULL,
            revoked BOOLEAN NOT NULL DEFAULT FALSE
        )
    """)

@instrument("acl")
def allowed_ids(conn, principal):
    rows = conn.execute("""
        SELECT c.id, a.readers, a.revoked
        FROM e2e_candidates c
        JOIN e2e_source_acl a
          ON a.source_sha256 =
             c.payload->>'source_sha256'
    """).fetchall()

    return sorted(
        key for key, readers, revoked in rows
        if authorize(principal, "query", [{
            "readers": readers,
            "revoked": revoked
        }])
    )


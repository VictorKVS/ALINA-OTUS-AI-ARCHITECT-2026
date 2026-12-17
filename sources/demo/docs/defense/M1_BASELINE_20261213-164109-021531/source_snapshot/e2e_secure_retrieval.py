"""ALINA DEMO-08.3.2.2 / CMP02, CMP08, CMP09.

Purpose: authorization-aware hybrid retrieval.
Basis: ALINA component architecture and source ACL.
Algorithm: authorized set intersection before retrieval.
Qdrant: MatchAny payload filter.
Neo4j: authorized seed and expansion relationships.
PostgreSQL: authoritative ACL and evidence.
Scope: single-source candidate relations.
Qualification: NOT_PERFORMED.
"""

from demo_telemetry import measure, observe_retrieval

import json
from pathlib import Path
from qdrant_client import QdrantClient, models
from neo4j import GraphDatabase

from demo_policy import USERS
from e2e_acl_registry import connect, allowed_ids
from demo_graphrag import ollama, env

OUT = Path(__file__).parent / "data/knowledge-demo"


def retrieve(question, principal, conn):

    allowed = allowed_ids(conn, principal)
    scope = set(allowed)

    if not allowed:
        return {
            "vector_ids": [],
            "graph_ids": [],
            "sources": []
        }

    vector = ollama("embed", {
        "model": "bge-m3",
        "input": question,
        "keep_alive": "0"
    })["embeddings"][0]

    if len(vector) != 1024:
        raise RuntimeError("Invalid vector dimension")

    with measure("vector_search"):
        client = QdrantClient(
            url="http://127.0.0.1:16333",
            timeout=30
        )

        try:
            hits = client.query_points(
                collection_name="alina_e2e_knowledge",
                query=vector,
                query_filter=models.Filter(
                    must=[
                        models.FieldCondition(
                            key="id",
                            match=models.MatchAny(any=allowed)
                        )
                    ]
                ),
                limit=5,
                with_payload=["id"]
            ).points

            seeds = [p.payload["id"] for p in hits]

        finally:
            client.close()

    if not set(seeds) <= scope:
        raise PermissionError("Vector scope violation")

    with measure("graph_search"):
        with GraphDatabase.driver(
            "bolt://127.0.0.1:17687",
            auth=("neo4j", env["NEO4J_PASSWORD"])
        ) as driver:

            with driver.session(database="neo4j") as session:

                rows = session.run("""
                    MATCH (a:E2EEntity)-[r:E2E_CANDIDATE]->(b:E2EEntity)
                    WHERE r.id IN $seeds
                      AND r.id IN $allowed
                    UNWIND [a,b] AS n
                    MATCH (n)-[related:E2E_CANDIDATE]-(:E2EEntity)
                    WHERE related.id IN $allowed
                      AND NOT related.id IN $seeds
                    RETURN DISTINCT related.id AS id
                    ORDER BY id LIMIT 7
                """, seeds=seeds, allowed=allowed)

                expanded = [row["id"] for row in rows]

    ids = list(dict.fromkeys(seeds + expanded))

    if not set(ids) <= scope:
        raise PermissionError("Graph scope violation")

    current = set(allowed_ids(conn, principal))

    if not set(ids) <= current:
        raise PermissionError("ACL changed")

    with measure("evidence"):
        records = dict(conn.execute("""
            SELECT id, payload
            FROM e2e_candidates
            WHERE id=ANY(%s)
              AND id=ANY(%s)
        """, (ids, list(current))).fetchall())

    if set(records) != set(ids):
        raise PermissionError("Evidence scope violation")

    sources = [
        {**records[key], "ref": f"S{i}"}
        for i, key in enumerate(ids, 1)
    ]

    observe_retrieval(len(seeds), len(expanded))

    return {
        "vector_ids": seeds,
        "graph_ids": expanded,
        "sources": sources
    }



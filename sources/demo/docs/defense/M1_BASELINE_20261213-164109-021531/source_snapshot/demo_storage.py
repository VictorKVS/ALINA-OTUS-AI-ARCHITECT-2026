"""ALINA DEMO-06.4 / CMP06, CMP07.
Store candidate relations and provenance.
Method: deterministic IDs, parameterized upserts,
property graph, BGE-M3 cosine vector index.
Qualification: NOT_PERFORMED.
"""
import json
import hashlib
import uuid
from pathlib import Path
from urllib.request import Request, build_opener, ProxyHandler

import psycopg
from psycopg.types.json import Jsonb
from neo4j import GraphDatabase
from qdrant_client import QdrantClient, models

base = Path("data/knowledge-demo")
items = json.loads(
    (base / "graph_candidates.json").read_text(encoding="utf-8")
)
env = dict(
    line.split("=", 1)
    for line in Path("demo-infra/.env").read_text().splitlines()
    if "=" in line
)

report = {"status": "FAILED"}

try:
    assert items
    for item in items:
        assert item["status"] == "REVIEW_REQUIRED"
        assert item["lexical_check"] == "PASS"
        raw = json.dumps(item, sort_keys=True, ensure_ascii=False)
        item["id"] = hashlib.sha256(raw.encode("utf-8")).hexdigest()

    items = list({i["id"]: i for i in items}.values())
    ids = [i["id"] for i in items]
    report["input_unique"] = len(items)

    # PostgreSQL
    with psycopg.connect(
        host="127.0.0.1",
        port=15432,
        dbname="alina_demo",
        user="alina",
        password=env["POSTGRES_PASSWORD"],
        connect_timeout=10
    ) as conn:
        with conn.cursor() as cur:
            cur.execute("""
                CREATE TABLE IF NOT EXISTS demo_candidates (
                    id TEXT PRIMARY KEY,
                    payload JSONB NOT NULL
                )
            """)
            for item in items:
                cur.execute("""
                    INSERT INTO demo_candidates VALUES (%s,%s)
                    ON CONFLICT (id) DO UPDATE
                    SET payload=EXCLUDED.payload
                """, (item["id"], Jsonb(item)))
            cur.execute(
                "SELECT count(*) FROM demo_candidates WHERE id=ANY(%s)",
                (ids,)
            )
            report["postgresql"] = cur.fetchone()[0]

    print("PostgreSQL:", report["postgresql"], flush=True)

    # Neo4j
    with GraphDatabase.driver(
        "bolt://127.0.0.1:17687",
        auth=("neo4j", env["NEO4J_PASSWORD"])
    ) as driver:
        driver.verify_connectivity()

        with driver.session(database="neo4j") as session:
            session.run("""
                CREATE CONSTRAINT demo_entity_name IF NOT EXISTS
                FOR (n:DemoEntity) REQUIRE n.name IS UNIQUE
            """).consume()

            session.run("""
                UNWIND $rows AS row
                MERGE (a:DemoEntity {name:row.subject})
                MERGE (b:DemoEntity {name:row.object})
                MERGE (a)-[r:CANDIDATE {id:row.id}]->(b)
                SET r += row
            """, rows=items).consume()

            result = session.run("""
                MATCH (a:DemoEntity)-[r:CANDIDATE]->(b:DemoEntity)
                WHERE r.id IN $ids
                RETURN count(r) AS relations,
                       collect(DISTINCT a.name) AS subjects,
                       collect(DISTINCT b.name) AS objects
            """, ids=ids).single()

            report["neo4j_relations"] = result["relations"]
            report["neo4j_entities"] = len(
                set(result["subjects"] + result["objects"])
            )

    print("Neo4j:", report["neo4j_relations"], flush=True)

    # BGE-M3
    texts = [
        " ".join(i[k] for k in
                 ("subject", "predicate", "object", "evidence"))
        for i in items
    ]

    req = Request(
        "http://127.0.0.1:11434/api/embed",
        data=json.dumps({
            "model": "bge-m3",
            "input": texts,
            "keep_alive": "0"
        }).encode("utf-8"),
        headers={"Content-Type": "application/json"}
    )

    with build_opener(ProxyHandler({})).open(
        req, timeout=300
    ) as response:
        vectors = json.load(response)["embeddings"]

    assert len(vectors) == len(items)
    assert all(len(v) == 1024 for v in vectors)

    # Qdrant
    client = QdrantClient(
        url="http://127.0.0.1:16333",
        timeout=30
    )

    collection = "alina_demo_knowledge"

    if not client.collection_exists(collection):
        client.create_collection(
            collection_name=collection,
            vectors_config=models.VectorParams(
                size=1024,
                distance=models.Distance.COSINE
            )
        )

    points = [
        models.PointStruct(
            id=str(uuid.uuid5(uuid.NAMESPACE_URL, item["id"])),
            vector=vector,
            payload=item
        )
        for item, vector in zip(items, vectors)
    ]

    client.upsert(
        collection_name=collection,
        points=points,
        wait=True
    )

    stored = client.retrieve(
        collection_name=collection,
        ids=[p.id for p in points],
        with_payload=True
    )

    report["qdrant_vectors"] = len(stored)
    report["vector_dimension"] = 1024
    report["approved_knowledge"] = 0

    assert all(
        report[k] == len(items)
        for k in (
            "postgresql",
            "neo4j_relations",
            "qdrant_vectors"
        )
    )

    report["status"] = "PASS"

except Exception as exc:
    report["error_type"] = type(exc).__name__
    raise

finally:
    report["qualification"] = "NOT_PERFORMED"
    (base / "storage_report.json").write_text(
        json.dumps(report, indent=2),
        encoding="utf-8"
    )
    print(json.dumps(report, indent=2))

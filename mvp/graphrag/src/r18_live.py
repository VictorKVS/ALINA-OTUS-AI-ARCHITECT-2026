"""New real-service adapter, restricted to isolated R18 loopback ports.
No external API or arbitrary endpoint parameters. No database reset.
"""
import json
import os
import re
import uuid
from pathlib import Path
from urllib.request import build_opener, ProxyHandler, Request, HTTPRedirectHandler

import psycopg
from psycopg.types.json import Jsonb
from neo4j import GraphDatabase
from qdrant_client import QdrantClient, models
from demo_policy import authorize

ROOT = Path(__file__).resolve().parents[1]
def config():
    values = {}
    for line in (ROOT / ".env").read_text(encoding="ascii").splitlines():
        if line.strip():
            key, value = line.split("=", 1)
            if key in values or not re.fullmatch(r"[a-f0-9]{64}", value):
                raise ValueError("Invalid local credentials; use setup_env.py")
            values[key] = value
    if set(values) != {"POSTGRES_PASSWORD", "NEO4J_PASSWORD", "QDRANT_API_KEY"}:
        raise ValueError("Invalid local credential keys")
    return values

class NoRedirect(HTTPRedirectHandler):
    def redirect_request(self, *args, **kwargs):
        raise RuntimeError("Unexpected local endpoint redirect")

def ollama(endpoint, body=None):
    if endpoint not in {"tags", "version", "embed", "chat"}:
        raise ValueError("Unsupported local model operation")
    req = Request("http://127.0.0.1:11434/api/" + endpoint,
                  data=None if body is None else json.dumps(body).encode(),
                  headers={"Content-Type": "application/json"})
    with build_opener(ProxyHandler({}), NoRedirect()).open(req, timeout=300) as response:
        return json.load(response)

def model_manifest():
    found = {m["name"]: m["digest"] for m in ollama("tags")["models"]}
    required = ("bge-m3:latest", "qwen3:8b")
    if not all(found.get(k) for k in required):
        raise RuntimeError("Missing local model: prepare bge-m3 and qwen3:8b first")
    return {"ollama_version": ollama("version")["version"],
            "models": {k: found[k] for k in required}}

def embedding(text):
    v = ollama("embed", {"model": "bge-m3", "input": text, "keep_alive": "0"})["embeddings"][0]
    if len(v) != 1024:
        raise RuntimeError("Invalid embedding size")
    return v

class ServiceConnectionError(RuntimeError):
    def __init__(self, service, cause_type):
        super().__init__(service + ': ' + cause_type)
        self.service = service
        self.cause_type = cause_type

class Store:
    def __init__(self):
        cfg = config()
        self.run_id = uuid.uuid4().hex
        self.collection = "alina_r18_" + self.run_id
        self.conn = self.driver = self.client = None
        self.graph_created = self.collection_created = False
        stage = 'postgres'
        try:
            self.conn = psycopg.connect(host="127.0.0.1", port=25432, dbname="alina_r18",
                                        user="alina_r18", password=cfg["POSTGRES_PASSWORD"], connect_timeout=10)
            stage = 'neo4j'
            self.driver = GraphDatabase.driver("bolt://127.0.0.1:27687", auth=("neo4j", cfg["NEO4J_PASSWORD"]))
            self.driver.verify_connectivity()
            stage = 'qdrant'
            self.client = QdrantClient(url="http://127.0.0.1:26333", api_key=cfg["QDRANT_API_KEY"], timeout=30, trust_env=False)
            self.client.get_collections()
        except Exception as exc:
            self.close()
            raise ServiceConnectionError(stage, type(exc).__name__) from None
        except BaseException:
            self.close()
            raise

    def seed(self, rows):
        self.conn.execute("CREATE TEMP TABLE candidates (id TEXT PRIMARY KEY, payload JSONB NOT NULL) ON COMMIT DROP")
        self.conn.execute("CREATE TEMP TABLE acl (source_sha256 TEXT PRIMARY KEY, readers TEXT[] NOT NULL, revoked BOOL NOT NULL DEFAULT FALSE) ON COMMIT DROP")
        for r in rows:
            payload = {k:v for k,v in r.items() if k != "readers"}
            self.conn.execute("INSERT INTO candidates VALUES (%s,%s)", (r["id"], Jsonb(payload)))
            self.conn.execute("INSERT INTO acl VALUES (%s,%s,FALSE)", (r["source_sha256"], r["readers"]))
        with self.driver.session(database="neo4j") as s:
            if s.run("MATCH (n:R18Entity {run:$run}) RETURN count(n) AS n", run=self.run_id).single()["n"]:
                raise RuntimeError("Graph collision")
            self.graph_created = True
            s.run("""UNWIND $rows AS row
                MERGE (a:R18Entity {run:$run, name:row.subject})
                MERGE (b:R18Entity {run:$run, name:row.object})
                MERGE (a)-[r:R18_CANDIDATE {run:$run, id:row.id}]->(b)""",
                  run=self.run_id, rows=rows).consume()
        if self.client.collection_exists(self.collection):
            raise RuntimeError("Collection collision")
        self.client.create_collection(self.collection, vectors_config=models.VectorParams(size=1024, distance=models.Distance.COSINE))
        self.collection_created = True
        # Deliberately seed-only index: graph relationship is a structured-only fact.
        seed = next(r for r in rows if r["id"] == "seed")
        self.client.upsert(self.collection, [models.PointStruct(id=1, vector=embedding(seed["evidence"]),
                           payload={"id":"seed"})], wait=True)

    def allowed(self, principal):
        rows = self.conn.execute("""SELECT c.id, a.readers, a.revoked FROM candidates c
             JOIN acl a ON a.source_sha256=c.payload->>'source_sha256'""").fetchall()
        return [key for key, readers, revoked in rows
                if authorize(principal, "query", [{"readers":readers, "revoked":revoked}])]

    def vector(self, question, allowed):
        points = self.client.query_points(collection_name=self.collection, query=embedding(question),
                    query_filter=models.Filter(must=[models.FieldCondition(key="id", match=models.MatchAny(any=allowed))]),
                    limit=1, with_payload=["id"], with_vectors=False).points
        return [p.payload["id"] for p in points]

    def expand(self, seeds, allowed):
        with self.driver.session(database="neo4j") as s:
            return [r["id"] for r in s.run("""MATCH (a:R18Entity {run:$run})-[r:R18_CANDIDATE {run:$run}]->(b:R18Entity {run:$run})
               WHERE r.id IN $seeds AND r.id IN $allowed
               UNWIND [a,b] AS n
               MATCH (n)-[e:R18_CANDIDATE {run:$run}]-(:R18Entity {run:$run})
               WHERE e.id IN $allowed AND NOT e.id IN $seeds
               RETURN DISTINCT e.id AS id ORDER BY id LIMIT 7""",
                   run=self.run_id, seeds=seeds, allowed=allowed)]

    def evidence(self, ids):
        return dict(self.conn.execute("SELECT id,payload FROM candidates WHERE id=ANY(%s)", (ids,)).fetchall())

    def revoke(self, key):
        self.conn.execute("""UPDATE acl SET revoked=TRUE WHERE source_sha256=
                           (SELECT payload->>'source_sha256' FROM candidates WHERE id=%s)""", (key,))

    def close(self):
        results = {}
        if self.conn is not None:
            try:
                self.conn.rollback()
                results["postgres"] = "ROLLED_BACK"
            except Exception:
                results["postgres"] = "FAILED"
            finally:
                self.conn.close()
        if self.driver is not None:
            try:
                if self.graph_created:
                    with self.driver.session(database="neo4j") as s:
                        s.run("MATCH (n:R18Entity {run:$run}) DETACH DELETE n", run=self.run_id).consume()
                        remaining = s.run("MATCH (n:R18Entity {run:$run}) RETURN count(n) AS n",run=self.run_id).single()["n"]
                        results["neo4j"] = "REMOVED" if not remaining else "FAILED"
            except Exception:
                results["neo4j"] = "FAILED"
            finally:
                self.driver.close()
        if self.client is not None:
            try:
                if self.collection_created:
                    self.client.delete_collection(self.collection)
                    results["qdrant"] = "REMOVED" if not self.client.collection_exists(self.collection) else "FAILED"
            except Exception:
                results["qdrant"] = "FAILED"
            finally:
                self.client.close()
        return results

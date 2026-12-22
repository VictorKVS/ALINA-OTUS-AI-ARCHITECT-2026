"""R18 GraphRAG adapter, CMP02/06/07/09/10/13.
SR-FR-02/06/09/10/13; ADR-SUB-04-04/07/08.
Repository archive ACL, intent, grounding and StateGraph reused unchanged.
Synthetic single-source edges; no persistent knowledge approvals or concurrency claim.
"""
import os
os.environ["LANGSMITH_TRACING"] = "false"
os.environ["LANGCHAIN_TRACING_V2"] = "false"
import hashlib
import json
import uuid
from demo_policy import authorize
from demo_grounded_answer import grounded_answer
from demo_workflow import run

def digest(value):
    return hashlib.sha256(value.encode("utf-8")).hexdigest()

def fixture():
    """Authored source facts, not an LLM extraction result. Only seed is indexed."""
    secret = "r18-" + uuid.uuid4().hex[:16]
    facts = [
        ("seed", "is", "a synthetic ALINA training project", ["analyst_a", "analyst_b"]),
        ("restricted", "has confidential code", secret, ["analyst_a"]),
    ]
    rows = []
    for key, predicate, value, readers in facts:
        evidence = f"Project Orion {predicate} {value}."
        h = digest(evidence)
        rows.append(dict(id=key, subject="Project Orion", predicate=predicate,
                         object=value, evidence=evidence, source_sha256=h,
                         fragment_sha256=h, chunk_sha256=h, locator="TXT:1",
                         status="REVIEW_REQUIRED", readers=readers))
    return rows, secret

def retrieve(store, question, principal, expand=True):
    """Only SQL-authorized ids may enter either index or output; fail closed."""
    allowed = set(store.allowed(principal))
    if not allowed:
        return {"vector_ids": [], "graph_ids": [], "sources": []}
    seeds = list(dict.fromkeys(store.vector(question, sorted(allowed))))
    if not set(seeds) <= allowed:
        raise PermissionError("Vector scope violation")
    expanded = list(dict.fromkeys(store.expand(seeds, sorted(allowed)))) if expand and seeds else []
    if not set(expanded) <= allowed or set(expanded) & set(seeds):
        raise PermissionError("Graph scope violation")
    ids = seeds + expanded
    if not set(ids) <= set(store.allowed(principal)):
        raise PermissionError("ACL changed before evidence")
    records = store.evidence(ids)
    if set(records) != set(ids):
        raise PermissionError("Missing or unexpected evidence")
    sources = []
    for i, key in enumerate(ids, 1):
        item = records[key]
        if item.get("id") != key:
            raise PermissionError("Evidence ID mismatch")
        sources.append({**item, "ref": f"S{i}"})
    if not set(ids) <= set(store.allowed(principal)):
        raise PermissionError("ACL changed before context")
    return {"vector_ids": seeds, "graph_ids": expanded, "sources": sources}

def answer(store, question, principal, model, expand=True, trace=None):
    """StateGraph calls bounded local intent model, deterministic evidence renderer.
    Revalidation before generation and before output; no streaming or cache.
    """
    touched = set()
    def protected(query):
        data = retrieve(store, query, principal, expand)
        ids = {x["id"] for x in data["sources"]}
        touched.update(ids)
        if not ids <= set(store.allowed(principal)):
            raise PermissionError("Context scope")
        if trace is not None:
            trace.append({"vector_ids": data["vector_ids"], "graph_ids": data["graph_ids"],
                          "context_ids": sorted(ids)})
        result = grounded_answer(query, data["sources"], model)
        if not ids <= set(store.allowed(principal)):
            raise PermissionError("Output scope")
        return {**result, "vector_hits": len(data["vector_ids"]),
                "graph_expansion": len(data["graph_ids"])}
    result = run(question, protected)
    if not touched <= set(store.allowed(principal)):
        raise PermissionError("Final scope")
    if not {s["id"] for s in result.get("sources", [])} <= touched:
        raise PermissionError("Unexpected output evidence")
    return result

"""ALINA DEMO-08.3.3 / CMP02, CMP09, CMP10, CMP13.

Purpose: authorization-aware analytical generation.
Basis: existing ALINA architecture and LangGraph workflow.
Algorithm: ACL-filtered retrieval, context revalidation,
local generation, citation and output authorization.
Alternative: output-only filtering rejected because
restricted evidence would already reach the model.
Scope: synthetic single-tenant demonstration.
Qualification: NOT_PERFORMED.
"""

from demo_telemetry import instrument

import json
import re
from pathlib import Path

from demo_policy import USERS
from e2e_acl_registry import connect, allowed_ids
from e2e_secure_retrieval import retrieve
from demo_graphrag import ollama
from demo_workflow import run
from demo_grounded_answer import grounded_answer

OUT = Path(__file__).parent / "data/knowledge-demo"


@instrument("workflow")
def secure_ask(question, principal, conn):

    def protected_retriever(query):

        data = retrieve(query, principal, conn)
        sources = data["sources"]

        ids = {s["id"] for s in sources}

        if not ids <= set(allowed_ids(conn, principal)):
            raise PermissionError("Context authorization failed")

        result = grounded_answer(query, sources, ollama)

        if not ids <= set(allowed_ids(conn, principal)):
            raise PermissionError("Output authorization failed")

        return {
            **result,
            "vector_hits": len(data["vector_ids"]),
            "graph_expansion": len(data["graph_ids"])
        }

    result = run(question, protected_retriever)

    ids = {s["id"] for s in result.get("sources", [])}

    if not ids <= set(allowed_ids(conn, principal)):
        raise PermissionError("Final authorization failed")

    return result



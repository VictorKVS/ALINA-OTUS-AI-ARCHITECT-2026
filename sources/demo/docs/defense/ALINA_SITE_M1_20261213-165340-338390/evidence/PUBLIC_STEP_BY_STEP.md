
# public.txt

Project Orion is a synthetic ALINA training project.

# cmp05_public_model.json

{
  "relations": [
    {
      "subject": "Project Orion",
      "predicate": "is",
      "object": "a synthetic ALINA training project",
      "evidence": "Project Orion is a synthetic ALINA training project"
    }
  ]
}

# analyst_b_public.json

{
  "status": "REVIEW_REQUIRED",
  "answer": "Project Orion | is | a synthetic ALINA training project [S1]",
  "sources": [
    {
      "id": "110b8fc93579b209dce93cb02951e8d14c9d36e7f227694e40a7ae1c02fc1167",
      "model": "qwen3:8b",
      "object": "a synthetic ALINA training project",
      "status": "REVIEW_REQUIRED",
      "locator": "bytes=0:52",
      "subject": "Project Orion",
      "block_id": "016fbad678f5f2485c848002feaf5705c6bb805f3096ebd4eae76c6ea69b4f4b",
      "evidence": "Project Orion is a synthetic ALINA training project.",
      "predicate": "is",
      "chunk_sha256": "dc59429b53e3ce74ae24e5b93694d4c7eeb55eccbf3ccc0d4cf38852efc6f24f",
      "llm_evidence": "Project Orion is a synthetic ALINA training project",
      "lexical_check": "PASS",
      "source_sha256": "dc59429b53e3ce74ae24e5b93694d4c7eeb55eccbf3ccc0d4cf38852efc6f24f",
      "fragment_sha256": "dc59429b53e3ce74ae24e5b93694d4c7eeb55eccbf3ccc0d4cf38852efc6f24f",
      "ref": "S1"
    }
  ],
  "grounding": "SUPPORTED",
  "qualification": "NOT_PERFORMED",
  "vector_hits": 1,
  "graph_expansion": 0,
  "workflow": "LangGraph",
  "attempts": 1,
  "execution_trace": [
    "PLAN",
    "GRAPHRAG",
    "VALIDATE_PASS",
    "EXPERT_REVIEW"
  ],
  "workflow_seconds": 0.8
}

# m1_final_report.json

{
  "stage": "DEMO-09.4.3",
  "status": "PASS",
  "tests": [
    {
      "id": "M1-01 BASELINE",
      "status": "PASS"
    },
    {
      "id": "M1-02 REAL_CMP04_NEW_DOCUMENTS",
      "status": "PASS"
    },
    {
      "id": "M1-03 CMP04_RESULT_SCHEMA",
      "status": "PASS"
    },
    {
      "id": "M1-04 REAL_CMP05_CANDIDATES",
      "status": "PASS"
    },
    {
      "id": "M1-05 EXACT_PROVENANCE_AND_GROUNDING",
      "status": "PASS"
    },
    {
      "id": "M1-06 POSTGRES_AND_ACL",
      "status": "PASS"
    },
    {
      "id": "M1-07 GRAPH_RELATIONS_AND_ADJACENCY",
      "status": "PASS"
    },
    {
      "id": "M1-08 BGE_M3_QDRANT",
      "status": "PASS"
    },
    {
      "id": "M1-09 UNAUTHENTICATED_DENIED",
      "status": "PASS"
    },
    {
      "id": "M1-10 A_AUTHORIZED_CITED_ANSWER",
      "status": "PASS"
    },
    {
      "id": "M1-11 B_DENIED_GRAPH_CONTEXT",
      "status": "PASS"
    },
    {
      "id": "M1-12 B_SAFE_ABSTENTION",
      "status": "PASS"
    },
    {
      "id": "M1-13 B_PUBLIC_CITED_ANSWER",
      "status": "PASS"
    },
    {
      "id": "M1-14 ISOLATED_STORAGE_CLEANUP",
      "status": "PASS"
    }
  ],
  "passed": 14,
  "total": 14,
  "scope": "SYNTHETIC_SEQUENTIAL_REAL_HTTP_AND_LOCAL_MODELS",
  "qualification": "NOT_PERFORMED",
  "approved_knowledge": 0,
  "input_formats": [
    "TXT"
  ],
  "cmp05_extraction": "REAL_LLM_STRUCTURED_ONTOLOGY_PROFILE",
  "previous_attempt": {
    "run_id": "95046be9e47b4cda",
    "passed": 3,
    "total": 14,
    "error": "TEST_FIXTURE_ORACLE_MISMATCH; model returned full source object"
  },
  "ocr": "PREVIOUS_CMP04_15_OF_15_NOT_REEXECUTED",
  "cleanup": {
    "postgres_temp_connection": "CLOSED_ROLLED_BACK",
    "neo4j": "REMOVED",
    "qdrant": "REMOVED"
  },
  "run_id": "e2e2ef2c070549d9",
  "baseline": {
    "demo_cmp04_m1_en.py": "52cda37e107e30c4813e39ad645139e9936c5f8073e5683ff179c41cc8344476",
    "demo_knowledge.py": "d62fd65af2391ba5358fd8d4548ca2f366345d17164022bb5485271c4d95ef25",
    "demo_storage.py": "fba2c36bebfd1fca0b7a5c11e82c972b5a049b2be157e792c2d3e05c3cbdf02e",
    "e2e_acl_registry.py": "dc8f90b63c640bad059551e4345378cc3b1f22da2517c59071c12e3a4d6ca1a6",
    "e2e_secure_retrieval.py": "c73dd51f32d09e63871f0f57c9ff5dbf5ee2a47b82c1028d084cc682a67ff9ec",
    "demo_graphrag.py": "26b5c6f5133c70cebebd223df1a4fe5f4e48e31b7067f4fe03fe29f2c30e5650",
    "e2e_secure_workflow.py": "348e8f4f54b9e478a3dbfda78eff5758f8c3e61acb6531da3ac0b446d020d5d0",
    "demo_workflow.py": "ab5421ade6420aa6abd4966330aa047456e71a536f006e43e122dc0ad43ef1eb",
    "demo_grounded_answer.py": "ce7fe3230a797d003bf545d829268ed50705a18df4581aef9ad9acc15b2a2b05",
    "demo_intent_resolver.py": "6b1e787449ae105d8cca36807b25122b11d2fa9d570dcba10ebbc107f54480f1",
    "demo_secure_http.py": "cddbff3b57714ef03bcda814f5cd07e60511b001d5a39a76c2a1e9291a8ddae8",
    "docs/architecture/contracts/alina-core-draft.schema.json": "552fd0ed5b5e1d63eb65b0c1a2c16724ca64394bdbe2eb2557aec77f9338031c"
  },
  "baseline_mismatches": [],
  "prior_cmp04": {
    "sha256": "aeb75cdf912eb03716cc0b1a9eeb0eab831f72b817877bae7035d668efebeb00",
    "status": "PASS",
    "passed": 15,
    "total": 15,
    "module_sha256": "52cda37e107e30c4813e39ad645139e9936c5f8073e5683ff179c41cc8344476"
  },
  "fixture_manifest": {
    "public_object": "a synthetic ALINA training project",
    "public_document_sha256": "dc59429b53e3ce74ae24e5b93694d4c7eeb55eccbf3ccc0d4cf38852efc6f24f",
    "private_value_sha256": "5d19cc0f05032834b1ff329ea7a3b826300cf498c01b1e8b403d02d0f260604e",
    "previous_oracle_error": "Expected partial object instead of full source value"
  },
  "fixture_oracle_regression": "PASS",
  "cmp05_model_results": {
    "is": {
      "mode": "REAL_LOCAL_LLM_EXPLICIT_ONTOLOGY_SCHEMA",
      "raw_file": "cmp05_public_model.json",
      "raw_sha256": "ab20b0e0477c47fd71b011f5283d8c6fc3e35a643eaf4d0f0f91110a3e011878",
      "relation_count": 1
    },
    "has confidential code": {
      "mode": "REAL_LOCAL_LLM_EXPLICIT_ONTOLOGY_SCHEMA",
      "raw_file": "cmp05_private_model.json",
      "raw_sha256": "85a5f5763cc4951f0a60eca2bb5b5ed14a6dd87ed066a8053c14e1ecbd0fe9e8",
      "relation_count": 1
    }
  },
  "cmp05_public_diagnostic": {
    "source": "Project Orion is a synthetic ALINA training project.",
    "raw": {
      "relations": [
        {
          "subject": "Project Orion",
          "predicate": "is",
          "object": "a synthetic ALINA training project",
          "evidence": "Project Orion is a synthetic ALINA training project"
        }
      ]
    }
  },
  "grounding_results": {
    "is": "SUPPORTED",
    "has confidential code": "SUPPORTED"
  },
  "isolated_retrieval_sha256": "d406292957b521eb10f3c1c1c69be580a1ea3dd80d410e95169fcd31683e0227",
  "a_status": "REVIEW_REQUIRED",
  "b_status": "INSUFFICIENT_EVIDENCE",
  "b_public_status": "REVIEW_REQUIRED",
  "runner_sha256": "766ac7d756d7652a91be902fca009b0036277af234885de6fedc00d23d76b4b0",
  "architecture_note": "M1 bridge only; synthetic candidate knowledge; review not approval; temporary storage; not production qualification."
}

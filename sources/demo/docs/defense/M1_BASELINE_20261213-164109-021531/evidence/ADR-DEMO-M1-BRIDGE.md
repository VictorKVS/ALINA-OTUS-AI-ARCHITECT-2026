# ADR-DEMO-M1-BRIDGE — M1 integration experiment

Status: PROPOSED; acceptance scope is synthetic and sequential.
Basis: CMP04Result and existing CMP05–CMP13 implementation; CMP01/02 HTTP and ACL.
Decision: reuse parser, candidate extractor, ACL, retrieval, grounding and HTTP; isolate only storage names.
CMP05 model uses a bounded structured ontology profile; fixed independent fixture manifest resolves the prior partial-object test defect; it receives document text, not the test oracle. Candidate extraction is checked by the known synthetic predicate grammar. The LLM is not trusted to approve knowledge. Full original text and hashes are retained.
PostgreSQL temporary relations, separate Neo4j labels, separate Qdrant collection. Remove only the experiment objects and record cleanup.
Alternative: reuse the persistent demo corpus directly; rejected to preserve prior regression evidence.
Limits: TXT bridge; PDF/OCR separately tested in DEMO-09.3.3; no production parser sandbox, concurrent revocation, production persistence, general extraction accuracy or compliance qualification.
Acceptance: M1-01 through M1-14; see m1_final_report.json.

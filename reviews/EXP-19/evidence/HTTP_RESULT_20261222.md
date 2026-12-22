# EXP-19.05 — UNIT_AND_HTTP_CONTROLLED
User run: 2026-12-22T20:56:06.4702250Z; commit 3d04453227695680a14d2cc96ffb4847419160b0; Python 3.10.11; tracked changes empty; exit 0.
24/24 PASS (15 unit + 9 HTTP), 4.537 s.
Combined log SHA-256 independently verified against report: 177BA5D515C9DF0C91793877877EAD5564601B94020C2A960797270FC8D33A0A.
Separate stderr SHA-256: 70CE4E58B84D3DAB0AF8F71D9D417E50CDC8FCB5D33713891EF3E4C1C9C17D81.
Runner fixes 1fae5af and 3d04453 validated. LangChainPendingDeprecationWarning observed; dependency compatibility review pending, no failure.
HTTP loopback with mocked GraphRAG executor: equivalence, auth, origin, role injection, ACL denial, safe errors and request bounds. No claim of live GraphRAG, actual prompt injection defense, concurrent revocation or industrial qualification. Raw uploaded files not committed.
Decision: controlled HTTP gate PASS; proceed to live tests.

"""Engineering passport.

Component: CMP-13 preliminary grounding.
Algorithm: DEMO-GROUND-01.
Design reference: CMP13 ALG05.
ADR: ADR-DEMO-CMP13-001 (PROPOSED).
Method: exact relational matching.
Input: structured query and ACL-filtered evidence.
Output: preliminary support assessment.
Limitations: no general natural language entailment.
Qualification: NOT_PERFORMED.
"""

import hashlib
import re
import unicodedata


def normalize(value):
    if not isinstance(value, str):
        raise ValueError("Invalid text")

    return " ".join(
        unicodedata.normalize("NFC", value).split()
    )


def assess_fact(subject, predicate, sources, claimed=None):
    subject = normalize(subject)
    predicate = normalize(predicate)

    if not subject or not predicate:
        raise ValueError("Empty query")

    matches = []

    for source in sources:
        evidence = source["evidence"]
        digest = hashlib.sha256(
            evidence.encode("utf-8")
        ).hexdigest()

        if (
            digest != source["fragment_sha256"]
            or not source["locator"]
            or not re.fullmatch(
                r"[0-9a-f]{64}",
                source["source_sha256"]
            )
        ):
            return {
                "status": "REJECTED",
                "reason": "EVIDENCE_INTEGRITY",
                "refs": []
            }

        if (
            normalize(source["subject"]) == subject
            and normalize(source["predicate"]) == predicate
        ):
            matches.append(source)

    values = {
        normalize(s["object"]) for s in matches
    }

    if len(values) != 1 or "" in values:
        return {
            "status": "UNCERTAIN",
            "reason": "MISSING_OR_AMBIGUOUS_FACT",
            "refs": []
        }

    value = next(iter(values))

    if claimed is not None and normalize(claimed) != value:
        return {
            "status": "UNSUPPORTED",
            "reason": "OBJECT_MISMATCH",
            "refs": []
        }

    return {
        "status": "SUPPORTED",
        "value": value,
        "refs": [s["ref"] for s in matches],
        "qualification": "NOT_PERFORMED"
    }
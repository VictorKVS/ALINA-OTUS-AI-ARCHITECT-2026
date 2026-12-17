"""Engineering passport.

Component: CMP13 preliminary grounding adapter.
Algorithm: DEMO-GROUND-02.
Dependency: DEMO-GROUND-01.
ADR: ADR-DEMO-CMP13-001 (PROPOSED).
Method: structured intent, bounded ontology resolution, and deterministic fact rendering.
Input: question, authorized evidence, local model adapter.
Output: candidate answer or safe abstention.
Trust: model output is untrusted.
Limitations: intent accuracy is not guaranteed.
Qualification: NOT_PERFORMED.
"""

import json
import re

from demo_grounding import assess_fact, normalize
from demo_intent_resolver import resolve_intent


def abstain(reason):
    return {
        "status": "INSUFFICIENT_EVIDENCE",
        "answer": (
            "\u041d\u0435\u0434\u043e\u0441\u0442\u0430"
            "\u0442\u043e\u0447\u043d\u043e "
            "\u0434\u043e\u043a\u0430\u0437\u0430"
            "\u0442\u0435\u043b\u044c\u0441\u0442\u0432."
        ),
        "sources": [],
        "grounding": reason
    }


def adapt_evidence(source):
    """CMP09-CMP13 digest field mapping.

    Preserve stored digest; never generate a new
    reference digest from the received evidence.
    """
    chunk = source.get("chunk_sha256")
    fragment = source.get("fragment_sha256")

    if chunk is not None and fragment is not None:
        if chunk != fragment:
            raise ValueError("Conflicting digests")

    digest = fragment if fragment is not None else chunk

    if not isinstance(digest, str):
        raise ValueError("Missing digest")

    if not re.fullmatch(r"[0-9a-f]{64}", digest):
        raise ValueError("Invalid digest")

    return {**source, "fragment_sha256": digest}


def grounded_answer(question, sources, model):

    if not sources:
        return abstain("NO_EVIDENCE")

    try:
        sources = [adapt_evidence(s) for s in sources]

        refs = [s["ref"] for s in sources]

        if len(refs) != len(set(refs)):
            return abstain("DUPLICATE_REFERENCE")

    except (ValueError, KeyError, TypeError):
        return abstain("INVALID_EVIDENCE_CONTRACT")

    response = model("chat", {
        "model": "qwen3:8b",
        "stream": False,
        "think": False,
        "format": {
            "type": "object",
            "properties": {
                "subject": {"type": "string"},
                "predicate": {"type": "string"}
            },
            "required": ["subject", "predicate"],
            "additionalProperties": False
        },
        "options": {
            "temperature": 0,
            "num_ctx": 4096
        },
        "messages": [
            {
                "role": "system",
                "content": (
                    "Extract the subject and requested "
                    "relation from the question. "
                    "Translate into English if necessary. "
                    "Do not answer the question. "
                    "Do not replace an unavailable relation "
                    "with a different relation. "
                    "For ambiguous or non-fact questions "
                    "return empty strings."
                )
            },
            {
                "role": "user",
                "content": json.dumps(
                    {"question": question},
                    ensure_ascii=False
                )
            }
        ]
    })

    try:
        intent = json.loads(
            response["message"]["content"]
        )

        if set(intent) != {"subject", "predicate"}:
            return abstain("INVALID_INTENT")

        subject = normalize(intent["subject"])
        predicate = normalize(intent["predicate"])

        if not subject or not predicate:
            return abstain("UNCERTAIN_INTENT")

        if len(subject) > 512 or len(predicate) > 256:
            return abstain("INVALID_INTENT")

    except (ValueError, KeyError, TypeError):
        return abstain("INVALID_INTENT")

    try:
        resolved = resolve_intent(
            question, subject, predicate
        )

        if resolved is None:
            return abstain("UNRESOLVED_INTENT")

        subject, predicate = resolved

        result = assess_fact(
            subject, predicate, sources
        )
    except (ValueError, KeyError, TypeError):
        return abstain("INVALID_EVIDENCE")

    if result["status"] != "SUPPORTED":
        return abstain(result["status"])

    selected = [
        s for s in sources
        if s["ref"] in result["refs"]
    ]

    if not selected or any(
        not re.fullmatch(r"S[1-9]\d*", s["ref"])
        for s in selected
    ):
        return abstain("INVALID_REFERENCE")

    # Render only the selected structured fact.
    # No free-form model answer is published.

    refs = " ".join(
        "[" + s["ref"] + "]"
        for s in selected
    )

    return {
        "status": "REVIEW_REQUIRED",
        "answer": (
            subject + " | " + predicate + " | "
            + result["value"] + " " + refs
        ),
        "sources": selected,
        "grounding": "SUPPORTED",
        "qualification": "NOT_PERFORMED"
    }
"""ALG-EXP-19-001 / SR-FR-02,13; SR-NFR-02,05.
ADR-EXP-19-001 (PROPOSED). SSE framing per WHATWG HTML.
Input: fully checked R18 result and mandatory authorization callback.
No raw LLM tokens. No additional model calls. Loopback experiment only.
Authorization/write race remains; already sent bytes cannot be revoked.
Qualification: NOT_PERFORMED.
"""
import json

MAX_BUFFER = 256 * 1024
CHUNK = 128

def frame(event, payload):
    if event not in {"answer_delta", "sources", "done", "error"}:
        raise ValueError("Invalid event")
    return ("event: " + event + "\ndata: " +
            json.dumps(payload, ensure_ascii=True, allow_nan=False,
                       separators=(",", ":")) + "\n\n").encode("ascii")

def prepare(result):
    if not isinstance(result, dict):
        raise ValueError("Invalid result")
    status = result.get("status")
    answer = result.get("answer")
    sources = result.get("sources")
    if not isinstance(answer, str) or not isinstance(sources, list):
        raise ValueError("Invalid result")
    if status == "REVIEW_REQUIRED":
        if result.get("grounding") != "SUPPORTED" or not sources:
            raise ValueError("Unsupported result")
    elif status == "INSUFFICIENT_EVIDENCE":
        if sources:
            raise ValueError("Unexpected sources")
        answer = "Недостаточно доказательств."
    else:
        raise ValueError("Invalid status")
    # Explicit public source projection; never expose internal ACL or payload.
    public = []
    for source in sources:
        item = {key: source[key] for key in ("ref", "locator", "source_sha256")}
        if not all(isinstance(v, str) for v in item.values()):
            raise ValueError("Invalid source")
        public.append(item)
    frames = []
    size = 0
    def add(event, payload):
        nonlocal size
        encoded = frame(event, payload)
        size += len(encoded)
        if size > MAX_BUFFER:
            raise ValueError("Buffer limit")
        frames.append(encoded)
    if len(answer) > MAX_BUFFER:
        raise ValueError("Buffer limit")
    for start in range(0, len(answer), CHUNK):
        add("answer_delta", {"text": answer[start:start+CHUNK]})
    add("sources", public)
    add("done", {"status": status})
    return tuple(frames)

def transmit(frames, authorized, write):
    """Call mandatory session + all-context ACL check before every write.
    Caller must supply a trusted checker and handle transport errors.
    """
    for item in frames:
        try:
            permitted = authorized() is True
        except Exception:
            permitted = False
        if not permitted:
            write(frame("error", {"status": "UNAVAILABLE"}))
            return False
        write(item)
    return True

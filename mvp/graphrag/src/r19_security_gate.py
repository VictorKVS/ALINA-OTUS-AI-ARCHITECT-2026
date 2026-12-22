"""ALG-EXP-19-002 / CMP02-CMP13.
ADR-EXP-19-001 (PROPOSED); SR-FR-02/13; SR-NFR-02/05.
Design reference: NIST SP 800-207, continuous access evaluation.
Input: server-side principal, bearer header, trusted complete R18 trace,
session registry and store. Output: fail-closed authorization callback.
Trace must be request-local and complete; never accept it from clients.
No new model calls. Check/write race remains.
Qualification: NOT_PERFORMED.
"""

def build_gate(registry, store, header, principal, trace, result):
    """Freeze context scope after successful R18 execution."""
    if principal is None or not isinstance(trace, list) or not trace:
        raise PermissionError("Missing trusted context")
    ids = set()
    for entry in trace:
        if not isinstance(entry, dict):
            raise PermissionError("Invalid trace")
        context = entry.get("context_ids")
        if not isinstance(context, list) or any(
            not isinstance(key, str) or not key for key in context
        ):
            raise PermissionError("Invalid context scope")
        ids.update(context)
    if not isinstance(result, dict):
        raise PermissionError("Invalid result")
    sources = result.get("sources")
    if not isinstance(sources, list):
        raise PermissionError("Invalid sources")
    for source in sources:
        if not isinstance(source, dict) or source.get("id") not in ids:
            raise PermissionError("Unexpected output source")
    if result.get("status") == "REVIEW_REQUIRED" and (not ids or not sources):
        raise PermissionError("Missing evidence")
    scope = frozenset(ids)

    def authorized():
        try:
            current = registry.authenticate(header)
            if current is None or current != principal:
                return False
            allowed = store.allowed(current)
            if not isinstance(allowed, (list, tuple, set, frozenset)):
                return False
            return scope <= set(allowed)
        except Exception:
            return False

    if not authorized():
        raise PermissionError("Output authorization denied")
    return authorized

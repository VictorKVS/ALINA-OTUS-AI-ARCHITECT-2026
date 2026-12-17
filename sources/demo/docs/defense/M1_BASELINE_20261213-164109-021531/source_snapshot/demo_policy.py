"""ALINA DEMO-08.3.1 / CMP-02.

Purpose: deterministic RBAC and source ACL.
Basis: ALINA_PROGRAM_BLOCKS_AND_BUILD_PLAN_v0.1.md,
CMP-02 and CMP-09, TZ-T06/T07/T12.
Algorithm: default deny; all source permissions
must permit access to derived knowledge.
Scope: synthetic single-tenant demonstration.
Identity authentication and storage integration pending.
Qualification: NOT_PERFORMED.
"""

from dataclasses import dataclass

ROLES = {
    "admin": frozenset({"read", "query", "manage_acl"}),
    "analyst": frozenset({"read", "query"})
}

@dataclass(frozen=True)
class Principal:
    user_id: str
    role: str

USERS = {
    "admin": Principal("admin", "admin"),
    "analyst_a": Principal("analyst_a", "analyst"),
    "analyst_b": Principal("analyst_b", "analyst")
}

def authorize(principal, action, grounds):
    if not isinstance(principal, Principal):
        return False

    if USERS.get(principal.user_id) != principal:
        return False

    if action not in ROLES.get(principal.role, frozenset()):
        return False

    if not grounds:
        return False

    for source in grounds:
        if not isinstance(source, dict):
            return False

        if source.get("revoked") is not False:
            return False

        readers = source.get("readers")

        if not isinstance(readers, list) or not readers:
            return False

        if not all(isinstance(x, str) for x in readers):
            return False

        if principal.user_id not in readers:
            return False

    return True

def self_test():
    a = USERS["analyst_a"]
    b = USERS["analyst_b"]
    admin = USERS["admin"]

    public = {
        "readers": ["admin", "analyst_a", "analyst_b"],
        "revoked": False
    }

    private = {
        "readers": ["admin", "analyst_a"],
        "revoked": False
    }

    revoked = {**private, "revoked": True}

    cases = [
        ("ACL-01", authorize(a, "read", [public])),
        ("ACL-02", authorize(b, "read", [public])),
        ("ACL-03", authorize(a, "read", [private])),
        ("ACL-04", not authorize(b, "read", [private])),
        ("ACL-05", not authorize(b, "read", [public, private])),
        ("ACL-06", not authorize(a, "read", [revoked])),
        ("ACL-07", not authorize(a, "read", [])),
        ("ACL-08", not authorize(a, "read", [{}])),
        ("ACL-09", not authorize(b, "manage_acl", [public])),
        ("ACL-10", authorize(admin, "manage_acl", [private])),
        ("ACL-11", not authorize(None, "read", [public])),
        ("ACL-12", not authorize(
            Principal("analyst_b", "admin"), "read", [private]
        )),
        ("ACL-13", not authorize(admin, "read", [revoked])),
        ("ACL-14", not authorize(a, "unknown", [public]))
    ]

    for name, passed in cases:
        assert passed, name
        print(f"{name}: PASS")

    print(f"TOTAL: {len(cases)}/{len(cases)} PASS")

if __name__ == "__main__":
    self_test()
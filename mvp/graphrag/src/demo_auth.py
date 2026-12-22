"""ALINA DEMO-08.3.4 / CMP01-CMP02.

Purpose: local demonstration authentication.
Method: cryptographically random bearer tokens,
SHA256 token digests and constant-time comparison.
Role assignment: server-side only.
Alternative: Keycloak deferred to industrial scope.
References: Python secrets and hmac APIs,
RFC 6750 bearer-token model.
Scope: process-local sessions, loopback only.
Qualification: NOT_PERFORMED.
"""

import hashlib
import hmac
import secrets
import time
import json
from pathlib import Path
from demo_policy import USERS

OUT = Path(__file__).parent / "data/knowledge-demo"


class SessionRegistry:

    def __init__(self):
        self._sessions = {}

    def issue(self, user_id, ttl=3600):

        if user_id not in USERS:
            raise PermissionError("Unknown identity")

        if type(ttl) is not int or not 1 <= ttl <= 3600:
            raise ValueError("Invalid TTL")

        token = secrets.token_urlsafe(32)
        digest = hashlib.sha256(
            token.encode("ascii")
        ).digest()

        self._sessions[digest] = (
            user_id,
            time.monotonic() + ttl
        )

        return token

    def authenticate(self, header):

        if not isinstance(header, str):
            return None

        if not header.startswith("Bearer "):
            return None

        token = header[7:]

        if not token.isascii() or len(token) != 43:
            return None

        digest = hashlib.sha256(
            token.encode("ascii")
        ).digest()

        for key, session in self._sessions.items():

            if hmac.compare_digest(key, digest):

                user_id, expires = session

                if time.monotonic() >= expires:
                    return None

                return USERS.get(user_id)

        return None

    def revoke(self, token):

        digest = hashlib.sha256(
            token.encode("ascii")
        ).digest()

        self._sessions.pop(digest, None)


def self_test():

    registry = SessionRegistry()

    a = registry.issue("analyst_a")
    b = registry.issue("analyst_b")
    admin = registry.issue("admin")

    report = {
        "status": "FAILED",
        "tests": [],
        "qualification": "NOT_PERFORMED"
    }

    def check(name, condition):
        if not condition:
            raise RuntimeError(name)
        report["tests"].append(name)
        print(name + ": PASS")

    try:
        check("AUTH-01 A_IDENTITY",
              registry.authenticate("Bearer " + a)
              == USERS["analyst_a"])

        check("AUTH-02 B_IDENTITY",
              registry.authenticate("Bearer " + b)
              == USERS["analyst_b"])

        check("AUTH-03 ADMIN_IDENTITY",
              registry.authenticate("Bearer " + admin)
              == USERS["admin"])

        check("AUTH-04 MISSING_TOKEN",
              registry.authenticate(None) is None)

        check("AUTH-05 INVALID_TOKEN",
              registry.authenticate("Bearer " + "x"*43)
              is None)

        check("AUTH-06 ROLE_SPOOFING",
              registry.authenticate("Bearer admin")
              is None)

        check("AUTH-07 UNIQUE_TOKENS",
              len({a, b, admin}) == 3)

        registry.revoke(a)

        check("AUTH-08 REVOKED_TOKEN",
              registry.authenticate("Bearer " + a)
              is None)

        temporary = registry.issue("analyst_a", ttl=1)
        time.sleep(1.1)

        check("AUTH-09 EXPIRED_TOKEN",
              registry.authenticate("Bearer " + temporary)
              is None)

        check("AUTH-10 MALFORMED_HEADER",
              registry.authenticate("Basic " + b)
              is None)

        try:
            registry.issue("unknown")
        except PermissionError:
            check("AUTH-11 UNKNOWN_IDENTITY", True)
        else:
            check("AUTH-11 UNKNOWN_IDENTITY", False)

        report["status"] = "PASS"

    finally:
        (OUT / "authentication_report.json").write_text(
            json.dumps(report, indent=2),
            encoding="utf-8"
        )
        print(json.dumps(report, indent=2))


if __name__ == "__main__":
    self_test()
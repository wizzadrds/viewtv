from __future__ import annotations

from dataclasses import dataclass
from hashlib import sha256


AUTHORIZATION_PHRASE = "AUTORIZO APPLY ACL 0061"


@dataclass(frozen=True)
class AclApplyAuthorization0061:
    operator_phrase: str
    readiness_0060_valid: bool
    live_precheck_clean: bool
    change_window_open: bool
    rollback_verified: bool


@dataclass(frozen=True)
class AclApplyAuthorizationResult0061:
    authorized: bool
    blockers: tuple[str, ...]
    intent_sha256: str | None


def evaluate_acl_apply_authorization(x: AclApplyAuthorization0061) -> AclApplyAuthorizationResult0061:
    blockers = []
    if x.operator_phrase != AUTHORIZATION_PHRASE:
        blockers.append("explicit_operator_authorization_missing")
    if not x.readiness_0060_valid:
        blockers.append("readiness_0060_invalid")
    if not x.live_precheck_clean:
        blockers.append("live_precheck_not_clean")
    if not x.change_window_open:
        blockers.append("change_window_closed")
    if not x.rollback_verified:
        blockers.append("rollback_not_verified")
    if blockers:
        return AclApplyAuthorizationResult0061(False, tuple(blockers), None)
    payload = "|".join([
        AUTHORIZATION_PHRASE,
        "readiness_0060_valid",
        "live_precheck_clean",
        "change_window_open",
        "rollback_verified",
    ]).encode()
    return AclApplyAuthorizationResult0061(True, (), sha256(payload).hexdigest())


def require_acl_apply_authorization(x: AclApplyAuthorization0061) -> str:
    r = evaluate_acl_apply_authorization(x)
    if not r.authorized or not r.intent_sha256:
        raise RuntimeError("0061 acl apply blocked: " + ",".join(r.blockers))
    return r.intent_sha256

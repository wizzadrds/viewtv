from __future__ import annotations

from dataclasses import dataclass


@dataclass(frozen=True)
class ApplyAuthorization0057:
    readiness_attested: bool
    operator_authorized: bool
    change_window_open: bool
    rollback_verified: bool


@dataclass(frozen=True)
class ApplyAuthorizationResult0057:
    allowed: bool
    blockers: tuple[str, ...]


def evaluate_authorization(x: ApplyAuthorization0057) -> ApplyAuthorizationResult0057:
    blockers = []
    if not x.readiness_attested:
        blockers.append("readiness_missing")
    if not x.operator_authorized:
        blockers.append("operator_authorization_missing")
    if not x.change_window_open:
        blockers.append("change_window_closed")
    if not x.rollback_verified:
        blockers.append("rollback_not_verified")
    return ApplyAuthorizationResult0057(allowed=not blockers, blockers=tuple(blockers))


def require_authorization(x: ApplyAuthorization0057) -> None:
    result = evaluate_authorization(x)
    if not result.allowed:
        raise RuntimeError("0057 apply authorization blocked: " + ",".join(result.blockers))

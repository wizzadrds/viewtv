from __future__ import annotations

from dataclasses import dataclass
from hashlib import sha256
import json


@dataclass(frozen=True)
class AclAuthorizationReadiness0061:
    explicit_phrase_gate_valid: bool
    generic_continue_blocked: bool
    readiness_0060_required: bool
    live_precheck_required: bool
    change_window_required: bool
    rollback_required: bool
    apply_still_disabled: bool


@dataclass(frozen=True)
class AclAuthorizationReadinessResult0061:
    ready: bool
    blockers: tuple[str, ...]
    attestation: str | None


def evaluate_authorization_readiness(x: AclAuthorizationReadiness0061) -> AclAuthorizationReadinessResult0061:
    checks = (
        ("explicit_phrase_gate_valid", x.explicit_phrase_gate_valid),
        ("generic_continue_blocked", x.generic_continue_blocked),
        ("readiness_0060_required", x.readiness_0060_required),
        ("live_precheck_required", x.live_precheck_required),
        ("change_window_required", x.change_window_required),
        ("rollback_required", x.rollback_required),
        ("apply_still_disabled", x.apply_still_disabled),
    )
    blockers = tuple(name for name, ok in checks if not ok)
    if blockers:
        return AclAuthorizationReadinessResult0061(False, blockers, None)
    payload=json.dumps(dict(checks),sort_keys=True,separators=(",",":")).encode()
    return AclAuthorizationReadinessResult0061(True,(),sha256(payload).hexdigest())


def require_authorization_readiness(x: AclAuthorizationReadiness0061) -> str:
    r=evaluate_authorization_readiness(x)
    if not r.ready or not r.attestation:
        raise RuntimeError("0061 authorization readiness blocked: "+",".join(r.blockers))
    return r.attestation

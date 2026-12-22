from __future__ import annotations

from dataclasses import dataclass
from hashlib import sha256
import json


@dataclass(frozen=True)
class AclReadiness0060:
    live_precheck_clean: bool
    transaction_gate_valid: bool
    dryrun_validated: bool
    rollback_verified: bool
    postchecks_defined: bool
    apply_still_disabled: bool


@dataclass(frozen=True)
class AclReadinessResult0060:
    ready: bool
    blockers: tuple[str, ...]
    attestation: str | None


def evaluate_readiness(x: AclReadiness0060) -> AclReadinessResult0060:
    checks = (
        ("live_precheck_clean", x.live_precheck_clean),
        ("transaction_gate_valid", x.transaction_gate_valid),
        ("dryrun_validated", x.dryrun_validated),
        ("rollback_verified", x.rollback_verified),
        ("postchecks_defined", x.postchecks_defined),
        ("apply_still_disabled", x.apply_still_disabled),
    )
    blockers = tuple(name for name, ok in checks if not ok)
    if blockers:
        return AclReadinessResult0060(False, blockers, None)
    payload = json.dumps(dict(checks), sort_keys=True, separators=(",", ":")).encode()
    return AclReadinessResult0060(True, (), sha256(payload).hexdigest())


def require_readiness(x: AclReadiness0060) -> str:
    r = evaluate_readiness(x)
    if not r.ready or not r.attestation:
        raise RuntimeError("0060 acl readiness blocked: " + ",".join(r.blockers))
    return r.attestation

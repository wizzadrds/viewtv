from __future__ import annotations

from dataclasses import dataclass
from hashlib import sha256
import json


@dataclass(frozen=True)
class AclReadiness0059:
    host_identity_valid: bool
    acl_baseline_valid: bool
    target_diff_minimal: bool
    backup_verified: bool
    dryrun_validated: bool
    recursive_acl_forbidden: bool


@dataclass(frozen=True)
class AclReadinessResult0059:
    ready: bool
    blockers: tuple[str, ...]
    attestation: str | None


def evaluate_readiness(x: AclReadiness0059) -> AclReadinessResult0059:
    blockers = []
    checks = (
        ("host_identity_valid", x.host_identity_valid),
        ("acl_baseline_valid", x.acl_baseline_valid),
        ("target_diff_minimal", x.target_diff_minimal),
        ("backup_verified", x.backup_verified),
        ("dryrun_validated", x.dryrun_validated),
        ("recursive_acl_forbidden", x.recursive_acl_forbidden),
    )
    for name, ok in checks:
        if not ok:
            blockers.append(name)
    if blockers:
        return AclReadinessResult0059(False, tuple(blockers), None)
    payload=json.dumps({k:v for k,v in checks},sort_keys=True,separators=(",",":")).encode()
    return AclReadinessResult0059(True, (), sha256(payload).hexdigest())


def require_readiness(x: AclReadiness0059) -> str:
    r=evaluate_readiness(x)
    if not r.ready or not r.attestation:
        raise RuntimeError("0059 acl readiness blocked: "+",".join(r.blockers))
    return r.attestation

from __future__ import annotations

from dataclasses import dataclass
from hashlib import sha256
import json


@dataclass(frozen=True)
class RotationReadiness0058:
    inventory_exact: bool
    source_map_valid: bool
    sequence_valid: bool
    rollback_matrix_valid: bool
    explicit_authorization_gate_present: bool
    no_secret_values_in_artifacts: bool


@dataclass(frozen=True)
class RotationReadinessResult0058:
    ready: bool
    blockers: tuple[str, ...]
    attestation: str | None


def evaluate_readiness(x: RotationReadiness0058) -> RotationReadinessResult0058:
    blockers = []
    checks = (
        ("inventory_exact", x.inventory_exact),
        ("source_map_valid", x.source_map_valid),
        ("sequence_valid", x.sequence_valid),
        ("rollback_matrix_valid", x.rollback_matrix_valid),
        ("explicit_authorization_gate_present", x.explicit_authorization_gate_present),
        ("no_secret_values_in_artifacts", x.no_secret_values_in_artifacts),
    )
    for name, ok in checks:
        if not ok:
            blockers.append(name)
    if blockers:
        return RotationReadinessResult0058(False, tuple(blockers), None)
    payload=json.dumps({k:v for k,v in checks},sort_keys=True,separators=(",",":")).encode()
    return RotationReadinessResult0058(True, (), sha256(payload).hexdigest())


def require_readiness(x: RotationReadiness0058) -> str:
    r=evaluate_readiness(x)
    if not r.ready or not r.attestation:
        raise RuntimeError("0058 readiness blocked: "+",".join(r.blockers))
    return r.attestation

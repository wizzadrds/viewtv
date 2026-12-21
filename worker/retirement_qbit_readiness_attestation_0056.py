from __future__ import annotations

from dataclasses import dataclass
from hashlib import sha256
import json


@dataclass(frozen=True)
class Readiness0056:
    preflight_ready: bool
    live_drift_clean: bool
    backup_integrity_ok: bool
    exact_commands_ok: bool
    rollback_ready: bool
    transaction_gate_ready: bool


@dataclass(frozen=True)
class ReadinessResult0056:
    ready: bool
    blockers: tuple[str, ...]
    attestation: str | None


def evaluate_readiness(x: Readiness0056) -> ReadinessResult0056:
    blockers = []
    mapping = (
        ("preflight_ready", x.preflight_ready),
        ("live_drift_clean", x.live_drift_clean),
        ("backup_integrity_ok", x.backup_integrity_ok),
        ("exact_commands_ok", x.exact_commands_ok),
        ("rollback_ready", x.rollback_ready),
        ("transaction_gate_ready", x.transaction_gate_ready),
    )
    for name, ok in mapping:
        if not ok:
            blockers.append(name)
    if blockers:
        return ReadinessResult0056(False, tuple(blockers), None)

    payload = json.dumps(
        {name: ok for name, ok in mapping},
        sort_keys=True,
        separators=(",", ":"),
    ).encode()
    return ReadinessResult0056(True, (), sha256(payload).hexdigest())


def require_readiness(x: Readiness0056) -> str:
    result = evaluate_readiness(x)
    if not result.ready or not result.attestation:
        raise RuntimeError("0056 readiness blocked: " + ",".join(result.blockers))
    return result.attestation

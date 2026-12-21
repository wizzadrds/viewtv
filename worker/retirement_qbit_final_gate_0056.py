from __future__ import annotations

from dataclasses import dataclass
from hashlib import sha256
import json


@dataclass(frozen=True)
class FinalGate0056:
    preflight_ready: bool
    exact_command_set: bool
    rollback_ready: bool
    backup_present: bool
    no_drift: bool


def evaluate(g: FinalGate0056) -> tuple[bool, tuple[str, ...]]:
    blockers = []
    if not g.preflight_ready:
        blockers.append("preflight_not_ready")
    if not g.exact_command_set:
        blockers.append("command_set_not_exact")
    if not g.rollback_ready:
        blockers.append("rollback_not_ready")
    if not g.backup_present:
        blockers.append("backup_missing")
    if not g.no_drift:
        blockers.append("state_drift_detected")
    return (not blockers, tuple(blockers))


def approval_token(g: FinalGate0056) -> str:
    ready, blockers = evaluate(g)
    if not ready:
        raise RuntimeError("0056 final gate blocked: " + ",".join(blockers))
    payload = json.dumps(
        {
            "preflight_ready": g.preflight_ready,
            "exact_command_set": g.exact_command_set,
            "rollback_ready": g.rollback_ready,
            "backup_present": g.backup_present,
            "no_drift": g.no_drift,
        },
        sort_keys=True,
        separators=(",", ":"),
    ).encode()
    return sha256(payload).hexdigest()

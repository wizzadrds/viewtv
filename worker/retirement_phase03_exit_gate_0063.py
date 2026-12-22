from __future__ import annotations

from dataclasses import dataclass


@dataclass(frozen=True)
class Phase03ExitGate0063:
    qbit_firewall_applied: bool
    qbit_firewall_postchecks_ok: bool
    credentials_rotated: bool
    credential_postchecks_ok: bool
    rollback_paths_verified: bool
    backend_regression_suite_ok: bool


@dataclass(frozen=True)
class Phase03ExitResult0063:
    complete: bool
    blockers: tuple[str, ...]


def evaluate_phase03_exit(x: Phase03ExitGate0063) -> Phase03ExitResult0063:
    blockers = []
    if not x.qbit_firewall_applied:
        blockers.append("qbit_firewall_apply_pending")
    if not x.qbit_firewall_postchecks_ok:
        blockers.append("qbit_firewall_postchecks_pending")
    if not x.credentials_rotated:
        blockers.append("credential_rotation_pending")
    if not x.credential_postchecks_ok:
        blockers.append("credential_postchecks_pending")
    if not x.rollback_paths_verified:
        blockers.append("rollback_verification_pending")
    if not x.backend_regression_suite_ok:
        blockers.append("backend_regression_suite_pending")
    return Phase03ExitResult0063(not blockers, tuple(blockers))


def require_phase03_exit(x: Phase03ExitGate0063) -> None:
    r = evaluate_phase03_exit(x)
    if not r.complete:
        raise RuntimeError("0063 phase03 exit blocked: " + ",".join(r.blockers))

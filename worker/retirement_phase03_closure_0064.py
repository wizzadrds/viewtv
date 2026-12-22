from __future__ import annotations

from dataclasses import dataclass


@dataclass(frozen=True)
class Phase03Closure0064:
    firewall_authorized: bool
    firewall_applied: bool
    firewall_postchecks_ok: bool
    credentials_authorized: bool
    credentials_rotated: bool
    credential_postchecks_ok: bool
    rollback_verified: bool
    backend_suite_ok: bool


@dataclass(frozen=True)
class Phase03ClosureResult0064:
    ready_to_close: bool
    blockers: tuple[str, ...]


def evaluate_phase03_closure(x: Phase03Closure0064) -> Phase03ClosureResult0064:
    blockers = []
    if not x.firewall_authorized:
        blockers.append("firewall_authorization_pending")
    if not x.firewall_applied:
        blockers.append("firewall_apply_pending")
    if not x.firewall_postchecks_ok:
        blockers.append("firewall_postchecks_pending")
    if not x.credentials_authorized:
        blockers.append("credential_authorization_pending")
    if not x.credentials_rotated:
        blockers.append("credential_rotation_pending")
    if not x.credential_postchecks_ok:
        blockers.append("credential_postchecks_pending")
    if not x.rollback_verified:
        blockers.append("rollback_verification_pending")
    if not x.backend_suite_ok:
        blockers.append("backend_suite_pending")
    return Phase03ClosureResult0064(not blockers, tuple(blockers))


def require_phase03_closure(x: Phase03Closure0064) -> None:
    result = evaluate_phase03_closure(x)
    if not result.ready_to_close:
        raise RuntimeError("0064 phase03 closure blocked: " + ",".join(result.blockers))

from __future__ import annotations

from dataclasses import dataclass


@dataclass(frozen=True)
class Phase03Evidence0065:
    firewall_gate_ready: bool
    firewall_apply_completed: bool
    firewall_postchecks_ok: bool
    credential_gate_ready: bool
    credential_rotation_completed: bool
    credential_postchecks_ok: bool
    exit_gate_consistent: bool
    closure_status_consistent: bool


@dataclass(frozen=True)
class Phase03EvidenceResult0065:
    consistent: bool
    closable: bool
    blockers: tuple[str, ...]


def evaluate_phase03_evidence(x: Phase03Evidence0065) -> Phase03EvidenceResult0065:
    blockers = []
    if not x.firewall_gate_ready:
        blockers.append("firewall_gate_not_ready")
    if not x.credential_gate_ready:
        blockers.append("credential_gate_not_ready")
    if not x.exit_gate_consistent:
        blockers.append("exit_gate_inconsistent")
    if not x.closure_status_consistent:
        blockers.append("closure_status_inconsistent")

    consistent = not blockers
    mutation_blockers = []
    if not x.firewall_apply_completed:
        mutation_blockers.append("firewall_apply_pending")
    if not x.firewall_postchecks_ok:
        mutation_blockers.append("firewall_postchecks_pending")
    if not x.credential_rotation_completed:
        mutation_blockers.append("credential_rotation_pending")
    if not x.credential_postchecks_ok:
        mutation_blockers.append("credential_postchecks_pending")

    return Phase03EvidenceResult0065(
        consistent=consistent,
        closable=consistent and not mutation_blockers,
        blockers=tuple(blockers + mutation_blockers),
    )


def require_phase03_closable(x: Phase03Evidence0065) -> None:
    r=evaluate_phase03_evidence(x)
    if not r.closable:
        raise RuntimeError("0065 phase03 not closable: " + ",".join(r.blockers))

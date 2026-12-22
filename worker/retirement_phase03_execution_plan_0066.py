from __future__ import annotations

from dataclasses import dataclass


@dataclass(frozen=True)
class Phase03ExecutionPlan0066:
    firewall_authorized: bool
    firewall_precheck_ok: bool
    firewall_applied: bool
    firewall_postcheck_ok: bool
    credentials_authorized: bool
    credentials_precheck_ok: bool
    credentials_rotated: bool
    credentials_postcheck_ok: bool
    backend_suite_ok: bool


@dataclass(frozen=True)
class Phase03ExecutionPlanResult0066:
    next_step: str
    closable: bool


def next_phase03_step(x: Phase03ExecutionPlan0066) -> Phase03ExecutionPlanResult0066:
    if not x.firewall_authorized:
        return Phase03ExecutionPlanResult0066("authorize_firewall", False)
    if not x.firewall_precheck_ok:
        return Phase03ExecutionPlanResult0066("run_firewall_precheck", False)
    if not x.firewall_applied:
        return Phase03ExecutionPlanResult0066("apply_firewall", False)
    if not x.firewall_postcheck_ok:
        return Phase03ExecutionPlanResult0066("validate_firewall", False)
    if not x.credentials_authorized:
        return Phase03ExecutionPlanResult0066("authorize_credentials", False)
    if not x.credentials_precheck_ok:
        return Phase03ExecutionPlanResult0066("run_credential_precheck", False)
    if not x.credentials_rotated:
        return Phase03ExecutionPlanResult0066("rotate_credentials", False)
    if not x.credentials_postcheck_ok:
        return Phase03ExecutionPlanResult0066("validate_credentials", False)
    if not x.backend_suite_ok:
        return Phase03ExecutionPlanResult0066("run_backend_regression", False)
    return Phase03ExecutionPlanResult0066("close_phase03", True)

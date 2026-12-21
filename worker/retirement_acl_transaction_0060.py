from __future__ import annotations

from dataclasses import dataclass


@dataclass(frozen=True)
class AclTransaction0060:
    precheck_clean: bool
    operator_authorized: bool
    change_window_open: bool
    post_file_id_same: bool
    post_admin_full: bool
    post_system_full: bool
    post_users_rx: bool
    post_authenticated_modify_absent: bool
    rollback_verified: bool


@dataclass(frozen=True)
class AclTransactionDecision0060:
    apply_allowed: bool
    commit_allowed: bool
    rollback_required: bool
    blockers: tuple[str, ...]


def evaluate_transaction(x: AclTransaction0060) -> AclTransactionDecision0060:
    blockers = []
    if not x.precheck_clean:
        blockers.append("precheck_not_clean")
    if not x.operator_authorized:
        blockers.append("operator_authorization_missing")
    if not x.change_window_open:
        blockers.append("change_window_closed")
    if not x.rollback_verified:
        blockers.append("rollback_not_verified")

    apply_allowed = not blockers
    if not apply_allowed:
        return AclTransactionDecision0060(False, False, False, tuple(blockers))

    post_ok = (
        x.post_file_id_same
        and x.post_admin_full
        and x.post_system_full
        and x.post_users_rx
        and x.post_authenticated_modify_absent
    )
    if post_ok:
        return AclTransactionDecision0060(True, True, False, ())

    post_blockers = []
    if not x.post_file_id_same:
        post_blockers.append("post_file_id_drift")
    if not x.post_admin_full:
        post_blockers.append("post_admin_full_missing")
    if not x.post_system_full:
        post_blockers.append("post_system_full_missing")
    if not x.post_users_rx:
        post_blockers.append("post_users_rx_missing")
    if not x.post_authenticated_modify_absent:
        post_blockers.append("post_broad_modify_still_present")
    return AclTransactionDecision0060(True, False, True, tuple(post_blockers))

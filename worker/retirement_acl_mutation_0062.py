from __future__ import annotations

from dataclasses import dataclass


@dataclass(frozen=True)
class AclMutation0062:
    exact_file_id_match: bool
    exact_path_match: bool
    authorization_0061_valid: bool
    change_window_open: bool
    backup_verified: bool
    target_only: bool
    recursive: bool


@dataclass(frozen=True)
class AclMutationDecision0062:
    executable: bool
    blockers: tuple[str, ...]


def evaluate_acl_mutation(x: AclMutation0062) -> AclMutationDecision0062:
    blockers = []
    if not x.exact_file_id_match:
        blockers.append("file_id_mismatch")
    if not x.exact_path_match:
        blockers.append("path_mismatch")
    if not x.authorization_0061_valid:
        blockers.append("authorization_0061_invalid")
    if not x.change_window_open:
        blockers.append("change_window_closed")
    if not x.backup_verified:
        blockers.append("backup_not_verified")
    if not x.target_only:
        blockers.append("target_scope_invalid")
    if x.recursive:
        blockers.append("recursive_acl_forbidden")
    return AclMutationDecision0062(not blockers, tuple(blockers))


def require_acl_mutation(x: AclMutation0062) -> None:
    r = evaluate_acl_mutation(x)
    if not r.executable:
        raise RuntimeError("0062 acl mutation blocked: " + ",".join(r.blockers))

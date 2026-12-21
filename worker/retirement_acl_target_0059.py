from __future__ import annotations

from dataclasses import dataclass


@dataclass(frozen=True)
class AclTarget0059:
    preserve_admin_full_control: bool
    preserve_system_full_control: bool
    preserve_users_read_execute: bool
    remove_authenticated_users_modify: bool
    disable_inheritance_on_target_only: bool
    recursive: bool


@dataclass(frozen=True)
class AclTargetResult0059:
    safe: bool
    blockers: tuple[str, ...]


def evaluate_acl_target(x: AclTarget0059) -> AclTargetResult0059:
    blockers = []
    if not x.preserve_admin_full_control:
        blockers.append("admin_control_not_preserved")
    if not x.preserve_system_full_control:
        blockers.append("system_control_not_preserved")
    if not x.preserve_users_read_execute:
        blockers.append("users_read_execute_not_preserved")
    if not x.remove_authenticated_users_modify:
        blockers.append("broad_modify_not_removed")
    if not x.disable_inheritance_on_target_only:
        blockers.append("inheritance_scope_invalid")
    if x.recursive:
        blockers.append("recursive_acl_forbidden")
    return AclTargetResult0059(not blockers, tuple(blockers))


def require_safe_target(x: AclTarget0059) -> None:
    result = evaluate_acl_target(x)
    if not result.safe:
        raise RuntimeError("0059 acl target blocked: " + ",".join(result.blockers))

from __future__ import annotations

from dataclasses import dataclass


@dataclass(frozen=True)
class AclBaseline0059:
    admin_full_control: bool
    system_full_control: bool
    users_read_execute: bool
    authenticated_users_modify: bool
    inherited_entries_present: bool
    recursive_change_requested: bool


@dataclass(frozen=True)
class AclBaselineResult0059:
    ready: bool
    blockers: tuple[str, ...]


def evaluate_acl_baseline(x: AclBaseline0059) -> AclBaselineResult0059:
    blockers = []
    if not x.admin_full_control:
        blockers.append("admin_full_control_missing")
    if not x.system_full_control:
        blockers.append("system_full_control_missing")
    if not x.users_read_execute:
        blockers.append("users_read_execute_missing")
    if not x.authenticated_users_modify:
        blockers.append("authenticated_users_modify_missing")
    if not x.inherited_entries_present:
        blockers.append("inherited_entries_missing")
    if x.recursive_change_requested:
        blockers.append("recursive_acl_forbidden")
    return AclBaselineResult0059(not blockers, tuple(blockers))


def require_acl_baseline(x: AclBaseline0059) -> None:
    result = evaluate_acl_baseline(x)
    if not result.ready:
        raise RuntimeError("0059 acl baseline blocked: " + ",".join(result.blockers))

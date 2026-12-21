from __future__ import annotations

from dataclasses import dataclass


EXPECTED_FILE_ID = "0x000000000000000000680000000213f6"
EXPECTED_BACKUP_SHA256 = "BE5055CA45D7C06232BB8CA46ED495600C54A0C8B4DE2FE06BDF5FC62CD61D5E"


@dataclass(frozen=True)
class LiveAclPrecheck0060:
    file_id: str
    backup_sha256: str
    admin_full_control: bool
    system_full_control: bool
    users_read_execute: bool
    authenticated_users_modify: bool
    inherited_entries_present: bool


@dataclass(frozen=True)
class LiveAclPrecheckResult0060:
    clean: bool
    blockers: tuple[str, ...]


def evaluate_live_precheck(x: LiveAclPrecheck0060) -> LiveAclPrecheckResult0060:
    blockers = []
    if x.file_id != EXPECTED_FILE_ID:
        blockers.append("file_id_drift")
    if x.backup_sha256 != EXPECTED_BACKUP_SHA256:
        blockers.append("backup_hash_mismatch")
    if not x.admin_full_control:
        blockers.append("admin_baseline_drift")
    if not x.system_full_control:
        blockers.append("system_baseline_drift")
    if not x.users_read_execute:
        blockers.append("users_baseline_drift")
    if not x.authenticated_users_modify:
        blockers.append("authenticated_users_baseline_drift")
    if not x.inherited_entries_present:
        blockers.append("inheritance_baseline_drift")
    return LiveAclPrecheckResult0060(not blockers, tuple(blockers))


def require_live_precheck(x: LiveAclPrecheck0060) -> None:
    result = evaluate_live_precheck(x)
    if not result.clean:
        raise RuntimeError("0060 live acl precheck blocked: " + ",".join(result.blockers))

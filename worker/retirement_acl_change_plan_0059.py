from __future__ import annotations

from dataclasses import dataclass


EXPECTED_PATH = r"C:\VIEWTV\media\descargas_temporales"
EXPECTED_FILE_ID = "0x000000000000000000680000000213f6"
EXPECTED_BACKUP_SHA256 = "BE5055CA45D7C06232BB8CA46ED495600C54A0C8B4DE2FE06BDF5FC62CD61D5E"


@dataclass(frozen=True)
class AclChangePlan0059:
    path: str
    file_id: str
    backup_sha256: str
    recursive: bool


@dataclass(frozen=True)
class AclChangePlanResult0059:
    ready: bool
    blockers: tuple[str, ...]


def evaluate_acl_change_plan(x: AclChangePlan0059) -> AclChangePlanResult0059:
    blockers = []
    if x.path != EXPECTED_PATH:
        blockers.append("path_drift")
    if x.file_id != EXPECTED_FILE_ID:
        blockers.append("file_id_drift")
    if x.backup_sha256 != EXPECTED_BACKUP_SHA256:
        blockers.append("backup_hash_mismatch")
    if x.recursive:
        blockers.append("recursive_acl_forbidden")
    return AclChangePlanResult0059(not blockers, tuple(blockers))


def require_acl_change_plan(x: AclChangePlan0059) -> None:
    result = evaluate_acl_change_plan(x)
    if not result.ready:
        raise RuntimeError("0059 acl change plan blocked: " + ",".join(result.blockers))

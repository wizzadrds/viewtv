from __future__ import annotations

from dataclasses import dataclass


@dataclass(frozen=True)
class FileIdentity0059:
    logical_root: str
    host_path_resolved: bool
    volume_serial_present: bool
    file_id_present: bool
    recursive_acl_requested: bool


@dataclass(frozen=True)
class FileIdentityDecision0059:
    ready: bool
    blockers: tuple[str, ...]


def evaluate_identity(x: FileIdentity0059) -> FileIdentityDecision0059:
    blockers = []
    if x.logical_root != "/media/descargas_temporales":
        blockers.append("unexpected_logical_root")
    if not x.host_path_resolved:
        blockers.append("host_path_unresolved")
    if not x.volume_serial_present:
        blockers.append("volume_serial_missing")
    if not x.file_id_present:
        blockers.append("file_id_missing")
    if x.recursive_acl_requested:
        blockers.append("recursive_acl_forbidden")
    return FileIdentityDecision0059(not blockers, tuple(blockers))


def require_exact_identity(x: FileIdentity0059) -> None:
    result = evaluate_identity(x)
    if not result.ready:
        raise RuntimeError("0059 file identity blocked: " + ",".join(result.blockers))

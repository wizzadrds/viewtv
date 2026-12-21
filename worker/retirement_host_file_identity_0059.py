from __future__ import annotations

from dataclasses import dataclass


@dataclass(frozen=True)
class HostIdentity0059:
    host_path: str
    volume_serial: str
    file_id: str
    is_directory: bool
    recursive_acl: bool


@dataclass(frozen=True)
class HostIdentityResult0059:
    ready: bool
    blockers: tuple[str, ...]


EXPECTED_PATH = r"C:\VIEWTV\media\descargas_temporales"


def evaluate_host_identity(x: HostIdentity0059) -> HostIdentityResult0059:
    blockers = []
    if x.host_path != EXPECTED_PATH:
        blockers.append("unexpected_host_path")
    if len(x.volume_serial) != 9 or "-" not in x.volume_serial:
        blockers.append("invalid_volume_serial")
    if not x.file_id.startswith("0x") or len(x.file_id) < 10:
        blockers.append("invalid_file_id")
    if not x.is_directory:
        blockers.append("target_not_directory")
    if x.recursive_acl:
        blockers.append("recursive_acl_forbidden")
    return HostIdentityResult0059(not blockers, tuple(blockers))


def require_host_identity(x: HostIdentity0059) -> None:
    result = evaluate_host_identity(x)
    if not result.ready:
        raise RuntimeError("0059 host identity blocked: " + ",".join(result.blockers))

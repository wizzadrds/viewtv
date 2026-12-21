from __future__ import annotations

from dataclasses import dataclass


@dataclass(frozen=True)
class BackupIntegrity0056:
    firewall_backup_present: bool
    firewall_backup_hash_matches: bool
    inventory_present: bool
    inventory_hash_matches: bool


@dataclass(frozen=True)
class BackupIntegrityResult0056:
    valid: bool
    blockers: tuple[str, ...]


def evaluate_backup_integrity(x: BackupIntegrity0056) -> BackupIntegrityResult0056:
    blockers = []
    if not x.firewall_backup_present:
        blockers.append("firewall_backup_missing")
    elif not x.firewall_backup_hash_matches:
        blockers.append("firewall_backup_hash_mismatch")

    if not x.inventory_present:
        blockers.append("inventory_missing")
    elif not x.inventory_hash_matches:
        blockers.append("inventory_hash_mismatch")

    return BackupIntegrityResult0056(valid=not blockers, blockers=tuple(blockers))


def require_backup_integrity(x: BackupIntegrity0056) -> None:
    result = evaluate_backup_integrity(x)
    if not result.valid:
        raise RuntimeError("0056 backup integrity blocked: " + ",".join(result.blockers))

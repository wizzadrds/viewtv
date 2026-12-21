import pytest
from worker.retirement_qbit_backup_integrity_0056 import (
    BackupIntegrity0056, evaluate_backup_integrity, require_backup_integrity
)


def good(**kw):
    d=dict(
        firewall_backup_present=True,
        firewall_backup_hash_matches=True,
        inventory_present=True,
        inventory_hash_matches=True,
    )
    d.update(kw)
    return BackupIntegrity0056(**d)


def test_matching_backup_is_valid():
    r=evaluate_backup_integrity(good())
    assert r.valid
    assert r.blockers==()


@pytest.mark.parametrize("field,blocker",[
    ("firewall_backup_present","firewall_backup_missing"),
    ("firewall_backup_hash_matches","firewall_backup_hash_mismatch"),
    ("inventory_present","inventory_missing"),
    ("inventory_hash_matches","inventory_hash_mismatch"),
])
def test_each_integrity_failure_blocks(field,blocker):
    r=evaluate_backup_integrity(good(**{field:False}))
    assert not r.valid
    assert blocker in r.blockers


def test_require_backup_integrity_fails_closed():
    with pytest.raises(RuntimeError,match="backup integrity blocked"):
        require_backup_integrity(good(inventory_hash_matches=False))

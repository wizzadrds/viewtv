import pytest
from worker.retirement_acl_live_precheck_0060 import (
    EXPECTED_FILE_ID,EXPECTED_BACKUP_SHA256,
    LiveAclPrecheck0060,evaluate_live_precheck,require_live_precheck
)


def good(**kw):
    d=dict(
        file_id=EXPECTED_FILE_ID,
        backup_sha256=EXPECTED_BACKUP_SHA256,
        admin_full_control=True,
        system_full_control=True,
        users_read_execute=True,
        authenticated_users_modify=True,
        inherited_entries_present=True,
    )
    d.update(kw)
    return LiveAclPrecheck0060(**d)


def test_current_shape_is_clean():
    r=evaluate_live_precheck(good())
    assert r.clean
    assert r.blockers==()


@pytest.mark.parametrize("field,value,blocker",[
    ("file_id","0xdeadbeef","file_id_drift"),
    ("backup_sha256","0"*64,"backup_hash_mismatch"),
    ("admin_full_control",False,"admin_baseline_drift"),
    ("system_full_control",False,"system_baseline_drift"),
    ("users_read_execute",False,"users_baseline_drift"),
    ("authenticated_users_modify",False,"authenticated_users_baseline_drift"),
    ("inherited_entries_present",False,"inheritance_baseline_drift"),
])
def test_each_drift_blocks(field,value,blocker):
    r=evaluate_live_precheck(good(**{field:value}))
    assert not r.clean
    assert blocker in r.blockers


def test_require_live_precheck_fails_closed():
    with pytest.raises(RuntimeError,match="0060 live acl precheck blocked"):
        require_live_precheck(good(file_id="changed"))

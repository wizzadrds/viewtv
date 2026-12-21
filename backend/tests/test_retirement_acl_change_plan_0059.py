import pytest
from worker.retirement_acl_change_plan_0059 import (
    EXPECTED_PATH,EXPECTED_FILE_ID,EXPECTED_BACKUP_SHA256,
    AclChangePlan0059,evaluate_acl_change_plan,require_acl_change_plan
)


def good(**kw):
    d=dict(path=EXPECTED_PATH,file_id=EXPECTED_FILE_ID,backup_sha256=EXPECTED_BACKUP_SHA256,recursive=False)
    d.update(kw)
    return AclChangePlan0059(**d)


def test_exact_plan_is_ready():
    r=evaluate_acl_change_plan(good())
    assert r.ready
    assert r.blockers==()


@pytest.mark.parametrize("field,value,blocker",[
    ("path",r"C:\VIEWTV\media","path_drift"),
    ("file_id","0xdeadbeef","file_id_drift"),
    ("backup_sha256","0"*64,"backup_hash_mismatch"),
    ("recursive",True,"recursive_acl_forbidden"),
])
def test_each_drift_blocks(field,value,blocker):
    r=evaluate_acl_change_plan(good(**{field:value}))
    assert not r.ready
    assert blocker in r.blockers


def test_require_plan_fails_closed():
    with pytest.raises(RuntimeError,match="0059 acl change plan blocked"):
        require_acl_change_plan(good(recursive=True))

import pytest
from worker.retirement_host_file_identity_0059 import (
    EXPECTED_PATH, HostIdentity0059, evaluate_host_identity, require_host_identity
)


def good(**kw):
    d=dict(
        host_path=EXPECTED_PATH,
        volume_serial="EE4E-C000",
        file_id="0x000000000000000000680000000213f6",
        is_directory=True,
        recursive_acl=False,
    )
    d.update(kw)
    return HostIdentity0059(**d)


def test_real_shape_is_ready():
    r=evaluate_host_identity(good())
    assert r.ready
    assert r.blockers==()


@pytest.mark.parametrize("field,value,blocker",[
    ("host_path",r"C:\VIEWTV\media","unexpected_host_path"),
    ("volume_serial","BAD","invalid_volume_serial"),
    ("file_id","123","invalid_file_id"),
    ("is_directory",False,"target_not_directory"),
    ("recursive_acl",True,"recursive_acl_forbidden"),
])
def test_each_identity_drift_blocks(field,value,blocker):
    r=evaluate_host_identity(good(**{field:value}))
    assert not r.ready
    assert blocker in r.blockers


def test_require_host_identity_fails_closed():
    with pytest.raises(RuntimeError,match="0059 host identity blocked"):
        require_host_identity(good(recursive_acl=True))

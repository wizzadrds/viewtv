import pytest
from worker.retirement_file_identity_gate_0059 import FileIdentity0059,evaluate_identity,require_exact_identity


def good(**kw):
    d=dict(
        logical_root="/media/descargas_temporales",
        host_path_resolved=True,
        volume_serial_present=True,
        file_id_present=True,
        recursive_acl_requested=False,
    )
    d.update(kw)
    return FileIdentity0059(**d)


def test_exact_identity_can_be_ready():
    r=evaluate_identity(good())
    assert r.ready
    assert r.blockers==()


@pytest.mark.parametrize("field,value,blocker",[
    ("host_path_resolved",False,"host_path_unresolved"),
    ("volume_serial_present",False,"volume_serial_missing"),
    ("file_id_present",False,"file_id_missing"),
    ("recursive_acl_requested",True,"recursive_acl_forbidden"),
])
def test_each_missing_identity_requirement_blocks(field,value,blocker):
    r=evaluate_identity(good(**{field:value}))
    assert not r.ready
    assert blocker in r.blockers


def test_wrong_root_blocks():
    r=evaluate_identity(good(logical_root="/media"))
    assert "unexpected_logical_root" in r.blockers


def test_require_exact_identity_fails_closed():
    with pytest.raises(RuntimeError,match="0059 file identity blocked"):
        require_exact_identity(good(file_id_present=False))

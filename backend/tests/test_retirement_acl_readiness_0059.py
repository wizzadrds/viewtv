import pytest
from worker.retirement_acl_readiness_0059 import AclReadiness0059,evaluate_readiness,require_readiness


def good(**kw):
    d=dict(
        host_identity_valid=True,
        acl_baseline_valid=True,
        target_diff_minimal=True,
        backup_verified=True,
        dryrun_validated=True,
        recursive_acl_forbidden=True,
    )
    d.update(kw)
    return AclReadiness0059(**d)


def test_all_checks_issue_attestation():
    r=evaluate_readiness(good())
    assert r.ready
    assert r.blockers==()
    assert r.attestation is not None
    assert len(r.attestation)==64


@pytest.mark.parametrize("field",[
    "host_identity_valid","acl_baseline_valid","target_diff_minimal",
    "backup_verified","dryrun_validated","recursive_acl_forbidden",
])
def test_each_failure_blocks(field):
    r=evaluate_readiness(good(**{field:False}))
    assert not r.ready
    assert field in r.blockers
    assert r.attestation is None


def test_attestation_is_deterministic():
    assert require_readiness(good())==require_readiness(good())


def test_require_readiness_fails_closed():
    with pytest.raises(RuntimeError,match="0059 acl readiness blocked"):
        require_readiness(good(backup_verified=False))

import pytest
from worker.retirement_acl_readiness_0060 import AclReadiness0060,evaluate_readiness,require_readiness


def good(**kw):
    d=dict(
        live_precheck_clean=True,
        transaction_gate_valid=True,
        dryrun_validated=True,
        rollback_verified=True,
        postchecks_defined=True,
        apply_still_disabled=True,
    )
    d.update(kw)
    return AclReadiness0060(**d)


def test_all_checks_issue_attestation():
    r=evaluate_readiness(good())
    assert r.ready
    assert r.blockers==()
    assert r.attestation is not None
    assert len(r.attestation)==64


@pytest.mark.parametrize("field",[
    "live_precheck_clean","transaction_gate_valid","dryrun_validated",
    "rollback_verified","postchecks_defined","apply_still_disabled",
])
def test_each_failure_blocks(field):
    r=evaluate_readiness(good(**{field:False}))
    assert not r.ready
    assert field in r.blockers
    assert r.attestation is None


def test_attestation_is_deterministic():
    assert require_readiness(good())==require_readiness(good())


def test_require_readiness_fails_closed():
    with pytest.raises(RuntimeError,match="0060 acl readiness blocked"):
        require_readiness(good(live_precheck_clean=False))

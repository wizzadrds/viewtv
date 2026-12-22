import pytest
from worker.retirement_acl_authorization_readiness_0061 import (
    AclAuthorizationReadiness0061,evaluate_authorization_readiness,require_authorization_readiness
)


def good(**kw):
    d=dict(
        explicit_phrase_gate_valid=True,
        generic_continue_blocked=True,
        readiness_0060_required=True,
        live_precheck_required=True,
        change_window_required=True,
        rollback_required=True,
        apply_still_disabled=True,
    )
    d.update(kw)
    return AclAuthorizationReadiness0061(**d)


def test_all_checks_issue_attestation():
    r=evaluate_authorization_readiness(good())
    assert r.ready
    assert r.blockers==()
    assert r.attestation is not None
    assert len(r.attestation)==64


@pytest.mark.parametrize("field",[
    "explicit_phrase_gate_valid","generic_continue_blocked","readiness_0060_required",
    "live_precheck_required","change_window_required","rollback_required","apply_still_disabled",
])
def test_each_failure_blocks(field):
    r=evaluate_authorization_readiness(good(**{field:False}))
    assert not r.ready
    assert field in r.blockers
    assert r.attestation is None


def test_attestation_is_deterministic():
    assert require_authorization_readiness(good())==require_authorization_readiness(good())


def test_require_fails_closed():
    with pytest.raises(RuntimeError,match="0061 authorization readiness blocked"):
        require_authorization_readiness(good(generic_continue_blocked=False))

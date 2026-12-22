import pytest
from worker.retirement_acl_apply_authorization_0061 import (
    AUTHORIZATION_PHRASE,AclApplyAuthorization0061,
    evaluate_acl_apply_authorization,require_acl_apply_authorization
)


def good(**kw):
    d=dict(
        operator_phrase=AUTHORIZATION_PHRASE,
        readiness_0060_valid=True,
        live_precheck_clean=True,
        change_window_open=True,
        rollback_verified=True,
    )
    d.update(kw)
    return AclApplyAuthorization0061(**d)


def test_exact_authorization_allows_intent():
    r=evaluate_acl_apply_authorization(good())
    assert r.authorized
    assert r.blockers==()
    assert r.intent_sha256 is not None
    assert len(r.intent_sha256)==64


def test_generic_continue_does_not_authorize():
    r=evaluate_acl_apply_authorization(good(operator_phrase="continua"))
    assert not r.authorized
    assert "explicit_operator_authorization_missing" in r.blockers


@pytest.mark.parametrize("field,blocker",[
    ("readiness_0060_valid","readiness_0060_invalid"),
    ("live_precheck_clean","live_precheck_not_clean"),
    ("change_window_open","change_window_closed"),
    ("rollback_verified","rollback_not_verified"),
])
def test_each_required_gate_blocks(field,blocker):
    r=evaluate_acl_apply_authorization(good(**{field:False}))
    assert not r.authorized
    assert blocker in r.blockers


def test_require_fails_closed_without_exact_phrase():
    with pytest.raises(RuntimeError,match="0061 acl apply blocked"):
        require_acl_apply_authorization(good(operator_phrase="si"))


def test_intent_hash_is_deterministic():
    assert require_acl_apply_authorization(good())==require_acl_apply_authorization(good())

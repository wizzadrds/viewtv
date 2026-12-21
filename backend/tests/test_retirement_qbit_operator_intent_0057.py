import pytest
from worker.retirement_qbit_operator_intent_0057 import (
    OperatorIntent0057, REQUIRED_INTENT, evaluate_operator_intent, require_operator_intent
)


def good(**kw):
    d=dict(
        phrase=REQUIRED_INTENT,
        readiness_attestation="a"*64,
        rollback_verified=True,
        change_window_open=True,
    )
    d.update(kw)
    return OperatorIntent0057(**d)


def test_exact_phrase_authorizes():
    r=evaluate_operator_intent(good())
    assert r.authorized
    assert r.intent_hash is not None
    assert len(r.intent_hash)==64


@pytest.mark.parametrize("field,value,blocker",[
    ("phrase","continua","explicit_phrase_missing"),
    ("readiness_attestation","short","readiness_attestation_invalid"),
    ("rollback_verified",False,"rollback_not_verified"),
    ("change_window_open",False,"change_window_closed"),
])
def test_each_missing_condition_blocks(field,value,blocker):
    r=evaluate_operator_intent(good(**{field:value}))
    assert not r.authorized
    assert blocker in r.blockers
    assert r.intent_hash is None


def test_generic_continue_is_not_authorization():
    with pytest.raises(RuntimeError,match="operator intent blocked"):
        require_operator_intent(good(phrase="continua"))


def test_intent_hash_is_deterministic():
    assert require_operator_intent(good()) == require_operator_intent(good())

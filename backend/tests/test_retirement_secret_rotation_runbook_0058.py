import pytest
from worker.retirement_secret_rotation_runbook_0058 import (
    REQUIRED_INTENT_0058,
    ROTATION_ORDER_0058,
    RotationRunbook0058,
    evaluate_rotation_authorization,
    require_rotation_authorization,
)


def good(**kw):
    d=dict(
        inventory_names_only=True,
        source_map_ready=True,
        explicit_operator_intent=REQUIRED_INTENT_0058,
        rollback_ready=True,
        consumer_validation_ready=True,
    )
    d.update(kw)
    return RotationRunbook0058(**d)


def test_exact_intent_allows():
    r=evaluate_rotation_authorization(good())
    assert r.allowed
    assert r.blockers==()


def test_generic_continue_does_not_authorize_rotation():
    r=evaluate_rotation_authorization(good(explicit_operator_intent="continua"))
    assert not r.allowed
    assert "explicit_rotation_intent_missing" in r.blockers


@pytest.mark.parametrize("field,blocker",[
    ("inventory_names_only","unsafe_inventory"),
    ("source_map_ready","source_map_missing"),
    ("rollback_ready","rollback_not_ready"),
    ("consumer_validation_ready","consumer_validation_missing"),
])
def test_each_safety_condition_blocks(field,blocker):
    r=evaluate_rotation_authorization(good(**{field:False}))
    assert not r.allowed
    assert blocker in r.blockers


def test_rotation_order_keeps_jwt_last():
    assert ROTATION_ORDER_0058[-1] == "JWT_SECRET"


def test_require_rotation_authorization_fails_closed():
    with pytest.raises(RuntimeError,match="0058 rotation authorization blocked"):
        require_rotation_authorization(good(explicit_operator_intent="continua"))

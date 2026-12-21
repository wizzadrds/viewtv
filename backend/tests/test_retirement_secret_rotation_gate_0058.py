import pytest
from worker.retirement_secret_rotation_gate_0058 import (
    SENSITIVE_KEYS, RotationPlan0058, evaluate_rotation, require_rotation_closed
)


def base(**kw):
    d=dict(
        present_in_api=SENSITIVE_KEYS,
        present_in_worker=SENSITIVE_KEYS,
        consumers_restarted=True,
        old_values_revoked=True,
        validation_passed=True,
    )
    d.update(kw)
    return RotationPlan0058(**d)


def test_complete_rotation_can_close():
    r=evaluate_rotation(base())
    assert r.ready_to_close
    assert r.blockers==()


@pytest.mark.parametrize("field,value,blocker",[
    ("consumers_restarted",False,"consumers_not_restarted"),
    ("old_values_revoked",False,"old_values_not_revoked"),
    ("validation_passed",False,"post_rotation_validation_missing"),
])
def test_operational_requirements_fail_closed(field,value,blocker):
    r=evaluate_rotation(base(**{field:value}))
    assert not r.ready_to_close
    assert blocker in r.blockers


def test_api_inventory_mismatch_blocks():
    r=evaluate_rotation(base(present_in_api=SENSITIVE_KEYS[:-1]))
    assert "api_sensitive_key_inventory_mismatch" in r.blockers


def test_worker_inventory_mismatch_blocks():
    r=evaluate_rotation(base(present_in_worker=SENSITIVE_KEYS[:-1]))
    assert "worker_sensitive_key_inventory_mismatch" in r.blockers


def test_require_rotation_closed_raises_when_old_values_live():
    with pytest.raises(RuntimeError,match="0058 rotation blocked"):
        require_rotation_closed(base(old_values_revoked=False))

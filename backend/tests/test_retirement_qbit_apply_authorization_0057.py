import pytest
from worker.retirement_qbit_apply_authorization_0057 import ApplyAuthorization0057, evaluate_authorization, require_authorization


def good(**kw):
    d=dict(
        readiness_attested=True,
        operator_authorized=True,
        change_window_open=True,
        rollback_verified=True,
    )
    d.update(kw)
    return ApplyAuthorization0057(**d)


def test_all_conditions_allow():
    r=evaluate_authorization(good())
    assert r.allowed
    assert r.blockers==()


@pytest.mark.parametrize("field,blocker",[
    ("readiness_attested","readiness_missing"),
    ("operator_authorized","operator_authorization_missing"),
    ("change_window_open","change_window_closed"),
    ("rollback_verified","rollback_not_verified"),
])
def test_each_missing_condition_blocks(field,blocker):
    r=evaluate_authorization(good(**{field:False}))
    assert not r.allowed
    assert blocker in r.blockers


def test_require_authorization_fails_closed():
    with pytest.raises(RuntimeError,match="0057 apply authorization blocked"):
        require_authorization(good(operator_authorized=False))

import pytest
from worker.retirement_phase03_exit_gate_0063 import Phase03ExitGate0063,evaluate_phase03_exit,require_phase03_exit


def good(**kw):
    d=dict(
        qbit_firewall_applied=True,
        qbit_firewall_postchecks_ok=True,
        credentials_rotated=True,
        credential_postchecks_ok=True,
        rollback_paths_verified=True,
        backend_regression_suite_ok=True,
    )
    d.update(kw)
    return Phase03ExitGate0063(**d)


def test_all_conditions_close_phase03():
    r=evaluate_phase03_exit(good())
    assert r.complete
    assert r.blockers==()


@pytest.mark.parametrize("field,blocker",[
    ("qbit_firewall_applied","qbit_firewall_apply_pending"),
    ("qbit_firewall_postchecks_ok","qbit_firewall_postchecks_pending"),
    ("credentials_rotated","credential_rotation_pending"),
    ("credential_postchecks_ok","credential_postchecks_pending"),
    ("rollback_paths_verified","rollback_verification_pending"),
    ("backend_regression_suite_ok","backend_regression_suite_pending"),
])
def test_each_missing_condition_blocks_exit(field,blocker):
    r=evaluate_phase03_exit(good(**{field:False}))
    assert not r.complete
    assert blocker in r.blockers


def test_current_real_state_is_blocked_by_two_real_mutations():
    r=evaluate_phase03_exit(Phase03ExitGate0063(
        qbit_firewall_applied=False,
        qbit_firewall_postchecks_ok=False,
        credentials_rotated=False,
        credential_postchecks_ok=False,
        rollback_paths_verified=True,
        backend_regression_suite_ok=True,
    ))
    assert not r.complete
    assert "qbit_firewall_apply_pending" in r.blockers
    assert "credential_rotation_pending" in r.blockers


def test_require_fails_closed():
    with pytest.raises(RuntimeError,match="0063 phase03 exit blocked"):
        require_phase03_exit(good(credentials_rotated=False))

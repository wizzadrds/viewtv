import pytest
from worker.retirement_phase03_evidence_0065 import Phase03Evidence0065,evaluate_phase03_evidence,require_phase03_closable


def state(**kw):
    d=dict(
        firewall_gate_ready=True,
        firewall_apply_completed=False,
        firewall_postchecks_ok=False,
        credential_gate_ready=True,
        credential_rotation_completed=False,
        credential_postchecks_ok=False,
        exit_gate_consistent=True,
        closure_status_consistent=True,
    )
    d.update(kw)
    return Phase03Evidence0065(**d)


def test_current_state_is_consistent_but_not_closable():
    r=evaluate_phase03_evidence(state())
    assert r.consistent
    assert not r.closable
    assert "firewall_apply_pending" in r.blockers
    assert "credential_rotation_pending" in r.blockers


def test_all_mutations_and_postchecks_make_it_closable():
    r=evaluate_phase03_evidence(state(
        firewall_apply_completed=True,
        firewall_postchecks_ok=True,
        credential_rotation_completed=True,
        credential_postchecks_ok=True,
    ))
    assert r.consistent
    assert r.closable
    assert r.blockers==()


@pytest.mark.parametrize("field,blocker",[
    ("firewall_gate_ready","firewall_gate_not_ready"),
    ("credential_gate_ready","credential_gate_not_ready"),
    ("exit_gate_consistent","exit_gate_inconsistent"),
    ("closure_status_consistent","closure_status_inconsistent"),
])
def test_evidence_inconsistency_blocks(field,blocker):
    r=evaluate_phase03_evidence(state(**{field:False}))
    assert not r.consistent
    assert blocker in r.blockers


def test_require_fails_closed():
    with pytest.raises(RuntimeError,match="0065 phase03 not closable"):
        require_phase03_closable(state())

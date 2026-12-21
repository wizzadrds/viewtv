import pytest
from worker.retirement_qbit_final_gate_0056 import FinalGate0056, approval_token, evaluate


def good():
    return FinalGate0056(True, True, True, True, True)


def test_good_gate_is_ready():
    ready, blockers = evaluate(good())
    assert ready
    assert blockers == ()


@pytest.mark.parametrize("field,blocker",[
    ("preflight_ready","preflight_not_ready"),
    ("exact_command_set","command_set_not_exact"),
    ("rollback_ready","rollback_not_ready"),
    ("backup_present","backup_missing"),
    ("no_drift","state_drift_detected"),
])
def test_each_guard_fails_closed(field, blocker):
    d=good().__dict__.copy()
    d[field]=False
    ready, blockers=evaluate(FinalGate0056(**d))
    assert not ready
    assert blocker in blockers


def test_token_is_deterministic():
    assert approval_token(good()) == approval_token(good())


def test_blocked_gate_cannot_issue_token():
    with pytest.raises(RuntimeError, match="final gate blocked"):
        approval_token(FinalGate0056(True,True,True,False,True))

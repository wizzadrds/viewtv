import pytest
from worker.retirement_qbit_readiness_attestation_0056 import Readiness0056, evaluate_readiness, require_readiness


def good(**kw):
    d=dict(
        preflight_ready=True,
        live_drift_clean=True,
        backup_integrity_ok=True,
        exact_commands_ok=True,
        rollback_ready=True,
        transaction_gate_ready=True,
    )
    d.update(kw)
    return Readiness0056(**d)


def test_all_gates_issue_attestation():
    r=evaluate_readiness(good())
    assert r.ready
    assert r.blockers==()
    assert r.attestation is not None
    assert len(r.attestation)==64


@pytest.mark.parametrize("field",[
    "preflight_ready",
    "live_drift_clean",
    "backup_integrity_ok",
    "exact_commands_ok",
    "rollback_ready",
    "transaction_gate_ready",
])
def test_each_gate_failure_blocks(field):
    r=evaluate_readiness(good(**{field:False}))
    assert not r.ready
    assert field in r.blockers
    assert r.attestation is None


def test_attestation_is_deterministic():
    assert require_readiness(good()) == require_readiness(good())


def test_require_readiness_fails_closed():
    with pytest.raises(RuntimeError,match="readiness blocked"):
        require_readiness(good(live_drift_clean=False))

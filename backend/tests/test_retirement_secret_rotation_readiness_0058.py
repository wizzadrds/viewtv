import pytest
from worker.retirement_secret_rotation_readiness_0058 import RotationReadiness0058,evaluate_readiness,require_readiness


def good(**kw):
    d=dict(
        inventory_exact=True,
        source_map_valid=True,
        sequence_valid=True,
        rollback_matrix_valid=True,
        explicit_authorization_gate_present=True,
        no_secret_values_in_artifacts=True,
    )
    d.update(kw)
    return RotationReadiness0058(**d)


def test_all_checks_issue_attestation():
    r=evaluate_readiness(good())
    assert r.ready
    assert r.blockers==()
    assert r.attestation is not None
    assert len(r.attestation)==64


@pytest.mark.parametrize("field",[
    "inventory_exact","source_map_valid","sequence_valid",
    "rollback_matrix_valid","explicit_authorization_gate_present",
    "no_secret_values_in_artifacts",
])
def test_each_failure_blocks(field):
    r=evaluate_readiness(good(**{field:False}))
    assert not r.ready
    assert field in r.blockers
    assert r.attestation is None


def test_attestation_is_deterministic():
    assert require_readiness(good())==require_readiness(good())


def test_require_readiness_fails_closed():
    with pytest.raises(RuntimeError,match="0058 readiness blocked"):
        require_readiness(good(no_secret_values_in_artifacts=False))

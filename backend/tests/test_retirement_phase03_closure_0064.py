import pytest
from worker.retirement_phase03_closure_0064 import Phase03Closure0064,evaluate_phase03_closure,require_phase03_closure


def good(**kw):
    d=dict(
        firewall_authorized=True,
        firewall_applied=True,
        firewall_postchecks_ok=True,
        credentials_authorized=True,
        credentials_rotated=True,
        credential_postchecks_ok=True,
        rollback_verified=True,
        backend_suite_ok=True,
    )
    d.update(kw)
    return Phase03Closure0064(**d)


def test_complete_state_closes_phase():
    r=evaluate_phase03_closure(good())
    assert r.ready_to_close
    assert r.blockers==()


@pytest.mark.parametrize("field,blocker",[
    ("firewall_authorized","firewall_authorization_pending"),
    ("firewall_applied","firewall_apply_pending"),
    ("firewall_postchecks_ok","firewall_postchecks_pending"),
    ("credentials_authorized","credential_authorization_pending"),
    ("credentials_rotated","credential_rotation_pending"),
    ("credential_postchecks_ok","credential_postchecks_pending"),
    ("rollback_verified","rollback_verification_pending"),
    ("backend_suite_ok","backend_suite_pending"),
])
def test_each_missing_condition_blocks(field,blocker):
    r=evaluate_phase03_closure(good(**{field:False}))
    assert not r.ready_to_close
    assert blocker in r.blockers


def test_current_state_reports_both_authorizations_pending():
    r=evaluate_phase03_closure(Phase03Closure0064(
        firewall_authorized=False,
        firewall_applied=False,
        firewall_postchecks_ok=False,
        credentials_authorized=False,
        credentials_rotated=False,
        credential_postchecks_ok=False,
        rollback_verified=True,
        backend_suite_ok=True,
    ))
    assert "firewall_authorization_pending" in r.blockers
    assert "credential_authorization_pending" in r.blockers


def test_require_fails_closed():
    with pytest.raises(RuntimeError,match="0064 phase03 closure blocked"):
        require_phase03_closure(good(firewall_applied=False))

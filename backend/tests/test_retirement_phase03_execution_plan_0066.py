from worker.retirement_phase03_execution_plan_0066 import Phase03ExecutionPlan0066,next_phase03_step


def s(**kw):
    d=dict(
        firewall_authorized=False,
        firewall_precheck_ok=False,
        firewall_applied=False,
        firewall_postcheck_ok=False,
        credentials_authorized=False,
        credentials_precheck_ok=False,
        credentials_rotated=False,
        credentials_postcheck_ok=False,
        backend_suite_ok=False,
    )
    d.update(kw)
    return Phase03ExecutionPlan0066(**d)


def test_current_next_step_is_firewall_authorization():
    r=next_phase03_step(s())
    assert r.next_step=="authorize_firewall"
    assert not r.closable


def test_sequence_is_strictly_ordered():
    assert next_phase03_step(s(firewall_authorized=True)).next_step=="run_firewall_precheck"
    assert next_phase03_step(s(firewall_authorized=True,firewall_precheck_ok=True)).next_step=="apply_firewall"
    assert next_phase03_step(s(firewall_authorized=True,firewall_precheck_ok=True,firewall_applied=True)).next_step=="validate_firewall"
    assert next_phase03_step(s(firewall_authorized=True,firewall_precheck_ok=True,firewall_applied=True,firewall_postcheck_ok=True)).next_step=="authorize_credentials"
    assert next_phase03_step(s(firewall_authorized=True,firewall_precheck_ok=True,firewall_applied=True,firewall_postcheck_ok=True,credentials_authorized=True)).next_step=="run_credential_precheck"
    assert next_phase03_step(s(firewall_authorized=True,firewall_precheck_ok=True,firewall_applied=True,firewall_postcheck_ok=True,credentials_authorized=True,credentials_precheck_ok=True)).next_step=="rotate_credentials"
    assert next_phase03_step(s(firewall_authorized=True,firewall_precheck_ok=True,firewall_applied=True,firewall_postcheck_ok=True,credentials_authorized=True,credentials_precheck_ok=True,credentials_rotated=True)).next_step=="validate_credentials"
    assert next_phase03_step(s(firewall_authorized=True,firewall_precheck_ok=True,firewall_applied=True,firewall_postcheck_ok=True,credentials_authorized=True,credentials_precheck_ok=True,credentials_rotated=True,credentials_postcheck_ok=True)).next_step=="run_backend_regression"


def test_all_green_closes_phase():
    r=next_phase03_step(s(
        firewall_authorized=True,
        firewall_precheck_ok=True,
        firewall_applied=True,
        firewall_postcheck_ok=True,
        credentials_authorized=True,
        credentials_precheck_ok=True,
        credentials_rotated=True,
        credentials_postcheck_ok=True,
        backend_suite_ok=True,
    ))
    assert r.next_step=="close_phase03"
    assert r.closable

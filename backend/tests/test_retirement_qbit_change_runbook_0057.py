from worker.retirement_qbit_change_runbook_0057 import build_runbook, validate_runbook


def test_runbook_validates():
    validate_runbook(build_runbook())


def test_authorization_and_window_are_prechecks():
    r=build_runbook()
    assert "verify_operator_authorization" in r.prechecks
    assert "verify_change_window_open" in r.prechecks


def test_viewtv_and_bittorrent_checked_before_disable():
    r=build_runbook()
    d=r.apply_steps.index("disable_only_four_known_broad_qbit_rules")
    assert r.apply_steps.index("verify_viewtv_8080_before_disable") < d
    assert r.apply_steps.index("verify_bittorrent_26338_before_disable") < d


def test_rollback_restores_full_firewall_backup():
    r=build_runbook()
    assert "restore_firewall_before_wfw" in r.rollback_steps


def test_postchecks_cover_public_and_broad_rules():
    r=build_runbook()
    assert "verify_no_public_qbit_allow" in r.postchecks
    assert "verify_no_broad_qbit_allow" in r.postchecks

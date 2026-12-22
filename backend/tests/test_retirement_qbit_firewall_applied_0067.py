import pytest
from worker.retirement_qbit_firewall_applied_0067 import QbitFirewallApplied0067,evaluate_qbit_firewall_applied,require_qbit_firewall_applied


def good(**kw):
    d=dict(
        target_rules_enabled=True,
        known_broad_rules_disabled=True,
        no_enabled_qbit_app_rules=True,
        qbit_webui_listening=True,
        bittorrent_tcp_listening=True,
        bittorrent_udp_listening=True,
        api_to_qbit_ok=True,
        worker_to_qbit_ok=True,
    )
    d.update(kw)
    return QbitFirewallApplied0067(**d)


def test_real_applied_state_is_valid():
    r=evaluate_qbit_firewall_applied(good())
    assert r.applied_and_validated
    assert r.blockers==()


@pytest.mark.parametrize("field",[
    "target_rules_enabled","known_broad_rules_disabled","no_enabled_qbit_app_rules",
    "qbit_webui_listening","bittorrent_tcp_listening","bittorrent_udp_listening",
    "api_to_qbit_ok","worker_to_qbit_ok",
])
def test_each_failed_postcheck_blocks(field):
    r=evaluate_qbit_firewall_applied(good(**{field:False}))
    assert not r.applied_and_validated
    assert field in r.blockers


def test_require_fails_closed():
    with pytest.raises(RuntimeError,match="0067 qbit firewall validation blocked"):
        require_qbit_firewall_applied(good(api_to_qbit_ok=False))

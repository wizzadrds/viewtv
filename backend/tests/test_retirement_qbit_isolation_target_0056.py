import pytest
from worker.retirement_qbit_isolation_target_0056 import (
    FirewallRule0056, IsolationTarget0056, recommended_target, validate_target
)


def test_recommended_target_is_valid():
    validate_target(recommended_target())


def test_public_profile_is_rejected():
    t=recommended_target()
    bad=IsolationTarget0056(t.webui_bind,t.webui_port,t.bittorrent_port,t.firewall_rules+(FirewallRule0056("TCP",8080,"Public","Any"),),t.viewtv_route)
    with pytest.raises(ValueError,match="firewall_rules"):
        validate_target(bad)


def test_webui_any_remote_is_rejected():
    t=recommended_target()
    rules=tuple(FirewallRule0056(r.protocol,r.local_port,r.profile,"Any") if r.local_port==8080 else r for r in t.firewall_rules)
    with pytest.raises(ValueError,match="firewall_rules"):
        validate_target(IsolationTarget0056(t.webui_bind,t.webui_port,t.bittorrent_port,rules,t.viewtv_route))


def test_missing_udp_bt_rule_is_rejected():
    t=recommended_target()
    rules=tuple(r for r in t.firewall_rules if not (r.protocol=="UDP" and r.local_port==26338))
    with pytest.raises(ValueError,match="firewall_rules"):
        validate_target(IsolationTarget0056(t.webui_bind,t.webui_port,t.bittorrent_port,rules,t.viewtv_route))


def test_route_change_is_rejected():
    t=recommended_target()
    with pytest.raises(ValueError,match="viewtv_route"):
        validate_target(IsolationTarget0056(t.webui_bind,t.webui_port,t.bittorrent_port,t.firewall_rules,"http://127.0.0.1:8080"))

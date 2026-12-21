import pytest
from worker.retirement_qbit_firewall_commands_0056 import EXPECTED, FirewallCommand0056, render_powershell, render_rollback, validate


def test_exact_expected_set_validates():
    validate(EXPECTED)


def test_render_contains_loopback_only_for_webui():
    lines=render_powershell()
    assert any("LocalPort 8080" in x and "RemoteAddress 127.0.0.1" in x for x in lines)
    assert not any("LocalPort 8080" in x and "RemoteAddress Any" in x for x in lines)


def test_bittorrent_tcp_udp_are_preserved():
    lines=render_powershell()
    assert any("Protocol TCP" in x and "LocalPort 26338" in x for x in lines)
    assert any("Protocol UDP" in x and "LocalPort 26338" in x for x in lines)


def test_public_profile_is_rejected():
    bad=(FirewallCommand0056("x","TCP",8080,"Public","127.0.0.1"),)+EXPECTED[1:]
    with pytest.raises(ValueError):
        validate(bad)


def test_any_remote_on_webui_is_rejected():
    bad=(FirewallCommand0056(EXPECTED[0].name,"TCP",8080,"Private","Any"),)+EXPECTED[1:]
    with pytest.raises(ValueError):
        validate(bad)


def test_rollback_removes_in_reverse_order():
    rb=render_rollback()
    assert "UDP 26338" in rb[0]
    assert "Loopback 8080" in rb[-1]

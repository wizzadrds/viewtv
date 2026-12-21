import pytest
from worker.retirement_qbit_isolation_gate_0056 import (
    QbitIsolationInventory0056,
    evaluate,
    require_safe_plan,
)


def current(**kw):
    data=dict(
        webui_port=8080,
        bittorrent_port=26338,
        webui_listens_all=True,
        viewtv_consumers=("http://host.docker.internal:8080","http://host.docker.internal:8080"),
        broad_inbound_rules=4,
    )
    data.update(kw)
    return QbitIsolationInventory0056(**data)


def test_current_inventory_is_blocked():
    d=evaluate(current())
    assert not d.ready
    assert "webui_not_restricted" in d.blockers
    assert "broad_qbit_firewall_rules" in d.blockers


def test_safe_target_requires_viewtv_route_and_preserves_bt_port():
    d=evaluate(current(webui_listens_all=False,broad_inbound_rules=0))
    assert d.ready


def test_changing_bittorrent_port_is_never_accepted():
    d=evaluate(current(webui_listens_all=False,broad_inbound_rules=0,bittorrent_port=40000))
    assert not d.ready
    assert "unexpected_bittorrent_port" in d.blockers


def test_unknown_viewtv_route_blocks():
    d=evaluate(current(webui_listens_all=False,broad_inbound_rules=0,viewtv_consumers=("http://127.0.0.1:8080",)))
    assert not d.ready
    assert "unexpected_viewtv_route" in d.blockers


def test_require_safe_plan_fails_closed():
    with pytest.raises(RuntimeError,match="0056 blocked"):
        require_safe_plan(current())

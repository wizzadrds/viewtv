import pytest
from worker.retirement_qbit_isolation_preflight_0056 import Preflight0056, evaluate_preflight, require_preflight


def current(**kw):
    d=dict(
        qbit_pid_present=True,
        webui_8080_global=True,
        bittorrent_26338_present=True,
        viewtv_routes=("http://host.docker.internal:8080","http://host.docker.internal:8080"),
        broad_rule_count=4,
        backup_present=True,
    )
    d.update(kw)
    return Preflight0056(**d)


def test_current_inventory_is_ready_for_controlled_apply():
    r=evaluate_preflight(current())
    assert r.ready_to_apply
    assert r.blockers==()


@pytest.mark.parametrize("field,value,blocker",[
    ("qbit_pid_present",False,"qbit_not_running"),
    ("webui_8080_global",False,"unexpected_webui_state"),
    ("bittorrent_26338_present",False,"bittorrent_26338_missing"),
    ("broad_rule_count",3,"unexpected_broad_rule_count"),
    ("backup_present",False,"firewall_backup_missing"),
])
def test_each_required_precondition_fails_closed(field,value,blocker):
    r=evaluate_preflight(current(**{field:value}))
    assert not r.ready_to_apply
    assert blocker in r.blockers


def test_route_drift_fails_closed():
    r=evaluate_preflight(current(viewtv_routes=("http://host.docker.internal:8080",)))
    assert not r.ready_to_apply
    assert "unexpected_viewtv_routes" in r.blockers


def test_require_preflight_raises_on_drift():
    with pytest.raises(RuntimeError,match="0056 preflight blocked"):
        require_preflight(current(backup_present=False))

import pytest
from worker.retirement_qbit_isolation_plan_0056 import Snapshot0056, build_plan, validate_plan


def current():
    return Snapshot0056(
        webui_port=8080,
        bittorrent_port=26338,
        viewtv_route="http://host.docker.internal:8080",
        broad_rules=4,
        webui_global=True,
    )


def test_current_snapshot_builds_reversible_plan():
    p=build_plan(current())
    validate_plan(p)
    assert len(p.steps)==11


def test_new_path_is_validated_before_old_rules_disabled():
    p=build_plan(current())
    actions=[s.action for s in p.steps]
    assert actions.index("validate_viewtv_reaches_8080") < actions.index("disable_only_broad_qbit_inbound_rules")


def test_bittorrent_validation_present_before_disable():
    p=build_plan(current())
    actions=[s.action for s in p.steps]
    assert actions.index("validate_bittorrent_26338_still_listens_tcp_udp") < actions.index("disable_only_broad_qbit_inbound_rules")


def test_bad_port_blocks_plan():
    with pytest.raises(ValueError,match="bittorrent"):
        build_plan(Snapshot0056(8080,40000,"http://host.docker.internal:8080",4,True))


def test_non_current_listener_state_blocks_plan():
    with pytest.raises(ValueError,match="global WebUI"):
        build_plan(Snapshot0056(8080,26338,"http://host.docker.internal:8080",4,False))

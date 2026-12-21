import pytest
from worker.retirement_qbit_live_drift_0056 import LiveState0056, evaluate_live, require_live_clean


def good(**kw):
    d=dict(
        qbit_running=True,
        webui_8080_listening=True,
        bittorrent_26338_listening=True,
        broad_rule_count=4,
        expected_backup_present=True,
    )
    d.update(kw)
    return LiveState0056(**d)


def test_expected_live_state_is_clean():
    r=evaluate_live(good())
    assert r.clean
    assert r.blockers==()


@pytest.mark.parametrize("field,value,blocker",[
    ("qbit_running",False,"qbit_not_running"),
    ("webui_8080_listening",False,"webui_8080_missing"),
    ("bittorrent_26338_listening",False,"bittorrent_26338_missing"),
    ("broad_rule_count",3,"broad_rule_count_drift"),
    ("expected_backup_present",False,"expected_backup_missing"),
])
def test_each_live_drift_blocks(field,value,blocker):
    r=evaluate_live(good(**{field:value}))
    assert not r.clean
    assert blocker in r.blockers


def test_require_live_clean_raises():
    with pytest.raises(RuntimeError,match="live drift blocked"):
        require_live_clean(good(broad_rule_count=5))

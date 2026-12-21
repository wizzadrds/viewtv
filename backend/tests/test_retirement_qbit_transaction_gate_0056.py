import pytest
from worker.retirement_qbit_transaction_gate_0056 import TransactionChecks0056, decide, require_commit


def good(**kw):
    d=dict(
        new_rules_created=True,
        viewtv_8080_ok=True,
        bittorrent_26338_tcp_ok=True,
        bittorrent_26338_udp_ok=True,
        public_qbit_allow_absent=True,
        broad_rules_disabled=True,
    )
    d.update(kw)
    return TransactionChecks0056(**d)


def test_all_postconditions_commit():
    d=decide(good())
    assert d.commit
    assert not d.rollback
    assert d.blockers==()


@pytest.mark.parametrize("field,blocker",[
    ("new_rules_created","new_rules_not_created"),
    ("viewtv_8080_ok","viewtv_8080_failed"),
    ("bittorrent_26338_tcp_ok","bittorrent_tcp_failed"),
    ("bittorrent_26338_udp_ok","bittorrent_udp_failed"),
    ("public_qbit_allow_absent","public_allow_still_present"),
    ("broad_rules_disabled","broad_rules_still_enabled"),
])
def test_any_failed_postcondition_forces_rollback(field,blocker):
    d=decide(good(**{field:False}))
    assert not d.commit
    assert d.rollback
    assert blocker in d.blockers


def test_require_commit_fails_closed():
    with pytest.raises(RuntimeError,match="must rollback"):
        require_commit(good(viewtv_8080_ok=False))

import pytest
from worker.retirement_acl_baseline_0059 import AclBaseline0059,evaluate_acl_baseline,require_acl_baseline


def good(**kw):
    d=dict(
        admin_full_control=True,
        system_full_control=True,
        users_read_execute=True,
        authenticated_users_modify=True,
        inherited_entries_present=True,
        recursive_change_requested=False,
    )
    d.update(kw)
    return AclBaseline0059(**d)


def test_current_acl_shape_is_accepted():
    r=evaluate_acl_baseline(good())
    assert r.ready
    assert r.blockers==()


@pytest.mark.parametrize("field,blocker",[
    ("admin_full_control","admin_full_control_missing"),
    ("system_full_control","system_full_control_missing"),
    ("users_read_execute","users_read_execute_missing"),
    ("authenticated_users_modify","authenticated_users_modify_missing"),
    ("inherited_entries_present","inherited_entries_missing"),
])
def test_each_expected_baseline_property_is_required(field,blocker):
    r=evaluate_acl_baseline(good(**{field:False}))
    assert not r.ready
    assert blocker in r.blockers


def test_recursive_acl_is_forbidden():
    r=evaluate_acl_baseline(good(recursive_change_requested=True))
    assert "recursive_acl_forbidden" in r.blockers


def test_require_acl_baseline_fails_closed():
    with pytest.raises(RuntimeError,match="0059 acl baseline blocked"):
        require_acl_baseline(good(authenticated_users_modify=False))

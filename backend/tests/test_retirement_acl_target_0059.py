import pytest
from worker.retirement_acl_target_0059 import AclTarget0059,evaluate_acl_target,require_safe_target


def good(**kw):
    d=dict(
        preserve_admin_full_control=True,
        preserve_system_full_control=True,
        preserve_users_read_execute=True,
        remove_authenticated_users_modify=True,
        disable_inheritance_on_target_only=True,
        recursive=False,
    )
    d.update(kw)
    return AclTarget0059(**d)


def test_minimal_target_is_safe():
    r=evaluate_acl_target(good())
    assert r.safe
    assert r.blockers==()


@pytest.mark.parametrize("field,blocker",[
    ("preserve_admin_full_control","admin_control_not_preserved"),
    ("preserve_system_full_control","system_control_not_preserved"),
    ("preserve_users_read_execute","users_read_execute_not_preserved"),
    ("remove_authenticated_users_modify","broad_modify_not_removed"),
    ("disable_inheritance_on_target_only","inheritance_scope_invalid"),
])
def test_each_required_property_blocks_when_missing(field,blocker):
    r=evaluate_acl_target(good(**{field:False}))
    assert not r.safe
    assert blocker in r.blockers


def test_recursive_change_is_forbidden():
    r=evaluate_acl_target(good(recursive=True))
    assert "recursive_acl_forbidden" in r.blockers


def test_require_safe_target_fails_closed():
    with pytest.raises(RuntimeError,match="0059 acl target blocked"):
        require_safe_target(good(remove_authenticated_users_modify=False))

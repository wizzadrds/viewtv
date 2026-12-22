import pytest
from worker.retirement_acl_mutation_0062 import AclMutation0062,evaluate_acl_mutation,require_acl_mutation


def good(**kw):
    d=dict(
        exact_file_id_match=True,
        exact_path_match=True,
        authorization_0061_valid=True,
        change_window_open=True,
        backup_verified=True,
        target_only=True,
        recursive=False,
    )
    d.update(kw)
    return AclMutation0062(**d)


def test_exact_transaction_is_executable():
    r=evaluate_acl_mutation(good())
    assert r.executable
    assert r.blockers==()


@pytest.mark.parametrize("field,value,blocker",[
    ("exact_file_id_match",False,"file_id_mismatch"),
    ("exact_path_match",False,"path_mismatch"),
    ("authorization_0061_valid",False,"authorization_0061_invalid"),
    ("change_window_open",False,"change_window_closed"),
    ("backup_verified",False,"backup_not_verified"),
    ("target_only",False,"target_scope_invalid"),
    ("recursive",True,"recursive_acl_forbidden"),
])
def test_each_invalid_condition_blocks(field,value,blocker):
    r=evaluate_acl_mutation(good(**{field:value}))
    assert not r.executable
    assert blocker in r.blockers


def test_require_fails_closed():
    with pytest.raises(RuntimeError,match="0062 acl mutation blocked"):
        require_acl_mutation(good(recursive=True))

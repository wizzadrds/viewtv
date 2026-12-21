from worker.retirement_acl_transaction_0060 import AclTransaction0060,evaluate_transaction


def base(**kw):
    d=dict(
        precheck_clean=True,
        operator_authorized=True,
        change_window_open=True,
        post_file_id_same=True,
        post_admin_full=True,
        post_system_full=True,
        post_users_rx=True,
        post_authenticated_modify_absent=True,
        rollback_verified=True,
    )
    d.update(kw)
    return AclTransaction0060(**d)


def test_happy_path_commits():
    r=evaluate_transaction(base())
    assert r.apply_allowed and r.commit_allowed
    assert not r.rollback_required
    assert r.blockers==()


def test_missing_authorization_blocks_before_apply():
    r=evaluate_transaction(base(operator_authorized=False))
    assert not r.apply_allowed
    assert not r.commit_allowed
    assert not r.rollback_required
    assert "operator_authorization_missing" in r.blockers


def test_closed_window_blocks_before_apply():
    r=evaluate_transaction(base(change_window_open=False))
    assert not r.apply_allowed
    assert "change_window_closed" in r.blockers


def test_failed_precheck_blocks_before_apply():
    r=evaluate_transaction(base(precheck_clean=False))
    assert not r.apply_allowed
    assert "precheck_not_clean" in r.blockers


def test_missing_rollback_blocks_before_apply():
    r=evaluate_transaction(base(rollback_verified=False))
    assert not r.apply_allowed
    assert "rollback_not_verified" in r.blockers


def test_postcheck_failure_forces_rollback():
    r=evaluate_transaction(base(post_authenticated_modify_absent=False))
    assert r.apply_allowed
    assert not r.commit_allowed
    assert r.rollback_required
    assert "post_broad_modify_still_present" in r.blockers


def test_file_id_drift_forces_rollback():
    r=evaluate_transaction(base(post_file_id_same=False))
    assert r.rollback_required
    assert "post_file_id_drift" in r.blockers

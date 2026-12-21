from worker.retirement_secret_rotation_sequence_0058 import ORDER, RotationStepState0058, evaluate_sequence


def done(key):
    return RotationStepState0058(key,True,True,True,True)


def test_empty_sequence_starts_with_qbit_password():
    r=evaluate_sequence(())
    assert not r.complete
    assert r.next_key=="QBITTORRENT_PASSWORD"


def test_cannot_skip_first_incomplete_step():
    states=(RotationStepState0058("QBITTORRENT_PASSWORD",True,True,False,False),)+tuple(done(k) for k in ORDER[1:])
    r=evaluate_sequence(states)
    assert r.next_key=="QBITTORRENT_PASSWORD"
    assert "QBITTORRENT_PASSWORD:not_validated" in r.blockers
    assert "QBITTORRENT_PASSWORD:old_value_not_revoked" in r.blockers


def test_advances_only_after_completed_prior_step():
    states=(done("QBITTORRENT_PASSWORD"), RotationStepState0058("QBITTORRENT_API_KEY",False,False,False,False))
    r=evaluate_sequence(states)
    assert r.next_key=="QBITTORRENT_API_KEY"


def test_jwt_is_last():
    assert ORDER[-1]=="JWT_SECRET"


def test_all_complete_closes_sequence():
    r=evaluate_sequence(tuple(done(k) for k in ORDER))
    assert r.complete
    assert r.next_key is None
    assert r.blockers==()

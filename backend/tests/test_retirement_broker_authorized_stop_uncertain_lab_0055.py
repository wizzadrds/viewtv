import sqlite3
import pytest

from test_qbit_stop_lab_0038 import sandbox, setup
from worker.retirement_broker_auth_lab_0055 import initialize
from worker.retirement_broker_recovery_lab_0055 import initialize_outcomes, recovery_state
from worker.retirement_broker_tcp_gateway_lab_0055 import AuthorizedCommand
from worker.retirement_broker_authorized_dispatch_lab_0055 import dispatch_authorized


def prep(lab):
    with sqlite3.connect(lab.db) as db:
        initialize(db)
        initialize_outcomes(db)


def test_failed_stop_post_becomes_uncertain_and_cannot_retry(sandbox):
    lab,snapshot,journals,fake,_=setup(sandbox)
    lab.registrar(2,8,snapshot,journals)
    prep(lab)
    fake.post_status=500

    first=AuthorizedCommand("STOP","a"*40,"9"*32)
    from app.qbittorrent import QBittorrentError
    with pytest.raises(QBittorrentError):
        dispatch_authorized(lab,first,b"k"*32)

    with sqlite3.connect(lab.db) as db:
        assert recovery_state(db,"9"*32)=="uncertain"

    second=AuthorizedCommand("STOP","a"*40,"a"*32)
    with pytest.raises(ValueError):
        dispatch_authorized(lab,second,b"k"*32)

    assert len(fake.calls)==1

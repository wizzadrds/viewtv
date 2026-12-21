import hmac
import json
import sqlite3
import pytest
from test_qbit_stop_lab_0038 import sandbox, setup
from worker.retirement_broker_auth_lab_0055 import initialize
from worker.retirement_broker_recovery_lab_0055 import initialize_outcomes
from worker.retirement_broker_gateway_lab_0055 import submit
from worker.retirement_broker_observe_lab_0055 import observe_stop

@pytest.mark.parametrize("resumed",[False,True])
def test_fresh_observation(sandbox,resumed):
    lab,snapshot,journals,fake,_=setup(sandbox)
    lab.registrar(2,8,snapshot,journals)
    with sqlite3.connect(lab.db) as db:
        initialize(db)
        initialize_outcomes(db)
    key=b"k"*32
    raw=json.dumps(dict(operation="STOP",hash="a"*40,request_id="b"*32)).encode()
    sig=hmac.digest(key,b"VIEWTV-0055\x00"+raw,"sha256")
    submit(lab,key,raw,sig)
    if resumed:
        fake.torrent["state"]="uploading"
    result=observe_stop(lab,"b"*32)
    assert result["custody_observed"] is not resumed
    assert not result["release_authorized"]
    assert not result["deletion_authorized"]
    assert len(fake.calls)==1

def test_observe_uncertain_stop_without_resend(sandbox):
    from app.qbittorrent import QBittorrentError
    lab,snapshot,journals,fake,_=setup(sandbox)
    lab.registrar(2,8,snapshot,journals)
    with sqlite3.connect(lab.db) as db:
        initialize(db)
        initialize_outcomes(db)
    key=b"k"*32
    raw=json.dumps(dict(operation="STOP",hash="a"*40,request_id="b"*32)).encode()
    sig=hmac.digest(key,b"VIEWTV-0055\x00"+raw,"sha256")
    fake.post_status=500
    with pytest.raises(QBittorrentError):
        submit(lab,key,raw,sig)
    fake.torrent["state"]="stoppedUP"
    result=observe_stop(lab,"b"*32)
    assert result["response"]=="uncertain"
    assert result["custody_observed"]
    assert not result["release_authorized"]
    assert not result["deletion_authorized"]
    assert len(fake.calls)==1

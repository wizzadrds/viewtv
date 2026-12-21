import hmac
import json
import pytest
from test_qbit_stop_lab_0038 import sandbox, setup
from worker.retirement_broker_auth_lab_0055 import initialize
from worker.retirement_broker_recovery_lab_0055 import initialize_outcomes
from worker.retirement_broker_stop_bridge_lab_0055 import stop_custodied
import sqlite3

@pytest.mark.parametrize("registered",[True,False])
def test_bridge(sandbox,registered):
    lab,snapshot,journals,fake,_ = setup(sandbox,extras=True)
    if registered:
        lab.registrar(2,8,snapshot,journals)
    with sqlite3.connect(lab.db) as db:
        initialize(db)
        initialize_outcomes(db)
    key=b"k"*32
    raw=json.dumps(dict(operation="STOP",hash="a"*40,request_id="b"*32)).encode()
    sig=hmac.digest(key,b"VIEWTV-0055\x00"+raw,"sha256")
    if registered:
        result=stop_custodied(lab,key,raw,sig)
        assert result["parada_observada"]
        assert not result["autoriza_borrado_fisico"]
        assert len(fake.calls)==1
        assert fake.other["state"]=="uploading"
        assert fake.files[-1]["size"]==488
    else:
        with pytest.raises(ValueError):
            stop_custodied(lab,key,raw,sig)
        assert not fake.calls

def test_bridge_no_retry_after_failed_post(sandbox):
    lab,snapshot,journals,fake,_ = setup(sandbox)
    lab.registrar(2,8,snapshot,journals)
    with sqlite3.connect(lab.db) as db:
        initialize(db)
        initialize_outcomes(db)
    fake.post_status=500
    key=b"k"*32
    def run(request):
        raw=json.dumps(dict(operation="STOP",hash="a"*40,request_id=request)).encode()
        sig=hmac.digest(key,b"VIEWTV-0055\x00"+raw,"sha256")
        return stop_custodied(lab,key,raw,sig)
    from app.qbittorrent import QBittorrentError
    from worker.retirement_broker_recovery_lab_0055 import recovery_state
    with pytest.raises(QBittorrentError):
        run("b"*32)
    assert lab.estado(8)["estado"]=="orden_pendiente"
    with sqlite3.connect(lab.db) as db:
        assert recovery_state(db,"b"*32)=="uncertain"
    with pytest.raises(ValueError):
        run("c"*32)
    assert len(fake.calls)==1

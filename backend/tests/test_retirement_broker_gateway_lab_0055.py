import hmac
import json
import sqlite3
import pytest
from test_qbit_stop_lab_0038 import sandbox, setup
from worker.retirement_broker_auth_lab_0055 import initialize
from worker.retirement_broker_recovery_lab_0055 import initialize_outcomes
from worker.retirement_broker_gateway_lab_0055 import submit

def test_gateway_blocks_start_after_stop(sandbox):
    lab,snapshot,journals,fake,_=setup(sandbox)
    lab.registrar(2,8,snapshot,journals)
    with sqlite3.connect(lab.db) as db:
        initialize(db)
        initialize_outcomes(db)
    key=b"k"*32
    def run(op,request):
        raw=json.dumps(dict(operation=op,hash="a"*40,request_id=request)).encode()
        sig=hmac.digest(key,b"VIEWTV-0055\x00"+raw,"sha256")
        return submit(lab,key,raw,sig)
    assert run("STOP","b"*32)["parada_observada"]
    with pytest.raises(ValueError,match="Custody blocks"):
        run("START","c"*32)
    assert len(fake.calls)==1

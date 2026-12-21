import sqlite3
import httpx
import pytest

from test_qbit_stop_lab_0038 import sandbox, setup
from worker.retirement_broker_auth_lab_0055 import initialize
from worker.retirement_broker_recovery_lab_0055 import initialize_outcomes, recovery_state
from worker.retirement_broker_tcp_gateway_lab_0055 import AuthorizedCommand
from worker.retirement_broker_authorized_dispatch_lab_0055 import dispatch_authorized
from worker.retirement_qbit_start_intent_lab_0046 import inicializar_inicio_0046


def prep(lab):
    with sqlite3.connect(lab.db) as db:
        initialize(db)
        initialize_outcomes(db)
        inicializar_inicio_0046(db)


def test_failed_start_post_becomes_uncertain_and_cannot_retry(sandbox):
    lab,snapshot,journals,fake,_=setup(sandbox)
    prep(lab)
    calls=[]
    original=fake.request
    def handler(req):
        if req.url.path=="/api/v2/torrents/start":
            calls.append(req)
            return httpx.Response(500,text="no")
        return original(req)
    lab.qbit._transport=httpx.MockTransport(handler)

    first=AuthorizedCommand("START","a"*40,"7"*32)
    with pytest.raises(httpx.HTTPStatusError):
        dispatch_authorized(lab,first,b"k"*32)

    with sqlite3.connect(lab.db) as db:
        assert recovery_state(db,"7"*32)=="uncertain"
        assert db.execute("SELECT estado FROM inicios_qbit_0046 WHERE hash=?",("a"*40,)).fetchone()==("pendiente",)

    second=AuthorizedCommand("START","a"*40,"8"*32)
    with pytest.raises((ValueError,sqlite3.IntegrityError)):
        dispatch_authorized(lab,second,b"k"*32)

    assert len(calls)==1

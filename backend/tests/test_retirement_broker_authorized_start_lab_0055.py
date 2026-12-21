import sqlite3
import pytest
import httpx

from test_qbit_stop_lab_0038 import sandbox, setup
from worker.retirement_broker_auth_lab_0055 import initialize
from worker.retirement_broker_recovery_lab_0055 import initialize_outcomes
from worker.retirement_broker_tcp_gateway_lab_0055 import AuthorizedCommand
from worker.retirement_broker_authorized_dispatch_lab_0055 import dispatch_authorized
from worker.retirement_qbit_start_intent_lab_0046 import inicializar_inicio_0046


def prep_start(lab):
    with sqlite3.connect(lab.db) as db:
        initialize(db)
        initialize_outcomes(db)
        inicializar_inicio_0046(db)


def test_authenticated_start_blocked_when_custody_exists(sandbox):
    lab,snapshot,journals,fake,_=setup(sandbox)
    lab.registrar(2,8,snapshot,journals)
    prep_start(lab)
    cmd=AuthorizedCommand("START","a"*40,"4"*32)
    with pytest.raises(ValueError):
        dispatch_authorized(lab,cmd,b"k"*32)
    assert fake.calls==[]


def test_authenticated_start_has_durable_intent_and_no_second_post(sandbox):
    lab,snapshot,journals,fake,_=setup(sandbox)
    prep_start(lab)
    start_calls=[]
    original=fake.request
    def handler(req):
        if req.url.path=="/api/v2/torrents/start":
            start_calls.append(req)
            return httpx.Response(200)
        return original(req)
    lab.qbit._transport=httpx.MockTransport(handler)
    cmd=AuthorizedCommand("START","a"*40,"5"*32)
    dispatch_authorized(lab,cmd,b"k"*32)
    assert len(start_calls)==1
    with sqlite3.connect(lab.db) as db:
        assert db.execute("SELECT estado FROM inicios_qbit_0046 WHERE hash=?",("a"*40,)).fetchone()==("confirmada",)
    second=AuthorizedCommand("START","a"*40,"6"*32)
    with pytest.raises((ValueError,sqlite3.IntegrityError)):
        dispatch_authorized(lab,second,b"k"*32)
    assert len(start_calls)==1

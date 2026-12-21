import sqlite3
import pytest

from test_qbit_stop_lab_0038 import sandbox, setup
from worker.retirement_broker_auth_lab_0055 import initialize
from worker.retirement_broker_recovery_lab_0055 import initialize_outcomes
from worker.retirement_broker_tcp_gateway_lab_0055 import AuthorizedCommand
from worker.retirement_broker_authorized_dispatch_lab_0055 import dispatch_authorized


def prep(lab):
    with sqlite3.connect(lab.db) as db:
        initialize(db)
        initialize_outcomes(db)


def test_authenticated_stop_still_requires_exact_custody(sandbox):
    lab,snapshot,journals,fake,_=setup(sandbox,extras=True)
    prep(lab)
    cmd=AuthorizedCommand("STOP","a"*40,"1"*32)
    with pytest.raises(ValueError):
        dispatch_authorized(lab,cmd,b"k"*32)
    assert fake.calls==[]


def test_authenticated_stop_uses_existing_custody_bridge(sandbox):
    lab,snapshot,journals,fake,_=setup(sandbox,extras=True)
    lab.registrar(2,8,snapshot,journals)
    prep(lab)
    cmd=AuthorizedCommand("STOP","a"*40,"2"*32)
    result=dispatch_authorized(lab,cmd,b"k"*32)
    assert result["parada_observada"]
    assert not result["autoriza_borrado_fisico"]
    assert len(fake.calls)==1
    assert fake.other["state"]=="uploading"
    assert fake.files[-1]["size"]==488


def test_requires_exact_authorized_command_type(sandbox):
    lab,*_=setup(sandbox)
    prep(lab)
    with pytest.raises(TypeError,match="AuthorizedCommand"):
        dispatch_authorized(lab,{"operation":"STOP"},b"k"*32)


def test_rejects_bad_internal_key_before_dispatch(sandbox):
    lab,*_=setup(sandbox)
    prep(lab)
    cmd=AuthorizedCommand("STOP","a"*40,"3"*32)
    with pytest.raises(ValueError,match="internal key"):
        dispatch_authorized(lab,cmd,b"short")

import sqlite3
import pytest
from worker.retirement_broker_auth_lab_0055 import initialize
from worker.retirement_broker_recovery_lab_0055 import initialize_outcomes, record_outcome
from worker.retirement_broker_reconcile_lab_0055 import reconcile_stop

@pytest.mark.parametrize("state",[None,"registrada","orden_pendiente","parada_observada","bloqueada"])
@pytest.mark.parametrize("ack",[False,True])
def test_reconcile(state,ack):
    db = sqlite3.connect(":memory:")
    initialize(db)
    initialize_outcomes(db)
    db.execute("CREATE TABLE custodia(hash TEXT, estado TEXT)")
    db.execute("INSERT INTO broker_requests_0055 VALUES (?,?,?)",("b"*32,"STOP","a"*40))
    if state:
        db.execute("INSERT INTO custodia VALUES (?,?)",("a"*40,state))
    db.commit()
    if ack:
        record_outcome(db,"b"*32,"acknowledged")
    result = reconcile_stop(db,"b"*32)
    assert result["custody_observed"] == (state == "parada_observada")
    assert result["response"] == ("acknowledged" if ack else "uncertain")
    assert not result["release_authorized"]
    assert not result["deletion_authorized"]
    db.close()

import json
import sqlite3
import pytest
from worker.retirement_qbit_start_intent_lab_0046 import inicializar_inicio_0046
from worker.retirement_broker_custody_lab_0055 import inspect_custody

@pytest.mark.parametrize("custodied,prior", [(False,False),(True,False),(False,True),(True,True)])
def test_inspect(custodied,prior):
    db = sqlite3.connect(":memory:")
    inicializar_inicio_0046(db)
    db.execute("CREATE TABLE custodia(hash TEXT, estado TEXT)")
    if custodied:
        db.execute("INSERT INTO custodia VALUES (?,?)",("a"*40,"registrada"))
    if prior:
        db.execute("INSERT INTO inicios_qbit_0046 VALUES (?,?)",("a"*40,"pendiente"))
    raw = json.dumps(dict(operation="START",hash="A"*40,request_id="b"*32)).encode()
    result = inspect_custody(db,raw)
    assert result["start_blocked"] == (custodied or prior)
    assert result["execution_authorized"] is False
    assert result["deletion_authorized"] is False
    db.close()

@pytest.mark.parametrize("blocked",[True,False])
def test_atomic_admission(blocked):
    import hmac
    from worker.retirement_broker_auth_lab_0055 import admit, initialize
    db = sqlite3.connect(":memory:")
    inicializar_inicio_0046(db)
    initialize(db)
    db.execute("CREATE TABLE custodia(hash TEXT, estado TEXT)")
    if blocked:
        db.execute("INSERT INTO custodia VALUES (?,?)",("a"*40,"registrada"))
    db.commit()
    raw = json.dumps(dict(operation="START",hash="a"*40,request_id="b"*32)).encode()
    key = b"k"*32
    sig = hmac.digest(key,b"VIEWTV-0055\x00"+raw,"sha256")
    if blocked:
        with pytest.raises(ValueError):
            admit(db,key,raw,sig,custody=True)
    else:
        admit(db,key,raw,sig,custody=True)
    expected = (0 if blocked else 1,)
    assert db.execute("SELECT count(*) FROM broker_requests_0055").fetchone() == expected
    assert db.execute("SELECT count(*) FROM inicios_qbit_0046").fetchone() == expected
    db.close()

import sqlite3

from test_qbit_stop_lab_0038 import sandbox, setup
from worker.retirement_broker_auth_lab_0055 import initialize
from worker.retirement_broker_recovery_lab_0055 import initialize_outcomes, recovery_state, record_outcome
from worker.retirement_qbit_start_intent_lab_0046 import inicializar_inicio_0046


def test_uncertain_start_state_survives_reopen(tmp_path):
    db_path=tmp_path/"journal.db"
    db=sqlite3.connect(db_path)
    initialize(db)
    initialize_outcomes(db)
    inicializar_inicio_0046(db)
    db.execute("INSERT INTO broker_requests_0055(request_id,operation,target) VALUES(?,?,?)",("1"*32,"START","a"*40))
    db.commit()
    record_outcome(db,"1"*32,"uncertain")
    db.execute("INSERT INTO inicios_qbit_0046(hash,estado) VALUES(?,?)",("a"*40,"pendiente"))
    db.commit()
    db.close()

    db=sqlite3.connect(db_path)
    assert recovery_state(db,"1"*32)=="uncertain"
    assert db.execute("SELECT estado FROM inicios_qbit_0046 WHERE hash=?",("a"*40,)).fetchone()==("pendiente",)
    db.close()


def test_uncertain_stop_state_survives_reopen(sandbox):
    lab,snapshot,journals,fake,_=setup(sandbox)
    lab.registrar(2,8,snapshot,journals)
    with sqlite3.connect(lab.db) as db:
        initialize(db)
        initialize_outcomes(db)
        db.execute("INSERT INTO broker_requests_0055(request_id,operation,target) VALUES(?,?,?)",("2"*32,"STOP","a"*40))
        db.commit()
        record_outcome(db,"2"*32,"uncertain")
    with sqlite3.connect(lab.db) as db:
        assert recovery_state(db,"2"*32)=="uncertain"
    assert lab.estado(8)["estado"]=="registrada"
    assert fake.calls==[]

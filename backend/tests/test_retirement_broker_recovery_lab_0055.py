import sqlite3
import pytest
from worker.retirement_broker_auth_lab_0055 import initialize
from worker.retirement_broker_recovery_lab_0055 import initialize_outcomes, record_outcome, recovery_state

@pytest.mark.parametrize("state", [None, "acknowledged", "uncertain"])
def test_recovery(tmp_path,state):
    path = tmp_path / "journal.db"
    db = sqlite3.connect(path)
    initialize(db)
    initialize_outcomes(db)
    db.execute("INSERT INTO broker_requests_0055 VALUES (?,?,?)", ("b"*32,"STOP","a"*40))
    db.commit()
    if state:
        record_outcome(db,"b"*32,state)
    db.close()
    db = sqlite3.connect(path)
    assert recovery_state(db,"b"*32) == (state or "uncertain")
    assert recovery_state(db,"c"*32) == "unknown"
    if state:
        with pytest.raises(sqlite3.IntegrityError):
            record_outcome(db,"b"*32,"uncertain")
    db.close()

def test_unknown():
    db = sqlite3.connect(":memory:")
    initialize(db)
    initialize_outcomes(db)
    with pytest.raises(ValueError):
        record_outcome(db,"b"*32,"acknowledged")
    db.close()

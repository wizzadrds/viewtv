import hmac
import sqlite3
import json
import pytest
from worker.retirement_broker_auth_lab_0055 import admit, initialize

KEY = b"k"*32
RAW = json.dumps(dict(operation="STOP", hash="a"*40, request_id="b"*32)).encode()
SIG = hmac.digest(KEY, b"VIEWTV-0055\x00"+RAW, "sha256")


def test_replay_after_reopen(tmp_path):
    path = tmp_path / "lab.db"
    db = sqlite3.connect(path)
    initialize(db)
    assert admit(db, KEY, RAW, SIG)[0] == "STOP"
    db.close()
    db = sqlite3.connect(path)
    with pytest.raises(sqlite3.IntegrityError):
        admit(db, KEY, RAW, SIG)
    assert db.execute("SELECT count(*) FROM broker_requests_0055").fetchone() == (1,)
    db.close()


@pytest.mark.parametrize("key,raw,sig", [(b"x"*32,RAW,SIG),(KEY,RAW+b" ",SIG),(KEY,RAW,b"x"*32),(b"x",RAW,SIG)])
def test_reject(key,raw,sig):
    db = sqlite3.connect(":memory:")
    initialize(db)
    with pytest.raises(ValueError):
        admit(db,key,raw,sig)
    assert db.execute("SELECT count(*) FROM broker_requests_0055").fetchone() == (0,)
    db.close()


def test_missing_journal():
    db = sqlite3.connect(":memory:")
    with pytest.raises(sqlite3.OperationalError):
        admit(db,KEY,RAW,SIG)
    db.close()

"""Actual process termination around simulated POST, offline only."""
import multiprocessing
import os
import sqlite3
import hmac
import json
import httpx
import pytest
from worker.retirement_qbit_start_intent_lab_0046 import inicializar_inicio_0046
from worker.retirement_broker_auth_lab_0055 import initialize
from worker.retirement_broker_recovery_lab_0055 import initialize_outcomes, recovery_state
from worker.retirement_broker_integrated_lab_0055 import execute

KEY = b"k"*32
RAW = json.dumps(dict(operation="STOP",hash="a"*40,request_id="b"*32)).encode()
SIG = hmac.digest(KEY,b"VIEWTV-0055\x00"+RAW,"sha256")

def child(path, marker, after):
    db = sqlite3.connect(path)
    def handler(req):
        if after:
            with open(marker,"wb") as f:
                f.write(req.content)
                f.flush()
                os.fsync(f.fileno())
        os._exit(73)
    execute(db,KEY,RAW,SIG,httpx.MockTransport(handler))

@pytest.mark.parametrize("after",[False,True])
def test_crash(tmp_path,after):
    path = tmp_path / "journal.db"
    marker = tmp_path / "mock-effect"
    db = sqlite3.connect(path)
    initialize(db)
    initialize_outcomes(db)
    inicializar_inicio_0046(db)
    db.execute("CREATE TABLE custodia(hash TEXT, estado TEXT)")
    db.commit()
    db.close()
    process = multiprocessing.get_context("spawn").Process(target=child,args=(path,marker,after))
    process.start()
    process.join(10)
    if process.is_alive():
        process.kill()
        process.join()
        pytest.fail("Child timeout")
    assert process.exitcode == 73
    assert marker.exists() == after
    db = sqlite3.connect(path)
    assert recovery_state(db,"b"*32) == "uncertain"
    assert db.execute("PRAGMA integrity_check").fetchone() == ("ok",)
    calls = []
    def handler(req):
        calls.append(req)
        return httpx.Response(200)
    with pytest.raises((sqlite3.IntegrityError, ValueError)):
        execute(db,KEY,RAW,SIG,httpx.MockTransport(handler))
    assert not calls
    db.close()

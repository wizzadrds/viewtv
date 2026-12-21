"""Concurrent admission of the same hash in separate SQLite connections."""
import concurrent.futures
import threading
import sqlite3
import json
import hmac
from worker.retirement_broker_auth_lab_0055 import initialize, admit
from worker.retirement_qbit_start_intent_lab_0046 import inicializar_inicio_0046

def test_concurrent_start(tmp_path):
    path = tmp_path / "journal.db"
    db = sqlite3.connect(path)
    initialize(db)
    inicializar_inicio_0046(db)
    db.execute("CREATE TABLE custodia(hash TEXT, estado TEXT)")
    db.commit()
    db.close()
    barrier = threading.Barrier(2)
    def attempt(request):
        db = sqlite3.connect(path, timeout=5)
        key = b"k"*32
        raw = json.dumps(dict(operation="START",hash="a"*40,request_id=request)).encode()
        sig = hmac.digest(key,b"VIEWTV-0055\x00"+raw,"sha256")
        try:
            barrier.wait(timeout=5)
            admit(db,key,raw,sig,custody=True)
            return True
        except (ValueError,sqlite3.IntegrityError):
            return False
        finally:
            db.close()
    with concurrent.futures.ThreadPoolExecutor(max_workers=2) as pool:
        results = list(pool.map(attempt,["b"*32,"c"*32]))
    assert sorted(results) == [False,True]
    db = sqlite3.connect(path)
    assert db.execute("SELECT count(*) FROM broker_requests_0055").fetchone() == (1,)
    assert db.execute("SELECT count(*) FROM inicios_qbit_0046").fetchone() == (1,)
    db.close()

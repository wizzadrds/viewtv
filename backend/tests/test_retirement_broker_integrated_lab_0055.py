import hmac
import sqlite3
import json
import httpx
import pytest
from worker.retirement_qbit_start_intent_lab_0046 import inicializar_inicio_0046
from worker.retirement_broker_auth_lab_0055 import initialize
from worker.retirement_broker_recovery_lab_0055 import initialize_outcomes, recovery_state
from worker.retirement_broker_integrated_lab_0055 import execute

@pytest.mark.parametrize("op", ["START","STOP"])
@pytest.mark.parametrize("status", [200,500])
def test_integrated(tmp_path,op,status):
    path = tmp_path / "journal.db"
    db = sqlite3.connect(path)
    initialize(db)
    initialize_outcomes(db)
    inicializar_inicio_0046(db)
    db.execute("CREATE TABLE custodia(hash TEXT, estado TEXT)")
    db.commit()
    key = b"k"*32
    raw = json.dumps(dict(operation=op,hash="a"*40,request_id="b"*32)).encode()
    sig = hmac.digest(key,b"VIEWTV-0055\x00"+raw,"sha256")
    calls = []
    def handler(req):
        with sqlite3.connect(path) as observer:
            assert recovery_state(observer,"b"*32) == "uncertain"
        calls.append(req.url.path)
        return httpx.Response(status)
    transport = httpx.MockTransport(handler)
    if status == 200:
        execute(db,key,raw,sig,transport)
    else:
        with pytest.raises(httpx.HTTPStatusError):
            execute(db,key,raw,sig,transport)
    db.close()
    db = sqlite3.connect(path)
    assert recovery_state(db,"b"*32) == ("acknowledged" if status == 200 else "uncertain")
    with pytest.raises((sqlite3.IntegrityError, ValueError)):
        execute(db,key,raw,sig,transport)
    assert calls == ["/api/v2/torrents/"+op.lower()]
    db.close()

@pytest.mark.parametrize("first_status", [200,500])
def test_new_id_cannot_bypass_hash_fence(tmp_path,first_status):
    db = sqlite3.connect(tmp_path / "journal.db")
    initialize(db)
    initialize_outcomes(db)
    inicializar_inicio_0046(db)
    db.execute("CREATE TABLE custodia(hash TEXT, estado TEXT)")
    db.commit()
    key = b"k"*32
    calls = []
    def handler(req):
        calls.append(req.content)
        return httpx.Response(first_status)
    transport = httpx.MockTransport(handler)
    def run(op,target,request):
        raw = json.dumps(dict(operation=op,hash=target,request_id=request)).encode()
        sig = hmac.digest(key,b"VIEWTV-0055\x00"+raw,"sha256")
        return execute(db,key,raw,sig,transport)
    if first_status == 200:
        run("STOP","a"*40,"b"*32)
    else:
        with pytest.raises(httpx.HTTPStatusError):
            run("STOP","a"*40,"b"*32)
    with pytest.raises((sqlite3.IntegrityError, ValueError)):
        run("START","A"*40,"c"*32)
    assert len(calls) == 1
    if first_status == 200:
        run("START","d"*40,"e"*32)
    else:
        with pytest.raises(httpx.HTTPStatusError):
            run("START","d"*40,"e"*32)
    assert len(calls) == 2
    db.close()

def test_custody_changes_after_admission(tmp_path, monkeypatch):
    import worker.retirement_broker_integrated_lab_0055 as module
    path = tmp_path / "journal.db"
    db = sqlite3.connect(path)
    initialize(db)
    initialize_outcomes(db)
    inicializar_inicio_0046(db)
    db.execute("CREATE TABLE custodia(hash TEXT, estado TEXT)")
    db.commit()
    original = module.admit
    def changed(*args, **kwargs):
        result = original(*args, **kwargs)
        with sqlite3.connect(path) as other:
            other.execute("INSERT INTO custodia VALUES (?,?)",("a"*40,"registrada"))
        return result
    monkeypatch.setattr(module,"admit",changed)
    key = b"k"*32
    raw = json.dumps(dict(operation="START",hash="a"*40,request_id="b"*32)).encode()
    sig = hmac.digest(key,b"VIEWTV-0055\x00"+raw,"sha256")
    calls = []
    def handler(req):
        calls.append(req)
        return httpx.Response(200)
    with pytest.raises(ValueError,match="Custody changed"):
        execute(db,key,raw,sig,httpx.MockTransport(handler))
    assert not calls
    assert recovery_state(db,"b"*32) == "uncertain"
    assert db.execute("SELECT estado FROM inicios_qbit_0046").fetchone() == ("pendiente",)
    db.close()

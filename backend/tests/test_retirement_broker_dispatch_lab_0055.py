import hmac
import sqlite3
import json
import httpx
import pytest
from worker.retirement_broker_auth_lab_0055 import initialize
from worker.retirement_broker_recovery_lab_0055 import initialize_outcomes
from worker.retirement_broker_dispatch_lab_0055 import dispatch

KEY = b"k"*32
RAW = json.dumps(dict(operation="STOP", hash="a"*40, request_id="b"*32)).encode()
SIG = hmac.digest(KEY, b"VIEWTV-0055\x00"+RAW, "sha256")


@pytest.mark.parametrize("status", [200, 500])
def test_dispatch_once(tmp_path, status):
    path = tmp_path / "journal.db"
    db = sqlite3.connect(path)
    initialize(db)
    initialize_outcomes(db)
    calls = []
    def handler(req):
        with sqlite3.connect(path) as observer:
            assert observer.execute("SELECT count(*) FROM broker_requests_0055").fetchone() == (1,)
        calls.append(req)
        return httpx.Response(status)
    mock = httpx.MockTransport(handler)
    if status == 200:
        assert dispatch(db, KEY, RAW, SIG, mock) == "b"*32
    else:
        with pytest.raises(httpx.HTTPStatusError):
            dispatch(db, KEY, RAW, SIG, mock)
    with pytest.raises(sqlite3.IntegrityError):
        dispatch(db, KEY, RAW, SIG, mock)
    assert len(calls) == 1
    assert calls[0].url.path == "/api/v2/torrents/stop"
    assert calls[0].content == b"hashes=" + b"a"*40
    db.close()


def test_no_real_transport():
    db = sqlite3.connect(":memory:")
    initialize(db)
    initialize_outcomes(db)
    with pytest.raises(ValueError):
        dispatch(db, KEY, RAW, SIG, None)
    assert db.execute("SELECT count(*) FROM broker_requests_0055").fetchone() == (0,)
    db.close()

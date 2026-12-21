import sqlite3
import pytest

from worker.retirement_broker_session_auth_lab_0055 import CLIENT_ID, authenticate_session, sign


def auth(conn, key, now, issued, counter, payload=b"abc"):
    return authenticate_session(
        conn,
        client_id=CLIENT_ID,
        issued_at=issued,
        counter=counter,
        payload=payload,
        signature=sign(CLIENT_ID, issued, counter, payload, key),
        key=key,
        now=now,
    )


def test_monotonic_counter_survives_reopen(tmp_path):
    db = tmp_path / "auth.db"
    key = b"k" * 32
    c = sqlite3.connect(db)
    assert auth(c, key, 1000, 1000, 1).counter == 1
    c.close()
    c = sqlite3.connect(db)
    assert auth(c, key, 1001, 1001, 2).counter == 2
    with pytest.raises(PermissionError, match="replay"):
        auth(c, key, 1002, 1002, 2)


def test_old_timestamp_rejected():
    c = sqlite3.connect(":memory:")
    key = b"k" * 32
    issued = 100
    sig = sign(CLIENT_ID, issued, 1, b"x", key)
    with pytest.raises(PermissionError, match="expired"):
        authenticate_session(c, client_id=CLIENT_ID, issued_at=issued, counter=1, payload=b"x", signature=sig, key=key, now=200)


def test_stale_clock_rejected_after_newer_message():
    c = sqlite3.connect(":memory:")
    key = b"k" * 32
    auth(c, key, 1000, 1000, 1)
    with pytest.raises(PermissionError, match="stale"):
        auth(c, key, 1000, 999, 2)


def test_modified_payload_rejected():
    c = sqlite3.connect(":memory:")
    key = b"k" * 32
    sig = sign(CLIENT_ID, 1000, 1, b"abc", key)
    with pytest.raises(PermissionError, match="signature"):
        authenticate_session(c, client_id=CLIENT_ID, issued_at=1000, counter=1, payload=b"abd", signature=sig, key=key, now=1000)

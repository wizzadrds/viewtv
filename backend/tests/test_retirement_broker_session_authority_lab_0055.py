import sqlite3
import pytest
from worker.retirement_broker_session_auth_lab_0055 import CLIENT_ID, authenticate_session, sign

def invoke(conn, counter=1, issued=1000):
    key=b"k"*32
    payload=b"payload"
    return authenticate_session(
        conn,
        client_id=CLIENT_ID,
        issued_at=issued,
        counter=counter,
        payload=payload,
        signature=sign(CLIENT_ID,issued,counter,payload,key),
        key=key,
        now=issued,
    )

def test_forces_and_verifies_synchronous_full():
    conn=sqlite3.connect(":memory:")
    conn.execute("PRAGMA synchronous=OFF")
    invoke(conn)
    assert conn.execute("PRAGMA synchronous").fetchone()==(2,)

def test_rejects_malformed_existing_schema():
    conn=sqlite3.connect(":memory:")
    conn.execute("CREATE TABLE broker_client_sessions_0055(client_id TEXT PRIMARY KEY NOT NULL,last_counter INTEGER NOT NULL,last_issued_at INTEGER NOT NULL,unexpected TEXT)")
    with pytest.raises(RuntimeError,match="schema"):
        invoke(conn)

def test_rejects_foreign_open_transaction():
    conn=sqlite3.connect(":memory:")
    conn.execute("CREATE TABLE unrelated(x INTEGER)")
    conn.execute("BEGIN")
    with pytest.raises(RuntimeError,match="transaction"):
        invoke(conn)

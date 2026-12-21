from __future__ import annotations

import hashlib
import hmac
import sqlite3
import time
from dataclasses import dataclass

DOMAIN = b"VIEWTV-0055-SESSION-AUTH\x00"
CLIENT_ID = "viewtv-docker"
MAX_SKEW_SECONDS = 30
_EXPECTED_COLUMNS = [
    ("client_id", "TEXT", 1, None, 1),
    ("last_counter", "INTEGER", 1, None, 0),
    ("last_issued_at", "INTEGER", 1, None, 0),
]


@dataclass(frozen=True)
class SessionAuth:
    client_id: str
    issued_at: int
    counter: int
    payload: bytes


def sign(client_id: str, issued_at: int, counter: int, payload: bytes, key: bytes) -> bytes:
    if client_id != CLIENT_ID:
        raise ValueError("client")
    if len(key) != 32:
        raise ValueError("key")
    if issued_at < 0 or counter < 0:
        raise ValueError("range")
    msg = (
        DOMAIN
        + client_id.encode("ascii")
        + b"\x00"
        + str(issued_at).encode("ascii")
        + b"\x00"
        + str(counter).encode("ascii")
        + b"\x00"
        + payload
    )
    return hmac.digest(key, msg, hashlib.sha256)


def _prepare_authority(conn: sqlite3.Connection) -> None:
    if conn.in_transaction:
        raise RuntimeError("transaction")
    conn.execute("PRAGMA synchronous=FULL")
    synchronous = conn.execute("PRAGMA synchronous").fetchone()
    if synchronous != (2,):
        raise RuntimeError("synchronous")
    conn.execute(
        """
        CREATE TABLE IF NOT EXISTS broker_client_sessions_0055 (
            client_id TEXT PRIMARY KEY NOT NULL,
            last_counter INTEGER NOT NULL,
            last_issued_at INTEGER NOT NULL
        )
        """
    )
    info = conn.execute("PRAGMA table_info(broker_client_sessions_0055)").fetchall()
    actual = [(row[1], row[2].upper(), row[3], row[4], row[5]) for row in info]
    if actual != _EXPECTED_COLUMNS:
        raise RuntimeError("schema")


def authenticate_session(
    conn: sqlite3.Connection,
    *,
    client_id: str,
    issued_at: int,
    counter: int,
    payload: bytes,
    signature: bytes,
    key: bytes,
    now: int | None = None,
) -> SessionAuth:
    if client_id != CLIENT_ID:
        raise PermissionError("client")
    if len(signature) != 32:
        raise PermissionError("signature")
    now = int(time.time()) if now is None else int(now)
    if abs(now - int(issued_at)) > MAX_SKEW_SECONDS:
        raise PermissionError("expired")
    expected = sign(client_id, issued_at, counter, payload, key)
    if not hmac.compare_digest(expected, signature):
        raise PermissionError("signature")

    _prepare_authority(conn)
    conn.execute("BEGIN IMMEDIATE")
    try:
        row = conn.execute(
            "SELECT last_counter,last_issued_at FROM broker_client_sessions_0055 WHERE client_id=?",
            (client_id,),
        ).fetchone()
        if row is not None:
            last_counter, last_issued_at = row
            if issued_at < last_issued_at:
                raise PermissionError("stale")
            if counter <= last_counter:
                raise PermissionError("replay")
            conn.execute(
                "UPDATE broker_client_sessions_0055 SET last_counter=?,last_issued_at=? WHERE client_id=?",
                (counter, issued_at, client_id),
            )
        else:
            conn.execute(
                "INSERT INTO broker_client_sessions_0055(client_id,last_counter,last_issued_at) VALUES(?,?,?)",
                (client_id, counter, issued_at),
            )
        conn.commit()
    except Exception:
        conn.rollback()
        raise

    return SessionAuth(client_id, issued_at, counter, payload)

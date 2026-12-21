from __future__ import annotations

import hashlib
import hmac
import sqlite3
from dataclasses import dataclass

DOMAIN = b"VIEWTV-0055-CLIENT-AUTH\x00"
CLIENT_ID = "viewtv-docker"
MAX_NONCE = 64
MAX_FRAME = 546


@dataclass(frozen=True)
class AuthenticatedClient:
    client_id: str
    frame: bytes


def _db(conn: sqlite3.Connection) -> None:
    conn.execute(
        """
        CREATE TABLE IF NOT EXISTS broker_client_nonces_0055 (
            client_id TEXT NOT NULL,
            nonce BLOB NOT NULL,
            PRIMARY KEY (client_id, nonce)
        )
        """
    )


def sign(client_id: str, nonce: bytes, frame: bytes, key: bytes) -> bytes:
    if client_id != CLIENT_ID:
        raise ValueError("client")
    if not (16 <= len(nonce) <= MAX_NONCE):
        raise ValueError("nonce")
    if not (35 <= len(frame) <= MAX_FRAME):
        raise ValueError("frame")
    if len(key) != 32:
        raise ValueError("key")
    msg = DOMAIN + client_id.encode("ascii") + b"\x00" + nonce + b"\x00" + frame
    return hmac.digest(key, msg, hashlib.sha256)


def authenticate_once(
    conn: sqlite3.Connection,
    *,
    client_id: str,
    nonce: bytes,
    frame: bytes,
    signature: bytes,
    allowed_keys: dict[str, bytes],
) -> AuthenticatedClient:
    if client_id != CLIENT_ID:
        raise PermissionError("client")
    key = allowed_keys.get(client_id)
    if key is None or len(key) != 32:
        raise PermissionError("key")
    if not (16 <= len(nonce) <= MAX_NONCE):
        raise ValueError("nonce")
    if not (35 <= len(frame) <= MAX_FRAME):
        raise ValueError("frame")
    if len(signature) != 32:
        raise PermissionError("signature")

    expected = sign(client_id, nonce, frame, key)
    if not hmac.compare_digest(expected, signature):
        raise PermissionError("signature")

    _db(conn)
    conn.execute("BEGIN IMMEDIATE")
    try:
        exists = conn.execute(
            "SELECT 1 FROM broker_client_nonces_0055 WHERE client_id=? AND nonce=?",
            (client_id, nonce),
        ).fetchone()
        if exists:
            raise PermissionError("replay")
        conn.execute(
            "INSERT INTO broker_client_nonces_0055(client_id,nonce) VALUES(?,?)",
            (client_id, nonce),
        )
        conn.commit()
    except Exception:
        conn.rollback()
        raise

    return AuthenticatedClient(client_id=client_id, frame=frame)

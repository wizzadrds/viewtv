from __future__ import annotations

import sqlite3

from worker.retirement_broker_tcp_transport_lab_0055 import recv_packet
from worker.retirement_broker_session_auth_lab_0055 import authenticate_session
import hashlib
import hmac
from worker.retirement_broker_frame_lab_0055 import decode


def receive_authenticated_command(
    sock,
    conn: sqlite3.Connection,
    *,
    client_id: str,
    issued_at: int,
    counter: int,
    signature: bytes,
    session_key: bytes,
    frame_key: bytes,
    now: int,
    timeout: float = 5.0,
):
    packet = recv_packet(sock, timeout)
    session = authenticate_session(
        conn,
        client_id=client_id,
        issued_at=issued_at,
        counter=counter,
        payload=packet.payload,
        signature=signature,
        key=session_key,
        now=now,
    )
    raw, frame_signature = decode(session.payload)
    expected = hmac.digest(frame_key, b"VIEWTV-0055\x00" + raw, hashlib.sha256)
    if not hmac.compare_digest(expected, frame_signature):
        raise ValueError("frame signature")
    return raw

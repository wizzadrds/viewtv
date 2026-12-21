from __future__ import annotations

import hashlib
import hmac
import sqlite3
from dataclasses import dataclass

from worker.retirement_broker_tcp_transport_lab_0055 import recv_packet
from worker.retirement_broker_session_auth_lab_0055 import authenticate_session
from worker.retirement_broker_frame_lab_0055 import decode
from worker.retirement_broker_wire_lab_0055 import decode_wire
from worker.retirement_broker_envelope_lab_0055 import parse_command


@dataclass(frozen=True)
class AuthorizedCommand:
    operation: str
    target: str
    request_id: str


def receive_authenticated_command(
    sock,
    conn: sqlite3.Connection,
    *,
    session_key: bytes,
    frame_key: bytes,
    now: int,
    timeout: float = 5.0,
) -> AuthorizedCommand:
    packet = recv_packet(sock, timeout)
    wire = decode_wire(packet.payload)
    session = authenticate_session(
        conn,
        client_id=wire.client_id,
        issued_at=wire.issued_at,
        counter=wire.counter,
        payload=wire.frame,
        signature=wire.signature,
        key=session_key,
        now=now,
    )
    raw, frame_signature = decode(session.payload)
    expected = hmac.digest(frame_key, b"VIEWTV-0055\x00" + raw, hashlib.sha256)
    if not hmac.compare_digest(expected, frame_signature):
        raise ValueError("frame signature")
    operation, target, request_id = parse_command(raw)
    return AuthorizedCommand(operation, target, request_id)

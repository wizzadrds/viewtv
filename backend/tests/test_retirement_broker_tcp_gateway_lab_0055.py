import hmac
import sqlite3
import socket

import pytest

from worker.retirement_broker_client_lab_0055 import build_frame
from worker.retirement_broker_session_auth_lab_0055 import CLIENT_ID, sign
from worker.retirement_broker_tcp_transport_lab_0055 import send_packet
from worker.retirement_broker_tcp_gateway_lab_0055 import receive_authenticated_command


def make_pair(payload, *, issued=1000, counter=1, session_key=b"s"*32):
    a, b = socket.socketpair()
    sig = sign(CLIENT_ID, issued, counter, payload, session_key)
    send_packet(a, payload, 0.5)
    return a, b, sig


def test_end_to_end_authenticated_frame():
    frame_key = b"k" * 32
    raw = b'{"operation":"START","request_id":"11111111111111111111111111111111","hash":"0123456789abcdef0123456789abcdef01234567"}'
    frame = build_frame(raw, frame_key)
    a, b, sig = make_pair(frame)
    try:
        conn = sqlite3.connect(":memory:")
        got = receive_authenticated_command(
            b,
            conn,
            client_id=CLIENT_ID,
            issued_at=1000,
            counter=1,
            signature=sig,
            session_key=b"s"*32,
            frame_key=frame_key,
            now=1000,
            timeout=0.5,
        )
        assert got == raw
    finally:
        a.close(); b.close()


def test_replay_blocked_before_frame_reuse():
    frame_key = b"k" * 32
    raw = b'{"operation":"STOP","request_id":"22222222222222222222222222222222","hash":"0123456789abcdef0123456789abcdef01234567"}'
    frame = build_frame(raw, frame_key)
    conn = sqlite3.connect(":memory:")

    a, b, sig = make_pair(frame)
    try:
        assert receive_authenticated_command(
            b, conn, client_id=CLIENT_ID, issued_at=1000, counter=1, signature=sig,
            session_key=b"s"*32, frame_key=frame_key, now=1000, timeout=0.5,
        ) == raw
    finally:
        a.close(); b.close()

    a, b, sig = make_pair(frame)
    try:
        with pytest.raises(PermissionError, match="replay"):
            receive_authenticated_command(
                b, conn, client_id=CLIENT_ID, issued_at=1000, counter=1, signature=sig,
                session_key=b"s"*32, frame_key=frame_key, now=1000, timeout=0.5,
            )
    finally:
        a.close(); b.close()


def test_bad_session_signature_rejected_before_frame_decode():
    frame_key = b"k" * 32
    raw = b'{"operation":"START","request_id":"33333333333333333333333333333333","hash":"0123456789abcdef0123456789abcdef01234567"}'
    frame = build_frame(raw, frame_key)
    a, b, sig = make_pair(frame)
    bad = bytes([sig[0] ^ 1]) + sig[1:]
    try:
        with pytest.raises(PermissionError, match="signature"):
            receive_authenticated_command(
                b, sqlite3.connect(":memory:"), client_id=CLIENT_ID, issued_at=1000, counter=1,
                signature=bad, session_key=b"s"*32, frame_key=frame_key, now=1000, timeout=0.5,
            )
    finally:
        a.close(); b.close()


def test_bad_frame_hmac_rejected_after_session_auth():
    frame_key = b"k" * 32
    raw = b'{"operation":"START","request_id":"44444444444444444444444444444444","hash":"0123456789abcdef0123456789abcdef01234567"}'
    frame = bytearray(build_frame(raw, frame_key))
    frame[-1] ^= 1
    frame = bytes(frame)
    a, b, sig = make_pair(frame)
    try:
        with pytest.raises(ValueError):
            receive_authenticated_command(
                b, sqlite3.connect(":memory:"), client_id=CLIENT_ID, issued_at=1000, counter=1,
                signature=sig, session_key=b"s"*32, frame_key=frame_key, now=1000, timeout=0.5,
            )
    finally:
        a.close(); b.close()

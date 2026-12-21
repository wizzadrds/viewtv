import sqlite3
import socket
import pytest

from worker.retirement_broker_client_lab_0055 import build_frame
from worker.retirement_broker_session_auth_lab_0055 import CLIENT_ID, sign
from worker.retirement_broker_tcp_transport_lab_0055 import send_packet
from worker.retirement_broker_tcp_gateway_lab_0055 import receive_authenticated_command, AuthorizedCommand
from worker.retirement_broker_wire_lab_0055 import encode_wire


def packet(raw, *, issued=1000, counter=1, session_key=b"s"*32, frame_key=b"k"*32):
    frame=build_frame(raw,frame_key)
    sig=sign(CLIENT_ID,issued,counter,frame,session_key)
    return encode_wire(client_id=CLIENT_ID,issued_at=issued,counter=counter,signature=sig,frame=frame)


def run_once(conn, payload, *, now=1000, session_key=b"s"*32, frame_key=b"k"*32):
    a,b=socket.socketpair()
    try:
        send_packet(a,payload,0.5)
        return receive_authenticated_command(b,conn,session_key=session_key,frame_key=frame_key,now=now,timeout=0.5)
    finally:
        a.close(); b.close()


def test_end_to_end_authenticated_wire():
    raw=b'{"operation":"START","request_id":"11111111111111111111111111111111","hash":"0123456789abcdef0123456789abcdef01234567"}'
    assert run_once(sqlite3.connect(":memory:"),packet(raw))==AuthorizedCommand("START","0123456789abcdef0123456789abcdef01234567","11111111111111111111111111111111")


def test_replay_blocked_from_wire():
    raw=b'{"operation":"STOP","request_id":"22222222222222222222222222222222","hash":"0123456789abcdef0123456789abcdef01234567"}'
    conn=sqlite3.connect(":memory:")
    p=packet(raw)
    assert run_once(conn,p)==AuthorizedCommand("STOP","0123456789abcdef0123456789abcdef01234567","22222222222222222222222222222222")
    with pytest.raises(PermissionError,match="replay"):
        run_once(conn,p)


def test_wrong_session_signature_rejected_from_wire():
    raw=b'{"operation":"START","request_id":"33333333333333333333333333333333","hash":"0123456789abcdef0123456789abcdef01234567"}'
    p=bytearray(packet(raw))
    # Signature begins after version/client-len/timestamp/counter = 18 bytes.
    p[18] ^= 1
    with pytest.raises(PermissionError,match="signature"):
        run_once(sqlite3.connect(":memory:"),bytes(p))


def test_bad_frame_hmac_rejected_from_wire():
    raw=b'{"operation":"START","request_id":"44444444444444444444444444444444","hash":"0123456789abcdef0123456789abcdef01234567"}'
    frame=bytearray(build_frame(raw,b"k"*32))
    frame[-1]^=1
    frame=bytes(frame)
    sig=sign(CLIENT_ID,1000,1,frame,b"s"*32)
    p=encode_wire(client_id=CLIENT_ID,issued_at=1000,counter=1,signature=sig,frame=frame)
    with pytest.raises(ValueError,match="frame signature"):
        run_once(sqlite3.connect(":memory:"),p)

import sqlite3
import socket
import pytest

from worker.retirement_broker_client_lab_0055 import build_frame
from worker.retirement_broker_session_auth_lab_0055 import CLIENT_ID, sign
from worker.retirement_broker_tcp_transport_lab_0055 import send_packet
from worker.retirement_broker_tcp_gateway_lab_0055 import receive_authenticated_command, AuthorizedCommand
from worker.retirement_broker_wire_lab_0055 import encode_wire


def make_packet(raw, *, issued=1000, counter=1, session_key=b"s"*32, frame_key=b"k"*32):
    frame=build_frame(raw,frame_key)
    sig=sign(CLIENT_ID,issued,counter,frame,session_key)
    return encode_wire(client_id=CLIENT_ID,issued_at=issued,counter=counter,signature=sig,frame=frame)


def receive(conn,payload,*,now=1000):
    a,b=socket.socketpair()
    try:
        send_packet(a,payload,0.5)
        return receive_authenticated_command(
            b,conn,session_key=b"s"*32,frame_key=b"k"*32,now=now,timeout=0.5
        )
    finally:
        a.close(); b.close()


def test_returns_only_validated_command():
    raw=b'{"operation":"START","request_id":"11111111111111111111111111111111","hash":"ABCDEF0123456789ABCDEF0123456789ABCDEF01"}'
    got=receive(sqlite3.connect(":memory:"),make_packet(raw))
    assert got==AuthorizedCommand("START","abcdef0123456789abcdef0123456789abcdef01","11111111111111111111111111111111")


def test_unknown_operation_rejected_after_authentication():
    raw=b'{"operation":"PAUSE","request_id":"22222222222222222222222222222222","hash":"0123456789abcdef0123456789abcdef01234567"}'
    frame=build_frame.__globals__["encode"](raw, __import__("hmac").digest(b"k"*32,b"VIEWTV-0055\x00"+raw,"sha256"))
    sig=sign(CLIENT_ID,1000,1,frame,b"s"*32)
    payload=encode_wire(client_id=CLIENT_ID,issued_at=1000,counter=1,signature=sig,frame=frame)
    with pytest.raises(ValueError,match="Invalid operation"):
        receive(sqlite3.connect(":memory:"),payload)


def test_extra_field_rejected_after_authentication():
    raw=b'{"operation":"STOP","request_id":"33333333333333333333333333333333","hash":"0123456789abcdef0123456789abcdef01234567","extra":1}'
    frame=build_frame.__globals__["encode"](raw, __import__("hmac").digest(b"k"*32,b"VIEWTV-0055\x00"+raw,"sha256"))
    sig=sign(CLIENT_ID,1000,1,frame,b"s"*32)
    payload=encode_wire(client_id=CLIENT_ID,issued_at=1000,counter=1,signature=sig,frame=frame)
    with pytest.raises(ValueError,match="Invalid fields"):
        receive(sqlite3.connect(":memory:"),payload)


def test_bad_request_id_rejected_after_authentication():
    raw=b'{"operation":"STOP","request_id":"bad","hash":"0123456789abcdef0123456789abcdef01234567"}'
    frame=build_frame.__globals__["encode"](raw, __import__("hmac").digest(b"k"*32,b"VIEWTV-0055\x00"+raw,"sha256"))
    sig=sign(CLIENT_ID,1000,1,frame,b"s"*32)
    payload=encode_wire(client_id=CLIENT_ID,issued_at=1000,counter=1,signature=sig,frame=frame)
    with pytest.raises(ValueError,match="Invalid request id"):
        receive(sqlite3.connect(":memory:"),payload)

import pytest
from worker.retirement_broker_wire_lab_0055 import encode_wire, decode_wire, HEADER, VERSION

def test_wire_round_trip():
    sig=b"s"*32
    frame=b"f"*35
    raw=encode_wire(client_id="viewtv-docker",issued_at=1000,counter=7,signature=sig,frame=frame)
    msg=decode_wire(raw)
    assert (msg.client_id,msg.issued_at,msg.counter,msg.signature,msg.frame)==("viewtv-docker",1000,7,sig,frame)

def test_wire_rejects_trailing_byte():
    raw=encode_wire(client_id="viewtv-docker",issued_at=1,counter=1,signature=b"s"*32,frame=b"f"*35)
    with pytest.raises(ValueError,match="length"):
        decode_wire(raw+b"x")

def test_wire_rejects_wrong_version():
    raw=bytearray(encode_wire(client_id="viewtv-docker",issued_at=1,counter=1,signature=b"s"*32,frame=b"f"*35))
    raw[0]=2
    with pytest.raises(ValueError,match="version"):
        decode_wire(bytes(raw))

def test_wire_rejects_non_ascii_client():
    raw=bytearray(encode_wire(client_id="viewtv-docker",issued_at=1,counter=1,signature=b"s"*32,frame=b"f"*35))
    raw[HEADER.size]=0xff
    with pytest.raises(ValueError,match="client"):
        decode_wire(bytes(raw))

import pytest
from worker.retirement_broker_wire_lab_0055 import encode_wire, decode_wire, MAX_CLIENT_ID, MAX_FRAME


def test_maximum_sizes_round_trip():
    client="c"*MAX_CLIENT_ID
    frame=b"f"*MAX_FRAME
    raw=encode_wire(client_id=client,issued_at=2**63-1,counter=2**63-1,signature=b"s"*32,frame=frame)
    msg=decode_wire(raw)
    assert msg.client_id==client
    assert msg.frame==frame
    assert msg.issued_at==2**63-1
    assert msg.counter==2**63-1


def test_empty_client_rejected():
    with pytest.raises(ValueError,match="client"):
        encode_wire(client_id="",issued_at=1,counter=1,signature=b"s"*32,frame=b"f"*35)


def test_short_frame_rejected():
    with pytest.raises(ValueError,match="frame"):
        encode_wire(client_id="viewtv-docker",issued_at=1,counter=1,signature=b"s"*32,frame=b"f"*34)


def test_long_frame_rejected():
    with pytest.raises(ValueError,match="frame"):
        encode_wire(client_id="viewtv-docker",issued_at=1,counter=1,signature=b"s"*32,frame=b"f"*(MAX_FRAME+1))


def test_negative_values_rejected():
    with pytest.raises(ValueError,match="range"):
        encode_wire(client_id="viewtv-docker",issued_at=-1,counter=1,signature=b"s"*32,frame=b"f"*35)
    with pytest.raises(ValueError,match="range"):
        encode_wire(client_id="viewtv-docker",issued_at=1,counter=-1,signature=b"s"*32,frame=b"f"*35)

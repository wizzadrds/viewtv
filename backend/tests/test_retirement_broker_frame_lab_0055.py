import pytest
from worker.retirement_broker_frame_lab_0055 import encode,decode

@pytest.mark.parametrize("size",[1,128,512])
def test_roundtrip(size):
    raw=b"x"*size
    sig=b"s"*32
    assert decode(encode(raw,sig))==(raw,sig)

@pytest.mark.parametrize("frame",[b"",b"\x00\x00"+b"s"*32,b"\x02\x01"+b"x"*513+b"s"*32,b"\x00\x01"+b"x"+b"s"*32+b"z",b"\x00\x02"+b"x"+b"s"*32])
def test_invalid(frame):
    with pytest.raises(ValueError):
        decode(frame)

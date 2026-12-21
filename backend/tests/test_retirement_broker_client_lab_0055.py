import json
import hmac
import pytest
from worker.retirement_broker_client_lab_0055 import build_frame
from worker.retirement_broker_frame_lab_0055 import decode

@pytest.mark.parametrize("op", ["START", "STOP"])
def test_frame(op):
    raw=json.dumps(dict(operation=op,hash="a"*40,request_id="b"*32)).encode()
    payload, signature=decode(build_frame(raw,b"k"*32))
    assert payload==raw
    assert signature==hmac.digest(b"k"*32,b"VIEWTV-0055\x00"+raw,"sha256")

def test_bad_key():
    with pytest.raises(ValueError):
        build_frame(b"{}",b"k")

def test_bad_command():
    with pytest.raises(ValueError):
        build_frame(b"{}",b"k"*32)

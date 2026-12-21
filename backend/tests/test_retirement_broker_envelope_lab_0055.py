import json
import pytest
from worker.retirement_broker_envelope_lab_0055 import parse_command

def envelope(**changes):
    return json.dumps(dict(operation="START", hash="A"*40, request_id="b"*32) | changes).encode()

def test_valid():
    assert parse_command(envelope()) == ("START", "a"*40, "b"*32)

@pytest.mark.parametrize("changes", [
    {"operation":"DELETE"}, {"operation":"start"}, {"hash":"all"},
    {"hash":"a"*39}, {"hash":"a"*40+"|"+ "b"*40},
    {"request_id":None}, {"request_id":"b"*31}, {"extra":True},
    {"hash":123}, {"operation":[]},
])
def test_reject(changes):
    with pytest.raises(ValueError):
        parse_command(envelope(**changes))

@pytest.mark.parametrize("raw", [b"[]", b"{}", b"x"*513, b'{"operation":"START","operation":"STOP"}'])
def test_bad_raw(raw):
    with pytest.raises(ValueError):
        parse_command(raw)

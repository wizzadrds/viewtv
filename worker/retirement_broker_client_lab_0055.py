"""Offline transport client: builds authenticated frames, no network side effects."""
import hmac
from worker.retirement_broker_envelope_lab_0055 import parse_command
from worker.retirement_broker_frame_lab_0055 import encode

def build_frame(raw: bytes, key: bytes) -> bytes:
    if type(key) is not bytes or len(key) < 32:
        raise ValueError("Invalid key")
    parse_command(raw)
    return encode(raw, hmac.digest(key, b"VIEWTV-0055\x00" + raw, "sha256"))

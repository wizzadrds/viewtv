from __future__ import annotations

import hashlib
import hmac
import json

from worker.retirement_broker_tcp_gateway_lab_0055 import AuthorizedCommand
from worker.retirement_broker_gateway_lab_0055 import submit


def dispatch_authorized(lab, command: AuthorizedCommand, internal_key: bytes):
    if type(command) is not AuthorizedCommand:
        raise TypeError("AuthorizedCommand required")
    if type(internal_key) is not bytes or len(internal_key) != 32:
        raise ValueError("internal key")
    raw = json.dumps(
        {
            "operation": command.operation,
            "hash": command.target,
            "request_id": command.request_id,
        },
        separators=(",", ":"),
        sort_keys=True,
    ).encode("ascii")
    signature = hmac.digest(internal_key, b"VIEWTV-0055\x00" + raw, hashlib.sha256)
    return submit(lab, internal_key, raw, signature)

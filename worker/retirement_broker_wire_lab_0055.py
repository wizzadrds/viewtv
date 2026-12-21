from __future__ import annotations

import struct
from dataclasses import dataclass

VERSION = 1
MAX_CLIENT_ID = 32
MAX_FRAME = 546
HEADER = struct.Struct("!BBQQ32sH")


@dataclass(frozen=True)
class WireMessage:
    client_id: str
    issued_at: int
    counter: int
    signature: bytes
    frame: bytes


def encode_wire(*, client_id: str, issued_at: int, counter: int, signature: bytes, frame: bytes) -> bytes:
    try:
        client_raw = client_id.encode("ascii")
    except UnicodeEncodeError as exc:
        raise ValueError("client") from exc
    if not (1 <= len(client_raw) <= MAX_CLIENT_ID):
        raise ValueError("client")
    if issued_at < 0 or counter < 0:
        raise ValueError("range")
    if len(signature) != 32:
        raise ValueError("signature")
    if not (35 <= len(frame) <= MAX_FRAME):
        raise ValueError("frame")
    return HEADER.pack(VERSION, len(client_raw), issued_at, counter, signature, len(frame)) + client_raw + frame


def decode_wire(packet: bytes) -> WireMessage:
    if not isinstance(packet, bytes) or len(packet) < HEADER.size + 1 + 35:
        raise ValueError("packet")
    version, client_len, issued_at, counter, signature, frame_len = HEADER.unpack(packet[:HEADER.size])
    if version != VERSION:
        raise ValueError("version")
    if not (1 <= client_len <= MAX_CLIENT_ID):
        raise ValueError("client")
    if not (35 <= frame_len <= MAX_FRAME):
        raise ValueError("frame")
    expected = HEADER.size + client_len + frame_len
    if len(packet) != expected:
        raise ValueError("length")
    client_raw = packet[HEADER.size:HEADER.size + client_len]
    frame = packet[HEADER.size + client_len:]
    try:
        client_id = client_raw.decode("ascii")
    except UnicodeDecodeError as exc:
        raise ValueError("client") from exc
    return WireMessage(client_id, issued_at, counter, signature, frame)

from __future__ import annotations

import socket
import struct
from dataclasses import dataclass

MAX_PACKET = 1024
HEADER = struct.Struct("!I")


@dataclass(frozen=True)
class Packet:
    payload: bytes


def encode_packet(payload: bytes) -> bytes:
    if not payload or len(payload) > MAX_PACKET:
        raise ValueError("payload")
    return HEADER.pack(len(payload)) + payload


def recv_exact(sock: socket.socket, size: int) -> bytes:
    if size < 0:
        raise ValueError("size")
    out = bytearray()
    while len(out) < size:
        chunk = sock.recv(size - len(out))
        if not chunk:
            raise EOFError("truncated")
        out += chunk
    return bytes(out)


def recv_packet(sock: socket.socket, timeout: float = 5.0) -> Packet:
    if timeout <= 0 or timeout > 5.0:
        raise ValueError("timeout")
    previous = sock.gettimeout()
    sock.settimeout(timeout)
    try:
        raw_len = recv_exact(sock, HEADER.size)
        (length,) = HEADER.unpack(raw_len)
        if length < 1 or length > MAX_PACKET:
            raise ValueError("length")
        payload = recv_exact(sock, length)
        return Packet(payload)
    finally:
        sock.settimeout(previous)


def send_packet(sock: socket.socket, payload: bytes, timeout: float = 5.0) -> None:
    if timeout <= 0 or timeout > 5.0:
        raise ValueError("timeout")
    packet = encode_packet(payload)
    previous = sock.gettimeout()
    sock.settimeout(timeout)
    try:
        sock.sendall(packet)
    finally:
        sock.settimeout(previous)

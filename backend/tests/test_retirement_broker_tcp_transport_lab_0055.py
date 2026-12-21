import socket
import struct
import threading
import time

import pytest

from worker.retirement_broker_tcp_transport_lab_0055 import (
    MAX_PACKET,
    encode_packet,
    recv_packet,
    send_packet,
)


def test_round_trip_socketpair():
    a, b = socket.socketpair()
    try:
        send_packet(a, b"hello", 0.5)
        assert recv_packet(b, 0.5).payload == b"hello"
    finally:
        a.close(); b.close()


def test_rejects_oversize_before_send():
    with pytest.raises(ValueError, match="payload"):
        encode_packet(b"x" * (MAX_PACKET + 1))


def test_rejects_declared_oversize_without_body():
    a, b = socket.socketpair()
    try:
        a.sendall(struct.pack("!I", MAX_PACKET + 1))
        with pytest.raises(ValueError, match="length"):
            recv_packet(b, 0.5)
    finally:
        a.close(); b.close()


def test_truncated_body_rejected():
    a, b = socket.socketpair()
    try:
        a.sendall(struct.pack("!I", 5) + b"ab")
        a.close()
        with pytest.raises(EOFError, match="truncated"):
            recv_packet(b, 0.5)
    finally:
        b.close()


def test_total_read_timeout():
    a, b = socket.socketpair()
    try:
        start = time.monotonic()
        with pytest.raises(socket.timeout):
            recv_packet(b, 0.15)
        elapsed = time.monotonic() - start
        assert 0.10 <= elapsed <= 0.8
    finally:
        a.close(); b.close()


def test_partial_header_then_timeout():
    a, b = socket.socketpair()
    try:
        a.sendall(b"\x00\x00")
        with pytest.raises(socket.timeout):
            recv_packet(b, 0.15)
    finally:
        a.close(); b.close()


def test_peer_can_recover_after_bad_connection():
    a1, b1 = socket.socketpair()
    try:
        a1.sendall(struct.pack("!I", MAX_PACKET + 50))
        with pytest.raises(ValueError):
            recv_packet(b1, 0.2)
    finally:
        a1.close(); b1.close()

    a2, b2 = socket.socketpair()
    try:
        send_packet(a2, b"next", 0.5)
        assert recv_packet(b2, 0.5).payload == b"next"
    finally:
        a2.close(); b2.close()

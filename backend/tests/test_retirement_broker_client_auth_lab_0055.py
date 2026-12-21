import sqlite3
import pytest

from worker.retirement_broker_client_auth_lab_0055 import (
    CLIENT_ID,
    authenticate_once,
    sign,
)


def test_authenticates_exact_client_and_blocks_replay():
    conn = sqlite3.connect(":memory:")
    key = b"k" * 32
    nonce = b"n" * 16
    frame = b"x" * 35
    sig = sign(CLIENT_ID, nonce, frame, key)
    got = authenticate_once(
        conn,
        client_id=CLIENT_ID,
        nonce=nonce,
        frame=frame,
        signature=sig,
        allowed_keys={CLIENT_ID: key},
    )
    assert got.client_id == CLIENT_ID
    assert got.frame == frame
    with pytest.raises(PermissionError, match="replay"):
        authenticate_once(
            conn,
            client_id=CLIENT_ID,
            nonce=nonce,
            frame=frame,
            signature=sig,
            allowed_keys={CLIENT_ID: key},
        )


def test_rejects_unknown_client_before_acceptance():
    conn = sqlite3.connect(":memory:")
    key = b"k" * 32
    with pytest.raises(PermissionError, match="client"):
        authenticate_once(
            conn,
            client_id="other",
            nonce=b"n" * 16,
            frame=b"x" * 35,
            signature=b"s" * 32,
            allowed_keys={CLIENT_ID: key},
        )


def test_rejects_wrong_key_signature():
    conn = sqlite3.connect(":memory:")
    nonce = b"n" * 16
    frame = b"x" * 35
    sig = sign(CLIENT_ID, nonce, frame, b"a" * 32)
    with pytest.raises(PermissionError, match="signature"):
        authenticate_once(
            conn,
            client_id=CLIENT_ID,
            nonce=nonce,
            frame=frame,
            signature=sig,
            allowed_keys={CLIENT_ID: b"b" * 32},
        )


def test_rejects_modified_frame():
    conn = sqlite3.connect(":memory:")
    key = b"k" * 32
    nonce = b"n" * 16
    frame = b"x" * 35
    sig = sign(CLIENT_ID, nonce, frame, key)
    with pytest.raises(PermissionError, match="signature"):
        authenticate_once(
            conn,
            client_id=CLIENT_ID,
            nonce=nonce,
            frame=b"y" + frame[1:],
            signature=sig,
            allowed_keys={CLIENT_ID: key},
        )

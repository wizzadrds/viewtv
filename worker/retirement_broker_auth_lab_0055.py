"""Offline authentication and durable replay fence; no network or torrent operations."""
import hashlib
import hmac
import sqlite3

from worker.retirement_broker_envelope_lab_0055 import parse_command


def admit(db: sqlite3.Connection, key: bytes, raw: bytes, signature: bytes, *, custody=False):
    if not isinstance(key, bytes) or len(key) < 32:
        raise ValueError("Invalid key")
    if not isinstance(raw, bytes) or len(raw) > 512:
        raise ValueError("Invalid envelope")
    expected = hmac.digest(key, b"VIEWTV-0055\x00" + raw, hashlib.sha256)
    if not isinstance(signature, bytes) or not hmac.compare_digest(expected, signature):
        raise ValueError("Authentication failed")
    op, target, request = parse_command(raw)
    if db.in_transaction:
        raise ValueError("Unexpected transaction")
    db.execute("BEGIN IMMEDIATE")
    try:
        if custody and op == "START":
            from worker.retirement_broker_custody_lab_0055 import inspect_custody
            if inspect_custody(db, raw)["start_blocked"]:
                raise ValueError("Custody blocks START")
            db.execute("INSERT INTO inicios_qbit_0046(hash,estado) VALUES (?,?)", (target,"pendiente"))
        # Conservative lab fence: no second command for a previously admitted hash.
        if db.execute("SELECT 1 FROM broker_requests_0055 WHERE target=?", (target,)).fetchone():
            raise sqlite3.IntegrityError("Hash requires manual reconciliation")
        db.execute("INSERT INTO broker_requests_0055 VALUES (?, ?, ?)", (request, op, target))
        db.commit()
    except BaseException:
        db.rollback()
        raise
    return op, target, request


def initialize(db: sqlite3.Connection):
    db.execute("CREATE TABLE broker_requests_0055 (request_id TEXT PRIMARY KEY NOT NULL, operation TEXT NOT NULL, target TEXT NOT NULL)")
    db.commit()

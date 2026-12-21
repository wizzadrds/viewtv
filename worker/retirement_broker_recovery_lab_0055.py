"""0055 isolated recovery journal; no production operations."""
import sqlite3

def initialize_outcomes(db):
    db.execute("CREATE TABLE broker_outcomes_0055 (request_id TEXT PRIMARY KEY NOT NULL, state TEXT NOT NULL CHECK(state IN ('acknowledged','uncertain')))")
    db.commit()

def record_outcome(db, request, state):
    if state not in ("acknowledged", "uncertain") or db.in_transaction:
        raise ValueError("Invalid outcome")
    with db:
        if db.execute("SELECT 1 FROM broker_requests_0055 WHERE request_id=?", (request,)).fetchone() is None:
            raise ValueError("Unknown request")
        db.execute("INSERT INTO broker_outcomes_0055 VALUES (?,?)", (request,state))

def recovery_state(db, request):
    row = db.execute("SELECT o.state FROM broker_requests_0055 r LEFT JOIN broker_outcomes_0055 o ON r.request_id=o.request_id WHERE r.request_id=?", (request,)).fetchone()
    if row is None:
        return "unknown"
    return row[0] or "uncertain"

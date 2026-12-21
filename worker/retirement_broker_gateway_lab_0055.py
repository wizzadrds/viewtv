"""Single custody-aware entry point for offline broker experiments."""
import sqlite3
import httpx
from worker.retirement_qbit_stop_lab_0038 import CustodiaQbitLab0038
from worker.retirement_broker_envelope_lab_0055 import parse_command
from worker.retirement_broker_stop_bridge_lab_0055 import stop_custodied
from worker.retirement_broker_integrated_lab_0055 import execute

def submit(lab, key, raw, signature):
    if type(lab) is not CustodiaQbitLab0038 or type(lab.qbit._transport) is not httpx.MockTransport:
        raise ValueError("Only existing custody lab")
    lab._check()
    op, _, _ = parse_command(raw)
    if op == "STOP":
        return stop_custodied(lab,key,raw,signature)
    with sqlite3.connect(lab.db) as db:
        db.execute("PRAGMA synchronous=FULL")
        return execute(db,key,raw,signature,lab.qbit._transport)

"""Bridge to the existing exact-hash custody lab; no production transport."""
import sqlite3
from worker.retirement_qbit_stop_lab_0038 import CustodiaQbitLab0038
from worker.retirement_broker_auth_lab_0055 import admit
from worker.retirement_broker_envelope_lab_0055 import parse_command
from worker.retirement_broker_recovery_lab_0055 import record_outcome
import httpx

def stop_custodied(lab, key, raw, signature):
    if type(lab) is not CustodiaQbitLab0038 or type(lab.qbit._transport) is not httpx.MockTransport:
        raise ValueError("Only existing custody lab")
    op, target, request = parse_command(raw)
    if op != "STOP":
        raise ValueError("STOP required")
    with lab._tx() as db:
        rows = db.execute("SELECT descarga FROM custodia WHERE hash=? AND estado='registrada'", (target,)).fetchall()
        if len(rows) != 1:
            raise ValueError("Exact registered custody required")
    lab._check()
    with sqlite3.connect(lab.db) as db:
        db.execute("PRAGMA synchronous=FULL")
        db.execute("SELECT request_id,state FROM broker_outcomes_0055 LIMIT 0")
        admit(db,key,raw,signature,custody=True)
        try:
            lab.ordenar_stop(rows[0][0])
            result = lab.observar(rows[0][0])
        except Exception:
            record_outcome(db,request,"uncertain")
            raise
        record_outcome(db,request,"acknowledged")
        return result

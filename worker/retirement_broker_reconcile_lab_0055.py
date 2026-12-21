"""Read-only reconciliation of existing custody evidence, never releases a fence."""
from worker.retirement_broker_recovery_lab_0055 import recovery_state

def reconcile_stop(db, request):
    row = db.execute("SELECT operation,target FROM broker_requests_0055 WHERE request_id=?", (request,)).fetchone()
    if row is None or row[0] != "STOP":
        raise ValueError("Unknown STOP request")
    states = db.execute("SELECT estado FROM custodia WHERE lower(hash)=?", (row[1],)).fetchall()
    return {
        "response": recovery_state(db, request),
        "custody_observed": states == [("parada_observada",)],
        "release_authorized": False,
        "deletion_authorized": False,
    }

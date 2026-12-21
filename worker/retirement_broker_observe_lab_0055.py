"""Fresh STOP observation through the existing offline custody authority."""
import sqlite3
import httpx
from worker.retirement_qbit_stop_lab_0038 import CustodiaQbitLab0038
from worker.retirement_broker_reconcile_lab_0055 import reconcile_stop

def observe_stop(lab, request):
    if type(lab) is not CustodiaQbitLab0038 or type(lab.qbit._transport) is not httpx.MockTransport:
        raise ValueError("Only custody lab")
    with lab._tx() as db:
        row=db.execute("SELECT target FROM broker_requests_0055 WHERE request_id=? AND operation='STOP'",(request,)).fetchone()
        if row is None:
            raise ValueError("Unknown STOP")
        targets=db.execute("SELECT descarga FROM custodia WHERE hash=?",(row[0],)).fetchall()
        if len(targets)!=1:
            raise ValueError("Exact custody required")
    lab.observar(targets[0][0])
    with lab._tx() as db:
        return reconcile_stop(db,request)

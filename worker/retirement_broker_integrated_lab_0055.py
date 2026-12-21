"""0055 integrated offline execution with recovery outcomes."""
import httpx
from worker.retirement_broker_auth_lab_0055 import admit
from worker.retirement_broker_recovery_lab_0055 import record_outcome


def execute(db, key, raw, signature, transport):
    if type(transport) is not httpx.MockTransport:
        raise ValueError("Only mock transport is permitted")
    db.execute("SELECT request_id,state FROM broker_outcomes_0055 LIMIT 0")
    op, target, request = admit(db, key, raw, signature, custody=True)
    try:
        with httpx.Client(transport=transport, base_url="http://offline.invalid") as client:
            if op == "START":
                from worker.retirement_qbit_start_intent_lab_0046 import comprobar_inicio_0046
                db.execute("BEGIN IMMEDIATE")
                try:
                    comprobar_inicio_0046(db)
                    if db.execute("SELECT 1 FROM custodia WHERE lower(hash)=?", (target,)).fetchone():
                        raise ValueError("Custody changed before execution")
                    if db.execute("SELECT estado FROM inicios_qbit_0046 WHERE hash=?", (target,)).fetchone() != ("pendiente",):
                        raise ValueError("Missing pending intent")
                    response = client.post("/api/v2/torrents/start", data={"hashes": target})
                    response.raise_for_status()
                    db.execute("UPDATE inicios_qbit_0046 SET estado='confirmada' WHERE hash=?", (target,))
                    db.commit()
                except BaseException:
                    db.rollback()
                    raise
            else:
                response = client.post("/api/v2/torrents/stop", data={"hashes": target})
            response.raise_for_status()
    except Exception:
        record_outcome(db, request, "uncertain")
        raise
    record_outcome(db, request, "acknowledged")
    return request

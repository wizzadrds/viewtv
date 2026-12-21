"""Read-only lab custody check. Never grants execution or deletion authority."""
from worker.retirement_qbit_start_intent_lab_0046 import comprobar_inicio_0046, hubo_inicio_0046
from worker.retirement_broker_envelope_lab_0055 import parse_command


def inspect_custody(db, raw):
    op, target, request = parse_command(raw)
    comprobar_inicio_0046(db)
    rows = db.execute("SELECT estado FROM custodia WHERE lower(hash)=?", (target,)).fetchall()
    if len(rows) > 1:
        raise ValueError("Ambiguous custody")
    prior = hubo_inicio_0046(db, target)
    return {
        "custodied": bool(rows),
        "prior_start": prior,
        "start_blocked": bool(rows) or prior,
        "execution_authorized": False,
        "deletion_authorized": False,
    }

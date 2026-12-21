"""Legacy lab entry point: delegate to the custody-aware executor."""
from worker.retirement_broker_integrated_lab_0055 import execute


def dispatch(db, key, raw, signature, transport):
    return execute(db, key, raw, signature, transport)

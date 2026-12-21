from __future__ import annotations

from dataclasses import dataclass
from hashlib import sha256
import json


REQUIRED_INTENT = "AUTORIZO APPLY FIREWALL QBIT 0057"


@dataclass(frozen=True)
class OperatorIntent0057:
    phrase: str
    readiness_attestation: str
    rollback_verified: bool
    change_window_open: bool


@dataclass(frozen=True)
class OperatorIntentResult0057:
    authorized: bool
    blockers: tuple[str, ...]
    intent_hash: str | None


def evaluate_operator_intent(x: OperatorIntent0057) -> OperatorIntentResult0057:
    blockers = []
    if x.phrase != REQUIRED_INTENT:
        blockers.append("explicit_phrase_missing")
    if len(x.readiness_attestation) != 64:
        blockers.append("readiness_attestation_invalid")
    if not x.rollback_verified:
        blockers.append("rollback_not_verified")
    if not x.change_window_open:
        blockers.append("change_window_closed")
    if blockers:
        return OperatorIntentResult0057(False, tuple(blockers), None)

    payload = json.dumps(
        {
            "phrase": x.phrase,
            "readiness_attestation": x.readiness_attestation,
            "rollback_verified": x.rollback_verified,
            "change_window_open": x.change_window_open,
        },
        sort_keys=True,
        separators=(",", ":"),
    ).encode()
    return OperatorIntentResult0057(True, (), sha256(payload).hexdigest())


def require_operator_intent(x: OperatorIntent0057) -> str:
    result = evaluate_operator_intent(x)
    if not result.authorized or not result.intent_hash:
        raise RuntimeError("0057 operator intent blocked: " + ",".join(result.blockers))
    return result.intent_hash

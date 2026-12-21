from __future__ import annotations

from dataclasses import dataclass


REQUIRED_INTENT_0058 = "AUTORIZO ROTACION CREDENCIALES 0058"

ROTATION_ORDER_0058 = (
    "QBITTORRENT_PASSWORD",
    "QBITTORRENT_API_KEY",
    "JACKETT_API_KEY",
    "JELLYFIN_API_KEY",
    "TMDB_API_KEY",
    "JWT_SECRET",
)


@dataclass(frozen=True)
class RotationRunbook0058:
    inventory_names_only: bool
    source_map_ready: bool
    explicit_operator_intent: str
    rollback_ready: bool
    consumer_validation_ready: bool


@dataclass(frozen=True)
class RotationAuthorization0058:
    allowed: bool
    blockers: tuple[str, ...]


def evaluate_rotation_authorization(x: RotationRunbook0058) -> RotationAuthorization0058:
    blockers = []
    if not x.inventory_names_only:
        blockers.append("unsafe_inventory")
    if not x.source_map_ready:
        blockers.append("source_map_missing")
    if x.explicit_operator_intent != REQUIRED_INTENT_0058:
        blockers.append("explicit_rotation_intent_missing")
    if not x.rollback_ready:
        blockers.append("rollback_not_ready")
    if not x.consumer_validation_ready:
        blockers.append("consumer_validation_missing")
    return RotationAuthorization0058(not blockers, tuple(blockers))


def require_rotation_authorization(x: RotationRunbook0058) -> None:
    result = evaluate_rotation_authorization(x)
    if not result.allowed:
        raise RuntimeError("0058 rotation authorization blocked: " + ",".join(result.blockers))

from __future__ import annotations

from dataclasses import dataclass


SENSITIVE_KEYS = (
    "QBITTORRENT_API_KEY",
    "QBITTORRENT_PASSWORD",
    "JACKETT_API_KEY",
    "JELLYFIN_API_KEY",
    "JWT_SECRET",
    "TMDB_API_KEY",
)


@dataclass(frozen=True)
class RotationPlan0058:
    present_in_api: tuple[str, ...]
    present_in_worker: tuple[str, ...]
    consumers_restarted: bool
    old_values_revoked: bool
    validation_passed: bool


@dataclass(frozen=True)
class RotationDecision0058:
    ready_to_close: bool
    blockers: tuple[str, ...]


def evaluate_rotation(x: RotationPlan0058) -> RotationDecision0058:
    blockers = []
    expected = set(SENSITIVE_KEYS)
    if set(x.present_in_api) != expected:
        blockers.append("api_sensitive_key_inventory_mismatch")
    if set(x.present_in_worker) != expected:
        blockers.append("worker_sensitive_key_inventory_mismatch")
    if not x.consumers_restarted:
        blockers.append("consumers_not_restarted")
    if not x.old_values_revoked:
        blockers.append("old_values_not_revoked")
    if not x.validation_passed:
        blockers.append("post_rotation_validation_missing")
    return RotationDecision0058(not blockers, tuple(blockers))


def require_rotation_closed(x: RotationPlan0058) -> None:
    result = evaluate_rotation(x)
    if not result.ready_to_close:
        raise RuntimeError("0058 rotation blocked: " + ",".join(result.blockers))

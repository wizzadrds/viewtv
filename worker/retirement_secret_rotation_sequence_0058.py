from __future__ import annotations

from dataclasses import dataclass

ORDER = (
    "QBITTORRENT_PASSWORD",
    "QBITTORRENT_API_KEY",
    "JACKETT_API_KEY",
    "JELLYFIN_API_KEY",
    "TMDB_API_KEY",
    "JWT_SECRET",
)


@dataclass(frozen=True)
class RotationStepState0058:
    key: str
    rotated: bool
    propagated: bool
    validated: bool
    old_value_revoked: bool


@dataclass(frozen=True)
class SequenceDecision0058:
    complete: bool
    next_key: str | None
    blockers: tuple[str, ...]


def evaluate_sequence(states: tuple[RotationStepState0058, ...]) -> SequenceDecision0058:
    by_key = {s.key: s for s in states}
    blockers = []
    for key in ORDER:
        if key not in by_key:
            return SequenceDecision0058(False, key, ("state_missing",))
        s = by_key[key]
        step_blockers = []
        if not s.rotated:
            step_blockers.append("not_rotated")
        if not s.propagated:
            step_blockers.append("not_propagated")
        if not s.validated:
            step_blockers.append("not_validated")
        if not s.old_value_revoked:
            step_blockers.append("old_value_not_revoked")
        if step_blockers:
            blockers.extend(f"{key}:{b}" for b in step_blockers)
            return SequenceDecision0058(False, key, tuple(blockers))
    return SequenceDecision0058(True, None, ())

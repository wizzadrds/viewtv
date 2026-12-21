from __future__ import annotations

from dataclasses import dataclass


@dataclass(frozen=True)
class LiveState0056:
    qbit_running: bool
    webui_8080_listening: bool
    bittorrent_26338_listening: bool
    broad_rule_count: int
    expected_backup_present: bool


@dataclass(frozen=True)
class LiveDrift0056:
    clean: bool
    blockers: tuple[str, ...]


def evaluate_live(state: LiveState0056) -> LiveDrift0056:
    blockers = []
    if not state.qbit_running:
        blockers.append("qbit_not_running")
    if not state.webui_8080_listening:
        blockers.append("webui_8080_missing")
    if not state.bittorrent_26338_listening:
        blockers.append("bittorrent_26338_missing")
    if state.broad_rule_count != 4:
        blockers.append("broad_rule_count_drift")
    if not state.expected_backup_present:
        blockers.append("expected_backup_missing")
    return LiveDrift0056(clean=not blockers, blockers=tuple(blockers))


def require_live_clean(state: LiveState0056) -> None:
    result = evaluate_live(state)
    if not result.clean:
        raise RuntimeError("0056 live drift blocked: " + ",".join(result.blockers))

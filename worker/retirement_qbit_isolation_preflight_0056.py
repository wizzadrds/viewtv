from __future__ import annotations

from dataclasses import dataclass


@dataclass(frozen=True)
class Preflight0056:
    qbit_pid_present: bool
    webui_8080_global: bool
    bittorrent_26338_present: bool
    viewtv_routes: tuple[str, ...]
    broad_rule_count: int
    backup_present: bool


@dataclass(frozen=True)
class PreflightResult0056:
    ready_to_apply: bool
    blockers: tuple[str, ...]


def evaluate_preflight(p: Preflight0056) -> PreflightResult0056:
    blockers = []
    if not p.qbit_pid_present:
        blockers.append("qbit_not_running")
    if not p.webui_8080_global:
        blockers.append("unexpected_webui_state")
    if not p.bittorrent_26338_present:
        blockers.append("bittorrent_26338_missing")
    if p.viewtv_routes != (
        "http://host.docker.internal:8080",
        "http://host.docker.internal:8080",
    ):
        blockers.append("unexpected_viewtv_routes")
    if p.broad_rule_count != 4:
        blockers.append("unexpected_broad_rule_count")
    if not p.backup_present:
        blockers.append("firewall_backup_missing")
    return PreflightResult0056(not blockers, tuple(blockers))


def require_preflight(p: Preflight0056) -> None:
    result = evaluate_preflight(p)
    if not result.ready_to_apply:
        raise RuntimeError("0056 preflight blocked: " + ",".join(result.blockers))

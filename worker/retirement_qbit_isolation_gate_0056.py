from __future__ import annotations

from dataclasses import dataclass


@dataclass(frozen=True)
class QbitIsolationInventory0056:
    webui_port: int
    bittorrent_port: int
    webui_listens_all: bool
    viewtv_consumers: tuple[str, ...]
    broad_inbound_rules: int


@dataclass(frozen=True)
class IsolationDecision0056:
    ready: bool
    blockers: tuple[str, ...]


def evaluate(inv: QbitIsolationInventory0056) -> IsolationDecision0056:
    blockers = []
    if inv.webui_port != 8080:
        blockers.append("unexpected_webui_port")
    if inv.bittorrent_port != 26338:
        blockers.append("unexpected_bittorrent_port")
    if not inv.viewtv_consumers:
        blockers.append("no_viewtv_consumer")
    if any(url != "http://host.docker.internal:8080" for url in inv.viewtv_consumers):
        blockers.append("unexpected_viewtv_route")
    if inv.webui_listens_all:
        blockers.append("webui_not_restricted")
    if inv.broad_inbound_rules:
        blockers.append("broad_qbit_firewall_rules")
    return IsolationDecision0056(ready=not blockers, blockers=tuple(blockers))


def require_safe_plan(inv: QbitIsolationInventory0056) -> None:
    decision = evaluate(inv)
    if not decision.ready:
        raise RuntimeError("0056 blocked: " + ",".join(decision.blockers))

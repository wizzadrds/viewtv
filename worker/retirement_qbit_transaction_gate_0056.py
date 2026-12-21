from __future__ import annotations

from dataclasses import dataclass


@dataclass(frozen=True)
class TransactionChecks0056:
    new_rules_created: bool
    viewtv_8080_ok: bool
    bittorrent_26338_tcp_ok: bool
    bittorrent_26338_udp_ok: bool
    public_qbit_allow_absent: bool
    broad_rules_disabled: bool


@dataclass(frozen=True)
class TransactionDecision0056:
    commit: bool
    rollback: bool
    blockers: tuple[str, ...]


def decide(c: TransactionChecks0056) -> TransactionDecision0056:
    blockers = []
    if not c.new_rules_created:
        blockers.append("new_rules_not_created")
    if not c.viewtv_8080_ok:
        blockers.append("viewtv_8080_failed")
    if not c.bittorrent_26338_tcp_ok:
        blockers.append("bittorrent_tcp_failed")
    if not c.bittorrent_26338_udp_ok:
        blockers.append("bittorrent_udp_failed")
    if not c.public_qbit_allow_absent:
        blockers.append("public_allow_still_present")
    if not c.broad_rules_disabled:
        blockers.append("broad_rules_still_enabled")
    return TransactionDecision0056(
        commit=not blockers,
        rollback=bool(blockers),
        blockers=tuple(blockers),
    )


def require_commit(c: TransactionChecks0056) -> None:
    d = decide(c)
    if not d.commit:
        raise RuntimeError("0056 transaction must rollback: " + ",".join(d.blockers))

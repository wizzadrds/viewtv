from __future__ import annotations

from dataclasses import dataclass


@dataclass(frozen=True)
class QbitFirewallApplied0067:
    target_rules_enabled: bool
    known_broad_rules_disabled: bool
    no_enabled_qbit_app_rules: bool
    qbit_webui_listening: bool
    bittorrent_tcp_listening: bool
    bittorrent_udp_listening: bool
    api_to_qbit_ok: bool
    worker_to_qbit_ok: bool


@dataclass(frozen=True)
class QbitFirewallAppliedResult0067:
    applied_and_validated: bool
    blockers: tuple[str, ...]


def evaluate_qbit_firewall_applied(x: QbitFirewallApplied0067) -> QbitFirewallAppliedResult0067:
    checks = (
        ("target_rules_enabled", x.target_rules_enabled),
        ("known_broad_rules_disabled", x.known_broad_rules_disabled),
        ("no_enabled_qbit_app_rules", x.no_enabled_qbit_app_rules),
        ("qbit_webui_listening", x.qbit_webui_listening),
        ("bittorrent_tcp_listening", x.bittorrent_tcp_listening),
        ("bittorrent_udp_listening", x.bittorrent_udp_listening),
        ("api_to_qbit_ok", x.api_to_qbit_ok),
        ("worker_to_qbit_ok", x.worker_to_qbit_ok),
    )
    blockers = tuple(name for name, ok in checks if not ok)
    return QbitFirewallAppliedResult0067(not blockers, blockers)


def require_qbit_firewall_applied(x: QbitFirewallApplied0067) -> None:
    result = evaluate_qbit_firewall_applied(x)
    if not result.applied_and_validated:
        raise RuntimeError("0067 qbit firewall validation blocked: " + ",".join(result.blockers))

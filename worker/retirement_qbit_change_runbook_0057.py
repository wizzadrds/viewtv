from __future__ import annotations

from dataclasses import dataclass


@dataclass(frozen=True)
class ChangeRunbook0057:
    prechecks: tuple[str, ...]
    apply_steps: tuple[str, ...]
    postchecks: tuple[str, ...]
    rollback_steps: tuple[str, ...]


def build_runbook() -> ChangeRunbook0057:
    return ChangeRunbook0057(
        prechecks=(
            "verify_0056_readiness_attestation",
            "verify_live_drift_clean",
            "verify_backup_integrity",
            "verify_operator_authorization",
            "verify_change_window_open",
        ),
        apply_steps=(
            "create_loopback_8080_rule",
            "create_tcp_26338_rule",
            "create_udp_26338_rule",
            "verify_new_rules_exist",
            "verify_viewtv_8080_before_disable",
            "verify_bittorrent_26338_before_disable",
            "disable_only_four_known_broad_qbit_rules",
        ),
        postchecks=(
            "verify_viewtv_8080_after_disable",
            "verify_bittorrent_tcp_26338_after_disable",
            "verify_bittorrent_udp_26338_after_disable",
            "verify_no_public_qbit_allow",
            "verify_no_broad_qbit_allow",
        ),
        rollback_steps=(
            "remove_three_0056_rules_if_present",
            "restore_firewall_before_wfw",
            "verify_original_four_rules_restored",
            "verify_viewtv_8080_restored",
            "verify_bittorrent_26338_restored",
        ),
    )


def validate_runbook(r: ChangeRunbook0057) -> None:
    if r.prechecks[-1] != "verify_change_window_open":
        raise ValueError("change_window_check_missing")
    if "verify_operator_authorization" not in r.prechecks:
        raise ValueError("operator_authorization_missing")
    if r.apply_steps.index("verify_viewtv_8080_before_disable") > r.apply_steps.index("disable_only_four_known_broad_qbit_rules"):
        raise ValueError("unsafe_disable_order")
    if r.apply_steps.index("verify_bittorrent_26338_before_disable") > r.apply_steps.index("disable_only_four_known_broad_qbit_rules"):
        raise ValueError("unsafe_bittorrent_order")
    if r.rollback_steps[1] != "restore_firewall_before_wfw":
        raise ValueError("rollback_backup_missing")

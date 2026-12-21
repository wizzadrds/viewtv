from __future__ import annotations

from dataclasses import dataclass
from typing import Tuple


@dataclass(frozen=True)
class Snapshot0056:
    webui_port: int
    bittorrent_port: int
    viewtv_route: str
    broad_rules: int
    webui_global: bool


@dataclass(frozen=True)
class Step0056:
    order: int
    action: str
    reversible: bool


@dataclass(frozen=True)
class Plan0056:
    steps: Tuple[Step0056, ...]


def build_plan(snapshot: Snapshot0056) -> Plan0056:
    if snapshot.webui_port != 8080:
        raise ValueError("unexpected webui port")
    if snapshot.bittorrent_port != 26338:
        raise ValueError("unexpected bittorrent port")
    if snapshot.viewtv_route != "http://host.docker.internal:8080":
        raise ValueError("unexpected ViewTV route")
    if snapshot.broad_rules < 1:
        raise ValueError("expected broad rules for migration plan")
    if not snapshot.webui_global:
        raise ValueError("expected global WebUI before migration")

    steps = (
        Step0056(1, "export_full_firewall_backup", True),
        Step0056(2, "record_qbit_listener_inventory", True),
        Step0056(3, "create_explicit_private_tcp_8080_docker_scope_rule", True),
        Step0056(4, "create_explicit_private_tcp_26338_any_rule", True),
        Step0056(5, "create_explicit_private_udp_26338_any_rule", True),
        Step0056(6, "validate_viewtv_reaches_8080", True),
        Step0056(7, "validate_bittorrent_26338_still_listens_tcp_udp", True),
        Step0056(8, "disable_only_broad_qbit_inbound_rules", True),
        Step0056(9, "validate_viewtv_reaches_8080_again", True),
        Step0056(10, "validate_public_profile_has_no_qbit_allow", True),
        Step0056(11, "commit_if_all_checks_pass_else_restore_firewall_backup", True),
    )
    return Plan0056(steps)


def validate_plan(plan: Plan0056) -> None:
    orders = [s.order for s in plan.steps]
    if orders != list(range(1, len(plan.steps) + 1)):
        raise ValueError("order")
    if not all(s.reversible for s in plan.steps):
        raise ValueError("nonreversible")
    actions = [s.action for s in plan.steps]
    if actions.index("validate_viewtv_reaches_8080") > actions.index("disable_only_broad_qbit_inbound_rules"):
        raise ValueError("must validate new path before disabling old rules")
    if actions[-1] != "commit_if_all_checks_pass_else_restore_firewall_backup":
        raise ValueError("rollback gate")

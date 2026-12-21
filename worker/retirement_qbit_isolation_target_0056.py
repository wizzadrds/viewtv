from __future__ import annotations

from dataclasses import dataclass


@dataclass(frozen=True)
class FirewallRule0056:
    protocol: str
    local_port: int
    profile: str
    remote_scope: str


@dataclass(frozen=True)
class IsolationTarget0056:
    webui_bind: str
    webui_port: int
    bittorrent_port: int
    firewall_rules: tuple[FirewallRule0056, ...]
    viewtv_route: str


def validate_target(target: IsolationTarget0056) -> None:
    if target.webui_port != 8080:
        raise ValueError("webui_port")
    if target.bittorrent_port != 26338:
        raise ValueError("bittorrent_port")
    if target.viewtv_route != "http://host.docker.internal:8080":
        raise ValueError("viewtv_route")
    if target.webui_bind not in ("0.0.0.0", "::"):
        raise ValueError("webui_bind")

    expected = {
        ("TCP", 8080, "Private", "DockerDesktop"),
        ("TCP", 26338, "Private", "Any"),
        ("UDP", 26338, "Private", "Any"),
    }
    actual = {(r.protocol, r.local_port, r.profile, r.remote_scope) for r in target.firewall_rules}
    if actual != expected:
        raise ValueError("firewall_rules")


def recommended_target() -> IsolationTarget0056:
    return IsolationTarget0056(
        webui_bind="0.0.0.0",
        webui_port=8080,
        bittorrent_port=26338,
        firewall_rules=(
            FirewallRule0056("TCP", 8080, "Private", "DockerDesktop"),
            FirewallRule0056("TCP", 26338, "Private", "Any"),
            FirewallRule0056("UDP", 26338, "Private", "Any"),
        ),
        viewtv_route="http://host.docker.internal:8080",
    )

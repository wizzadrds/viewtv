from __future__ import annotations

from dataclasses import dataclass


@dataclass(frozen=True)
class FirewallCommand0056:
    name: str
    protocol: str
    local_port: int
    profile: str
    remote_address: str


EXPECTED = (
    FirewallCommand0056("ViewTV qBit WebUI Loopback 8080", "TCP", 8080, "Private", "127.0.0.1"),
    FirewallCommand0056("ViewTV qBit BitTorrent TCP 26338", "TCP", 26338, "Private", "Any"),
    FirewallCommand0056("ViewTV qBit BitTorrent UDP 26338", "UDP", 26338, "Private", "Any"),
)


def validate(commands: tuple[FirewallCommand0056, ...]) -> None:
    if commands != EXPECTED:
        raise ValueError("unexpected_firewall_command_set")


def render_powershell(commands: tuple[FirewallCommand0056, ...] = EXPECTED) -> tuple[str, ...]:
    validate(commands)
    return tuple(
        "New-NetFirewallRule "
        f"-DisplayName '{c.name}' "
        "-Direction Inbound -Action Allow "
        f"-Profile {c.profile} -Protocol {c.protocol} "
        f"-LocalPort {c.local_port} -RemoteAddress {c.remote_address}"
        for c in commands
    )


def render_rollback(commands: tuple[FirewallCommand0056, ...] = EXPECTED) -> tuple[str, ...]:
    validate(commands)
    return tuple(
        f"Remove-NetFirewallRule -DisplayName '{c.name}'"
        for c in reversed(commands)
    )

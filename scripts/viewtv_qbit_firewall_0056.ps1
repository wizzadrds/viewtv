param(
    [switch]$Apply,
    [string]$GateToken = ""
)

$rules = @(
    @{ Name='ViewTV qBit WebUI Loopback 8080'; Protocol='TCP'; Port=8080; Remote='127.0.0.1' },
    @{ Name='ViewTV qBit BitTorrent TCP 26338'; Protocol='TCP'; Port=26338; Remote='Any' },
    @{ Name='ViewTV qBit BitTorrent UDP 26338'; Protocol='UDP'; Port=26338; Remote='Any' }
)

if (-not $Apply) {
    $rules | ForEach-Object {
        "DRYRUN New-NetFirewallRule -DisplayName '$($_.Name)' -Direction Inbound -Action Allow -Profile Private -Protocol $($_.Protocol) -LocalPort $($_.Port) -RemoteAddress $($_.Remote)"
    }
    "DRYRUN ONLY - no firewall changes made"
    exit 0
}

if ([string]::IsNullOrWhiteSpace($GateToken)) {
    throw "Apply blocked: missing final gate token"
}

throw "Apply blocked: token presence alone is insufficient in 0056; real mutation remains disabled"

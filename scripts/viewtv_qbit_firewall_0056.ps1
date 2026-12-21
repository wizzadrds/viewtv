param([switch]$Apply)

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

throw "Apply mode intentionally disabled in 0056 until explicit authorization"

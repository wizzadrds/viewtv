param(
    [switch]$Apply,
    [switch]$OperatorAuthorized,
    [switch]$ChangeWindowOpen
)

Write-Output '0057 RUNBOOK PRECHECK'
Write-Output ('OperatorAuthorized=' + [bool]$OperatorAuthorized)
Write-Output ('ChangeWindowOpen=' + [bool]$ChangeWindowOpen)

if (-not $Apply) {
    Write-Output 'DRYRUN verify_0056_readiness_attestation'
    Write-Output 'DRYRUN verify_live_drift_clean'
    Write-Output 'DRYRUN verify_backup_integrity'
    Write-Output 'DRYRUN create_loopback_8080_rule'
    Write-Output 'DRYRUN create_tcp_26338_rule'
    Write-Output 'DRYRUN create_udp_26338_rule'
    Write-Output 'DRYRUN verify_viewtv_and_bittorrent'
    Write-Output 'DRYRUN disable_only_four_known_broad_qbit_rules'
    Write-Output 'DRYRUN postchecks_or_rollback'
    Write-Output 'DRYRUN ONLY - no firewall changes made'
    exit 0
}

if (-not $OperatorAuthorized) {
    throw '0057 Apply blocked: explicit operator authorization missing'
}
if (-not $ChangeWindowOpen) {
    throw '0057 Apply blocked: change window not open'
}

throw '0057 Apply remains intentionally disabled until the final reviewed mutation step'

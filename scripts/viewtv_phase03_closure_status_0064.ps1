param(
    [string]$FirewallAuthorization = '',
    [string]$CredentialAuthorization = ''
)

$RequiredFirewall = 'AUTORIZO APPLY FIREWALL QBIT 0057'
$RequiredCredentials = 'AUTORIZO ROTACION CREDENCIALES 0058'

Write-Output '0064 PHASE03 CLOSURE STATUS'
Write-Output ('FIREWALL_AUTH_OK=' + ($FirewallAuthorization -eq $RequiredFirewall))
Write-Output ('CREDENTIAL_AUTH_OK=' + ($CredentialAuthorization -eq $RequiredCredentials))
Write-Output 'FIREWALL_APPLY_REQUIRED=True'
Write-Output 'CREDENTIAL_ROTATION_REQUIRED=True'
Write-Output 'POSTCHECKS_REQUIRED=True'
Write-Output 'BACKEND_REGRESSION_REQUIRED=True'
Write-Output 'PHASE03_CLOSE_ALLOWED=False'
Write-Output 'READONLY STATUS ONLY - no mutations made'

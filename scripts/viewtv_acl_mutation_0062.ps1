param(
    [switch]$Apply,
    [string]$OperatorPhrase = '',
    [switch]$ChangeWindowOpen
)

$Path = 'C:\VIEWTV\media\descargas_temporales'
$ExpectedFileId = '0x000000000000000000680000000213f6'
$RequiredPhrase = 'AUTORIZO APPLY ACL 0061'
$Backup = 'C:\VIEWTV\backups\acl-0059-20261221\acl-before.xml'

function Assert-FileId {
    $current = (fsutil file queryfileid "$Path" | Out-String)
    if ($current -notmatch [regex]::Escape($ExpectedFileId)) {
        throw '0062 blocked: File ID drift'
    }
}

function Restore-BackupAcl {
    $previous = Import-Clixml -LiteralPath $Backup
    Set-Acl -LiteralPath $Path -AclObject $previous
}

Write-Output '0062 ACL MUTATION PRECHECK'
if (-not (Test-Path -LiteralPath $Path)) { throw '0062 blocked: target missing' }
if (-not (Test-Path -LiteralPath $Backup)) { throw '0062 blocked: backup missing' }
Assert-FileId

if (-not $Apply) {
    Write-Output 'DRYRUN disable inheritance on exact target only'
    Write-Output 'DRYRUN preserve inherited rules as explicit rules'
    Write-Output 'DRYRUN remove Authenticated Users Modify from exact target only'
    Write-Output 'DRYRUN verify same File ID and expected post-ACL'
    Write-Output 'DRYRUN rollback automatically from backup on any failure'
    Write-Output 'DRYRUN ONLY - no ACL changes made'
    exit 0
}

if ($OperatorPhrase -ne $RequiredPhrase) { throw '0062 Apply blocked: explicit authorization missing' }
if (-not $ChangeWindowOpen) { throw '0062 Apply blocked: change window not open' }

$original = Get-Acl -LiteralPath $Path
try {
    $acl = Get-Acl -LiteralPath $Path
    $acl.SetAccessRuleProtection($true, $true)

    $rules = @($acl.Access)
    foreach ($rule in $rules) {
        $isAuthenticatedUsers = $rule.IdentityReference.Value -match 'Usuarios autentificados|Authenticated Users'
        $hasModify = ($rule.FileSystemRights -band [System.Security.AccessControl.FileSystemRights]::Modify) -ne 0
        if ($isAuthenticatedUsers -and $hasModify -and -not $rule.IsInherited) {
            [void]$acl.RemoveAccessRuleSpecific($rule)
        }
    }

    Set-Acl -LiteralPath $Path -AclObject $acl
    Assert-FileId

    $post = Get-Acl -LiteralPath $Path
    $stillBroadModify = @($post.Access | Where-Object {
        $_.IdentityReference.Value -match 'Usuarios autentificados|Authenticated Users' -and
        (($_.FileSystemRights -band [System.Security.AccessControl.FileSystemRights]::Modify) -ne 0)
    }).Count -gt 0

    if ($stillBroadModify) { throw '0062 postcheck failed: broad Modify still present' }

    Write-Output '0062 APPLY COMPLETE'
}
catch {
    Write-Output '0062 APPLY FAILED - rolling back'
    Restore-BackupAcl
    Assert-FileId
    throw
}

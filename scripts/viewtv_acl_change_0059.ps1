param(
    [switch]$Apply,
    [switch]$OperatorAuthorized
)

$Path = 'C:\VIEWTV\media\descargas_temporales'
$ExpectedFileId = '0x000000000000000000680000000213f6'
$Backup = 'C:\VIEWTV\backups\acl-0059-20261221\acl-before.xml'

Write-Output '0059 ACL CHANGE PRECHECK'
$current = (fsutil file queryfileid "$Path" | Out-String)
if ($current -notmatch [regex]::Escape($ExpectedFileId)) {
    throw '0059 blocked: File ID drift'
}
if (-not (Test-Path -LiteralPath $Backup)) {
    throw '0059 blocked: ACL backup missing'
}

if (-not $Apply) {
    Write-Output 'DRYRUN disable inheritance on target only'
    Write-Output 'DRYRUN preserve Administrators FullControl'
    Write-Output 'DRYRUN preserve SYSTEM FullControl'
    Write-Output 'DRYRUN preserve Users ReadAndExecute'
    Write-Output 'DRYRUN remove Authenticated Users Modify on target only'
    Write-Output 'DRYRUN verify same File ID after change'
    Write-Output 'DRYRUN rollback via Import-Clixml + Set-Acl if validation fails'
    Write-Output 'DRYRUN ONLY - no ACL changes made'
    exit 0
}

if (-not $OperatorAuthorized) {
    throw '0059 Apply blocked: explicit operator authorization missing'
}

throw '0059 Apply remains intentionally disabled until reviewed mutation step'

param(
    [string]$OperatorPhrase = '',
    [switch]$Apply,
    [switch]$ChangeWindowOpen
)

$RequiredPhrase = 'AUTORIZO APPLY ACL 0061'
$Path = 'C:\VIEWTV\media\descargas_temporales'
$ExpectedFileId = '0x000000000000000000680000000213f6'
$Backup = 'C:\VIEWTV\backups\acl-0059-20261221\acl-before.xml'

Write-Output '0061 ACL APPLY AUTHORIZATION PRECHECK'

if (-not (Test-Path -LiteralPath $Path)) { throw '0061 blocked: target missing' }
$current = (fsutil file queryfileid "$Path" | Out-String)
if ($current -notmatch [regex]::Escape($ExpectedFileId)) { throw '0061 blocked: File ID drift' }
if (-not (Test-Path -LiteralPath $Backup)) { throw '0061 blocked: ACL backup missing' }

if (-not $Apply) {
    Write-Output 'DRYRUN require exact phrase: AUTORIZO APPLY ACL 0061'
    Write-Output 'DRYRUN require readiness 0060 valid'
    Write-Output 'DRYRUN require live precheck clean'
    Write-Output 'DRYRUN require change window open'
    Write-Output 'DRYRUN require rollback verified'
    Write-Output 'DRYRUN ONLY - no ACL changes made'
    exit 0
}

if ($OperatorPhrase -ne $RequiredPhrase) {
    throw '0061 Apply blocked: explicit operator authorization missing'
}
if (-not $ChangeWindowOpen) {
    throw '0061 Apply blocked: change window not open'
}

throw '0061 Apply remains intentionally disabled until reviewed mutation implementation'

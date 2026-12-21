param(
    [switch]$Apply,
    [switch]$OperatorAuthorized,
    [switch]$ChangeWindowOpen
)

$Path = 'C:\VIEWTV\media\descargas_temporales'
$ExpectedFileId = '0x000000000000000000680000000213f6'
$Backup = 'C:\VIEWTV\backups\acl-0059-20261221\acl-before.xml'

Write-Output '0060 ACL TRANSACTION PRECHECK'

if (-not (Test-Path -LiteralPath $Path)) { throw '0060 blocked: target missing' }
$current = (fsutil file queryfileid "$Path" | Out-String)
if ($current -notmatch [regex]::Escape($ExpectedFileId)) { throw '0060 blocked: File ID drift' }
if (-not (Test-Path -LiteralPath $Backup)) { throw '0060 blocked: ACL backup missing' }

if (-not $Apply) {
    Write-Output 'DRYRUN revalidate baseline ACL'
    Write-Output 'DRYRUN require explicit operator authorization'
    Write-Output 'DRYRUN require change window'
    Write-Output 'DRYRUN apply target-only ACL delta'
    Write-Output 'DRYRUN verify same File ID'
    Write-Output 'DRYRUN verify Administrators FullControl'
    Write-Output 'DRYRUN verify SYSTEM FullControl'
    Write-Output 'DRYRUN verify Users ReadAndExecute'
    Write-Output 'DRYRUN verify Authenticated Users Modify absent'
    Write-Output 'DRYRUN rollback automatically if any postcheck fails'
    Write-Output 'DRYRUN ONLY - no ACL changes made'
    exit 0
}

if (-not $OperatorAuthorized) { throw '0060 Apply blocked: explicit operator authorization missing' }
if (-not $ChangeWindowOpen) { throw '0060 Apply blocked: change window not open' }

throw '0060 Apply remains intentionally disabled until reviewed mutation step'

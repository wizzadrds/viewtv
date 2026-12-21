param(
    [string]$BackupDir = 'C:\VIEWTV\backups\qbit-fase03-20261221-171028'
)

$expected = @{
    'firewall-before.wfw' = '04161838E66BA6E38260797D3612DF22F5074D76AE76A72FDE1455E81C6A0663'
    'qbit-firewall-inventory.json' = '9FF46BAA3DEC1FF509D764DA29A3D879B00A1D3D306C5EED20D33DDC82385CA2'
}

$ok = $true
foreach ($name in $expected.Keys) {
    $path = Join-Path $BackupDir $name
    if (-not (Test-Path -LiteralPath $path -PathType Leaf)) {
        Write-Output "MISSING $name"
        $ok = $false
        continue
    }
    $actual = (Get-FileHash -LiteralPath $path -Algorithm SHA256).Hash
    if ($actual -ne $expected[$name]) {
        Write-Output "HASH_MISMATCH $name"
        $ok = $false
    } else {
        Write-Output "OK $name"
    }
}

if (-not $ok) {
    throw '0056 backup integrity check failed'
}

Write-Output 'BACKUP_INTEGRITY_OK=True'

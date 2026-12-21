# Offline end-to-end Docker to native Windows via stdout, no listener.
$ErrorActionPreference='Stop'
$root=Split-Path -Parent $MyInvocation.MyCommand.Path
$a=Get-Content -Raw (Join-Path $root 'viewtv_broker_frame_lab_0055.cs')
$b=Get-Content -Raw (Join-Path $root 'viewtv_broker_receiver_lab_0055.cs')
$b=$b.Replace('using System;','').Replace('using System.IO;','')
Add-Type -TypeDefinition ('using System.IO;'+[Environment]::NewLine+$a+[Environment]::NewLine+$b)
$key=[Text.Encoding]::ASCII.GetBytes(('k'*32))
$count=0
foreach($line in $input) {
    $frame=[Convert]::FromBase64String($line)
    $stream=New-Object System.IO.MemoryStream(,$frame)
    try { if(-not [ViewtvReceiver0055]::VerifyOne($stream,$key)){throw 'Invalid frame'} } finally {$stream.Dispose()}
    $count++
}
if($count -ne 2){throw 'Expected two frames'}
'DOCKER_WINDOWS_STREAM_PASS=2'

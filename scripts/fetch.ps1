. .\scripts\bootstrap.ps1
if((Get-PSDrive D).Free -lt 1GB){throw 'Need 1 GiB headroom'}
$base='https://zenodo.org/api/records/10716274/files/PaimioSB2023_'
foreach($item in @(
 @('labels.zip','labels.zip','0-8826052','1e32582ee53d46880904f9c6ad39c8547e86a853c01de68147735861378d0c36'),
 @('first.partial','images_part1.zip','0-1048575','f72e56e17a83c6efa5907067df4b7919f9ab1f808d10ae9e37089b6a67c82a93'),
 @('1048576-4194303.partial','images_part1.zip','1048576-4194303','3a2bd01e74ae898bb760df965f72a749f1af56169c1f689814b7d5a43a6ac481'),
 @('1976317156-1977317155.partial','images_part1.zip','1976317156-1977317155','d57b49b1c12e9b87d2e8968f311e35345d9e7a2fcf5e7835f70f065fde23f63d')
)){
 $name,$archive,$range,$hash=$item
 $path=Assert-ProjectPath "data\raw\$name"
 if(!(Test-Path -LiteralPath $path)){
  $tmp=Assert-ProjectPath ".local\temp\$([guid]::NewGuid()).partial"
  & $curl -q -fsSL --proto '=https' --retry 2 --max-time 180 --max-filesize 8826053 --range $range "$base$archive/content" -o $tmp
  if($LASTEXITCODE -or (Get-FileHash $tmp).Hash -ne $hash){throw "Failed $name"}
  [IO.File]::Move($tmp,$path)
 }
 if((Get-FileHash $path).Hash -ne $hash){throw "Invalid $name"}
 Write-Output "Verified $name"
}

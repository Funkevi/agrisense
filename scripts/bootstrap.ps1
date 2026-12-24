$ErrorActionPreference='Stop'
$root='D:\Chatgpt projects\AgriVision-AI'
if((Get-Location).Path -cne $root -or (Resolve-Path -LiteralPath .).Path -cne $root){throw 'Wrong root'}
function Assert-ProjectPath([string]$relative){
 $p=$root
 foreach($a in @('D:\','D:\Chatgpt projects',$root)){if((Get-Item -Force -LiteralPath $a).Attributes -band 1024){throw 'Link'}}
 foreach($part in $relative.Split('\')){
 if($part -notmatch '^[\w.-]+$' -or $part.EndsWith('.') -or $part -match '^(con|prn|aux|nul|com\d|lpt\d)(\.|$)'){throw 'Unsafe path'}
 $p=Join-Path $p $part
 if((Test-Path -LiteralPath $p) -and ((Get-Item -Force -LiteralPath $p).Attributes -band 1024)){throw 'Link'}
 }
 return $p
}
foreach($name in 'TEMP TMP TMPDIR PIP_CACHE_DIR CONDA_PKGS_DIRS CONDA_ENVS_PATH PYTHONPYCACHEPREFIX TORCH_HOME HF_HOME XDG_CACHE_HOME npm_config_cache MPLCONFIGDIR CPL_TMPDIR QTWEBENGINE_DICTIONARIES_PATH PYTEST_DEBUG_TEMPROOT MLFLOW_TRACKING_URI PYINSTALLER_CONFIG_DIR NUGET_PACKAGES DOTNET_CLI_HOME APPDATA LOCALAPPDATA HOME USERPROFILE XDG_CONFIG_HOME XDG_DATA_HOME QT_PROFILE QT_CACHE'.Split(' ')){
 $sub=if($name -in 'TEMP','TMP','TMPDIR'){ 'temp' }else{"cache\$name"}
 [Environment]::SetEnvironmentVariable($name,(Assert-ProjectPath ".local\$sub"),'Process')
}
$env:DOTNET_CLI_TELEMETRY_OPTOUT='1'
$env:PIP_DISABLE_PIP_VERSION_CHECK='1'
$env:HF_HUB_OFFLINE='1'
$env:PYTHONNOUSERSITE='1'
$env:DO_NOT_TRACK='1'
foreach($dir in '.local\temp','.local\cache','.local\envs','.local\logs','.local\state','runtime','docs','scripts','reports','web','src','data\raw','packaging\windows','dist\windows'){
 [void][IO.Directory]::CreateDirectory((Assert-ProjectPath $dir))
}
$csc='C:\Windows\Microsoft.NET\Framework64\v4.0.30319\csc.exe'
$curl='C:\Windows\System32\curl.exe'
foreach($tool in $csc,$curl){if((Get-Item -LiteralPath $tool).Attributes -band 1024){throw 'Tool link'}}


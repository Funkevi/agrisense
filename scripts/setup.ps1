. .\scripts\bootstrap.ps1
$folder=Assert-ProjectPath '.local\envs\geoai'
if((Get-PSDrive D).Free -lt 4GB){throw 'Need 4 GiB'}
$archives=Get-Content -Raw dependencies.lock.json | ConvertFrom-Json
foreach($pkg in $archives){
 $path=Assert-ProjectPath ".local\$($pkg.name).zip"
 if(!(Test-Path -LiteralPath $path)){
  if($pkg.url -notmatch '^https://(files.pythonhosted.org|www.python.org)/'){throw 'Origin'}
  $tmp=Assert-ProjectPath ".local\temp\$([guid]::NewGuid()).download"
  & $curl -q -fsSL --proto '=https' --max-time 300 --max-filesize $pkg.size $pkg.url -o $tmp
  if($LASTEXITCODE -or (Get-FileHash $tmp).Hash -ne $pkg.hash){throw 'Download failure'}
  [IO.File]::Move($tmp,$path)
 }
 if((Get-FileHash $path).Hash -ne $pkg.hash){throw 'Archive mismatch'}
}
if(!(Test-Path $folder)){
 $stage=".local\envs\$([guid]::NewGuid())"
 $target=Assert-ProjectPath $stage
 $seen=@{}
 foreach($pkg in $archives){
  $path=Assert-ProjectPath ".local\$($pkg.name).zip"
  $archive=[IO.Compression.ZipFile]::OpenRead($path)
  try{
   $sum=0
   foreach($entry in $archive.Entries){
    $name=$entry.FullName.Replace('/','\')
    if($name -match '(^|\\)\.{1,2}(\\|$)|[^\w.@+\\-]' -or $name.StartsWith('\') -or $seen[$name] -or ($entry.ExternalAttributes -shr 28 -band 15) -eq 10){throw "Unsafe $name"}
    $seen[$name]=1
    $sum+=$entry.Length
    if($sum -gt 800MB){throw 'Expansion'}
   }
  }finally{$archive.Dispose()}
  [IO.Compression.ZipFile]::ExtractToDirectory($path,$target)
 }
 [IO.Directory]::Move($target,$folder)
}
$python=Assert-ProjectPath '.local\envs\geoai\python.exe'
& $python -B -c "import sys,PIL,PySide6,sqlite3; print(sys.executable,sys.version,PIL.__version__,PySide6.__version__)"
if($LASTEXITCODE){throw 'Runtime failed'}

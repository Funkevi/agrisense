. .\scripts\bootstrap.ps1
$folder=Assert-ProjectPath 'dist\windows\AgriVisionAI'
$zip=Assert-ProjectPath 'dist\windows\AgriSense-0.1.7.zip'
if(Test-Path $zip){throw 'Existing archive'}
if((Get-PSDrive D).Free -lt 4GB){throw 'Insufficient space'}
foreach($dir in 'src','web','.local\envs\geoai'){
 if(Get-ChildItem -LiteralPath (Assert-ProjectPath $dir) -Force -Recurse -Attributes ReparsePoint){throw 'Link'}
}
[void][IO.Directory]::CreateDirectory($folder)
if(!(Test-Path "$folder\runtime")){Copy-Item -Recurse .local/envs/geoai "$folder\runtime"}
Copy-Item -Force -Recurse src,web $folder
Copy-Item ORIGIN.md $folder
[void][IO.Directory]::CreateDirectory("$folder\docs")
Copy-Item docs/HOW_TO_USE.md,docs/VALIDATION.md,docs/parent-results.json,docs/DATA_CARD.md,docs/MODEL_CARD.md,docs/acceptance.md,docs/RELEASE.md,docs/split.json "$folder\docs"
Copy-Item -Recurse -Force docs/images "$folder\docs"
& .local/envs/geoai/python.exe scripts/bundle_docs.py $folder
if($LASTEXITCODE){throw 'Guide staging failed'}
& $csc /nologo /target:winexe /platform:x64 /r:System.IO.Compression.dll /r:System.IO.Compression.FileSystem.dll "/out:$folder\AgriVisionAI.exe" packaging\windows\App.cs
if($LASTEXITCODE){throw 'Compiler'}
[IO.Compression.ZipFile]::CreateFromDirectory($folder,$zip,[IO.Compression.CompressionLevel]::Fastest,$false)
& .local/envs/geoai/python.exe scripts/bundle_docs.py $zip
if($LASTEXITCODE){throw 'Guide verification failed'}
$hash=(Get-FileHash $zip).Hash
(Get-Content -Raw packaging\windows\App.cs).Replace('HASHVALUE',$hash)|Set-Content -Encoding utf8BOM .local/Setup.cs
& $csc /nologo /target:winexe /platform:x64 /define:SETUP /r:System.IO.Compression.dll /r:System.IO.Compression.FileSystem.dll /out:dist\windows\AgriVisionAI-Setup-x64.exe .local\Setup.cs
if($LASTEXITCODE){throw 'Installer'}
Get-FileHash $zip,"$folder\AgriVisionAI.exe",'dist/windows/AgriVisionAI-Setup-x64.exe'|ForEach-Object {"$($_.Hash)  $([IO.Path]::GetRelativePath("$root\dist\windows",$_.Path))"} | Tee-Object dist/windows/SHA256SUMS.txt




. .\scripts\bootstrap.ps1
$folder=Assert-ProjectPath 'dist\windows\AgriVisionAI'
$zip=Assert-ProjectPath 'dist\windows\AgriSense-0.1.8.zip'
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
Copy-Item docs/HOW_TO_USE.md,docs/VALIDATION.md,docs/parent-results.json,docs/DATA_CARD.md,docs/MODEL_CARD.md,docs/acceptance.md,docs/RELEASE.md,docs/split.json,docs/detector-0.1.8.json "$folder\docs"
Copy-Item -Recurse -Force docs/images "$folder\docs"
& .local/envs/geoai/python.exe scripts/bundle_docs.py $folder
if($LASTEXITCODE){throw 'Guide staging failed'}
& $csc /nologo /target:winexe /platform:x64 /r:System.IO.Compression.dll /r:System.IO.Compression.FileSystem.dll "/out:$folder\AgriVisionAI.exe" packaging\windows\App.cs
if($LASTEXITCODE){throw 'Compiler'}
& .local/envs/geoai/python.exe packaging/windows/zip.py $folder $zip
if($LASTEXITCODE){throw 'Archive failed'}
& .local/envs/geoai/python.exe scripts/bundle_docs.py $zip
if($LASTEXITCODE){throw 'Guide verification failed'}
$hash=(Get-FileHash $zip).Hash
[IO.File]::WriteAllText("$root\.local\Setup.cs",[IO.File]::ReadAllText("$root\packaging\windows\App.cs").Replace('HASHVALUE',$hash),[Text.UTF8Encoding]::new($true))
& $csc /nologo /target:winexe /platform:x64 /define:SETUP /r:System.IO.Compression.dll /r:System.IO.Compression.FileSystem.dll /out:dist\windows\AgriVisionAI-Setup-x64.exe .local\Setup.cs
if($LASTEXITCODE){throw 'Installer'}
Get-FileHash $zip,"$folder\AgriVisionAI.exe",'dist/windows/AgriVisionAI-Setup-x64.exe'|ForEach-Object {"$($_.Hash)  $($_.Path.Substring("$root\dist\windows\".Length))"} | Set-Content dist/windows/SHA256SUMS.txt -Encoding ascii
Get-Content dist/windows/SHA256SUMS.txt




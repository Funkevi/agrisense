. .\scripts\bootstrap.ps1
$expected=@('8dbe7a71b45e469fa12c114ae5512c7c959a73ae84352269b1ac19e65fe92ebc','a71ebfd282d04adf8878d70b05e9069c45c767ff002709d8c95baf9c49c4f5b6','00e5707cffb4ca58c7ac41dc44e4e3f06da4406bd7ca9200a058b2e316b0e270','29973D50EE41F393D49D7A51AF063BBE4D7B84A6BF873ECC3526541C7407BE92','073F0303F5BB52F27221C35160861F8A603ADC2FAADB9869FED2ED467EC711E5','A6B9930C558E3DA5C0CD1C4475DD3422FED8917F3407F7B5DA18C42950F8FC89')
$i=0
foreach($spec in '1559329831-1565578355','1169391439-1176246815','440671061-446769595','696300680-702154996','1303599879-1309678346','1823668849-1829588277'){
 $file=Assert-ProjectPath "data\raw\$spec.partial"
 $bounds=$spec.Split('-')
 $length=[long]$bounds[1]-[long]$bounds[0]+1
 if(!(Test-Path $file)){
  if((Get-PSDrive D).Free -lt 2GB){throw 'space'}
  $stage=Assert-ProjectPath ".local\temp\$([guid]::NewGuid()).partial"
  $header=Assert-ProjectPath "reports\$spec.txt"
  & $curl -q -fsSL --proto '=https' --range $spec --max-filesize $length --max-time 150 -D $header 'https://zenodo.org/api/records/10716274/files/PaimioSB2023_images_part1.zip/content' -o $stage
  if($LASTEXITCODE -or (Get-Item $stage).Length -ne $length -or !(Select-String -LiteralPath $header -SimpleMatch "bytes $spec/1977317156" -Quiet)){throw "Failed $spec"}
  if((Get-FileHash $stage).Hash -ne $expected[$i]){throw 'range checksum'}
  [IO.File]::Move($stage,$file)
 }
 if((Get-FileHash $file).Hash -ne $expected[$i]){throw "checksum $spec"}
 $i++
}

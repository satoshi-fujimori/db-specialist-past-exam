# Download IPA DB specialist PM1/PM2 question and answer PDFs (FY2009-2025)
[Net.ServicePointManager]::SecurityProtocol = [Net.SecurityProtocolType]::Tls12
$ProgressPreference = 'SilentlyContinue'
$dir = 'D:\git-workspace\db-specialist-past-exam\pdf'
New-Item -ItemType Directory -Force $dir | Out-Null
$base = 'https://www.ipa.go.jp/shiken/mondai-kaiotu/'
$pages = '2025r07','2024r06','2023r05','2022r04','2021r03','2020r02','2019h31','2018h30','2017h29',
         '2016h28','2015h27','2014h26','2013h25','2012h24','2011h23','2010h22','2009h21'
foreach ($p in $pages) {
    $pageUrl = "$base$p.html"
    try {
        $html = (Invoke-WebRequest -Uri $pageUrl -UseBasicParsing).Content
    } catch { Write-Warning "page failed: $p $_"; continue }
    $links = [regex]::Matches($html, 'href="([^"]*_db_pm[12]_(qs|ans)\.pdf)"') |
             ForEach-Object { $_.Groups[1].Value } | Sort-Object -Unique
    Write-Host "$p : $($links.Count) files"
    foreach ($l in $links) {
        $url = [Uri]::new([Uri]$pageUrl, $l)
        $out = Join-Path $dir ([IO.Path]::GetFileName($url.AbsolutePath))
        if (Test-Path $out) { continue }
        try {
            Invoke-WebRequest -Uri $url -OutFile "$out.tmp" -UseBasicParsing
            Move-Item "$out.tmp" $out -Force
        } catch { Write-Warning "download failed: $url $_" }
        Start-Sleep -Seconds 1
    }
}
$n = (Get-ChildItem $dir -Filter *.pdf).Count
Write-Host "total: $n (expected 68)"

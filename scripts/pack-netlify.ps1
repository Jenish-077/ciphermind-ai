#Requires -Version 5.1
$ErrorActionPreference = "Stop"
$Root = if ($PSScriptRoot) { Split-Path -Parent $PSScriptRoot } else { Get-Location }
$Src = Join-Path $Root "website"
$Out = Join-Path $Root "ciphermind-netlify.zip"

if (-not (Test-Path (Join-Path $Src "index.html"))) {
    Write-Error "Missing website/index.html"
}

if (Test-Path $Out) { Remove-Item $Out -Force }

$Temp = Join-Path $env:TEMP ("ciphermind-netlify-" + [guid]::NewGuid().ToString("n"))
New-Item -ItemType Directory -Path $Temp | Out-Null
Copy-Item -Path (Join-Path $Src "*") -Destination $Temp -Recurse -Force
Compress-Archive -Path (Join-Path $Temp "*") -DestinationPath $Out -Force
Remove-Item $Temp -Recurse -Force

Write-Host "Created: $Out"
Write-Host "Upload this file at https://app.netlify.com/drop"

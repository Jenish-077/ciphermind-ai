#Requires -Version 5.1
<#
.SYNOPSIS
  Start Ciphermind API server (Flask worker).
#>
$ErrorActionPreference = "Stop"
$Root = if ($PSScriptRoot) { Split-Path -Parent $PSScriptRoot } else { Split-Path -Parent (Split-Path -Parent $MyInvocation.MyCommand.Path) }

$Venv = Join-Path $Root "ciphermind-env"
$Py = Join-Path $Venv "Scripts\python.exe"
if (-not (Test-Path $Py)) {
    Write-Host "Venv missing. Run scripts\install-ciphermind.ps1 first."
    exit 1
}

$Port = $env:CIPHERMIND_PORT
if (-not $Port) { $Port = "8888" }

Set-Location $Root
Write-Host "Starting Ciphermind on http://127.0.0.1:${Port}/"
& $Py (Join-Path $Root "ciphermind_server.py") --port $Port

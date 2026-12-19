#Requires -Version 5.1
<#
.SYNOPSIS
  Create venv and install Ciphermind Python dependencies.
#>
$ErrorActionPreference = "Stop"
$Root = if ($PSScriptRoot) { Split-Path -Parent $PSScriptRoot } else { Split-Path -Parent (Split-Path -Parent $MyInvocation.MyCommand.Path) }

$Venv = Join-Path $Root "ciphermind-env"
$Py = Join-Path $Venv "Scripts\python.exe"

Write-Host "Ciphermind install -> $Root"

if (-not (Test-Path $Py)) {
    Write-Host "Creating virtual environment..."
    python -m venv $Venv
}

& $Py -m pip install --upgrade pip
& $Py -m pip install -r (Join-Path $Root "requirements.txt")

Write-Host ""
Write-Host "Done. Start with: powershell -File scripts\start-ciphermind.ps1"
Write-Host "Landing page: http://127.0.0.1:8888/"

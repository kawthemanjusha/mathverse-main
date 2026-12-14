$ErrorActionPreference = "Stop"
$Root = Split-Path -Parent $MyInvocation.MyCommand.Path
Set-Location $Root

$UvPython = Join-Path $env:APPDATA "uv\python\cpython-3.14.5-windows-x86_64-none\python.exe"
$PythonCmd = $null

if (Test-Path $UvPython) {
    $PythonCmd = $UvPython
} elseif (Get-Command python -ErrorAction SilentlyContinue) {
    $PythonCmd = "python"
} elseif (Get-Command py -ErrorAction SilentlyContinue) {
    $PythonCmd = "py"
}

if (-not $PythonCmd) {
    Write-Host "No usable Python 3 interpreter found. Please install Python 3.10+." -ForegroundColor Red
    exit 1
}

Write-Host "Starting MATHVERSE - Beyond The Numbers on http://127.0.0.1:8000 ..." -ForegroundColor Cyan
Start-Process "http://127.0.0.1:8000"
& $PythonCmd -m backend.server

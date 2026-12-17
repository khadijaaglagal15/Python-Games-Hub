# setup.ps1 - creates .venv and installs requirements.txt (nothing is installed globally)
$ErrorActionPreference = 'Continue'
Set-Location -LiteralPath $PSScriptRoot

function Stop-Setup($Message) {
    Write-Host "ERROR: $Message" -ForegroundColor Red
    exit 1
}
function Write-Step($Message) { Write-Host "`n== $Message" -ForegroundColor Cyan }

Write-Step '1/5 Checking the environment'
& powershell -NoProfile -ExecutionPolicy Bypass -File (Join-Path $PSScriptRoot 'check_environment.ps1')
if ($LASTEXITCODE -ne 0) { Stop-Setup 'Fix the missing requirements listed above.' }

Write-Step '2/5 Creating missing folders'
foreach ($dir in 'core', 'games', 'gui\game_views', 'data', 'analytics', 'assets\images', 'assets\icons', 'assets\sounds', 'tests') {
    New-Item -ItemType Directory -Path $dir -Force | Out-Null
}

Write-Step '3/5 Creating the virtual environment'
$venvPython = Join-Path $PSScriptRoot '.venv\Scripts\python.exe'
if (Test-Path -LiteralPath $venvPython) {
    Write-Host '.venv already exists, keeping it.'
} else {
    if (Get-Command python -ErrorAction SilentlyContinue) { & python -m venv .venv }
    if (-not (Test-Path -LiteralPath $venvPython) -and (Get-Command py -ErrorAction SilentlyContinue)) { & py -3 -m venv .venv }
    if (-not (Test-Path -LiteralPath $venvPython)) { Stop-Setup 'Could not create .venv.' }
}

Write-Step '4/5 Installing dependencies'
& $venvPython -m pip install --upgrade pip
if ($LASTEXITCODE -ne 0) { Stop-Setup 'pip upgrade failed. Check your internet connection.' }
& $venvPython -m pip install -r requirements.txt
if ($LASTEXITCODE -ne 0) { Stop-Setup 'Dependency installation failed.' }

Write-Step '5/5 Verifying imports'
& $venvPython -c 'import tkinter, pandas, numpy, matplotlib; print(pandas.__version__, numpy.__version__, matplotlib.__version__)'
if ($LASTEXITCODE -ne 0) { Stop-Setup 'An import failed.' }

Write-Host "`nSetup complete. Installed packages:" -ForegroundColor Green
& $venvPython -m pip list
exit 0

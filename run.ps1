# run.ps1 - launches the application with the .venv interpreter
$ErrorActionPreference = 'Continue'
Set-Location -LiteralPath $PSScriptRoot
$venvPython = Join-Path $PSScriptRoot '.venv\Scripts\python.exe'

if (-not (Test-Path -LiteralPath $venvPython)) {
    Write-Host '.venv not found. Run setup.ps1 first:' -ForegroundColor Yellow
    Write-Host '  powershell -NoProfile -ExecutionPolicy Bypass -File .\setup.ps1'
    exit 1
}
& $venvPython (Join-Path $PSScriptRoot 'main.py')
if ($LASTEXITCODE -ne 0) {
    Write-Host "The application stopped with error code $LASTEXITCODE (details above)." -ForegroundColor Red
}
exit $LASTEXITCODE

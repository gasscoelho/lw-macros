$ErrorActionPreference = "Stop"

$projectRoot = Split-Path -Parent $MyInvocation.MyCommand.Path
Set-Location $projectRoot

python -m PyInstaller `
  --noconfirm `
  --clean `
  --noconsole `
  --onefile `
  --name "LastWarAutomation" `
  --icon "assets\\images\\app.ico" `
  --add-data "assets;assets" `
  app\\ui\\app.py

# One-time setup for the job-hunter skill on Windows.
# Run in a normal (not admin) PowerShell window, from anywhere:
#   powershell -ExecutionPolicy Bypass -File "<path-to-skill>\scripts\setup.ps1"

$ErrorActionPreference = "Stop"
$scripts = Split-Path -Parent $MyInvocation.MyCommand.Path

Write-Host "1/3 Node packages for the CV builder..."
Push-Location $scripts
npm install --no-audit --no-fund
Pop-Location

Write-Host "2/3 Python packages for the checks..."
python -m pip install --user --quiet python-docx pdfplumber pypdf

Write-Host "3/3 LibreOffice (turns the CV into a PDF for the page check)..."
$so = @("C:\Program Files\LibreOffice\program\soffice.exe", "C:\Program Files (x86)\LibreOffice\program\soffice.exe") |
  Where-Object { Test-Path $_ } | Select-Object -First 1
if ($so) { Write-Host "   found: $so" }
else {
  Write-Host "   not found. Install it with:  winget install TheDocumentFoundation.LibreOffice"
  Write-Host "   then run this setup again."
}

Write-Host "Done. Start Claude Code in your career-ops folder, then type:  /job-hunter run the search"

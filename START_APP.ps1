# Hospital App - PowerShell Startup Script

Write-Host ""
Write-Host "==========================================================" -ForegroundColor Cyan
Write-Host "  HOSPITAL APP - FLASK APPLICATION" -ForegroundColor Cyan
Write-Host "==========================================================" -ForegroundColor Cyan
Write-Host ""

# Set location to script directory
Set-Location $PSScriptRoot

# Check if Python is installed
try {
    $pythonVersion = python --version 2>&1
    Write-Host "✓ Python: $pythonVersion" -ForegroundColor Green
} catch {
    Write-Host "ERROR: Python is not installed or not in PATH" -ForegroundColor Red
    Write-Host "Please install Python 3.8+ and add it to your PATH" -ForegroundColor Red
    Read-Host "Press Enter to exit"
    exit 1
}

# Install dependencies
Write-Host ""
Write-Host "Installing dependencies from requirements.txt..." -ForegroundColor Yellow
python -m pip install -r requirements.txt 2>&1 | Out-Null

if ($LASTEXITCODE -ne 0) {
    Write-Host "ERROR: Failed to install dependencies" -ForegroundColor Red
    Write-Host "Please run manually: python -m pip install -r requirements.txt" -ForegroundColor Red
    Read-Host "Press Enter to exit"
    exit 1
}

Write-Host "✓ Dependencies installed successfully" -ForegroundColor Green

# Run verification
Write-Host ""
Write-Host "Running verification checks..." -ForegroundColor Yellow
python verify_setup.py

if ($LASTEXITCODE -ne 0) {
    Write-Host "ERROR: Verification failed" -ForegroundColor Red
    Read-Host "Press Enter to exit"
    exit 1
}

# Start Flask app
Write-Host ""
Write-Host "==========================================================" -ForegroundColor Cyan
Write-Host "  STARTING FLASK APPLICATION" -ForegroundColor Cyan
Write-Host "==========================================================" -ForegroundColor Cyan
Write-Host ""
Write-Host "Access the app at: http://127.0.0.1:5000" -ForegroundColor Green
Write-Host "Press Ctrl+C to stop the server" -ForegroundColor Yellow
Write-Host ""

python app.py

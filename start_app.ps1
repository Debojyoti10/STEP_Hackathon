# PlayWise Streamlit Application Launcher (PowerShell)
# ==================================================
#
# This script automatically sets up the environment and launches
# the PlayWise Streamlit web application on Windows using PowerShell.
#
# Usage: Right-click and "Run with PowerShell" or run from PowerShell

Write-Host ""
Write-Host "==========================================" -ForegroundColor Cyan
Write-Host " PlayWise Music Engine - Streamlit App" -ForegroundColor Cyan
Write-Host "==========================================" -ForegroundColor Cyan
Write-Host ""

# Function to check if a command exists
function Test-Command($cmdname) {
    return [bool](Get-Command -Name $cmdname -ErrorAction SilentlyContinue)
}

# Check if Python is installed
Write-Host "[1/4] Checking Python installation..." -ForegroundColor Green
if (-not (Test-Command "python")) {
    Write-Host "ERROR: Python is not installed or not in PATH" -ForegroundColor Red
    Write-Host "Please install Python 3.8 or higher from https://python.org" -ForegroundColor Yellow
    Read-Host "Press Enter to exit"
    exit 1
}

$pythonVersion = python --version
Write-Host "Found: $pythonVersion" -ForegroundColor Green

# Install dependencies
Write-Host ""
Write-Host "[2/4] Installing required packages..." -ForegroundColor Green
try {
    pip install -r requirements.txt
    if ($LASTEXITCODE -ne 0) {
        throw "pip install failed"
    }
    Write-Host "Dependencies installed successfully!" -ForegroundColor Green
} catch {
    Write-Host "ERROR: Failed to install dependencies" -ForegroundColor Red
    Write-Host "Please check your internet connection and try again" -ForegroundColor Yellow
    Read-Host "Press Enter to exit"
    exit 1
}

# Check for PlayWise engine modules
Write-Host ""
Write-Host "[3/4] Checking PlayWise engine modules..." -ForegroundColor Green

$requiredFiles = @(
    "playwise_engine.py",
    "song.py", 
    "playlist_engine.py",
    "playback_history.py",
    "song_rating_tree.py",
    "song_lookup.py",
    "playlist_sorter.py",
    "system_snapshot.py",
    "artist_blocklist.py",
    "duration_visualizer.py",
    "app.py"
)

$missingFiles = @()
foreach ($file in $requiredFiles) {
    if (-not (Test-Path $file)) {
        $missingFiles += $file
    }
}

if ($missingFiles.Count -gt 0) {
    Write-Host "ERROR: Missing required files:" -ForegroundColor Red
    foreach ($file in $missingFiles) {
        Write-Host "  - $file" -ForegroundColor Red
    }
    Write-Host "Make sure all PlayWise engine files are in the same directory" -ForegroundColor Yellow
    Read-Host "Press Enter to exit"
    exit 1
}

Write-Host "All required modules found!" -ForegroundColor Green

# Launch Streamlit
Write-Host ""
Write-Host "[4/4] Starting PlayWise Streamlit application..." -ForegroundColor Green
Write-Host ""
Write-Host "The application will open in your default web browser" -ForegroundColor Cyan
Write-Host "URL: http://localhost:8501" -ForegroundColor Cyan
Write-Host ""
Write-Host "Press Ctrl+C to stop the application" -ForegroundColor Yellow
Write-Host "==========================================" -ForegroundColor Cyan
Write-Host ""

try {
    # Launch Streamlit
    streamlit run app.py
} catch {
    Write-Host ""
    Write-Host "ERROR: Failed to start Streamlit" -ForegroundColor Red
    Write-Host "Make sure Streamlit is installed: pip install streamlit" -ForegroundColor Yellow
    Read-Host "Press Enter to exit"
    exit 1
}

Write-Host ""
Write-Host "Application stopped." -ForegroundColor Green
Read-Host "Press Enter to exit"

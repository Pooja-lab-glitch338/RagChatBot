# Starts the chatbot locally and opens a free public Cloudflare tunnel to it.
# Run this by right-clicking it in File Explorer -> "Run with PowerShell",
# or from a PowerShell prompt: .\run_public.ps1

$ErrorActionPreference = "Stop"
$root = Split-Path -Parent $MyInvocation.MyCommand.Path

Write-Host "Starting Streamlit app..." -ForegroundColor Cyan
Start-Process powershell -WorkingDirectory $root -ArgumentList "-NoExit", "-Command", "streamlit run app.py"

Write-Host "Waiting for it to come up on http://localhost:8501 ..." -ForegroundColor Cyan
$ready = $false
for ($i = 0; $i -lt 30; $i++) {
    try {
        $resp = Invoke-WebRequest -Uri "http://localhost:8501" -UseBasicParsing -TimeoutSec 2
        if ($resp.StatusCode -eq 200) { $ready = $true; break }
    } catch {}
    Start-Sleep -Seconds 1
}
if (-not $ready) {
    Write-Host "Streamlit didn't respond within 30s - check its window for errors before continuing." -ForegroundColor Yellow
}

Write-Host "Starting Cloudflare tunnel..." -ForegroundColor Cyan
Start-Process powershell -WorkingDirectory $root -ArgumentList "-NoExit", "-Command", ".\cloudflared.exe tunnel --url http://localhost:8501"

Write-Host ""
Write-Host "Two new windows just opened: one running Streamlit, one running the tunnel." -ForegroundColor Green
Write-Host "Look in the TUNNEL window for a box containing a line like https://xxxxx.trycloudflare.com" -ForegroundColor Green
Write-Host "That link is your public URL for this session - share that one." -ForegroundColor Green
Write-Host ""
Write-Host "To stop everything later: just close both of those windows." -ForegroundColor Green

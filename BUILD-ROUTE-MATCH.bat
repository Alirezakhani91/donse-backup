@echo off
cd /d "%~dp0"
python build_route_match.py
if errorlevel 1 (
  echo ERROR: Index creation failed. Do not publish yet.
  pause
  exit /b 1
)
echo.
echo Ready. Publish index.html, guest.html, route-config.json and route-match-index.json with Git.
pause

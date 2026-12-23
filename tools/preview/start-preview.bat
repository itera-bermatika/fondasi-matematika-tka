@echo off
setlocal
cd /d "%~dp0"
where py >nul 2>&1
if %errorlevel%==0 (
  start "" "http://localhost:8765/catalog.html"
  py -3 -m http.server 8765 --bind 127.0.0.1
  goto :end
)
where python >nul 2>&1
if %errorlevel%==0 (
  start "" "http://localhost:8765/catalog.html"
  python -m http.server 8765 --bind 127.0.0.1
  goto :end
)
echo Python belum terpasang. Instal Python 3 atau jalankan preview melalui server lokal lain.
pause
:end

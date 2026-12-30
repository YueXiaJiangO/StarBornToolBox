@echo off
setlocal
cd /d "%~dp0"

set "BACKEND_PORT=8765"

netstat -ano -p tcp | findstr /C:":%BACKEND_PORT%" | findstr /C:"LISTENING" >nul
if errorlevel 1 (
  echo [backend] starting uvicorn on 127.0.0.1:%BACKEND_PORT% ...
  start "StarBornToolBox backend" /D "%~dp0" cmd /k uv run uvicorn backend.app.main:app --reload --port %BACKEND_PORT%
) else (
  echo [backend] port %BACKEND_PORT% already listening - skipping.
)

echo [frontend] starting Vite dev server ...
start "StarBornToolBox frontend" /D "%~dp0frontend" cmd /k pnpm dev

timeout /t 3 /nobreak >nul

endlocal

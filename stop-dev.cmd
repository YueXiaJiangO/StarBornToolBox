@echo off
setlocal
echo [stop] stopping StarBornToolBox backend (8765) and frontend (5173) ...
powershell -NoProfile -ExecutionPolicy Bypass -Command "& { $hits = Get-CimInstance Win32_Process | Where-Object { $p = $_; $p.ProcessId -ne $PID -and $p.Name -match '^(python|pythonw|uv|node|cmd)\.exe$' -and $p.CommandLine -and ($p.CommandLine -like '*backend.app.main*' -or $p.CommandLine -like '*StarBornToolBox\frontend*' -or $p.CommandLine -like '*pnpm dev*') }; foreach ($p in $hits) { Write-Host ('[stop] ' + $p.Name + ' PID ' + $p.ProcessId); & taskkill /PID $p.ProcessId /T /F 2>$null | Out-Null }; foreach ($port in 8765,5173) { Get-NetTCPConnection -LocalPort $port -State Listen -ErrorAction SilentlyContinue | ForEach-Object { Write-Host ('[stop] port ' + $port + ' PID ' + $_.OwningProcess); & taskkill /PID $_.OwningProcess /T /F 2>$null | Out-Null } } }"
echo [stop] done.
endlocal

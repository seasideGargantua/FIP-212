@echo off

set "algo=%1"

if "%algo%"=="dfs" goto run
if "%algo%"=="bfs" goto run

echo usage: run_search.bat dfs^|bfs
exit /b 1

:run
echo running %algo%
python -c "print('ok', '%algo%')"

exit /b 0

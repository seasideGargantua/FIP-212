@echo off
rem run_search.bat  dfs ^| bfs
rem arg1 selects the search; missing or invalid arg prints usage
set algo=%1

if "%algo%"=="" goto usage
if /i "%algo%"=="dfs" goto run
if /i "%algo%"=="bfs" goto run
goto usage

:run
echo running %algo%
python search_cli.py %algo%
if errorlevel 1 exit /b 1
exit /b 0

:usage
echo usage: run_search.bat dfs^|bfs
exit /b 1

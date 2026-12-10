@echo off
set algo=%1

if "%algo%"=="dfs" (
  echo running dfs
  python dfs_maze.py
) else if "%algo%"=="bfs" (
  echo running bfs
  python bfs_shortest.py
) else (
  echo usage: %0 dfs^|bfs
  exit /b 1
)

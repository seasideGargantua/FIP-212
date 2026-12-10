#!/bin/bash
# run_search.sh  dfs|bfs
# 第 1 个参数决定跑哪个搜索，缺参或非法则打 usage 并以非 0 退出。

algo="$1"

case "$algo" in
  dfs|bfs)
    echo "running $algo"
    python search_cli.py "$algo" || exit 1
    exit 0
    ;;
  *)
    echo "usage: ./run_search.sh dfs|bfs"
    exit 1
    ;;
esac

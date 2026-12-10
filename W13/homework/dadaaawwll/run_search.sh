#!/usr/bin/env bash

usage() {
    printf 'Usage: %s {dfs|bfs}\n' "${0##*/}" >&2
    exit 2
}

if [ "$#" -ne 1 ]; then
    usage
fi

algo="$1"
case "$algo" in
    dfs|bfs) ;;
    *) usage ;;
esac

script_dir="$(CDPATH= cd -- "$(dirname -- "$0")" && pwd)" || exit 1
printf 'running %s\n' "$algo"

if command -v python3 >/dev/null 2>&1; then
    exec python3 "$script_dir/search.py" "$algo"
else
    exec python "$script_dir/search.py" "$algo"
fi

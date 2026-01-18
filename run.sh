#!/bin/sh
keyword_search() {
    uv run python3 src/anime_rag/keyword_search_cli.py "$@"
}

# -- dispatched --
cmd="$1"
shift

# check function exists?
if command -v "$cmd" > /dev/null 2>&1; then
    "$cmd" "$@"
else
    echo "Unknown command: $cmd"
    exit 1
fi

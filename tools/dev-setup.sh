#!/usr/bin/env bash
# Check that this machine has what the project needs. It installs nothing.
set -u

missing=0
for tool in task luajit lua5.1 stylua luacheck uv node gh lychee; do
    if command -v "$tool" > /dev/null; then
        echo "ok:      $tool"
    else
        echo "missing: $tool"
        missing=1
    fi
done
[ "$missing" = 0 ] || echo "See docs/DEVELOPMENT.md."
exit "$missing"

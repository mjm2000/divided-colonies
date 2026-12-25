#!/usr/bin/env bash
# build, then check braces and keys of the mod
set -e; cd "$(dirname "$0")"
/etc/profiles/per-user/jimmy/bin/python3 build.py "$@"
cd ../../build/great_awakenings
ParadoxModErrorChecker file | tail -5
timeout 100 ParadoxModErrorChecker $STRICT 2>&1 | tail -70

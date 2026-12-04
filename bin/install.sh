#!/usr/bin/env bash
# 依 skills.yaml 在本機建捷徑（加 --dry-run 只顯示不執行）
set -euo pipefail
exec python3 "$(dirname "$0")/lib/skills.py" install "$@"

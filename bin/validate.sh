#!/usr/bin/env bash
# 檢查 skills.yaml 和每個 skill 的格式
set -euo pipefail
exec python3 "$(dirname "$0")/lib/skills.py" validate "$@"

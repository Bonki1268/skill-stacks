#!/usr/bin/env bash
# 打包 dist/<名稱>.zip（不給名稱就打包所有 targets 含 claude-ai 的）
set -euo pipefail
exec python3 "$(dirname "$0")/lib/skills.py" package "$@"

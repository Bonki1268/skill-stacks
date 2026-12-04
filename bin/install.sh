#!/usr/bin/env bash
# 依 skills.yaml 在本機建捷徑（加 --dry-run 只顯示不執行）
set -euo pipefail
dir="$(cd "$(dirname "$0")" && pwd)"
# 啟用 .githooks/（commit 前自動更新 SKILLS.md）
if [[ " $* " != *" --dry-run "* ]]; then
  git -C "$dir/.." config core.hooksPath .githooks
fi
exec python3 "$dir/lib/skills.py" install "$@"

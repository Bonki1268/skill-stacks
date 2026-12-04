#!/usr/bin/env bash
# 從 skills.yaml 重新產生 SKILLS.md（給人看的 skill 清單）。加 --check 只檢查不寫入。
set -euo pipefail
exec python3 "$(dirname "$0")/lib/skills.py" catalog "$@"

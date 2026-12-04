# skill-stacks

同時管理 claude.ai、Claude Code、Codex 三個平台的 skill。完整規劃見 [skill倉庫規劃.md](skill倉庫規劃.md)。

## 結構

- `skills/own/`：自己寫的 skill
- `skills/third-party/`：網路上抓的 skill（保留原 LICENSE，`skills.yaml` 一定要寫 `upstream`）
- `skills.yaml`：每個 skill 的來源、用途和要裝到哪些平台
- [`plugin-docs/`](plugin-docs/)：用 `/plugin` 安裝的 plugin 的功能說明（plugin 不收進倉庫，這裡只放說明）
- [`SKILLS.md`](SKILLS.md)：給人看的 skill 清單，由 `skills.yaml` 自動產生，不要手動改

## 指令

| 指令 | 用途 |
|---|---|
| `bin/validate.sh` | 檢查格式（push 或開 PR 時 Actions 也會跑） |
| `bin/catalog.sh [--check]` | 重新產生 `SKILLS.md`（commit 時會自動跑） |
| `bin/install.sh [--dry-run]` | 在本機建捷徑到 Claude Code / Codex，並啟用 `.githooks/` |
| `bin/package.sh [名稱...]` | 打包 `dist/<名稱>.zip`，給 claude.ai 上傳 |

需要 Python 3 和 PyYAML（`pip install pyyaml`）。

## 平常的流程

- 改 skill → push，Actions 自動檢查
- 更新本機 → `git pull`
- 更新 claude.ai → `git tag vX.Y.Z && git push --tags`，到 GitHub Release 下載 zip 上傳
- 換電腦 → `git clone` 後執行 `bin/install.sh`

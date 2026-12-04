# 用 GitHub 管理 Skill 倉庫：規劃書

> 目標：用一個 GitHub 倉庫，同時管理 **claude.ai**、**Claude Code**、**Codex** 三個平台的 skill。
> 最後更新：2026-12-04

---

## 1. 查證結果

| 問題 | 結果 |
|---|---|
| claude.ai 會同步到 Claude Code 嗎？ | ✅ 會，官方確認**只能單向**：claude.ai → Claude Code。新 session 開始時同步，之後約每 10 分鐘檢查一次 |
| 可以關掉同步嗎？ | ✅ 可以，在 Claude Code 設定裡把 `syncClaudeAiSkills` 設成 `false` |
| 怎麼上傳到 claude.ai？ | 只能在網頁上手動上傳：Customize → Skills → + → Create skill → Upload a skill，上傳 zip |
| 能用 API 自動上傳嗎？ | ⚠️ `/v1/skills` 這個 API 是給 Claude API 用的，**不會出現在 claude.ai 帳號**，所以這一步沒辦法自動化 |
| Codex 從哪裡讀個人 skill？ | ⚠️ 沒查到確定答案。官方文件確定專案層級是 `.agents/skills`，個人層級有資料寫 `~/.codex/skills`。不過這台電腦上的 Codex 版 skill 放在 `~/.agents/skills/` |

三個平台的 skill 格式一樣，都是一個 `SKILL.md`（開頭寫 `name` 和 `description`），所以同一份檔案可以通用。

---

## 2. 架構

```
          GitHub（private repo，唯一來源）
          │
  ┌───────┼──────────────────┐
  │       │                  │
git pull  git pull     GitHub Actions 打包 zip
  │       │                  │ 手動上傳
  ▼       ▼                  ▼
Codex   Claude Code ◄──同步── claude.ai
（捷徑）（捷徑）
```

| 平台 | 讀取位置 | 從倉庫更新的方式 |
|---|---|---|
| Claude Code | `~/.claude/skills/<名稱>/` | 建捷徑（symlink）指向倉庫，`git pull` 後立刻生效 |
| Codex | `~/.agents/skills/<名稱>/`（待確認） | 同上 |
| claude.ai | 雲端 | GitHub Actions 打包 zip，手動上傳 |

---

## 3. 倉庫結構

```
skill-stacks/                  ← 建議設成 private repo
├── skills/
│   ├── own/                   ← 自己寫的
│   │   ├── character-sheet-prompt/
│   │   └── storyboard-prompt/
│   └── third-party/           ← 從網路上抓的
│       ├── archify/
│       ├── design/
│       │   ├── SKILL.md
│       │   ├── scripts/
│       │   └── references/
│       ├── ui-ux-pro-max/
│       └── ...
├── skills.yaml                ← 每個 skill 要裝到哪些平台、從哪裡來
├── SKILLS.md                  ← 給人看的 skill 清單，由 skills.yaml 自動產生
├── bin/
│   ├── catalog.sh             ← 重新產生 SKILLS.md
│   ├── install.sh             ← 依 skills.yaml 在本機建捷徑
│   ├── package.sh             ← 產生 dist/<名稱>.zip
│   ├── validate.sh            ← 檢查格式
│   └── lib/skills.py          ← 四個腳本共用的程式，平常不用動
├── .githooks/pre-commit       ← commit 前自動更新 SKILLS.md
├── .github/workflows/
│   ├── validate.yml           ← push 或開 PR 時檢查
│   └── release.yml            ← 打 tag 時把 zip 放到 GitHub Release
├── dist/                      ← 打包時才會出現，不會上傳 GitHub
├── README.md                  ← 倉庫首頁的簡短說明
├── .gitignore                 ← 不上傳的檔案（dist/、.DS_Store 等）
└── skill倉庫規劃.md            ← 這份規劃書
```

整個倉庫分成三塊：**skill 放哪裡**（`skills/`）、**設定寫在哪裡**（`skills.yaml`）、**工具在哪裡**（`bin/`、`.github/workflows/`）。

### 3.1 `skills/`：放 skill 本體

所有 skill 依來源分兩個資料夾，每個 skill 是一個資料夾，裡面至少有一個 `SKILL.md`：

```
skills/third-party/design/
├── SKILL.md        ← 必要，開頭寫 name 和 description
├── scripts/        ← 選用，skill 要執行的程式
└── references/     ← 選用，參考資料
```

資料夾還沒放 skill 時，裡面的 `.gitkeep` 只是讓 Git 保留空資料夾。

兩類分開放的原因：

| | `own/`（自己寫的） | `third-party/`（網路上抓的） |
|---|---|---|
| 修改 | 直接改 | 盡量不改；要改的話在 commit 寫清楚，方便之後合併上游 |
| 更新 | 自己決定 | 照 `upstream` 拉新版，手動合併 |
| 授權 | 自己的 | 保留原本的 LICENSE 檔，不能刪 |
| `upstream` | 不需要 | 一定要寫 |

安裝和打包時，平台看到的名稱還是 skill 資料夾名稱（例如 `design`），`own/`、`third-party/` 這一層只在倉庫裡用來分類，不會出現在 `~/.claude/skills/` 或 zip 裡。

### 3.2 `skills.yaml`：每個 skill 的設定

記錄每個 skill 的四件事：

| 欄位 | 意思 |
|---|---|
| `source` | 從哪來：`own` 或 `third-party`，要跟放的資料夾一致 |
| `targets` | 要裝到哪些平台（見下表） |
| `upstream` | 原始來源，`third-party` 一定要寫 |
| `summary` | 一句話說明用途，一定要寫，會出現在 `SKILLS.md` |

`targets` 有三個選項：

| 值 | 意思 |
|---|---|
| `claude-ai` | 打包成 zip 上傳 claude.ai，之後會自動同步回 Claude Code |
| `claude-code` | 在 `~/.claude/skills/` 建捷徑 |
| `codex` | 在 `~/.agents/skills/` 建捷徑 |

最上面的 `settings` 寫各平台的安裝位置。**每加一個 skill，資料夾要放進去，這裡也要登記，兩邊都要有**，否則 `validate.sh` 會報錯。

範例：

```yaml
settings:
  claude_code_dir: ~/.claude/skills
  codex_dir: ~/.agents/skills        # 規則 3：Codex 的安裝位置寫成設定值
skills:
  character-sheet-prompt:
    summary: 把角色外貌和畫風轉成「角色設計圖」提示詞
    source: own
    targets: [claude-ai]
  design:
    summary: 綜合設計：品牌識別、Logo、企業識別、簡報、橫幅、圖示
    source: third-party
    targets: [claude-ai, codex]      # Claude Code 靠 claude.ai 同步
    upstream: <原作者的 repo>          # claudekit
```

### 3.3 `bin/`：四個工具

| 指令 | 什麼時候用 | 做什麼 |
|---|---|---|
| `bin/validate.sh` | 改完 skill 後 | 檢查格式（規則 4 列的項目） |
| `bin/catalog.sh` | 改了 `skills.yaml` 後（commit 時會自動跑） | 重新產生 `SKILLS.md`；加 `--check` 只檢查不寫入 |
| `bin/install.sh` | 第一次設定、換電腦、改了 `targets` 後 | 依 `skills.yaml` 建捷徑，指向倉庫裡的 skill；順便啟用 `.githooks/` |
| `bin/package.sh [名稱...]` | 要更新 claude.ai 時 | 打包成 `dist/<名稱>.zip`；不給名稱就打包所有 `targets` 含 `claude-ai` 的 |

`install.sh` 的行為：
- `targets` 有 `claude-ai` 的不在 Claude Code 建捷徑（規則 1）
- 遇到已經存在、而且不是捷徑的資料夾，會跳過並提醒，不會刪掉
- 從 `skills.yaml` 拿掉的 skill，會清掉它指向倉庫的舊捷徑
- 加 `--dry-run` 只顯示要做什麼，不實際執行
- 可以用環境變數 `CLAUDE_CODE_SKILLS_DIR`、`CODEX_SKILLS_DIR` 暫時改安裝位置

`SKILLS.md` 怎麼保持最新：
- 內容全部從 `skills.yaml` 產生，不要手動改
- commit 時 `.githooks/pre-commit` 會自動重新產生並加進同一個 commit（`install.sh` 會設定 `git config core.hooksPath .githooks`）
- 忘了也沒關係：`validate.sh` 會檢查 `SKILLS.md` 是否跟 `skills.yaml` 一致，GitHub Actions 會擋下沒同步的 push

用捷徑的好處是 Claude Code 和 Codex 直接讀倉庫裡的檔案，`git pull` 拿到新版就馬上生效，不用再複製。

腳本需要 Python 3 和 PyYAML（`pip install pyyaml`）。

### 3.4 `.github/workflows/`：GitHub 自動做的事

- **`validate.yml`**：每次 push 或開 PR，自動跑 `validate.sh` 和 `package.sh`。有錯會在 GitHub 上顯示紅色叉叉。
- **`release.yml`**：push 一個 `v` 開頭的 tag（例如 `v1.0.0`），自動打包要上傳 claude.ai 的 skill，放到 GitHub Releases 頁面讓你下載。

---

## 4. 四條規則

1. **`targets` 有 `claude-ai` 的，就不在 `~/.claude/skills/` 建捷徑。**
   claude.ai 會把它同步到 Claude Code 的 `~/.claude/skills/synced/<帳號ID>/`，再建捷徑就會重複。之前 ui-ux-pro-max 出現兩份就是這個原因。

2. **腳本一律用相對路徑。**
   同步下來的檔案放在 `synced/<帳號ID>/<名稱>/`，寫死的 `~/.claude/skills/...` 或 `~/.Codex/skills/...` 都會找不到。
   改成「執行此 skill 資料夾內的 `scripts/search.py`」這種寫法。

3. **Codex 的安裝位置寫成設定值**，預設是 `~/.agents/skills`。
   第一次裝完，在 Codex 裡確認看得到 skill；看不到就改成 `~/.codex/skills`。兩個都裝可能會重複。

4. **`validate.sh` 要檢查：**
   - `SKILL.md` 一定要有 `name` 和 `description`
   - `name` 要跟資料夾名稱一樣
   - 不能有絕對路徑（`~/.claude`、`~/.Codex`、`/Users/` 等）
   - zip 解開後第一層就是 skill 資料夾
   - skill 放在 `own/` 或 `third-party/`，要跟 `skills.yaml` 的 `source` 一致
   - `third-party/` 的 skill 一定要有 `upstream`
   - 兩個資料夾裡不能有同名的 skill
   - 每個 skill 都要有 `summary`
   - `SKILLS.md` 要跟 `skills.yaml` 一致

---

## 5. 哪些 skill 不放進倉庫

| 類型 | 例子 | 怎麼管理 |
|---|---|---|
| Plugin 裡的 skill | claude-mem、comfy-cloud、floorplan | 繼續用 `/plugin` 管理 |
| Anthropic 提供的 skill | docx、pdf、pptx、xlsx、skill-creator 等 | 在 claude.ai 開關 |
| Claude Code 內建的 skill | code-review、simplify、loop 等 | 不用管 |

第三方 skill 會複製進 `skills/third-party/`，用 `upstream` 記下來源，要更新時再手動合併。

---

## 6. 另一個做法（比較單純，但會少東西）

把 `syncClaudeAiSkills` 設成 `false`，Claude Code 就只讀倉庫的捷徑，規則 1 就不需要了。

- **優點：** Claude Code 只有一個來源，不會重複
- **缺點：** Anthropic 提供的 docx、pdf、pptx、xlsx 等 skill 也不會再同步到 Claude Code

**建議：** 維持同步，用規則 1 來避免重複。

---

## 7. 平常的流程

| 情境 | 做法 |
|---|---|
| 新增 skill | 放進 `skills/own/` 或 `skills/third-party/`，在 `skills.yaml` 登記（含 `summary`），commit 時 `SKILLS.md` 會自動更新，執行 `bin/validate.sh`，需要的話再執行 `bin/install.sh` |
| 改 skill | 改完 push，Actions 會自動檢查 |
| 更新本機 | `git pull`，Claude Code 和 Codex 馬上生效。需要的話重開 Codex |
| 更新 claude.ai | `git tag vX.Y.Z && git push --tags`，到 GitHub Release 下載 zip 上傳，約 10 分鐘內同步回 Claude Code |
| 換電腦 | `git clone` 再執行 `bin/install.sh` |

---

## 8. 搬遷步驟

1. **建立倉庫**：建立 private repo，分兩類搬進來：
   - `skills/third-party/`：`~/.claude/skills/` 的 8 個 skill
     archify（tt-a1i）、banner-design、brand、design、design-system、slides、ui-styling（以上 claudekit）、ui-ux-pro-max
   - `skills/own/`：character-sheet-prompt、storyboard-prompt
     這兩個目前只在 claude.ai 上，從 `~/.claude/skills/synced/<帳號ID>/` 複製一份進倉庫
2. **合併版本並修路徑**：每個 skill 只留一份，把 Claude Code 版（`~/.claude/...`）和 Codex 版（`~/.Codex/...`）合併成相對路徑。
   目前兩邊內容不同的有 banner-design、design、ui-ux-pro-max。
3. **改成捷徑**：備份 `~/.claude/skills/` 和 `~/.agents/skills/`，移除舊檔案後執行 `install.sh`。
4. **上傳 claude.ai**：`targets` 有 `claude-ai` 的打包上傳，並關掉 claude.ai 上的舊版本：
   - `ui-ux-pro-max`（已有同步版本，換成倉庫版）
   - `grill-me` 或 `grilling` 擇一關閉（功能重複）
5. **確認**：開新的 Claude Code session 和 Codex，確認每個 skill 都只出現一次。

---

## 參考資料

- [Use skills in Claude（Claude 說明中心）](https://support.claude.com/en/articles/12512180-use-skills-in-claude)
- [Agent Skills overview（Claude Platform Docs）](https://platform.claude.com/docs/en/agents-and-tools/agent-skills/overview)
- [Codex Agent Skills（OpenAI）](https://developers.openai.com/codex/skills)
- [Build skills（OpenAI）](https://learn.chatgpt.com/docs/build-skills)

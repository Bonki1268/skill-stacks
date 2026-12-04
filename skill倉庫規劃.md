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
├── bin/
│   ├── install.sh             ← 依 skills.yaml 在本機建捷徑
│   ├── package.sh             ← 產生 dist/<名稱>.zip
│   └── validate.sh            ← 檢查格式
└── .github/workflows/
    ├── validate.yml           ← push 或開 PR 時檢查
    └── release.yml            ← 打 tag 時把 zip 放到 GitHub Release
```

兩類分開放的原因：

| | `own/`（自己寫的） | `third-party/`（網路上抓的） |
|---|---|---|
| 修改 | 直接改 | 盡量不改；要改的話在 commit 寫清楚，方便之後合併上游 |
| 更新 | 自己決定 | 照 `upstream` 拉新版，手動合併 |
| 授權 | 自己的 | 保留原本的 LICENSE 檔，不能刪 |
| `upstream` | 不需要 | 一定要寫 |

安裝和打包時，平台看到的名稱還是 skill 資料夾名稱（例如 `design`），`own/`、`third-party/` 這一層只在倉庫裡用來分類，不會出現在 `~/.claude/skills/` 或 zip 裡。

`skills.yaml` 範例：

```yaml
settings:
  claude_code_dir: ~/.claude/skills
  codex_dir: ~/.agents/skills        # 規則 3：Codex 的安裝位置寫成設定值
skills:
  character-sheet-prompt:
    source: own
    targets: [claude-ai]
  storyboard-prompt:
    source: own
    targets: [claude-ai]
  design:
    source: third-party
    targets: [claude-ai, codex]      # Claude Code 靠 claude.ai 同步
    upstream: <原作者的 repo>          # claudekit
  archify:
    source: third-party
    targets: [claude-code, codex]    # 要跑本機腳本，不上 claude.ai
    upstream: https://github.com/tt-a1i/archify
```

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
| 改 skill | 改完 push，Actions 會自動檢查 |
| 更新本機 | `git pull`，Claude Code 和 Codex 馬上生效。需要的話重開 Codex |
| 更新 claude.ai | 打 tag，到 GitHub Release 下載 zip 上傳，約 10 分鐘內同步回 Claude Code |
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

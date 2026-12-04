# claude-mem

claude-mem 讓 Claude Code 有跨 session 的記憶：它在背景記錄每次對話做了什麼，下一個 session 開始時，把相關的紀錄帶回來。

| 項目 | 內容 |
|---|---|
| 版本 | 17.1.1 |
| 作者 | Alex Newman（[thedotmack/claude-mem](https://github.com/thedotmack/claude-mem)） |
| 授權 | Apache-2.0 |
| 安裝方式 | `/plugin`，市集 `thedotmack` |
| 內容 | 30 個 skill、9 個 hook、1 個 MCP 伺服器（mcp-search） |
| 成本 | 每個 session 固定多約 2,900 token，另外 SessionStart 會帶入上次的記憶摘要 |
| 資料放哪裡 | 本機 SQLite 資料庫，在 `~/.claude-mem/`；要同步到雲端，用 cloud-sync 另外設定 |

指令名稱前面都會加 `claude-mem:`，例如 `/claude-mem:make-plan`。

## 一、自動在背景做的事（hook）

| 時機 | 做什麼 |
|---|---|
| Setup、SessionStart | 檢查版本、啟動背景 worker，把上次的記憶和待辦清單帶進對話 |
| UserPromptSubmit | 記錄你輸入的內容 |
| PreToolUse、PostToolUse、PostToolUseFailure | 記錄 Claude 用了哪些工具、結果如何，整理成「觀察紀錄」 |
| Stop、SubagentStop、SessionEnd | 整理這次 session 的摘要 |

這就是每次開 session 時，對話開頭會出現「上次做了什麼」那一段的原因。

## 二、MCP 工具（mcp-search）

給 Claude 用來查記憶的工具：search、timeline、get_observations 這三個是主要的搜尋流程，另外有 work_state_write 和 work_state_read 管理待辦清單，save_memory 存筆記，還有建立知識庫（corpus）的工具。

## 三、30 個 skill

### 記憶與回顧

| Skill | 用途 |
|---|---|
| mem-search | 搜尋過去的記憶：「之前解決過嗎？」「上次怎麼做的？」 |
| handoff | 產生 HANDOFF.md，記下目標、現況、改過的檔案、失敗的嘗試，讓新的 session 接手 |
| knowledge-agent | 從記憶建立特定主題的知識庫，再拿來問問題 |
| timeline-report | 把整個專案的歷史寫成一篇敘事報告 |
| weekly-digests | 把專案歷史按週寫成一章章的摘要 |
| request-progress | 把最近的對話整理成一個個需求，評估進度 |
| owner-goals | 從你自己打的提示詞整理出你想要什麼（目標、要求、規則） |
| screenpipe | 搜尋 Screenpipe 錄下的螢幕和聲音紀錄 |
| how-it-works | 解釋 claude-mem 怎麼運作、資料放哪裡 |

### 規劃與執行

| Skill | 用途 |
|---|---|
| make-plan | 寫分階段的實作計畫，先查文件 |
| do | 用 subagent 執行 make-plan 寫好的計畫 |
| build | 全自動：make-plan、do、babysit 串起來 |
| build-and-release | build 之後再發布 |
| pathfinder | 把程式碼庫依功能畫成流程圖，找出重複的地方，提出統一架構 |
| learn-codebase | 把整個程式碼庫的原始檔全部讀一遍 |
| smart-explore | 用 tree-sitter 解析程式結構，省 token 地找函式 |

### PR 與發布

| Skill | 用途 |
|---|---|
| babysit | 盯 PR 或審查流程，直到可以合併 |
| childhood | 發布之後繼續盯：套件、正式環境、晚到的 CI 或使用者回報 |
| release | 全自動發布：version-bump 加 childhood |
| version-bump | 只給 claude-mem 自己的 repo 用的發版流程，你用不到 |
| oh-my-issues | 把一堆 GitHub issue 依根本原因分群，整理成少數幾個主 issue |
| standup | 唯讀比較多個 worktree、分支或 PR 的變更，產出一份整合計畫 |

### 設定與維護

| Skill | 用途 |
|---|---|
| backup-setup | 設定、檢查、還原本機記憶資料庫的備份 |
| cloud-sync | 設定同步到 cmem.ai Pro（付費） |
| mode-creator | 自訂 claude-mem 要記哪些類型的東西，可加 Telegram 通知 |
| ccs-align | 定時檢查背景 worker 和記憶快取的進階功能 |
| agent-cost-report | 估算一段期間 agent 花了多少錢（用 OpenRouter 定價估計） |

### 其他

| Skill | 用途 |
|---|---|
| what-the | 用白話拆解技術的東西：誰、什麼、哪裡、為什麼、何時 |
| design-is | 用 Dieter Rams 的十條設計原則審查設計 |
| wowerpoint | 把一份文件做成 NotebookLM 風格的可愛簡報 |

## 四、和其他 skill 重疊的功能

| 功能 | claude-mem | 其他的 | 建議 |
|---|---|---|---|
| 盯 PR 到合併 | babysit | pstack 的 babysit、fix-ci；steward（內建） | 三個都會做，建議擇一 |
| 規劃 | make-plan、pathfinder | pstack 的 architect、figure-it-out | 用 pstack 時，poteto-mode 會自己挑 architect |
| 執行計畫 | do、build | pstack 的 swarm、arena、poteto-mode | do 照計畫分派；swarm、arena 是同時多做幾份 |
| 接手、回顧工作 | handoff、mem-search、standup、weekly-digests | pstack 的 recall、ketchup、what-did-i-get-done | claude-mem 有跨 session 的記憶，比較完整 |
| 白話解釋 | what-the | pstack 的 bro、teach | 重疊 |
| 理解程式碼 | learn-codebase、smart-explore、pathfinder | floorplan、pstack 的 how | floorplan 畫地圖；learn-codebase 全讀一遍，很花 token |
| 設計審查 | design-is | ui-ux-pro-max、design-taste-frontend | design-is 看原則；另外兩個看實際畫面 |
| 簡報 | wowerpoint | slides、pptx | 只有 wowerpoint 是 NotebookLM 風格 |
| 待辦清單 | work_state（MCP） | Claude Code 內建的待辦工具 | claude-mem 要求用它自己的，跨 session 會保留 |

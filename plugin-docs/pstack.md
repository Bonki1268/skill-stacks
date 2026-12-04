# pstack

pstack 是一套嚴謹的軟體工程工作流程。它的入口是 `poteto-mode`：先判斷任務屬於哪一種 playbook，開好待辦清單，再依步驟呼叫其他 skill。

| 項目 | 內容 |
|---|---|
| 安裝版本 | [michael-denyer/pstack-claude](https://github.com/michael-denyer/pstack-claude) 0.9.176，2026-12-04 安裝 |
| 原作者 | Lauren Tan（poteto），原版是 Cursor 的 plugin（[cursor/plugins](https://github.com/cursor/plugins/tree/main/pstack)） |
| 授權 | MIT |
| 安裝方式 | `/plugin marketplace add michael-denyer/pstack-claude`，再 `/plugin install pstack@pstack-claude` |
| 怎麼管理 | 用 `/plugin` 更新，不收進倉庫（見規劃書第 5 節） |
| 內容 | 68 個 skill、4 個 agent、1 個 hook |
| 成本 | 每個 session 固定多約 5,700 token（skill 說明加上 hook 的路由說明） |

指令名稱前面都會加 `pstack:`，例如 `/pstack:poteto-mode`。

## 一、自動觸發的方式

開 session、`/clear`、壓縮對話後，SessionStart hook 會加一段路由說明，要 Claude 在以下情況先用 `poteto-mode`：

- 改動超過一個檔案，或改了其他檔案會呼叫的函式簽章
- 涉及設計或架構的選擇
- 原因還不知道的 bug，或效能問題

只改一個檔案、問問題、一行修改，就直接做，不走 pstack。要關掉這個 hook，用 `/pstack:setup-pstack`。

hook 只讀設定檔、輸出文字，不連網，也不改檔案。

## 二、poteto-mode 的 22 個 playbook

| 類別 | playbook |
|---|---|
| 寫程式 | feature（新功能）、bug-fix（修 bug）、refactoring（重構）、prototype（原型）、multi-phase-plan（分階段計畫） |
| 查問題 | investigation（調查）、perf-issue（效能問題）、runtime-forensics（執行期鑑識）、trace-forensics（trace 分析）、visual-parity（畫面比對） |
| 改善品質 | hillclimb（逐步優化指標）、eval（評估）、authoring-a-skill（寫 skill） |
| PR 與出貨 | opening-a-pr（開 PR）、babysit（盯 PR）、shipping（出貨）、autopilot-stack、autopilot-full（自動駕駛） |
| 工作管理 | autonomous-run（無人值守執行）、pause-safely（安全暫停）、session-pickup（接手上次的工作）、worktree-cleanup（清理 worktree） |

## 三、68 個 skill

### 入口與設定

| Skill | 用途 |
|---|---|
| poteto-mode | 主要入口：選 playbook、開待辦、派 subagent、驗證成果 |
| poteto-help | 問 pstack 怎麼用、該選哪個 skill |
| setup-pstack | 設定各角色用哪個模型，或開關 SessionStart hook |
| automate-me | 把你的工作習慣寫成一個個人 `-mode` skill |

### 理解與解釋

| Skill | 用途 |
|---|---|
| how | 某段程式怎麼運作、東西該放哪一層 |
| why | 為什麼這樣設計、當初的取捨，附引用 |
| teach | 結合 how 和 why，把一整塊工作講到你真的懂 |
| bro | 把上一則回覆改成白話，不用術語 |
| in-your-own-words | 用自己的話複述你的目標，確認理解一致 |
| reframe | 教你這件事的專業術語，再用它們重寫你的描述 |
| recall | 從對話紀錄和現況整理出你最近在做什麼 |
| ketchup | 整理這段對話裡改了什麼、哪些事在等你決定 |
| ketchup-video | 同 ketchup，另外附一段有字幕的投影片影片 |
| what-did-i-get-done | 整理一段時間內你寫的 commit，變成進度報告 |

### 設計與規劃

| Skill | 用途 |
|---|---|
| architect | 先畫型別、函式簽章、模組結構，再寫程式 |
| figure-it-out | 沒有合適的 playbook 時，自己設計一份可稽核的流程 |
| sharpen | 把任務變得更深、不是更大，再重寫提示詞 |
| statechart | 用 TLA+ 檢查狀態流程，畫成 Mermaid 狀態圖 |

### 平行執行

| Skill | 用途 |
|---|---|
| arena | 同一件事派 N 個候選一起做，選最好的當底，再把其他人的優點嫁接進去 |
| swarm | 派 N 個 worker 平行做，最後彙整成一份報告 |

### 審查與驗證

| Skill | 用途 |
|---|---|
| interrogate | 讓對手模型挑戰改動或設計，只留下實際跑過能證明的問題 |
| blast-radius | 找出改動在 diff 以外可能弄壞的地方，並實際跑程式證明安全 |
| thermo-nuclear-review | 嚴格審查分支：bug、破壞性改動、安全、開發體驗 |
| thermo-nuclear-code-quality-review | 嚴格審查可維護性：抽象、大檔案、義大利麵式條件 |
| thermos | 同時跑上面兩個審查，再合併結果 |
| benchmark-checklist | 回報效能數字前，先檢查量測方法對不對 |
| show-me-your-work | 長時間或無人值守的工作，留一份決策紀錄（TSV） |
| tdd | 只有你明確要求、或有便宜的測試目標時，才先寫失敗的測試 |

### 程式碼品質

| Skill | 用途 |
|---|---|
| deslop | 清掉 AI 寫出來的冗餘程式碼 |
| no-comments | 派 comment-sicko 找出多餘的註解並修掉 |
| correct | 找出 agent 在這個 repo 反覆犯的錯，改架構、型別、lint 或測試讓它不可能再犯 |
| typescript-best-practices | 編輯 .ts、.tsx 時的 TypeScript 準則 |

### PR 與 CI

| Skill | 用途 |
|---|---|
| babysit | 盯一個 PR：修 CI、處理簡單的 review 意見，直到可以合併 |
| fix-ci | 找出失敗的 PR 檢查，看 log 並修正 |
| fix-merge-conflicts | 不用互動就解決 merge conflict，再跑建置和測試 |
| get-pr-comments | 抓出目前 PR 的 review 意見並摘要 |
| make-pr-easy-to-review | 整理 commit 紀錄、改寫 PR 說明、加上給審查者的註記 |

### 驗證 skill 產生器

| Skill | 用途 |
|---|---|
| create-verification-skill | 幫專案產生一個「像使用者一樣操作 app」的驗證 skill |
| maintain-verification-skill | 定期檢查那個驗證 skill 是否還跟功能一致 |
| create-formal-verification-skill | 幫專案產生形式化驗證 skill（TLA+、Lean、Kani 等） |
| maintain-formal-verification-skill | 程式改了之後，把形式化驗證的模型更新回來 |

### 寫作

| Skill | 用途 |
|---|---|
| unslop | 刪掉任何文字裡的 AI 痕跡 |
| technical-writing | 技術寫作標準：Diátaxis 架構、Google 開發者文件風格 |
| reflect | 從這次對話找出值得留下的經驗，改進現有的 skill |

### 24 個原則（principle-*）

平常不用自己呼叫，由 poteto-mode 和其他 skill 在需要時載入。

| 原則 | 一句話 |
|---|---|
| attack-the-premise | 同一個前提的修法失敗兩次，就先驗證前提 |
| boundary-discipline | 檢查集中在系統邊界，內部信任型別 |
| build-the-lever | 寫工具來做事或證明，不要手動 |
| encode-lessons-in-structure | 同一句提醒講第二次，就改成 lint 或檢查 |
| exhaust-the-design-space | 沒有前例的設計，先做 2 到 3 個原型比較 |
| experience-first | 使用者體驗優先於實作方便 |
| explain-the-number | 相信一個數字之前，先找出它的瓶頸 |
| fix-root-causes | 追到第一個出錯的地方修 |
| foundational-thinking | 先把資料結構想對 |
| guard-the-context-window | 大量輸出交給 subagent，主對話只留摘要 |
| laziness-protocol | 偏好刪除和最小的改動 |
| make-operations-idempotent | 重跑幾次結果都一樣 |
| migrate-callers-then-delete-legacy-apis | 換新 API 時同一波改完呼叫端並刪掉舊的 |
| minimize-reader-load | 減少讀者要追的層數和隱藏狀態 |
| model-the-domain | 狀態多、分支多時，先把領域模型做出來 |
| never-block-on-the-human | 可以復原的事不要停下來問 |
| outcome-oriented-execution | 重寫時直接走向目標架構，不留過渡的相容層 |
| prove-it-works | 在真的成品上驗證，不是「編譯過了」 |
| redesign-from-first-principles | 加新需求時，從頭想設計 |
| separate-before-serializing-shared-state | 多個執行者共用狀態時，先拆開，不要先加鎖 |
| sequence-verifiable-units | 拆成每步都能驗證的小單位 |
| subtract-before-you-add | 先刪死碼，再加新東西 |
| test-behavior-not-implementation | 測試使用者看得到的行為 |
| type-system-discipline | 讓不合法的狀態無法表示 |

## 四、4 個 agent

| Agent | 用途 |
|---|---|
| poteto-agent | poteto-mode 派出去寫程式的 subagent |
| comment-sicko | 專門找多餘註解的 subagent（no-comments 用） |
| thermo-nuclear-review-subagent | thermo-nuclear-review 的審查員 |
| thermo-nuclear-code-quality-review-subagent | thermo-nuclear-code-quality-review 的審查員 |

## 五、和現有 skill 重疊的功能

| 功能 | pstack | 現有的 | 建議 |
|---|---|---|---|
| 用追問檢驗計畫 | interrogate | grill-me | interrogate 是讓對手模型挑戰程式碼和設計；grill-me 是問你本人。用途不同，都留 |
| 去除 AI 寫作痕跡 | unslop、technical-writing | sepia | sepia 比較完整，有中文規則和各種文件類型。寫中文文件用 sepia，寫英文技術文件用 technical-writing |
| 清理程式碼 | deslop、thermo-nuclear-code-quality-review | simplify（內建） | 重疊。一般小清理用 simplify，要嚴格審查才用 thermo-nuclear |
| 程式碼審查 | thermo-nuclear-review、thermos | code-review、security-review（內建） | 重疊。內建的比較輕，thermos 最嚴格 |
| 盯 PR 到合併 | babysit、fix-ci、fix-merge-conflicts | claude-mem 的 babysit、steward（內建） | 重疊最多，三個都會做。建議擇一 |
| 規劃 | architect、figure-it-out | claude-mem 的 make-plan、pathfinder | 重疊。poteto-mode 會自動挑 architect，用 pstack 時就不用 make-plan |
| 平行執行 | swarm、arena | claude-mem 的 do | 部分重疊。do 是照計畫分派，swarm 和 arena 是同時多做幾份 |
| 理解程式碼 | how、teach | floorplan、claude-mem 的 learn-codebase、smart-explore | how 用文字解釋；floorplan 畫成地圖 |
| 白話解釋 | bro、teach | claude-mem 的 what-the | 重疊 |
| 接手、回顧工作 | recall、ketchup、what-did-i-get-done | claude-mem 的 handoff、mem-search、standup、weekly-digests | 重疊。claude-mem 有完整的跨 session 記憶，recall 只看對話紀錄和現況 |
| 狀態圖、架構圖 | statechart | archify | statechart 會用 TLA+ 驗證；只要畫圖用 archify |
| 改進 skill | reflect、automate-me | skill-creator（claude.ai） | 部分重疊。skill-creator 從零建立；reflect 改既有的 |

重疊最多的是 PR 這組：pstack、claude-mem 和 Claude Code 內建的 steward 都會盯 PR，可能搶著被觸發。

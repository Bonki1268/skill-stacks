# floorplan

floorplan 把程式碼庫畫成一張可互動的地圖：每個子系統、模組、檔案和 HTTP 路由都有白話的名稱和一句說明，再用 import 和 HTTP 呼叫連起來，可以放大縮小看不同層級。

| 項目 | 內容 |
|---|---|
| 版本 | 0.6.3 |
| 作者 | Hayden Smith（[haydenschmitty/floorplan](https://github.com/haydenschmitty/floorplan)） |
| 授權 | MIT |
| 安裝方式 | `/plugin`，市集 `floorplan` |
| 內容 | 1 個 skill（floorplan），另有說明文件和測試 |
| 成本 | 每個 session 固定多約 300 token |
| 輸出 | 專案裡的 `floorplan/index.html`，一個自成一體的網頁，可以離線開 |
| Codex | 自己支援 Codex（見原 repo 的 `docs/codex.md`），不用靠倉庫建捷徑 |

用 `/floorplan:floorplan`，或直接說「幫我畫這個專案的架構」。

## 一、能做什麼

| 功能 | 說明 |
|---|---|
| 程式碼地圖 | 掃描一個或多個 repo，畫出子系統、模組、檔案、路由和它們之間的連線 |
| 藍圖 | 程式還沒寫之前，從 PRD 或規格文件畫出需要哪些部分、怎麼接在一起 |
| 健康檢查 | 在地圖上標出有問題的地方 |
| 引導流程 | 帶你沿著一條請求或功能的路徑走一遍 |
| 最近的工作 | 標出最近改過的部分 |
| 在地圖上問問題 | 對地圖提問，答案會標在對應的節點上 |
| 更新 | 程式改了之後只重算變動的部分，不用整張重畫 |

## 二、隱私

- 地圖在瀏覽器裡跑，版面引擎和字型都打包在檔案裡，可以離線用，不會送出任何東西。
- 沒有分析或統計、沒有要安裝的相依套件、沒有安裝腳本。
- 唯一的對外連線是「加入等候名單」，你自己報名才會送出。
- 本機伺服器只聽 `127.0.0.1`，同一個網路的其他電腦連不到。

## 三、和其他 skill 重疊的功能

| 功能 | floorplan | 其他的 | 建議 |
|---|---|---|---|
| 架構圖 | 程式碼庫地圖 | archify | floorplan 自動從程式碼畫出來；archify 畫任何架構、流程、時序圖，也能從文字描述畫 |
| 理解程式碼 | 互動地圖 | pstack 的 how、teach；claude-mem 的 learn-codebase、pathfinder | how 用文字解釋；pathfinder 會提出重構建議；floorplan 最適合第一次看陌生的專案 |
| 從規格規劃 | 藍圖 | pstack 的 architect；claude-mem 的 make-plan | 藍圖是畫面；architect 寫型別和介面；make-plan 寫步驟 |

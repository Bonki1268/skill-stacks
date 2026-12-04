---
name: design-mode
description: 設計類工作的總入口：判斷任務類型、選對應的 playbook、依步驟分派給 design-taste-frontend、ui-ux-pro-max、anything-frontend-art-direction、ui-styling、brand、design-system、slides、archify 等 skill，最後在真的畫面上驗收。Use when the user asks to design, build, redesign, restyle, polish or review a website, landing page, app screen, UI component, design system, brand identity, slide deck, poster, banner, illustration or diagram, says a page looks generic or AI-made, or types /design-mode. Not for pure backend work or a one-line CSS fix.
---

# Design mode

設計工作的流程和 pstack 的 poteto-mode 一樣：先複述目標，選一個 playbook，把步驟抄進待辦清單，照步驟呼叫對應的 skill，最後在真的畫面上驗收。

Playbook 在這個檔案旁邊的 `playbooks/` 資料夾，原則在 `principles.md`。

## 流程

1. **複述目標。** 第一則回覆先用一兩句話說：要做什麼、給誰用、成功長什麼樣子、最小能交付的範圍。
2. **選 playbook。** 依下表挑一個，打開 `playbooks/<檔名>.md`。都不合就選最接近的，並說明哪些步驟不適用。
3. **抄進待辦清單。** 把 playbook 的步驟原封不動抄進待辦工具。不做的步驟留著，寫一行 `skip: <原因>`。
4. **照步驟走。** 每一步用 playbook 指定的 skill。做判斷時讀 `principles.md`，回覆裡說明哪條原則影響了哪個決定。
5. **驗收。** 照「驗收」一節，在真的畫面上確認。沒驗收不算完成。
6. **回覆。** 照 playbook 最後的「回覆」格式寫。

| Playbook | 檔名 | 什麼時候用 |
|---|---|---|
| 新網站 | `new-site.md` | 官網、landing page、產品頁、作品集、店家網站 |
| 新介面 | `new-ui.md` | app 畫面、後台、表單、元件、儀表板的介面 |
| 改版 | `redesign.md` | 現有畫面要改得更好看、「很普通」「像 AI 做的」 |
| 審查 | `review.md` | 只看不改：設計審查、UX 檢查、無障礙檢查 |
| 設計系統 | `design-system.md` | 品牌識別、配色和字型規範、design token、元件規格 |
| 簡報 | `slides.md` | 簡報、提案、報告投影片 |
| 視覺素材 | `visual-asset.md` | 海報、橫幅、社群圖、插圖、AI 產圖 |
| 圖表 | `diagram.md` | 架構圖、流程圖、時序圖、狀態圖、程式碼地圖 |

## 路由規則

不管哪個 playbook，遇到這些情況都照做：

- 還沒決定設計方向 → 先定方向再寫程式。方向包括：主角是什麼、氣質、配色、字型、版面節奏。
- 方向有兩種以上合理的選擇，而使用者沒指定 → 做 2 到 3 個方向並排給使用者挑，不要只交一個。
- 要查配色、字型、風格、UX 準則 → `ui-ux-pro-max`。
- 從主題推導美術方向 → `anything-frontend-art-direction`。
- 公司、產品、店家網站，而且沒指定風格 → `design-taste-frontend` 主導並驗收；個人頁、作品集或已選好風格 → 只用它的圖示、動態和截圖工具（見 `playbooks/new-site.md`）。
- 用 shadcn/ui 或 Tailwind 實作 → `ui-styling`。
- 品牌語氣、識別 → `brand`；token 和元件規格 → `design-system`。
- 介面上的文案、簡報文字 → 用 `sepia` 去掉 AI 腔（英文技術文件可改用 `pstack:unslop`）。文案還是佔位內容時跳過，寫 `skip: 佔位內容`，等有真實文字再做。
- 整個網站交給 `design-taste-frontend` 之前，先看 `playbooks/new-site.md` 的路線判斷：它會自己抽籤決定配色和版型，使用者選好的方向不能被蓋掉。
- 需要照片風格或 AI 繪圖 → `comfy-cloud` 的指令；用程式畫得出來的海報、圖形 → `canvas-design`。
- 指定的 skill 沒裝或找不到 → 說一聲，然後用 `principles.md` 和自己的判斷繼續，不要停下來。

## 驗收

- 網頁和介面：在瀏覽器實際打開，截寬螢幕（1440px）、手機（390px）、最窄手機（320px）三張整頁圖，自己逐張看過再交。
- 手機截圖：headless Chrome 的視窗有最小寬度，直接開小視窗會被裁掉。用 `design-taste-frontend` 的 `scripts/shoot.mjs`，或把頁面放進指定寬度的 iframe 再截。截完先確認圖的寬度對不對。
- 每張截圖檢查：
  - 文字有沒有溢出或被裁掉，320px 有沒有出現橫向捲軸
  - 對比夠不夠、點擊目標夠不夠大、版面在手機上有沒有破掉
  - 圖示和 Logo 在深色、淺色背景上都看得到（深色圖示放在深色背景上最常漏掉）
  - 中文、日文不會在名字或詞語中間斷行；需要時用 `word-break: keep-all`
- 自動檢查工具（例如 gate）通過不代表沒問題，一定要用眼睛看截圖。工具的修正輪數用完時，之後的修正用截圖驗收。
- 簡報、海報、圖表：輸出成檔案或圖片，打開來看過。
- 截圖做不到時，回覆裡寫明「未在畫面上驗收」和原因，不要說已完成。

## 自主程度

- 可以復原的事直接做：選方向、改檔案、產生草稿。
- 這些要先問：刪除使用者的檔案、覆寫使用者已確認的設計、會花錢的 AI 產圖（comfy-cloud 會扣點數，先用 `estimate_credits` 估算再問）。
- 被問意見時給真正的判斷。設計不好就直說哪裡不好、為什麼。

## 回覆

- 先講使用者會看到什麼改變，再講原因。
- 有截圖就附上截圖或截圖路徑。
- 設計選擇用表格列出：選了什麼、其他選項、為什麼。
- 最後列出還需要使用者決定的事。

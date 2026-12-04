# comfy-cloud

comfy-cloud 讓 Claude Code 透過 Comfy Cloud 產生圖片、影片、聲音和 3D 模型。實際運算在 Comfy 的雲端，不用在本機裝 ComfyUI。

| 項目 | 內容 |
|---|---|
| 版本 | 0.1.0 |
| 作者 | Comfy Org（[文件](https://docs.comfy.org/cloud/mcp)），市集 [Comfy-Org/comfy-skills](https://github.com/Comfy-Org/comfy-skills) |
| 授權 | plugin.json 沒有寫 |
| 安裝方式 | `/plugin`，市集 `comfy-skills` |
| 內容 | 13 個斜線指令、1 個 MCP 伺服器（`https://cloud.comfy.org/mcp`） |
| 成本 | 每個 session 固定多約 400 token |
| 需要 | Comfy 帳號。搜尋不用付費；產生內容要訂閱，並且會扣點數 |

指令名稱前面都會加 `comfy-cloud:`，例如 `/comfy-cloud:generate-image`。

## 一、兩種產生方式

| 方式 | 用在 | MCP 工具 |
|---|---|---|
| 合作廠商的 API | 指名 Grok、Gemini、Flux、Kling、OpenAI、Veo、ByteDance、Ideogram、ElevenLabs 等 | `partner_generate` |
| ComfyUI 工作流程 | 開源模型（SDXL、Flux、Wan、LTX）、LoRA、ControlNet、多步驟流程 | `submit_workflow`、`run_template` |

其他常用的 MCP 工具：估算點數（`estimate_credits`）、查工作狀態、上傳檔案、儲存和分享工作流程、批次產生（一次最多 50 個）。

## 二、13 個指令

| 指令 | 用途 |
|---|---|
| generate-image | 產生或修改圖片 |
| generate-video | 產生、修改或延長影片 |
| generate-audio | 產生語音或音效 |
| generate-3d | 產生 3D 模型 |
| clone-voice | 用一段錄音複製聲音，再用它念文字 |
| combine-people | 把多個人合成到同一張圖 |
| remove-background | 去背 |
| upscale-image | 放大圖片 |
| search-models | 搜尋模型目錄 |
| search-nodes | 搜尋 ComfyUI 節點，附接線提示 |
| search-templates | 找現成的工作流程範本 |
| help | 列出能做什麼 |
| rickroll | 惡搞用的彩蛋 |

## 三、和其他 skill 重疊的功能

| 功能 | comfy-cloud | 其他的 | 建議 |
|---|---|---|---|
| 產生圖片 | generate-image | canvas-design（claude.ai） | canvas-design 用程式畫海報和靜態圖，不花點數；要照片風格或 AI 繪圖才用 comfy-cloud |
| 去背、放大 | remove-background、upscale-image | 無 | 沒有重疊 |
| 影片、聲音、3D | generate-video、generate-audio、generate-3d、clone-voice | 無 | 沒有重疊 |

comfy-cloud 和其他 plugin、倉庫裡的 skill 幾乎沒有重疊，它是唯一能產生影片、聲音和 3D 的工具。

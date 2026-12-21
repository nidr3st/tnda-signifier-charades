# 檔案導覽（白話一頁版）：每個檔案是什麼、先看哪個、在哪裡
> 給剛加入的組員與使用的 AI 工具。一頁 PNG：`00_docs/overview-images/file-guide.png`（可直接傳給組員）。最後更新：2026-12-21。

## 先看這幾個（約 10 分鐘）
0. **`00_docs/HANDOFF.md`**：總說明（做了什麼、怎麼玩、必須保留的條件、誰管什麼）。
1. **`00_docs/HANDOFF-ART.md`**：這次美術的範圍、哪些檔案可以換、改完怎麼測。
2. **`00_docs/proposal/spec-v6/spec.md`**：遊戲在做什麼（一句話：高雄與阿姆斯特丹各一位，互相完成對方城市的一天）。
3. **這份導覽**：每個資料夾在哪裡、做什麼用。

## 資料夾地圖
| 位置 | 是什麼 | 誰會用到 |
|---|---|---|
| `README.md`、`AGENTS.md` | 入口與接手規則（給人與 AI 工具） | 所有人 |
| `00_docs/proposal/` | 規格、劇本、交接單（已定稿） | 想知道玩法時看，美術不需修改 |
| `00_docs/flowcharts/v9-2/` | 現行流程圖（網頁版，圖片為 WebP，在 `png/`） | 想看「一局怎麼進行」時 |
| `00_docs/art-direction/` | 美術風格評估與素材來源建議 | 美術 |
| `00_docs/research/` | 技術查證與測試說明（連線、手機） | 維護者；一般組員可略過 |
| `00_docs/overview-images/` | 一頁圖總覽（含本導覽 PNG） | 所有人 |
| `01_proto-web/` | **網頁原型本體**：打開就能玩的頁面與程式 | 所有人 |
| `01_proto-web/assets/avatar-kit/` | **造型庫圖檔**（人物部件、場景、貼紙、圖示） | **美術主要在這裡換圖** |
| `01_proto-web/css/ui.css` | 介面配色與字體 | 美術 |
| `01_proto-web/render/` | 畫圖程式（紙片拼貼畫法） | 美術可改 4 支，其餘已定稿 |
| `01_proto-web/data/content.json` | 牌與任務文字 | 組員提供內容 |
| `03_collage-render/` | 造型庫說明與風格文件（STYLE.md） | 美術 |
| `04_tools/` | 自動檢查腳本 | 開 PR 前跑，看有沒有錯誤項目 |
| `ASSETS.md` | 所有圖、音、字型的來源與授權登記表 | **新增素材一定要填** |

## 打開網站看看（5 分鐘）
在 repo 根目錄執行 `python3 01_proto-web/tools/server.py 8790`，瀏覽器開：
- 大螢幕：`http://localhost:8790/stage.html`
- 高雄手機：`/play.html?me=khh`；阿姆斯特丹手機：`/play.html?me=ams`
- 造型頁：`/costume.html`

## 我是美術，我的流程
1. 讀 HANDOFF-ART.md → 2. 從 `art/主題` 開分支 → 3. 在可改的位置換圖或調色 → 4. 跑 `check_art_assets.py`、`check_art_scope.py` → 5. 截圖改前改後 → 6. 用[回報單](ART-REPORT.md)寫 PR 說明並登記 ASSETS.md。

## 其他說明
- 人物形象採「造型版」，具體造型尚在討論；聲音由聲音負責人處理（見 HANDOFF-ART.md 第 6 節）。
- 版本號很多時看 `VERSIONS.md`（哪個是現行版）；新檔放哪看 `00_docs/FILING-RULES.md`。

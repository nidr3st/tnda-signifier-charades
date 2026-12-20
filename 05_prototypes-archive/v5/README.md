# v5：拼貼美術皮膚＋8 題題庫＋大螢幕／手機選卡（第一版交付）

**這是示意用原型，不是成品。** 動作是程式依骨架算出來的預錄，不是真人錄影；阿姆斯特丹的動作與荷蘭文小字未經當地組員確認。

## 跑起來（三種，由簡到繁）
1. **單機看畫面**：在 `gesture-proto/` 資料夾執行 `python3 -m http.server 8765`，瀏覽器開 `http://localhost:8765/v5/stage.html?auto&bots=14`（自動播＋14 個模擬觀眾）。
2. **單機＋手機分頁**：同上但不加參數，再開一個分頁 `http://localhost:8765/v5/play.html`（同一瀏覽器的分頁會互通）。空白鍵＝下一步。
3. **區網真手機**：`python3 v5/tools/server.py`（在 gesture-proto/ 上層資料夾），大螢幕開它印出的網址，手機連同一個 Wi-Fi 掃 QR。**尚未在現場 Wi-Fi 實測。**

## 截圖／除錯用網址參數
`stage.html?q=Q03&jump=s1|s2|s3|rv`：直接跳到第 N 題的線索階段 1／2／3 或揭曉。`play.html?demo=lock|watch|reveal`：手機端三種狀態。S 鍵換皮膚（collage／stick／khh／ams）。

## 一題怎麼走（對應流程圖 v3）
0–2 秒線索 1（只有頭和身體，手腳虛線）→ 2 秒線索 2（手腳、殘影、手腕軌跡；**手機選項此時才開**）→ 5 秒線索 3（道具、城市小字貼上）→ 12 秒或全員作答 → 揭曉（另一城市的版本並排、紅線連起兩張小字）。

## 檔案
- `stage.html`／`play.html`：大螢幕／手機。`core/`：遊戲規則、骨架、網路。
- `render/collage_kit.js`（拼貼元件，來自 collage-style）、`render/skin_collage.js`（雙城證物板；**要換美術改這支**）、`render/avatar.js`＋`skin_v3.js`（舊皮膚）。
- `questions.json`：8 題（格式見 handoff 第 4 節）。`clips/`：13 段 5 秒預錄骨架，由 `tools/gen_bank_clips.py` 依 gesture-bank 產生。
- `images/`：自審截圖。

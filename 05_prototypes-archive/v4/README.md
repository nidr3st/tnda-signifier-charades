# v4：錄 5 秒骨架／預錄題庫／大螢幕＋手機選卡
## 跑起來（全部免費、不租主機、不呼叫付費 API）
- **區網同步（建議）**：`python3 v4/tools/server.py`（在 gesture-proto/ 上層資料夾，或用絕對路徑）。大螢幕開 `http://localhost:8000/v4/stage.html`（有 QR），手機連同一個 Wi-Fi 掃碼。伺服器只轉傳訊息，用筆電當主機，只用標準庫。
- **單機示範（完全離線、沒有 server.py）**：任何靜態伺服器，例如 `python3 -m http.server`；大螢幕與手機頁開在**同一個瀏覽器**不同分頁，用 BroadcastChannel 同步。
- 沒手機：大螢幕按 `B` 或網址 `?bots=14` 有模擬觀眾；`?auto` 全自動輪播展示；`S` 換皮膚。
- 空白鍵＝下一步（開始／提前揭曉／下一題）。
## 結構
- `core/skeleton.js` 骨架格式 clip（14 點×15fps×5s≈13KB json）、錄製器、MediaPipe 轉換
- `core/game.js` 規則（lobby→watch→reveal，計分）；`core/net.js` 傳輸；`tools/server.py` 轉傳
- `render/avatar.js` 渲染層介面；`render/skin_v3.js` 現有化身。**換拼貼皮膚**＝新增 `render/skin_collage.js`，呼叫 `Avatar.register('collage',{bg,draw(ctx,c,j)})`，再在 stage.html 引入並把 CITY 對應改掉
- `clips/*.json` 預錄骨架；`questions.json` 佔位題目 `{clip,answer,distractors[3]}`（題庫討論串直接取代）
- `record.html` 錄製：示範動作或鏡頭 → 倒數 3 秒錄 5 秒 → 下載 json 或存進瀏覽器題庫（大螢幕會自動載入）
## 未實測
- 真人鏡頭姿態辨識（headless 無人像，只驗證模型能載入、錄製流程用示範動作跑通）
- 真實手機＋區網（用多個瀏覽器分頁模擬手機）；校園／展場 Wi-Fi 若開 client isolation 手機會連不到，備案：手機開熱點給筆電，或用單機示範
